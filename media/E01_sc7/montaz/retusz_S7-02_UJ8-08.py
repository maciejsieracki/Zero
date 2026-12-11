#!/usr/bin/env python3
"""S7-02 (v10, 0 USD): UJ8-08 - biurko z lampka za Markiem (prawa sciana, caly klip) usuniete; ma byc tylko sciana i drzwi (ECHO-358, ECHO-359 P13).
Oryginal UJ8-08.mp4 (nie _biurko_v9). Kamera statyczna (pomiar), Marek i krzeslo prawie nieruchomi na prawym brzegu, wiec granica Marek/krzeslo
to recznie opisana linia (prawa krawedz sylwetki), miekka 1 px. Czysta plyta zbudowana syntetycznie (brak zrodla czystej sciany):
(1) lampka i jej cien: wypelnienie wiersz po wierszu kolorem sciany obok (kol. 744-748) + delikatne plamy;
(2) drzwi i sciana: kolumny z wiersza 226-231 przedluzone w dol do linii podlogi (drzwi do podlogi, sciana, listwa przypodlogowa);
(3) podloga: kolor z probek jasnej podlogi przy krzesle, gradient i ziarno.
Wyjscie: wideo/UJ8-08_v10a_bez_biurka.mp4 (+ meta, podglad). Uzycie: python3 -I media/E01_sc7/montaz/retusz_S7-02_UJ8-08.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import retusz_v10_lib as L
src = 'media/E01_sc7/wideo/UJ8-08.mp4'; out = 'media/E01_sc7/wideo/UJ8-08_v10a_bez_biurka.mp4'
v = L.read(src); H, W = L.H, L.W
rng = np.random.default_rng(3)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# prawa krawedz sylwetki Marek+krzeslo (y -> x), pomiar na powiekszeniu
PTS = [(200, 636), (217, 641), (240, 657), (262, 661), (278, 662), (280, 666), (286, 676), (292, 685), (305, 686), (330, 677), (375, 667), (412, 659), (450, 652), (470, 649), (480, 647)]
xb = np.interp(np.arange(H), [p[0] for p in PTS], [p[1] for p in PTS]).astype(np.float32)[:, None] + 1.0
yd = 233 + 0.1 * (xx - 660) - 9                       # gorna krawedz biurka przy scianie (minus margines)
fl = 338 + 0.15 * (xx - 700)                          # linia sciana/podloga (drzwi sa ok. 2 m, klamka ok. 1 m)
reg_desk = (xx >= xb) & (yy >= yd) & (xx >= 640) & (yy >= 200)
lamp = (xx >= 750) & (yy >= 118) & (yy <= 262)
base = v.astype(np.float32).mean(0)                   # tlo nieruchome; do plyty bierzemy klatke 40 (Marek nieruchomy w prawym pasie)
f = v[40].astype(np.float32).copy()
P = f.copy()
# (1) lampka i jej cien: prostokat x>=750, y 118-262 wypelniony kolorem sciany z kol. 744-748 (wygladzonym w pionie, bez poswiaty lampki),
# plamy niskiej czestotliwosci, miekkie brzegi (rampa 12 px) - bez ostrych krawedzi
col = ndi.gaussian_filter1d(f[:, 744:749].mean(1), 8, axis=0, mode='nearest')
blot = ndi.gaussian_filter(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (10, 14, 0)) * 4.0
rx = np.clip((xx - 742) / 14.0, 0, 1); ry = np.clip((yy - 104) / 16.0, 0, 1)
Al = (rx * ry * (yy <= 262))[..., None]
Pl = f * (1 - Al) + (col[:, None, :] + blot) * Al
P = Pl.copy()
# (2) przedluzenie kolumn drzwi i sciany w dol do podlogi; wiersze zrodlowe 226-231 po wypelnieniu lampki
src_rows = P[226:232].mean(0)                          # (W,3)
tt = np.clip((yy - 232) / np.maximum(fl - 232, 1), 0, 1)[..., None]
wall = src_rows[None, :, :] * (1 - 0.16 * tt) + ndi.gaussian_filter(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (10, 25, 0)) * 4
# listwa przypodlogowa (poza drzwiami x 655-742): ciemny braz
bb = (np.clip((yy - (fl - 9)) / 2 + 0.5, 0, 1) * np.clip((fl - yy) / 2 + 0.5, 0, 1) * (1 - np.clip((xx - 742) * -0.25, 0, 1) * 0 )) * ~((xx >= 653) & (xx <= 742))
base_col = np.array([88, 58, 42], np.float32)
wall = wall * (1 - bb[..., None]) + (base_col * (0.9 + 0.1 * (xx / W))[..., None]) * bb[..., None]
# (3) podloga: probki jasnej podlogi przy krzesle, lekki gradient w dol, plamy
t2 = np.clip((yy - fl) / np.maximum(H - fl, 1), 0, 1)[..., None]
near = np.array([212, 177, 132], np.float32)           # jasna podloga przy krzesle (x ok. 680)
far = np.array([150, 126, 98], np.float32)             # podloga w cieniu, daleko od krzesla i blisko sciany
dx = np.clip((xx - 680) / 174.0, 0, 1)[..., None]
mix = np.clip(0.9 * np.exp(-np.clip(xx - 655, 0, None) / 40.0)[..., None] * (0.25 + 0.75 * t2), 0, 1)
floor = far + (near - far) * mix
# detal podlogi: syntetyczne ziarno wielu skal (kafelkowanie z prawdziwej podlogi odrzucone - przenosilo ksztalty)
det = ndi.gaussian_filter(rng.normal(0, 1, (H, W, 1)).astype(np.float32), (0.8, 0.8, 0)) * 6 + ndi.gaussian_filter(rng.normal(0, 1, (H, W, 1)).astype(np.float32), (2.5, 4, 0)) * 7
floor = floor + det + ndi.gaussian_filter(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (9, 22, 0)) * 6
# zaciemnienie przy scianie (ambient occlusion) tuz pod linia sciana/podloga
floor = floor * (1 - 0.22 * np.exp(-np.clip(yy - fl, 0, None) / 14.0))[..., None]
newbg = np.where((yy > fl)[..., None], floor, wall)
P = np.where(reg_desk[..., None], newbg, P)
# maska miekka: 1 px na granicy Marek/krzeslo; gora (sciana) ciagla kolorystycznie
Ad = ndi.gaussian_filter(reg_desk.astype(np.float32), 1.0)
Ad = np.where(xx < 645, 0, Ad)
A = np.maximum(Ad, Al[..., 0])[..., None]
res = []
for i in range(len(v)):
    fi = v[i].astype(np.float32)
    plate = P + rng.normal(0, 1.8, P.shape).astype(np.float32)
    res.append(np.clip(fi * (1 - A) + plate * A, 0, 255).astype(np.uint8))
res = np.stack(res)
L.write(res, out)
L.meta(out, src, 'S7-02', 'biurko z lampka za Markiem usuniete (czysta plyta sciany/drzwi/podlogi, maska Marek+krzeslo)', 'media/E01_sc7/montaz/retusz_S7-02_UJ8-08.py')
L.prepost('S7-02', v, res, [0, 45, 89], 'UJ8-08')
