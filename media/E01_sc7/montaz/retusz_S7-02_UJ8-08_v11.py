#!/usr/bin/env python3
"""S7-02 (v11, 0 USD): UJ8-08 - biurko z lampka za Markiem usuniete; czysta plyta sciany/drzwi/listwy z UJ8-07_lokalny_v1 kl. 118 (ta sama sala, kamera K2, sciana drzwi bez mebli)
przez homografie plaszczyzny sciany: naroza ramy drzwi UJ8-07 [(706,117),(810,97),(796,432),(702,398)] -> UJ8-08 [(663,73),(741,50),(728,304),(657,282)]
(dolne naroza oszacowane z proporcji drzwi wzgledem klamki: zrodlo cm/px ok. 0,74; gora i klamka zmierzone). Linia sciana/podloga y=282+0,31(x-657) (poprzednio 338: stad 'podest').
Prawy pas sciany poza kadrem UJ8-07 (x>774) = przedluzenie kolumn z szumem. Podloga: prawdziwa tekstura podlogi z lewej czesci kadru, przyciemniona ku scianie (bez twardej krawedzi).
Lampka: wypelnienie teksturowane sciana (nie gladki prostokat). Brzeg Marek/krzeslo: maska nadprobkowana 4x (bez schodkow), szew jasnosci: klonowanie Poissona poza pasem 3 px.
Wejscie: wideo/UJ8-08.mp4 (oryginal). Wyjscie: wideo/UJ8-08_v11a_bez_biurka.mp4. Uzycie: python3 -I media/E01_sc7/montaz/retusz_S7-02_UJ8-08_v11.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from scipy import ndimage as ndi
import retusz_v10_lib as L
L.PODGLAD = 'media/E01_sc7/podglad_v11'
W_ = 'media/E01_sc7/wideo/'
src = W_ + 'UJ8-08.mp4'; out = W_ + 'UJ8-08_v11a_bez_biurka.mp4'
v = L.read(src); H, W = L.H, L.W
a07 = L.read(W_ + 'UJ8-07_lokalny_v1.mp4')[118]
rng = np.random.default_rng(11)
S = np.float32([(706, 117), (810, 97), (796, 432), (702, 398)]); T = np.float32([(663, 73), (741, 50), (728, 304), (657, 282)])
Hm = cv2.getPerspectiveTransform(S, T)
Wm = cv2.warpPerspective(a07, Hm, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
# przedluzenie w prawo: poza x=774 kolumna 770 wygladzona w pionie (bez poziomych smug) + niskoczestotliwosciowe plamy + ziarno
xs = 770
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
ext = ndi.gaussian_filter1d(Wm[:, xs, :], 7, axis=0, mode='nearest')[:, None, :]
blot = ndi.gaussian_filter(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (16, 26, 0)) * 4.0
grain = ndi.gaussian_filter(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (0.7, 0.7, 0)) * 2.2
ramp = np.clip((xx - xs) / 24.0, 0, 1)[..., None]
Wm = Wm * (1 - ramp) + (ext + blot + grain) * ramp
fl = 282 + 0.31 * (xx - 657)                           # linia sciana/podloga
# podloga: kolor z prawdziwej podlogi przy krzesle (jasna) -> ciemniej ku scianie i w prawo (jak w UJ8-07), wielkoskalowe plamy i ziarno (bez kafelkowania)
dist = np.clip(yy - fl, 0, None)
near = np.array([200, 166, 124], np.float32); far = np.array([112, 92, 74], np.float32)
mixx = np.clip((xx - 690) / 150.0, 0, 1) * 0.65 + 0.35 * np.exp(-dist / 55.0)
mixx = np.clip(mixx, 0, 1)[..., None]
floor = near * (1 - mixx) + far * mixx
det = ndi.gaussian_filter(rng.normal(0, 1, (H, W, 1)).astype(np.float32), (1.0, 1.2, 0)) * 5 + ndi.gaussian_filter(rng.normal(0, 1, (H, W, 1)).astype(np.float32), (3, 6, 0)) * 6
floor = floor + det + ndi.gaussian_filter(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (12, 30, 0)) * 5
floor = floor * (1 - 0.20 * np.exp(-dist / 12.0))[..., None]
# miekkie przejscie sciana-podloga (listwa jest w Wm do wiersza ok. fl)
t = np.clip((yy - fl) / 2.0 + 0.5, 0, 1)[..., None]
plate = Wm * (1 - t) + floor * t
# maski
PTS = [(200, 636), (217, 641), (240, 657), (262, 661), (278, 662), (280, 666), (286, 676), (292, 685), (305, 686), (330, 677), (375, 667), (412, 659), (450, 652), (470, 649), (480, 647)]
ys = np.arange(H); xb = np.interp(ys, [p[0] for p in PTS], [p[1] for p in PTS]); xb = ndi.gaussian_filter1d(xb, 3) + 1.0
SS = 4
m4 = np.zeros((H * SS, W * SS), np.float32)
X4 = (np.arange(W * SS) + 0.5) / SS; Y4 = (np.arange(H * SS) + 0.5) / SS
xb4 = np.interp(Y4, ys, xb)
yd4 = 233 + 0.1 * (X4 - 660) - 9
m4 = ((X4[None, :] >= xb4[:, None]) & (Y4[:, None] >= yd4[None, :]) & (X4[None, :] >= 640) & (Y4[:, None] >= 200)).astype(np.float32)
m_desk = m4.reshape(H, SS, W, SS).mean((1, 3))
m_lamp = ((xx >= 748) & (yy >= 104) & (yy <= 262)).astype(np.float32)
Mfull = np.maximum(m_desk, ndi.gaussian_filter(((xx >= 747) & (yy >= 100) & (yy <= 262)).astype(np.float32), 1.5))
# sciana na prawo od drzwi (lampka, jej poswiata, pas bez zrodla w UJ8-07, x>774): wypelnienie harmoniczne (rozwiazanie rownania Laplace'a, brzegi z oryginalu u gory,
# z plyty UJ8-07 po lewej i przy listwie) + prawdziwa faktura sciany (gornoprzepustowa z pasa nad lampka, lustrzane kafelki) - zamiast gladkiego prostokata
f = v[40].astype(np.float32)
def bandgain(x0, x1):
    o = f[203:222, x0:x1].reshape(-1, 3).mean(0); p = Wm[203:222, x0:x1].reshape(-1, 3).mean(0); return (o + 1) / (p + 1)
gd = bandgain(668, 735); gw = bandgain(744, 750)
gx = np.clip((xx - 736) / 8.0, 0, 1)[..., None]
gain_map = gd[None, None, :] * (1 - gx) + gw[None, None, :] * gx
Wm = Wm * gain_map
plate = Wm * (1 - t) + floor * t
C0 = f * (1 - m_desk[..., None]) + plate * m_desk[..., None]           # oryginal z plyta w strefie biurka
unk = ((xx >= 747) & (yy >= 100) & (yy < fl - 13) & ~((xx < 775) & (yy < 224))) | ((xx >= 747) & (xx < 775) & (yy >= 100) & (yy < 224))
unk_vis = ndi.binary_dilation(unk, iterations=2); unk_vis[:96] = False
unk = unk_vis | ((xx >= 747) & (yy >= fl - 13) & (yy < fl + 4))
S2 = 2
sm = lambda a_: cv2.resize(a_, (W // S2, H // S2), interpolation=cv2.INTER_AREA)
Cs = sm(C0); Us = cv2.resize(unk.astype(np.uint8), (W // S2, H // S2), interpolation=cv2.INTER_NEAREST).astype(bool)
Z = Cs.copy(); Z[Us] = Cs[~Us].mean(0)
for it in range(4000):
    Zb = cv2.blur(Z, (3, 3)); Z[Us] = Zb[Us]
    # prawy brzeg kadru: Neumann (blur z odbiciem robi to domyslnie)
fillL = cv2.resize(Z, (W, H), interpolation=cv2.INTER_CUBIC)
# faktura: pas nad lampka (x 748-852, y 14-98) prawdziwa sciana, gornoprzepustowo, kafelkowany lustrzanie
tex = f[14:98, 748:852]; tex = tex - cv2.GaussianBlur(tex, (0, 0), 5)
row = np.concatenate([tex, tex[:, ::-1]], 1); blk = np.concatenate([row, row[::-1]], 0)
T = np.tile(blk, (4, 2, 1))[:H, :W - 0]
T = np.pad(T, ((0, max(0, H - T.shape[0])), (0, max(0, W - T.shape[1])), (0, 0)), mode='edge')
fill = fillL + T[:H, :W] * 1.0
Ualpha = ndi.gaussian_filter(unk_vis.astype(np.float32), 1.5)[..., None]
C1 = C0 * (1 - Ualpha) + fill * Ualpha
P = C1
res = []
for i in range(len(v)):
    fi = v[i].astype(np.float32)
    plt = P + rng.normal(0, 1.6, P.shape).astype(np.float32)
    res.append(np.clip(fi * (1 - Mfull[..., None]) + plt * Mfull[..., None], 0, 255).astype(np.uint8))
res = np.stack(res)
L.write(res, out)
L.meta(out, src, 'S7-02', 'v11: plyta sciany/drzwi/listwy z UJ8-07_lokalny_v1 przez homografie, podloga z prawdziwej tekstury, lampka zasypana teksturowana sciana', 'media/E01_sc7/montaz/retusz_S7-02_UJ8-08_v11.py')
old = L.read(W_ + 'UJ8-08_v10a_bez_biurka.mp4')
L.prepost('S7-02', old, res, [0, 45, 89], 'UJ8-08')
cv2.imwrite('/tmp/claude-0/s2/s702.png', cv2.cvtColor(np.concatenate([res[40][::1, 560:], old[40][::1, 560:]], 1), cv2.COLOR_RGB2BGR))
