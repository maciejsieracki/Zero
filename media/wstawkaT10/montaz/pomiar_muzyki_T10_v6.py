#!/usr/bin/env python3
"""Pomiar poziomu dzingla w wstawce T-10 v6 metoda Evaluatora (OCENA_wideo_T10_v1.md K5): regresja skladowej muzyki
(film z muzyka - film bez muzyki) wzgledem SUROWEGO pliku dzingla (bez filtra), z wyrownaniem opoznienia dekodera (+-0,1 s),
w oknach: korpus 0,75-2,0 s, ogon 2,0-3,6 s, srednio 0,6-3,6 s (po rampie 0,5 s, przed wygaszeniem pliku 3,6-4,0).
Cel: -18,8 dB (ECHO-184, wariant A orkiestratora), tolerancja +-0,5 dB. Dodatkowo: koniec wybrzmienia vs pierwsze slowo,
tlo studia wzgledem mowy, glosnosc calosci. Uzycie: python3 media/wstawkaT10/montaz/pomiar_muzyki_T10_v2.py"""
import json, subprocess
import numpy as np
SR = 48000
Z = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v6.mp4'
B = 'media/wstawkaT10/montaz/T10_v6_bez_muzyki.mp4'
J = 'media/muzyka/E01/E01_M_wstawkaT10_dzingiel_TV_v2a.mp3'
OS = json.load(open('media/wstawkaT10/montaz/T10_os_v6.json'))
def dec(p):
    return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), np.float32).astype(np.float64)
a, b, m = dec(Z), dec(B), dec(J)
n = min(len(a), len(b)); r = a[:n] - b[:n]; M = np.zeros(n); M[:min(n, len(m))] = m[:min(n, len(m))]
i0, j0 = int(0.6 * SR), int(3.6 * SR); x = r[i0:j0]
lag = max(range(-4800, 4801), key=lambda L: abs(np.dot(x, M[i0 + L:j0 + L])) / (np.linalg.norm(M[i0 + L:j0 + L]) + 1e-12))
M = np.roll(M, -lag)
def gain(t0, t1):
    i, j = int(t0 * SR), int(t1 * SR); g = np.linalg.lstsq(M[i:j, None], r[i:j], rcond=None)[0][0]
    res = np.linalg.norm(r[i:j] - g * M[i:j]) / (np.linalg.norm(r[i:j]) + 1e-12)
    return round(float(20 * np.log10(abs(g))), 2), round(float(res), 3)
okna = {'korpus': (0.75, 2.0), 'ogon': (2.0, 3.6), 'srednio': (0.6, 3.6)}
dz = {k: dict(okno_s=list(v), wzmocnienie_dB=gain(*v)[0], resztka=gain(*v)[1]) for k, v in okna.items()}
for k in dz: dz[k]['roznica_dB'] = round(dz[k]['wzmocnienie_dB'] + 18.8, 2); dz[k]['ok_0_5dB'] = bool(abs(dz[k]['roznica_dB']) <= 0.5)
e = 20 * np.log10(np.sqrt(np.convolve(r ** 2, np.ones(480) / 480, 'same')) + 1e-12)
koniec = float(np.where(e[:int(4.5 * SR)] > -60)[0][-1] / SR)
rms_4_05_4_51 = float(20 * np.log10(np.sqrt((r[int(4.05 * SR):int(4.51 * SR)] ** 2).mean()) + 1e-12))
def rms_db(v): return 20 * np.log10(np.sqrt((v ** 2).mean()) + 1e-12)
sp = np.zeros(n, bool)
for s0, s1, _ in OS['frazy_mowy_s']: sp[int(s0 * SR):int(s1 * SR)] = True
tlo = np.concatenate([b[int(0.4 * SR):int(5.0 * SR)], b[int(23.0 * SR):int(23.4 * SR)]])
loud = subprocess.run(['ffmpeg', '-hide_banner', '-i', Z, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float([l for l in loud.splitlines() if l.strip().startswith('I:')][-1].split()[1])
out = dict(cel_dB=-18.8, opoznienie_probki=lag, dzingiel=dz, koniec_dzingla_ponad_minus60dBFS_s=round(koniec, 3), roznica_RMS_4_05_4_51_dBFS=round(rms_4_05_4_51, 1), pierwsze_slowo_s=OS['frazy_mowy_s'][0][0],
           mowa_RMS_dBFS=round(rms_db(b[sp]), 1), tlo_wzgledem_mowy_dB=round(rms_db(tlo) - rms_db(b[sp]), 1), glosnosc_calosci_LUFS=I)
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open('media/wstawkaT10/montaz/T10_v6_pomiar_muzyki.json', 'w'), ensure_ascii=False, indent=1)
# ECHO-193: poczatek dzingla po skroceniu rampy do 20 ms - wzmocnienie w pierwszych 0,25 s vs korpus, szczyt i trzask na starcie
g0, r0 = gain(0.0, 0.25)
zs = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', Z, '-map', '0:a:0', '-ar', str(SR), '-f', 'f32le', '-'])
st = np.frombuffer(zs, np.float32).reshape(-1, 2)
pk = float(20 * np.log10(np.abs(st[:int(4.0 * SR)]).max() + 1e-12))
clip = int((np.abs(st) >= 0.999).sum())
d = np.abs(np.diff(st[:int(0.05 * SR)], axis=0)).max(); d_ref = np.abs(np.diff(st[int(0.05 * SR):int(1.0 * SR)], axis=0)).max()
out['poczatek'] = dict(okno_s=[0.0, 0.25], wzmocnienie_dB=g0, resztka=r0, wzgledem_korpusu_dB=round(g0 - dz['korpus']['wzmocnienie_dB'], 2),
                       ok_do_1dB=bool(g0 - dz['korpus']['wzmocnienie_dB'] >= -1.0), szczyt_miksu_0_4s_dBFS=round(pk, 2),
                       probek_ponad_0_999=clip, max_skok_probki_0_50ms=round(float(d), 4), max_skok_probki_50ms_1s=round(float(d_ref), 4),
                       trzask=bool(d > 2 * d_ref))
print(out['poczatek'])
json.dump(out, open('media/wstawkaT10/montaz/T10_v6_pomiar_muzyki.json', 'w'), ensure_ascii=False, indent=1)
# ECHO-194: koniec wstawki - mowa = v5, szelest odlozenia caly, wyciszenie tla do ciecia, pasek do klatki 402
v5 = dec('media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v5.mp4')
k = min(len(v5), len(a), int(24.9 * SR))
env10 = lambda s, t0, t1: [round(float(rms_db(s[int(t * SR):int((t + 0.05) * SR)])), 1) for t in np.arange(t0, t1, 0.05)]
fr = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', Z, '-vf', 'crop=854:4:0:380,format=rgb24', '-f', 'rawvideo', '-']), np.uint8).reshape(-1, 4, 854, 3).astype(float)
bar = ((fr[..., 0] > 150) & (fr[..., 1] < 80) & (fr[..., 2] < 80)).mean((1, 2)) > 0.9   # czerwona linia nad paskiem (y 380-383)
out['koniec'] = dict(dlugosc_s=round(len(a) / SR, 3), roznica_v6_v5_do_24_9s_dB=round(float(rms_db(a[:k] - v5[:k]) - rms_db(v5[:k])), 1),
                     obwiednia_bez_muzyki_24_9_25_33_co_50ms_dBFS=env10(b, 24.9, 25.33),
                     szelest_odlozenia_s=[25.02, 25.33], pasek_klatek_z_paskiem=int(bar.sum()), pasek_ostatnia_klatka=int(np.where(bar)[0].max()),
                     pasek_ciagle_od_0_do_klatki=int(np.argmax(~bar)) - 1, klatek=len(fr))
print(out['koniec'])
json.dump(out, open('media/wstawkaT10/montaz/T10_v6_pomiar_muzyki.json', 'w'), ensure_ascii=False, indent=1)
