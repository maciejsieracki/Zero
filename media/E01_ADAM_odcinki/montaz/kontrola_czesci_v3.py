#!/usr/bin/env python3
"""Kontrola czesci E01 v3 (jak v2; zrodla z lukami PTS porownywane na osi PTS zrodla: fps=24 powtarza klatke;
  test dodatkowy: przesuniecie obrazu i audio w punktach co 5 s po kazdej luce do konca sceny).
Wersja v2 (ZERO-E01-MONTAZ-012, ECHO-200): pomiar z gotowych plikow.
- dodatkowo: true peak (ebur128 peak=true) i mowa LUFS kazdej sceny w gotowej czesci vs plik zrodlowy;
  regula mowy jak media/miks_kontrola/pomiar_poziomow_sc0-6.py (bloki M 400 ms, okno [p1-0,3; p2+0,3],
  prog max(P10+10, P95-20), bramkowanie wzgledne -10 LU); p1/p2 przepisane z tamtego pliku (tylko odczyt).
- klatki (pakiety) i probki audio (po zdekodowaniu) vs suma scen
- blackdetect / silencedetect: zdarzenia w oknie +-2 s wokol zlaczy, porownane z krawedziami zrodel
- synchronizacja: przesuniecie audio (korelacja z audio zrodla, probki) i obrazu (najlepsza klatka wg PSNR)
  na koncu kazdej sceny
- jakosc: SSIM / PSNR obrazu kazdej sceny wzgledem pliku zrodlowego
Uzycie: python3 kontrola_czesci_v1.py sklad.json wynik.json
"""
import json, re, subprocess, sys
import numpy as np

FPS, SR = 24, 48000


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def klatki(p):
    o = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
             "stream=nb_read_packets", "-of", "csv=p=0", p]).stdout
    return int(o.strip())


def audio(p, start=None, dur=None, src_shift=0.0):
    cmd = ["ffmpeg", "-v", "error"]
    cmd += ["-i", p]
    af = f"aresample={SR}"
    if start is not None:
        af += f",atrim=start={start + src_shift:.6f}:duration={dur:.6f}"
    cmd += ["-map", "0:a:0", "-af", af, "-ac", "1", "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.float32)


def detekcje(p):
    e = run(["ffmpeg", "-v", "info", "-i", p, "-vf", "blackdetect=d=0.04:pix_th=0.10", "-af",
             "silencedetect=n=-60dB:d=0.1", "-f", "null", "-"]).stderr
    black = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)]
    ss = [float(x) for x in re.findall(r"silence_start: ([-\d.]+)", e)]
    se = [float(x) for x in re.findall(r"silence_end: ([-\d.]+)", e)]
    sil = list(zip(ss, se + [None] * (len(ss) - len(se))))
    return black, sil


def lag_audio(out, src, scena, t_out, okno=4.0):
    """Przesuniecie audio czesci wzgledem zrodla w oknie konczacym sie na t_out (czas w czesci)."""
    t_src = t_out - scena["start_s"]
    a = audio(out, t_out - okno, okno)
    b = audio(src, t_src - okno - 0.05, okno + 0.1, scena["audio_przesuniecie_glowy_s"])
    n = min(len(a), int(okno * SR))
    a = a[:n]
    c = np.correlate(b, a, mode="valid")  # b dluzsze o 0,1 s
    cs = np.concatenate([[0.0], np.cumsum(b.astype(np.float64) ** 2)])
    nb = np.sqrt(cs[n:n + len(c)] - cs[:len(c)]) + 1e-12
    v = c / ((np.linalg.norm(a) + 1e-12) * nb)
    lag = int(np.argmax(v)); best = v[lag]
    return int(lag - int(0.05 * SR)), float(best)


def vf_src(scena):
    if scena.get("luki_pts"):
        return f"setpts=PTS-STARTPTS,fps=24:round=near,trim=end_frame={scena['klatki']},setpts=N/24/TB"
    return "setpts=N/24/TB"


def lag_obraz(out, src, scena, kl_out):
    """Najlepiej pasujaca klatka zrodla (+-2) do klatki kl_out czesci, wg PSNR."""
    kl_src = kl_out - scena["start_klatka"]
    def ram(p, k, pre="null"):
        return subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"{pre},select=eq(n\\,{k})", "-vframes", "1",
                               "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    x = np.frombuffer(ram(out, kl_out), np.uint8).astype(float)
    wyn = {}
    for d in range(-2, 3):
        k = kl_src + d
        if k < 0 or k >= scena["klatki"]:
            continue
        y = np.frombuffer(ram(src, k, vf_src(scena)), np.uint8).astype(float)
        if len(y) != len(x):
            continue
        mse = np.mean((x - y) ** 2)
        wyn[d] = 99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)
    d = max(wyn, key=wyn.get)
    return d, round(wyn[d], 2), {k: round(v, 2) for k, v in wyn.items()}


def jakosc(out, src, scena):
    a, b = scena["start_klatka"], scena["start_klatka"] + scena["klatki"]
    e = run(["ffmpeg", "-v", "info", "-i", out, "-i", src, "-lavfi",
             f"[0:v]trim=start_frame={a}:end_frame={b},setpts=N/24/TB[x];[1:v]{vf_src(scena)}[y];"
             "[x]split[x1][x2];[y]split[y1][y2];[x1][y1]ssim;[x2][y2]psnr=stats_file=/dev/stderr", "-f", "null", "-"]).stderr
    ssim = float(re.search(r"SSIM .*All:([\d.]+)", e).group(1))
    psnr = re.search(r"PSNR .*average:([\d.inf]+)", e).group(1)
    ramki = [float(x) for x in re.findall(r"psnr_avg:(inf|[0-9]+\.[0-9]+)", e)]
    return ssim, float(psnr), min(ramki), len(ramki)

import os, tempfile
P12 = {"1": (33.70, 34.86), "2": (19.785, 70.641), "3": (12.051, 51.877), "T-10": (3.427, 22.0),
       "4": (6.52, 66.45), "5": (6.005, 95.475), "6": (5.51, 56.905)}
TMP = tempfile.mkdtemp()


def wav(x, name):
    w = os.path.join(TMP, name)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", w],
                   input=x.astype(np.float32).tobytes(), check=True)
    return w


def stereo(p, start_sample=0, n=None, head=0.0):
    af = f"aresample={SR}" + (f",atrim=start={head:.6f}" if head else "")
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-map", "0:a:0", "-af", af, "-ac", "2",
                                      "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    x = x.reshape(-1, 2)
    return x[start_sample:start_sample + n] if n else x[start_sample:]


def ebur(p):
    r = run(["ffmpeg", "-v", "verbose", "-nostats", "-i", p, "-af", "ebur128=peak=true:framelog=verbose", "-f", "null", "-"]).stderr
    ms = [(float(t), -200.0 if m == "-inf" else float(m)) for t, m in re.findall(r"t:\s*([\d.]+)\s+TARGET:\S+ LUFS\s+M:\s*(-?[\d.]+|-inf)", r)]
    summ = r[r.rfind("Summary:"):]
    I = float(re.search(r"I:\s*(-?[\d.]+) LUFS", summ).group(1))
    TP = float(re.search(r"Peak:\s*(-?[\d.]+|-inf) dBFS", summ).group(1))
    return I, TP, np.array(ms)


def gated(Mv):
    Mv = np.asarray(Mv); Mv = Mv[Mv > -70]
    if len(Mv) == 0: return None
    e = lambda x: -0.691 + 10 * np.log10(np.mean(10 ** ((x + 0.691) / 10)))
    rel = e(Mv) - 10; Mv = Mv[Mv > rel]
    return round(float(e(Mv)), 2)


def mowa(p, nr, przes):
    I, TP, Ms = ebur(p)
    if nr not in P12:
        return I, TP, None
    p1, p2 = P12[nr][0] - przes, P12[nr][1] - przes
    t_c = Ms[:, 0] - 0.2; okn = (t_c >= p1 - 0.3) & (t_c <= p2 + 0.3) & (Ms[:, 0] >= 0.4); Mw = Ms[okn, 1]
    thr = max(np.percentile(Mw, 10) + 10, np.percentile(Mw, 95) - 20)
    return I, TP, gated(Ms[okn & (Ms[:, 1] >= thr), 1])


def poziomy(out, s):
    n = s["klatki"] * 2000
    a = stereo(out, int(round(s["start_s"] * SR)), n)
    b = stereo(s["plik"], 0, n, s["audio_przesuniecie_glowy_s"])
    Ia, TPa, Ma = mowa(wav(a, "a.wav"), s["nr"], s["audio_przesuniecie_glowy_s"])
    Ib, TPb, Mb = mowa(wav(b, "b.wav"), s["nr"], s["audio_przesuniecie_glowy_s"])
    return {"czesc": {"I_LUFS": Ia, "TP_dBTP": TPa, "mowa_LUFS": Ma}, "zrodlo_przyciete": {"I_LUFS": Ib, "TP_dBTP": TPb, "mowa_LUFS": Mb},
            "TP_ponad_-1dBTP": TPa > -1.0, "mowa_w_celu_-20,5+-1": (Ma is None) or abs(Ma + 20.5) <= 1.0}



def main():
    sklad = json.load(open(sys.argv[1]))
    W = {}
    for nazwa, cz in sklad.items():
        out = cz["plik"]
        kl = klatki(out)
        pr = len(audio(out))
        black, sil = detekcje(out)
        sceny = cz["sceny"]
        zlacza = [s["start_s"] for s in sceny[1:]]
        wynik = {"klatki_plik": kl, "klatki_suma_scen": cz["klatki_suma_scen"],
                 "obraz_s": kl / FPS, "audio_probki": pr, "audio_s": pr / SR,
                 "audio_minus_obraz_ms": round((pr / SR - kl / FPS) * 1000, 2),
                 "black_wszystkie": black, "cisza_wszystkie": sil, "zlacza": []}
        for t in zlacza:
            wynik["zlacza"].append({
                "t_s": t,
                "black_w_oknie_2s": [b for b in black if b[1] > t - 2 and b[0] < t + 2],
                "cisza_w_oknie_2s": [s for s in sil if (s[1] or 1e9) > t - 2 and s[0] < t + 2]})
        # krawedzie zrodel (czy czern/cisza jest juz w zrodle)
        wynik["sceny"] = []
        for s in sceny:
            sb, ss = detekcje(s["plik"])
            d = s["klatki"] / FPS
            t_end = s["start_s"] + d
            la, kor = lag_audio(out, s["plik"], s, t_end - 0.1)
            lo = lag_obraz(out, s["plik"], s, s["start_klatka"] + s["klatki"] - 3)
            lo0 = lag_obraz(out, s["plik"], s, s["start_klatka"] + 2)
            ssim, psnr, psnr_min, n_por = jakosc(out, s["plik"], s)
            poz = poziomy(out, s)
            po_luce = []
            for i0, t_luki, _ in s.get("luki_pts", []):
                t = t_luki - s["audio_przesuniecie_glowy_s"] + 0.1
                while t < s["klatki"] / FPS - 0.2:
                    k = s["start_klatka"] + int(t * FPS)
                    lo_ = lag_obraz(out, s["plik"], s, k)
                    la_, kor_ = lag_audio(out, s["plik"], s, s["start_s"] + t + 0.5, okno=1.0)
                    po_luce.append({"t_w_scenie_s": round(t, 3), "obraz_przesuniecie_klatek": lo_[0], "psnr": lo_[1],
                                    "audio_przesuniecie_probek": la_, "korelacja": round(kor_, 4)})
                    t += 5.0
            wynik["sceny"].append({
                "nr": s["nr"], "plik": s["plik"], "start_s": s["start_s"], "klatki": s["klatki"],
                "zrodlo_black_krawedzie": [b for b in sb if b[0] < 2 or b[1] > d - 2],
                "zrodlo_cisza_krawedzie": [x for x in ss if x[0] < 2 or (x[1] or 1e9) > d - 2],
                "koniec_sceny_audio_przesuniecie_probek": la, "korelacja": round(kor, 4),
                "koniec_sceny_obraz_przesuniecie_klatek": lo[0], "obraz_psnr_dopasowania": lo[1],
                "poczatek_sceny_obraz_przesuniecie_klatek": lo0[0],
                "ssim": ssim, "psnr_dB": psnr, "psnr_min_klatki_dB": psnr_min, "klatek_porownanych": n_por, "poziomy": poz, "luki_pts_zrodla": s.get("luki_pts", []), "test_po_luce": po_luce})
        W[nazwa] = wynik
        I, TP, _ = ebur(out)
        wynik["calosc_I_LUFS"], wynik["calosc_TP_dBTP"] = I, TP
        print(json.dumps({nazwa: {k: v for k, v in wynik.items() if k not in ("sceny",)}}, ensure_ascii=False))
        for s in wynik["sceny"]:
            print(json.dumps(s, ensure_ascii=False))
    json.dump(W, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)


main()
