#!/usr/bin/env python3
"""Pomiar P2-002 v5 vs v6 (0 USD): (a) audio v6 == v5 (probki), (b) obraz v6 vs v5 rozni sie tylko we wstawkach, (c) w klatkach z widocznym Markiem
(klatka v6 ~ klatka UJ8-04_r2) mowa przy zamknietych ustach i usta otwarte bez mowy, tolerancja +-0,2 s (ruch ust = piksele wnetrza ust w ROI 290,270,430,350).
Uzycie: python3 -I media/E01_sc7/montaz/pomiar_ust_p2_002_v6.py -> pomiar_ust_p2_002_v6.json"""
import json, os, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, '../wideo'); FPS = 24; SR = 48000; T0 = 20.125
V = {n: os.path.join(H, f'E01_SCENA07_{n}_zastepcze_UJ8-09.mp4') for n in ('v5', 'v6')}
def raw(c, extra):
    return subprocess.run(['ffmpeg', '-v', 'error', *c, *extra], capture_output=True, check=True).stdout
def aud(p):
    return np.frombuffer(raw(['-i', p], ['-vn', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-']), '<f4')
a5, a6 = aud(V['v5']), aud(V['v6'])
R = {'audio_v6_rowne_v5': bool(a5.shape == a6.shape and np.abs(a5 - a6).max() < 1e-6), 'audio_maks_roznica': float(np.abs(a5 - a6).max()) if a5.shape == a6.shape else None}
stem = np.frombuffer(raw(['-i', os.path.join(H, 'E01_SCENA07_stem_mowa_v6_offsety.flac')], ['-f', 'f32le', '-ar', str(SR), '-ac', '1', '-']), '<f4')
def frames(p, vf, w, h, ss=None, t=None):
    c = (['-ss', str(ss)] if ss is not None else []) + (['-t', str(t)] if t else []) + ['-i', p]
    return np.frombuffer(raw(c, ['-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']), np.uint8).reshape(-1, h, w, 3)
a, b = 20, 30                                      # okno s osi
f5 = frames(V['v5'], 'scale=854:480', 854, 480, a, b - a).astype(np.int16); f6 = frames(V['v6'], 'scale=854:480', 854, 480, a, b - a).astype(np.int16)
d56 = np.abs(f5 - f6).mean((1, 2, 3))
src = frames(os.path.join(W, 'UJ8-04_r2.mp4'), 'scale=854:480', 854, 480).astype(np.int16)
n = len(f6)
marek = np.array([np.abs(f6[i] - src[min(int(round((a + i / FPS - T0) * FPS)), len(src) - 1)]).mean() < 4 for i in range(n)])
roz = [i for i in range(n) if d56[i] > 2.0]
R['obraz_v6_inne_niz_v5_s'] = [round(a + roz[0] / FPS, 3), round(a + (roz[-1] + 1) / FPS, 3)] if roz else None
R['klatki_inne_niz_v5'] = len(roz)
# ciagle odcinki wstawek (nie-Marek) w oknie 23-29,3 s
wst, i = [], 0
while i < n:
    t = a + i / FPS
    if 23.0 <= t < 28.7 and not marek[i]:
        j = i
        while j < n and not marek[j]: j += 1
        wst.append((round(t, 3), round(a + j / FPS, 3), round((j - i) / FPS, 3))); i = j
    else: i += 1
R['wstawki_s_od_do_dl'] = wst
def usta(f):
    out = []
    for fr in f:
        r = fr[270:350, 290:430]; out.append(int((r.sum(2) < 200).sum()))
    return np.array(out)
u6 = usta(f6); u5 = usta(f5)
open_ = lambda u: u > 2650                          # prog: zamkniete ~2410-2430, otwarte >= 2700
def mowa(t):                                          # energia stemu w oknie 0,1 s
    s = stem[int(t * SR):int(t * SR) + SR // 10]; return 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9) > -45
def policz(u, widoczny, tol=0.2):
    t_ = lambda i: a + i / FPS; zle_zam, zle_otw = 0, 0
    for i in range(n):
        t = t_(i)
        if not (23.08 <= t < 29.3) or not widoczny[i]: continue
        sp = any(mowa(t + k / FPS) for k in range(int(-tol * FPS), int(tol * FPS) + 1))   # mowa gdziekolwiek w oknie +-tol
        sp_all = all(mowa(t + k / FPS) for k in range(int(-tol * FPS), int(tol * FPS) + 1))
        if (not open_(u)[i]) and sp_all: zle_zam += 1; LISTA.append(round(t, 3))      # usta zamkniete, a mowa ciagla w calym oknie +-tol
        if open_(u)[i] and not sp: zle_otw += 1            # usta otwarte, a w oknie +-tol ciszy
    return round(zle_zam / FPS, 3), round(zle_otw / FPS, 3)
LISTA = []
vis5 = np.ones(n, bool)
R['v5_mowa_przy_zamknietych_ustach_s'], R['v5_usta_otwarte_bez_mowy_s'] = policz(u5, vis5)
LISTA.clear()
R['v6_mowa_przy_zamknietych_ustach_s'], R['v6_usta_otwarte_bez_mowy_s'] = policz(u6, marek)
R['v6_klatki_zamkniete_przy_mowie_t_s'] = list(LISTA)
R['v6_Marek_widoczny_w_P2_002_s'] = round(sum(1 for i in range(n) if marek[i] and 23.08 <= a + i / FPS < 29.3) / FPS, 3)
R['v6_wstawki_razem_s'] = round(sum(w[2] for w in wst), 3)
R['uwaga'] = 'zamkniete usta + ciagla mowa liczone tylko gdy mowa w calym oknie +-0,2 s klatki; otwarte usta + brak mowy w oknie +-0,2 s'
json.dump(R, open(os.path.join(H, 'pomiar_ust_p2_002_v6.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(R, ensure_ascii=False, indent=1))
