#!/usr/bin/env python3
"""Pomiar poziomu dzingla w wstawce T-10 v3 metoda Evaluatora (OCENA_wideo_T10_v1.md K5): regresja skladowej muzyki
(film z muzyka - film bez muzyki) wzgledem SUROWEGO pliku dzingla (bez filtra), z wyrownaniem opoznienia dekodera (+-0,1 s),
w oknach: korpus 0,75-2,0 s, ogon 2,0-3,6 s, srednio 0,6-3,6 s (po rampie 0,5 s, przed wygaszeniem pliku 3,6-4,0).
Cel: -18,8 dB (ECHO-184, wariant A orkiestratora), tolerancja +-0,5 dB. Dodatkowo: koniec wybrzmienia vs pierwsze slowo,
tlo studia wzgledem mowy, glosnosc calosci. Uzycie: python3 media/wstawkaT10/montaz/pomiar_muzyki_T10_v2.py"""
import json, subprocess
import numpy as np
SR = 48000
Z = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v3.mp4'
B = 'media/wstawkaT10/montaz/T10_v3_bez_muzyki.mp4'
J = 'media/muzyka/E01/E01_M_wstawkaT10_dzingiel_TV_v2c.mp3'
OS = json.load(open('media/wstawkaT10/montaz/T10_os_v3.json'))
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
tlo = np.concatenate([b[int(0.4 * SR):int(5.0 * SR)], b[int(26.3 * SR):int(28.0 * SR)]])
loud = subprocess.run(['ffmpeg', '-hide_banner', '-i', Z, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float([l for l in loud.splitlines() if l.strip().startswith('I:')][-1].split()[1])
out = dict(cel_dB=-18.8, opoznienie_probki=lag, dzingiel=dz, koniec_dzingla_ponad_minus60dBFS_s=round(koniec, 3), roznica_RMS_4_05_4_51_dBFS=round(rms_4_05_4_51, 1), pierwsze_slowo_s=OS['frazy_mowy_s'][0][0],
           mowa_RMS_dBFS=round(rms_db(b[sp]), 1), tlo_wzgledem_mowy_dB=round(rms_db(tlo) - rms_db(b[sp]), 1), glosnosc_calosci_LUFS=I)
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open('media/wstawkaT10/montaz/T10_v3_pomiar_muzyki.json', 'w'), ensure_ascii=False, indent=1)
# ECHO-189: glosnosc nowej frazy F5 (WHO) wzgledem F1-F4 w wersji bez muzyki (EBU R128, momentary->integrated na wycinkach)
def lufs(t0, t1):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-ss', str(t0), '-t', str(t1 - t0), '-i', B, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float([l for l in e.splitlines() if l.strip().startswith('I:')][-1].split()[1])
fr = OS['frazy_mowy_s']; l14 = lufs(fr[0][0], fr[3][1]); l5 = lufs(fr[4][0], fr[4][1])
out['glos_LUFS'] = dict(F1_F4=l14, F5_WHO_nowe_nagranie=l5, roznica_LU=round(l5 - l14, 1), ok_1LU=bool(abs(l5 - l14) <= 1.0))
print(out['glos_LUFS'])
json.dump(out, open('media/wstawkaT10/montaz/T10_v3_pomiar_muzyki.json', 'w'), ensure_ascii=False, indent=1)
