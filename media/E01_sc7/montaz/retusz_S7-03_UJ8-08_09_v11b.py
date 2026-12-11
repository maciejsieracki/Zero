#!/usr/bin/env python3
"""S7-03 (v11b, 0 USD): UJ8-08 i UJ8-09 - tablica miala prosty szkic 'kwadrat -> haczyk' zamiast schematu z UJ8-05/06/07 (kontynuacja tego, co postacie rozpisaly).
(1) prosty szkic z UJ8-08 zmazany (kreda = jasne cienkie kreski; tlo = mediana 31 px, bez kresek; ziarno).
(2) schemat z UJ8-07_lokalny_v1 kl. 118 (tablica widoczna, postacie siedza po prawej): kreda wyodrebniona (jasnosc - tlo medianowe), przeniesiona
    homografia: czworokat tablicy w UJ8-07 [(0,0),(205,38),(212,297),(0,392)] -> widoczny czworokat tablicy w UJ8-08 [(0,0),(177,0),(190,226),(0,364)]
    (prawa krawedz i listwa wg pomiaru; gora tablicy w UJ8-08 poza kadrem, wiec skrocenie ok. 5-8 proc.). Przyblizona homografia: opisane w raporcie.
(3) UJ8-09 zastepcze = ostatnia klatka (89) poprawionego UJ8-08, ta sama obrobka (przytrzymanie, wygaszanie do czerni, etykieta jak w v1).
Wejscie: wideo/UJ8-08_v11b_bez_biurka.mp4 (po S7-02 v11). Wyjscie: wideo/UJ8-08_v11b.mp4, wideo/UJ8-09_zastepcze_v11b.mp4 + meta + podglad.
Uzycie: python3 -I media/E01_sc7/montaz/retusz_S7-03_UJ8-08_09_v11b.py"""
import sys, os, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from scipy import ndimage as ndi
import retusz_v10_lib as L
L.PODGLAD = 'media/E01_sc7/podglad_v11b'
W_ = 'media/E01_sc7/wideo/'
src = W_ + 'UJ8-08_v11b_bez_biurka.mp4'; out = W_ + 'UJ8-08_v11b.mp4'; out9 = W_ + 'UJ8-09_zastepcze_v11b.mp4'
v = L.read(src); a07 = L.read(W_ + 'UJ8-07_lokalny_v1.mp4')[118]
H, W = L.H, L.W
rng = np.random.default_rng(5)
def chalk_alpha(f, thr=7.0, gain=34.0):
    lum = f.astype(np.float32).mean(-1)
    bg = ndi.median_filter(lum, size=15)
    return np.clip((lum - bg - thr) / gain, 0, 1)
# --- (1) zmazanie prostego szkicu w UJ8-08 (region tablicy, bez listwy) ---
f0 = v[40]
reg = np.zeros((H, W), bool); reg[20:160, 15:165] = True
al = chalk_alpha(f0, 5.0, 25.0) > 0.05
sk = ndi.binary_dilation(al & reg, iterations=3)
med = np.stack([ndi.median_filter(f0[..., c], size=31) for c in range(3)], -1).astype(np.float32)
# --- (2) schemat z UJ8-07 ---
S = np.float32([(0, 0), (205, 38), (212, 297), (0, 392)]); T = np.float32([(0, 0), (177, 0), (190, 226), (0, 364)])
M = cv2.getPerspectiveTransform(S, T)
alp07 = chalk_alpha(a07) * (np.arange(H)[:, None] < 410)           # bez listwy/tacki
# tylko wnetrze tablicy w UJ8-07: nad linia tablica-listwa
yy, xx = np.mgrid[0:H, 0:W]
board07 = (xx < 200) & (yy > 8) & (yy < (392 - (392 - 297) * xx / 212.0) - 6) & (yy > (38 * xx / 205.0) + 4 if False else True)
alp07 = alp07 * board07
alw = cv2.warpPerspective(alp07.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC)
colw = cv2.warpPerspective(a07.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC)
boardT = np.zeros((H, W), np.float32); cv2.fillPoly(boardT, [np.int32([(0, 0), (172, 0), (185, 218), (0, 354)])], 1.0)
boardT = ndi.gaussian_filter(boardT, 1.2)
alw = np.clip(alw, 0, 1) * boardT * 0.92
res = []
for i in range(len(v)):
    f = v[i].astype(np.float32)
    m = ndi.gaussian_filter(sk.astype(np.float32), 1.0)[..., None]
    base = f * (1 - m) + (med + rng.normal(0, 2.0, med.shape).astype(np.float32)) * m
    # kolor kredy: jasny, lekko ciepły
    chalk = np.clip(colw * 1.0, 0, 255)
    r = base * (1 - alw[..., None]) + chalk * alw[..., None]
    res.append(np.clip(r, 0, 255).astype(np.uint8))
res = np.stack(res)
L.write(res, out)
L.meta(out, src, 'S7-03', 'schemat z UJ8-07 (homografia) zamiast prostego szkicu na tablicy', 'media/E01_sc7/montaz/retusz_S7-03_UJ8-08_09_v11b.py')
# --- (3) UJ8-09 zastepcze z klatki 89 ---
etykieta = ("drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='ZASTEPCZE UJ8-09 (Q25 otwarte)':fontsize=16:"
            "fontcolor=0xFFD54F:x=0.03*w:y=h-0.05*h-th")
if os.path.exists(out9): sys.exit(f'{out9} istnieje')
r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf',
    f'select=eq(n\\,89),setpts=N/24/TB,tpad=stop_mode=clone:stop=27,fade=t=out:st=0.29:d=0.875:color=black,{etykieta},format=yuv420p',
    '-frames:v', '28', '-r', '24', '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', '-an', '-movflags', '+faststart', out9], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
L.meta(out9, out, 'S7-03', 'zastepcze UJ8-09: klatka 89 poprawionego UJ8-08, 28 klatek, wygaszanie do czerni, etykieta jak v1', 'media/E01_sc7/montaz/retusz_S7-03_UJ8-08_09_v11b.py')
raw07 = np.zeros((H, W, 3), np.uint8); raw07[:] = a07
L.prepost('S7-03', L.read(W_ + 'UJ8-08_v11.mp4'), res, [0, 45, 89], 'UJ8-08')
