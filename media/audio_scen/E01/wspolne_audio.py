#!/usr/bin/env python3
"""Wspolne funkcje pomiaru i miksu dla pelnego audio scen 7 i 8 (ZERO-E01-AUDIO-016).
Metoda mowy jak AUDYT_czasow_dialogow_E01.md: mono 48 kHz, szczyt w ramkach 10 ms, mowa = >= 3 kolejne ramki > -35 dBFS.
Uruchamiac z katalogu repozytorium (sciezki wzgledne)."""
import json, re, subprocess
import numpy as np

SR = 48000


def load(path, sr=SR, mono=True):
    """Plik -> float32 (mono: [n]; stereo: [n,2]) przez ffmpeg."""
    ch = 1 if mono else 2
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', str(ch), '-ar', str(sr), '-f', 'f32le', '-'])
    x = np.frombuffer(raw, np.float32).copy()
    return x if mono else x.reshape(-1, 2)


def write_wav(path, x, sr=SR, codec='pcm_s24le'):
    x = np.asarray(x, np.float32)
    ch = 1 if x.ndim == 1 else x.shape[1]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', str(ch), '-i', '-',
                          '-c:a', codec, path], stdin=subprocess.PIPE)
    p.communicate(x.astype(np.float32).tobytes())
    assert p.returncode == 0, path


def frames_db(x, sr=SR, ms=10):
    n = int(sr * ms / 1000); m = len(x) // n
    pk = np.abs(x[:m * n]).reshape(m, n).max(1)
    return 20 * np.log10(pk + 1e-12)


def speech_segments(x, sr=SR, thr=-35.0, minf=3, ms=10):
    """Odcinki mowy [(od_s, do_s)] w sygnale mono: >= minf kolejnych ramek > thr. Pauzy = przerwy miedzy odcinkami."""
    db = frames_db(x, sr, ms); on = db > thr; seg = []; i = 0; n = len(on)
    while i < n:
        if on[i]:
            j = i
            while j < n and on[j]: j += 1
            if j - i >= minf: seg.append([i, j])
            i = j
        else:
            i += 1
    out = []
    for a, b in seg:  # scal odcinki - pojedyncze krotkie wyskoki ponizej minf nie przerywaja pauzy
        out.append([a * ms / 1000, b * ms / 1000])
    return out


def speech_span(path):
    x = load(path); s = speech_segments(x)
    return (s[0][0], s[-1][1], len(x) / SR, s) if s else (None, None, len(x) / SR, s)


def ebur(path_or_args):
    """Zintegrowana glosnosc I [LUFS] i true peak [dBTP] z ffmpeg ebur128 (na pliku)."""
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path_or_args, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
    tp = float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', o)[-1])
    return I, tp


def momentary(path):
    """Glosnosc chwilowa M (400 ms, co 100 ms) z ffmpeg ebur128 metadata -> (t[s], M[LUFS])."""
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=metadata=1,ametadata=print:key=lavfi.r128.M',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    t = [float(v) for v in re.findall(r'pts_time:([\d.]+)', o)]
    m = [float(v) for v in re.findall(r'lavfi\.r128\.M=(-?[\d.]+|-inf)', o)]
    n = min(len(t), len(m))
    return np.array(t[:n]), np.array(m[:n])


def gated_lufs(blocks_m):
    """Calka BS.1770 po blokach M (bramka -70 LUFS i -10 LU)."""
    b = np.asarray([v for v in blocks_m if v > -70])
    if not len(b): return None
    e = 10 ** (b / 10); L = 10 * np.log10(e.mean())
    b2 = b[b > L - 10]
    return float(10 * np.log10((10 ** (b2 / 10)).mean()))


def f0_yin(x, sr=SR, fmin=60, fmax=400, hop=0.01, win=0.04, thr=0.15):
    """YIN (wektorowo, funkcja roznicowa przez FFT): F0 [Hz] na ramke (np.nan gdy bezdzwieczne / cisza < -35 dBFS)."""
    w = int(win * sr); h = int(hop * sr); tmin = int(sr / fmax); tmax = int(sr / fmin)
    L = w + tmax; starts = np.arange(0, len(x) - L, h)
    if not len(starts): return np.array([])
    F = np.stack([x[s:s + L] for s in starts]).astype(np.float64)
    nfft = 1 << int(np.ceil(np.log2(2 * L)))
    A = np.fft.irfft(np.fft.rfft(F, nfft) * np.conj(np.fft.rfft(F[:, :w], nfft)), nfft)[:, :tmax + 1]
    e = np.cumsum(F ** 2, 1); e0 = e[:, w - 1]
    et = np.stack([e[:, t + w - 1] - (e[:, t - 1] if t > 0 else 0) for t in range(tmax + 1)], 1)
    d = e0[:, None] + et - 2 * A; d[:, 0] = 0
    c = np.cumsum(d[:, 1:], 1); dn = np.ones_like(d); dn[:, 1:] = d[:, 1:] * np.arange(1, tmax + 1) / np.maximum(c, 1e-12)
    out = np.full(len(starts), np.nan)
    loud = np.abs(F[:, :w]).max(1) >= 10 ** (-35 / 20)
    for i in np.where(loud)[0]:
        idx = np.where(dn[i, tmin:] < thr)[0]
        if not len(idx): continue
        t = idx[0] + tmin
        while t + 1 <= tmax and dn[i, t + 1] < dn[i, t]: t += 1
        out[i] = sr / t
    return out
