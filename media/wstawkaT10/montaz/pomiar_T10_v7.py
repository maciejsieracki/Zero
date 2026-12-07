#!/usr/bin/env python3
"""Pomiary wstawki T-10 v7 (ZERO-E01-T10-WIDEO-010 runda 7, ECHO-195), z GOTOWYCH plikow, bez kosztu:
 1. dzingiel metoda Evaluatora (regresja (z muzyka - bez muzyki) wzgledem surowego pliku), okna korpus 0,75-2,0, ogon 2,0-2,8,
    srednio 0,6-2,8, poczatek 0-0,25; resztka dzingla 2,9 s-pierwsze slowo; trzask na starcie.
 2. pierwsze slowo po cieciu: z dzwieku v7 bez muzyki (RMS 10 ms; prog = tlo 1,0-2,8 s + 12 dB, trwale 50 ms).
 3. obraz: v7 kl. 0-69 vs v6 kl. 0-69, v7 kl. 70-563 vs v6 kl. 114-607 (PSNR); pasek (czerwona linia y 380-383).
 4. dzwiek: v7 od 2,917 s vs v6 od 4,750 s (roznica do konca wyciszenia), koniec: obwiednia 23,0-23,5 s, ostatnie probki.
Uzycie: python3 -I media/wstawkaT10/montaz/pomiar_T10_v7.py"""
import json, subprocess
import numpy as np
SR = 48000; FPS = 24; SS = 44 / FPS
Z = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v7.mp4'
Z6 = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v6.mp4'
B = 'media/wstawkaT10/montaz/T10_v7_bez_muzyki.mp4'
B6 = 'media/wstawkaT10/montaz/T10_v6_bez_muzyki.mp4'
J = 'media/muzyka/E01/E01_M_wstawkaT10_dzingiel_TV_v2a.mp3'
def dec(p, ch=1):
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0', '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']), np.float32).astype(np.float64)
    return x if ch == 1 else x.reshape(-1, 2)
def rms_db(v): return float(20 * np.log10(np.sqrt((v ** 2).mean()) + 1e-12))
a, b, m = dec(Z), dec(B), dec(J)
n = min(len(a), len(b)); r = a[:n] - b[:n]; M = np.zeros(n); M[:min(n, len(m))] = m[:min(n, len(m))]
i0, j0 = int(0.6 * SR), int(2.8 * SR); x = r[i0:j0]
lag = max(range(-4800, 4801), key=lambda L: abs(np.dot(x, M[i0 + L:j0 + L])) / (np.linalg.norm(M[i0 + L:j0 + L]) + 1e-12))
M = np.roll(M, -lag)
def gain(t0, t1):
    i, j = int(t0 * SR), int(t1 * SR); g = np.linalg.lstsq(M[i:j, None], r[i:j], rcond=None)[0][0]
    return round(float(20 * np.log10(abs(g))), 2), round(float(np.linalg.norm(r[i:j] - g * M[i:j]) / (np.linalg.norm(r[i:j]) + 1e-12)), 3)
out = dict(cel_dB=-18.8, opoznienie_probki=lag, dzingiel={})
for k, w in {'korpus': (0.75, 2.0), 'ogon': (2.0, 2.8), 'srednio': (0.6, 2.8), 'poczatek': (0.0, 0.25)}.items():
    g, res = gain(*w); out['dzingiel'][k] = dict(okno_s=list(w), wzmocnienie_dB=g, resztka=res, roznica_dB=round(g + 18.8, 2))
out['dzingiel']['poczatek']['wzgledem_korpusu_dB'] = round(out['dzingiel']['poczatek']['wzmocnienie_dB'] - out['dzingiel']['korpus']['wzmocnienie_dB'], 2)
st = dec(Z, 2)
d = np.abs(np.diff(st[:int(0.05 * SR)], axis=0)).max(); d_ref = np.abs(np.diff(st[int(0.05 * SR):int(1.0 * SR)], axis=0)).max()
out['dzingiel']['trzask_start'] = dict(max_skok_0_50ms=round(float(d), 4), max_skok_50ms_1s=round(float(d_ref), 4), trzask=bool(d > 2 * d_ref))
out['dzingiel']['szczyt_miksu_0_3s_dBFS'] = round(float(20 * np.log10(np.abs(st[:3 * SR]).max())), 2)
# 2. pierwsze slowo po cieciu
e = np.array([rms_db(b[i:i + 480]) for i in range(0, len(b) - 480, 480)])  # 10 ms
tlo = float(np.median(e[100:280])); thr = tlo + 12
k = next(i for i in range(int(2.917 * 100), len(e) - 5) if (e[i:i + 5] > thr).all())
out['pierwsze_slowo'] = dict(ciecie_UJ601_UJ602_s=round(70 / FPS, 3), tlo_1_2_8s_dBFS=round(tlo, 1), prog_dBFS=round(thr, 1), poczatek_s=round(k / 100, 2),
                             po_cieciu_s=round(k / 100 - 70 / FPS, 2), obwiednia_3_30_3_50_co_10ms=[round(float(v), 1) for v in e[330:350]])
w0 = out['pierwsze_slowo']['poczatek_s']
out['dzingiel']['resztka_2_9s_do_pierwszego_slowa_dBFS'] = round(rms_db(r[int(2.9 * SR):int(w0 * SR)]), 1)
out['dzingiel']['resztka_od_2_9s_do_konca_dBFS'] = round(rms_db(r[int(2.9 * SR):]), 1)
# 3. obraz
def frames(p):
    return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'format=gray', '-f', 'rawvideo', '-']), np.uint8).reshape(-1, 480, 854).astype(float)
f7, f6 = frames(Z), frames(Z6)
psnr = lambda p, q: float(10 * np.log10(255 ** 2 / (((p - q) ** 2).mean() + 1e-9)))
p1 = [psnr(f7[i], f6[i]) for i in range(70)]; p2 = [psnr(f7[i], f6[i + 44]) for i in range(70, len(f7))]
p2_bad = [psnr(f7[i], f6[i + 43]) for i in range(70, 80)]
fr = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', Z, '-vf', 'crop=854:4:0:380,format=rgb24', '-f', 'rawvideo', '-']), np.uint8).reshape(-1, 4, 854, 3).astype(float)
bar = ((fr[..., 0] > 150) & (fr[..., 1] < 80) & (fr[..., 2] < 80)).mean((1, 2)) > 0.9
out['obraz'] = dict(klatek=len(f7), psnr_v7_0_69_vs_v6_0_69_min_dB=round(min(p1), 1), psnr_v7_70_563_vs_v6_114_607_min_dB=round(min(p2), 1),
                    psnr_kontrola_przesuniecie_o_43_min_dB=round(min(p2_bad), 1), ciecie_UJ601_ruch_v7_69_70=round(float(np.abs(f7[70] - f7[69]).mean()), 1),
                    pasek_klatek=int(bar.sum()), pasek_ostatnia_klatka=int(np.where(bar)[0].max()), pasek_ciagle_od_0_do=int(np.argmax(~bar)) - 1)
# 4. dzwiek vs v6 i koniec
b6 = dec(B6); i7, i6 = int(70 / FPS * SR), int(114 / FPS * SR); L = int((23.37 - 70 / FPS) * SR)
seg7, seg6 = b[i7:i7 + L], b6[i6:i6 + L]
e7 = np.array([rms_db(seg7[i:i + 480]) for i in range(0, L - 480, 480)]); e6 = np.array([rms_db(seg6[i:i + 480]) for i in range(0, L - 480, 480)])
xc = {lg: float(np.corrcoef(e7[50:-50], e6[50 + lg:len(e6) - 50 + lg])[0, 1]) for lg in range(-20, 21)}
best = max(xc, key=xc.get); mowa = e6 > -35
out['dzwiek_vs_v6'] = dict(okno_v7_s=[round(70 / FPS, 3), 23.37], uwaga='tlo studia ciagle od 0 s (nie przesuwane), wiec porownanie obwiedni mowy 10 ms',
                           przesuniecie_najlepszej_korelacji_ms=best * 10, korelacja_obwiedni=round(xc[best], 4),
                           mediana_roznicy_obwiedni_w_mowie_dB=round(float(np.median(np.abs(e7 - e6)[mowa])), 2))
env = lambda s, t0, t1: [round(rms_db(s[int(t * SR):int((t + 0.05) * SR)]), 1) for t in np.arange(t0, t1 - 1e-9, 0.05)]
s7 = dec(Z, 2)
out['koniec'] = dict(dlugosc_audio_s=round(len(a) / SR, 3), obwiednia_v7_23_0_23_5_co_50ms=env(b, 23.0, 23.5),
                     obwiednia_v6_odpowiednik_24_83_25_33=env(b6, 23.0 + SS, 23.5 + SS),
                     ostatnie_10ms_v7_dBFS=round(rms_db(s7[-480:]), 1), ostatnia_probka_abs=round(float(np.abs(s7[-1]).max()), 6),
                     max_skok_ostatnie_20ms=round(float(np.abs(np.diff(s7[-960:], axis=0)).max()), 5))
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open('media/wstawkaT10/montaz/T10_v7_pomiar.json', 'w'), ensure_ascii=False, indent=1)
