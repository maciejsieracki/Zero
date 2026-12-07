#!/usr/bin/env python3
"""Scena 0 (czolowka), runda 2: osobne sciezki z narzedzia zrodlowego narzedzia/zloz_audio_scen.py (galaz '0', miks 62 s)
-> to samo ciecie co media/scena0/montaz/skroc_scene0_35s.sh (atrim + fade 30 ms na kazdym odcinku) -> regresja pliku
finalnego E01_SCENA00_ADAM_Czolowka.mp4 wzgledem [muzyka, tlo] (sprawdzenie, ze to ta sama wersja) i glosnosc skladowych.
Porownanie z wzorcem: glosnosc skladowej muzyki sceny 5 (podglad v8 - v7) w oknach bez dialogu (przed + po).
Wynik: media/miks_kontrola/scena0_skladowe_runda2.json (+ wav skladowych w katalogu tymczasowym)."""
import json, os, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, 'narzedzia'); sys.argv = ['x', 'brak']   # ONLY={'brak'} -> import bez budowania
import zloz_audio_scen as Z
TMP = tempfile.mkdtemp(prefix='s0_r2_'); SR = 44100
SEG = [(0.0, 4.0), (4.0, 8.0), (10.04, 13.54), (16.08, 19.58), (22.13, 25.63), (29.17, 32.67), (34.21, 37.71), (41.25, 45.25), (56.0, 58.5), (59.0, 62.0)]
EV = [Z.fx('S0_pianino_A4', 2.0, target=-14, kind='muzyka'), Z.fx('S0_pianino_A4', 6.0, target=-14, kind='muzyka'),
      Z.fx('S0_pianino_Bb4', 11.0, target=-14, kind='muzyka'),
      Z.fx('S0_pianino_A4', 22.5, target=-16, kind='muzyka'), Z.fx('S0_pianino_A4', 23.7, target=-16, kind='muzyka'),
      Z.fx('S0_pianino_A4', 31.0, target=-18, kind='muzyka'), Z.fx('S0_pianino_A4', 42.0, target=-12, kind='muzyka'),
      Z.fx('S0_pad_Amoll', 29.5, target=-30, fade_in=4, fade_out=3, kind='muzyka')]   # = galaz '0' zloz_audio_scen.py
BG = 'media/scena0/tlo/tlo_scena0_A_C_62s.mp3'


def wav_build(name, bg_gain, events):
    """Z.build zapisuje mp3 128k; tu ta sama sciezka filtrow, ale wynik PCM (podmiana kodeka w wywolaniu ffmpeg)."""
    out = os.path.join(TMP, name + '.mp3'); orig = Z.subprocess.check_call
    def cc(cmd, *a, **k):
        i = cmd.index('libmp3lame'); cmd = cmd[:i - 1] + ['-c:a', 'pcm_f32le', '-f', 'wav'] + cmd[i + 3:]
        return orig(cmd, *a, **k)
    Z.subprocess.check_call = cc
    try: Z.build(out, 62, BG, bg_gain, [], events)
    finally: Z.subprocess.check_call = orig
    return out


def dec(p, filt=None):
    a = ['ffmpeg', '-v', 'error', '-i', p] + (['-af', filt] if filt else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.check_output(a), np.float32).astype(np.float64).reshape(-1, 2)


def tnij(x):
    parts = []
    for a, b in SEG:
        s = x[int(round(a * SR)):int(round(b * SR))].copy(); f = int(0.03 * SR); r = np.linspace(0, 1, f)[:, None]
        s[:f] *= r; s[-f:] *= r[::-1]; parts.append(s)
    return np.vstack(parts)


def lufs(x):
    w = os.path.join(TMP, 'm.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', w], input=x.astype(np.float32).tobytes(), check=True)
    import re
    r = subprocess.run(['ffmpeg', '-nostats', '-i', w, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    s = r[r.rfind('Summary:'):]
    return float(re.search(r'I:\s*(-?[\d.]+) LUFS', s).group(1)), float(re.search(r'Peak:\s*(-?[\d.]+|-inf) dBFS', s).group(1))


def main():
    muz = tnij(dec(wav_build('muzyka', -200, EV))); tlo = tnij(dec(wav_build('tlo', 0, [])))
    fin = dec('media/E01_ADAM_sceny_finalne/E01_SCENA00_ADAM_Czolowka.mp4')
    n = min(len(fin), len(muz), len(tlo)); out = dict(dlugosc_s=round(n / SR, 3), regresja={})
    for ch in range(2):
        X = np.stack([muz[:n, ch], tlo[:n, ch]], 1); g, *_ = np.linalg.lstsq(X, fin[:n, ch], rcond=None)
        r = fin[:n, ch] - X @ g
        out['regresja']['LP'[ch]] = dict(muzyka_dB=round(20 * np.log10(abs(g[0])), 2), tlo_dB=round(20 * np.log10(abs(g[1])), 2),
                                        R2=round(float(1 - np.sum(r ** 2) / np.sum(fin[:n, ch] ** 2)), 4))
    out['muzyka_LUFS'], out['muzyka_TP_dBTP'] = lufs(muz[:n]); out['tlo_LUFS'], _ = lufs(tlo[:n]); out['calosc_LUFS_final'], out['calosc_TP_final'] = lufs(fin[:n])
    # wzorzec: skladowa muzyki sceny 5 (podglad v8 - v7) w oknach bez dialogu, glosnosc zintegrowana po sklejeniu okien
    a = dec('media/muzyka/E01/podglad/E01_SCENA05_z_muzyka_podglad_v8.mp4'); b = dec('media/E01_ADAM_sceny_finalne/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4')
    m = min(len(a), len(b)); r5 = a[:m] - b[:m]
    okna = [(2.1, 5.41), (96.07, 106.64)]
    out['wzorzec_sc5_muzyka_bez_dialogu_LUFS'] = lufs(np.vstack([r5[int(x * SR):int(y * SR)] for x, y in okna]))[0]
    out['wzorzec_sc5_okna_s'] = okna
    out['piki_plikow_nut_dBFS'] = {k: float(subprocess.run(['ffmpeg', '-hide_banner', '-i', f'media/dzwieki_dodatkowe/{k}.mp3', '-af', 'volumedetect', '-f', 'null', '-'],
                                   capture_output=True, text=True).stderr.split('max_volume: ')[1].split(' dB')[0]) for k in ('S0_pianino_A4', 'S0_pianino_Bb4', 'S0_pad_Amoll')}
    out['wzmocnienie_nut_wzgl_pliku_dB'] = {'A4 (cel szczytu -14/-16/-18/-12)': [round(t - out['piki_plikow_nut_dBFS']['S0_pianino_A4'], 1) for t in (-14, -16, -18, -12)],
                                            'Bb4 (cel -14)': round(-14 - out['piki_plikow_nut_dBFS']['S0_pianino_Bb4'], 1),
                                            'pad (cel -30)': round(-30 - out['piki_plikow_nut_dBFS']['S0_pad_Amoll'], 1)}
    np.save(os.path.join(TMP, 'muz.npy'), muz[:n]); np.save(os.path.join(TMP, 'tlo.npy'), tlo[:n]); out['tmp'] = TMP
    json.dump(out, open('media/miks_kontrola/scena0_skladowe_runda2.json', 'w'), ensure_ascii=False, indent=1); print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
