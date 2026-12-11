#!/usr/bin/env python3
"""S7-11 (v10, 0 USD): UJ8-26 - mgielka przy 'Powiedzial?' (kl. 36-66 klipu, 124,3-125,3 s) znika; para ma isc tylko z garnka.
Plyta tla = mediana czystych klatek (22-28 i 68-78; tlo rozmyte, kamera statyczna) w prostokacie x>=574 (poza twarza i wlosami Very).
Maska: |klatka - plyta| (rozmyte), prog, rozmycie sigma 6 -> gladka, bez szwow. Wejscie wideo/UJ8-26_lokalny_v1.mp4, wyjscie wideo/UJ8-26_v10.mp4.
Uzycie: python3 -I media/E01_sc7/montaz/retusz_S7-11_UJ8-26.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import retusz_v10_lib as L
src = 'media/E01_sc7/wideo/UJ8-26_lokalny_v1.mp4'; out = 'media/E01_sc7/wideo/UJ8-26_v10.mp4'
v = L.read(src); vf = v.astype(np.float32)
plate = np.median(np.concatenate([vf[22:29], vf[68:79]]), 0)
R = np.zeros((L.H, L.W), np.float32); R[100:360, 574:854] = 1
R = ndi.gaussian_filter(R, 4)
rng = np.random.default_rng(11); res = v.copy()
for i in range(30, 72):
    dd = ndi.gaussian_filter(np.abs(vf[i] - plate).mean(-1), 2)
    d = (dd > 2.5) & (dd < 60)   # mgielka = lagodne rozjasnienie; ostre roznice (wlosy Very) wykluczone
    d = ndi.binary_opening(d, iterations=2)
    d = ndi.binary_dilation(d, iterations=7)
    # ochrona twarzy/wlosow: gdzie klatka i plyta sie roznia ostro (krawedz profilu) maska nie siega
    prot = ndi.binary_dilation(dd >= 60, iterations=3)
    d = d & ~prot
    m = np.clip(ndi.gaussian_filter(d.astype(np.float32), 6) * R, 0, 1)[..., None]
    p = plate + rng.normal(0, 1.5, plate.shape).astype(np.float32)
    res[i] = np.clip(vf[i] * (1 - m) + p * m, 0, 255).astype(np.uint8)
L.write(res, out)
L.meta(out, src, 'S7-11', 'mgielka z ust usunieta z rozmytego tla (plyta z czystych klatek)', 'media/E01_sc7/montaz/retusz_S7-11_UJ8-26.py')
L.prepost('S7-11', v, res, [40, 46, 52, 58], 'UJ8-26')
