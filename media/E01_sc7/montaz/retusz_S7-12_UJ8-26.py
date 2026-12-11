#!/usr/bin/env python3
"""S7-12 (v10, 0 USD): UJ8-26 - w zblizeniu Very brakowalo Agi (jest w UJ8-25 i UJ8-27). Aga z UJ8-25_r2_lokalny_v1 kl. 105-123 (usta zamkniete, usmiech,
bez mowy; patrz podglad) wycieta (GrabCut na kazdej klatce, maska zerodowana 1 px i rozmyta), skala x1,15, wstawiona w prawy dolny rog zblizenia
(glowa na wysokosci ramienia Very, patrzy w gore na nia), przed jej ramieniem. 19 klatek zrodla zwolnione x2 i zapetlone tam-i-z-powrotem na cale klatki 22-120 klipu.
Wejscie wideo/UJ8-26_v10.mp4 (po S7-11), wyjscie wideo/UJ8-26_v10b_aga.mp4. Uzycie: python3 -I media/E01_sc7/montaz/retusz_S7-12_UJ8-26.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from scipy import ndimage as ndi
import retusz_v10_lib as L
src = 'media/E01_sc7/wideo/UJ8-26_v10.mp4'; out = 'media/E01_sc7/wideo/UJ8-26_v10b_aga.mp4'
v = L.read(src); a25 = L.read('media/E01_sc7/wideo/UJ8-25_r2_lokalny_v1.mp4')
X0, Y0, X1, Y1 = 560, 140, 854, 480
SC = 1.15; LEFT, TOP = 578, 228
def seg(f):
    img = cv2.cvtColor(f[Y0:Y1, X0:X1], cv2.COLOR_RGB2BGR)
    m = np.full(img.shape[:2], cv2.GC_PR_BGD, np.uint8)
    m[:12, :] = cv2.GC_BGD; m[:, :6] = cv2.GC_BGD; m[245:300, 235:] = cv2.GC_BGD
    cv2.ellipse(m, (150, 110), (110, 120), 0, 0, 360, cv2.GC_PR_FGD, -1)
    m[200:, 40:] = cv2.GC_PR_FGD; m[140:, 100:230] = cv2.GC_FGD; m[245:300, 235:] = cv2.GC_BGD
    cv2.grabCut(img, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    mk = ((m == 1) | (m == 3)).astype(np.uint8)
    mk = ndi.binary_fill_holes(mk).astype(np.uint8)
    lab, n = ndi.label(mk); 
    if n > 1: mk = (lab == (np.argmax(ndi.sum(mk, lab, range(1, n + 1))) + 1)).astype(np.uint8)
    return cv2.erode(mk, np.ones((3, 3), np.uint8))
cuts = []
for i in range(105, 124):
    crop = a25[i][Y0:Y1, X0:X1]; mk = seg(a25[i])
    al = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 0.9)
    cuts.append((cv2.resize(crop, None, fx=SC, fy=SC, interpolation=cv2.INTER_CUBIC), cv2.resize(al, None, fx=SC, fy=SC, interpolation=cv2.INTER_LINEAR)))
res = v.copy(); seq = list(range(19)) + list(range(17, 0, -1))   # tam i z powrotem
for k, i in enumerate(range(22, len(v))):
    j = seq[(k // 2) % len(seq)]; c, a = cuts[j]
    h, w = a.shape
    x1 = min(LEFT + w, L.W); y1 = min(TOP + h, L.H)
    f = res[i].astype(np.float32); aa = a[:y1 - TOP, :x1 - LEFT, None]
    f[TOP:y1, LEFT:x1] = f[TOP:y1, LEFT:x1] * (1 - aa) + c[:y1 - TOP, :x1 - LEFT].astype(np.float32) * aa
    res[i] = np.clip(f, 0, 255).astype(np.uint8)
L.write(res, out)
L.meta(out, src, 'S7-12', 'Aga wstawiona w zblizenie Very (z UJ8-25 kl. 105-123, usta zamkniete)', 'media/E01_sc7/montaz/retusz_S7-12_UJ8-26.py')
L.prepost('S7-12', v, res, [22, 60, 100, 119], 'UJ8-26')
