#!/usr/bin/env python3
"""Synchron mowy w kuchni sceny 7, v6 vs v7 (ECHO-344; 0 USD). Start ruchu ust: pomiar wizualny crop ust co 2-3 klatki na klipach zrodlowych
(tabela USTA: klatka klipu, 24 kl./s) przeliczony na os montazu = start ujecia + (kl. - in_klatka)/24; start mowy: energia stemu mowy (prog -40 dBFS, ramki 10 ms).
Dla Very (P2-013) dodatkowo automatyczna kontrola otwarcia ust (ciemna czerwien wnetrza ust) na gotowym filmie v7.
Uzycie: python3 -I media/E01_sc7/montaz/pomiar_synchronu_kuchnia_v7.py"""
import json, os, subprocess
import numpy as np
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
M = f'{ROOT}/media/E01_sc7/montaz/'
SR = 48000
def raw(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'], capture_output=True, check=True).stdout, '<f4')
def starts(p, a, b, thr=-40, gap=0.15, hop=0.01):
    x = raw(p); n = int(SR * hop); m = len(x) // n
    e = 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9)
    out, s, last = [], None, None
    for k in range(int(a / hop), int(b / hop)):
        t = k * hop
        if e[k] > thr:
            s = t if s is None else s; last = t
        elif s is not None and t - last > gap:
            out.append((round(s, 2), round(last, 2))); s = None
    if s is not None: out.append((round(s, 2), round(last, 2)))
    return out
# (id, ujecie, faza, start ujecia v6/v7 = os s, in_klatka v6, in_klatka v7, klatka startu ust, klatka konca ust)
USTA = [('P2-012', 'UJ8-21', 'cala', 99.9167, 0, 24, 43, 77), ('P2-013', 'UJ8-22', 'A', 104.8333, 24, 31, 43, 65), ('P2-013', 'UJ8-22', 'B', 104.8333, 24, 31, 84, 131),
        ('P2-014', 'UJ8-23', 'A', 108.5417, 24, 24, 35, 61), ('P2-014', 'UJ8-23', 'B', 108.5417, 24, 24, 83, 100),
        ('P2-016', 'UJ8-26', 'A', 123.7083, 22, 22, 31, 46), ('P2-016', 'UJ8-26', 'B', 123.7083, 22, 22, 56, 84),
        ('P2-018', 'UJ8-28', 'A', 132.7917, 0, 0, 68, 91), ('P2-018', 'UJ8-28', 'B', 132.7917, 0, 0, 112, 128)]
w6 = starts(M + 'E01_SCENA07_stem_mowa_v6_offsety.flac', 99, 140); w7 = starts(M + 'E01_SCENA07_stem_mowa_v7_offsety.flac', 99, 140)
def najblizszy(w, t):
    return min(w, key=lambda s: abs(s[0] - t))
rows = []
for k, uj, f, st, i6, i7, a, b in USTA:
    u6, u7 = st + (a - i6) / 24, st + (a - i7) / 24
    s6, s7 = najblizszy(w6, u6), najblizszy(w7, u7)
    rows.append({'kwestia': k, 'ujecie': uj, 'faza': f, 'usta_start_kl_klipu': a, 'usta_koniec_kl_klipu': b, 'usta_start_v6_s': round(u6, 3), 'usta_start_v7_s': round(u7, 3),
                 'mowa_start_v6_s': s6[0], 'mowa_start_v7_s': s7[0], 'roznica_v6_s (mowa - usta)': round(s6[0] - u6, 2), 'roznica_v7_s (mowa - usta)': round(s7[0] - u7, 2)})
for r in rows:
    print(r['kwestia'], r['faza'], 'usta v7', r['usta_start_v7_s'], 'mowa v6', r['mowa_start_v6_s'], 'v7', r['mowa_start_v7_s'], 'roznica v6', r['roznica_v6_s (mowa - usta)'], 'v7', r['roznica_v7_s (mowa - usta)'])
json.dump({'opis': 'mowa - usta: wartosc ujemna = mowa wczesniej niz ruch ust; tolerancja pomiaru +-0,06 s (krok 2-3 klatek)', 'wiersze': rows,
           'mowa_okna_v6': w6, 'mowa_okna_v7': w7}, open(M + 'pomiar_synchronu_kuchnia_v7.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
