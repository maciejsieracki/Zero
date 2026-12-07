#!/usr/bin/env python3
"""Pomiar poziomu dzingla TV w gotowej wstawce T-10 metoda pomiar_muzyki_wzorzec_S5.py (ECHO-184): regresja skladowej
muzyki (film z muzyka - film bez muzyki) wzgledem pliku dzingla po filtrze "telewizor" (200-6000 Hz, ten sam co w montazu),
z wyrownaniem opoznienia dekodera (+-0,1 s), w oknie po rampie wejscia (0,6-3,9 s; dzingiel konczy sie przed pierwsza kwestia, wiec tylko okno "przed pierwsza").
Wzorzec sceny 5: -18,84 dB przed / -23,19 pod dialogiem / -18,73 po; tolerancja +-0,5 dB. Dodatkowo: glosnosc calosci
(EBU R128) i poziom tla studia wzgledem mowy (RMS). Uzycie: python3 media/wstawkaT10/montaz/pomiar_muzyki_T10.py"""
import json, subprocess
import numpy as np
SR = 48000
Z = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV.mp4'
B = 'media/wstawkaT10/montaz/T10_v1_bez_muzyki.mp4'
J = 'media/muzyka/E01/E01_M_wstawkaT10_dzingiel_TV_v1.mp3'
OS = json.load(open('media/wstawkaT10/montaz/T10_os_v1.json'))
def dec(p, af=None):
    c = ['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0'] + (['-af', af] if af else []) + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.check_output(c), np.float32).astype(np.float64)
a, b = dec(Z), dec(B); m = dec(J, 'aresample=48000,highpass=f=200,lowpass=f=6000')
n = min(len(a), len(b)); r = a[:n] - b[:n]; M = np.zeros(n); k = min(n, len(m)); M[:k] = m[:k]
i, j = int(0.6 * SR), int(3.9 * SR)
# wyrownanie opoznienia (dekodery MP3/AAC, kilka ms): przesuniecie +-0,1 s o najwiekszej korelacji
x = r[i:j]; lag = max(range(-4800, 4801), key=lambda L: abs(np.dot(x, M[i + L:j + L])) / (np.linalg.norm(M[i + L:j + L]) + 1e-12))
M = np.roll(M, -lag)
g = float(np.linalg.lstsq(M[i:j, None], r[i:j], rcond=None)[0][0]); gdb = 20 * np.log10(abs(g))
res = np.linalg.norm(r[i:j] - g * M[i:j]) / (np.linalg.norm(r[i:j]) + 1e-12)
def rms_db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)
fr = [f for f in OS['frazy_mowy_s']]
sp = np.zeros(n, bool)
for s0, s1, _ in fr: sp[int(s0 * SR):int(s1 * SR)] = True
tlo = np.concatenate([b[int(0.4 * SR):int(4.3 * SR)], b[int(25.5 * SR):int(28.0 * SR)]])
loud = subprocess.run(['ffmpeg', '-hide_banner', '-i', Z, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = [l for l in loud.splitlines() if l.strip().startswith('I:')][-1].split()[1]
out = dict(dzingiel=dict(okno_s=[0.6, 3.9], opoznienie_probki=lag, wzmocnienie_dB=round(gdb, 2), wzorzec_przed_dB=-18.84, roznica_dB=round(gdb + 18.84, 2),
                         ok_0_5dB=bool(abs(gdb + 18.84) <= 0.5), resztka_regresji=round(float(res), 3),
                         pod_dialogiem='brak muzyki (dzingiel konczy sie 4,0 s, mowa od 4,51 s)'),
           mowa_RMS_dBFS=round(rms_db(b[sp]), 1), tlo_studia_bez_mowy_RMS_dBFS=round(rms_db(tlo), 1),
           tlo_wzgledem_mowy_dB=round(rms_db(tlo) - rms_db(b[sp]), 1), glosnosc_calosci_LUFS=float(I))
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open('media/wstawkaT10/montaz/T10_v1_pomiar_muzyki.json', 'w'), ensure_ascii=False, indent=1)
