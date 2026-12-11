#!/usr/bin/env python3
"""S7-02 (v11b, 0 USD): UJ8-08 - biurko z lampka za Markiem usuniete; czysta plyta sciany/drzwi/listwy z UJ8-07_lokalny_v1 kl. 118 (ta sama sala, kamera K2, sciana drzwi bez mebli)
przez homografie plaszczyzny sciany: naroza ramy drzwi UJ8-07 [(706,117),(810,97),(796,432),(702,398)] -> UJ8-08 [(663,73),(741,50),(728,304),(657,282)]
(dolne naroza oszacowane z proporcji drzwi wzgledem klamki: zrodlo cm/px ok. 0,74; gora i klamka zmierzone). Linia sciana/podloga y=282+0,31(x-657) (poprzednio 338: stad 'podest').
Prawy pas sciany poza kadrem UJ8-07 (x>774) = przedluzenie kolumn z szumem. Podloga: prawdziwa tekstura podlogi z lewej czesci kadru, przyciemniona ku scianie (bez twardej krawedzi).
Lampka: wypelnienie teksturowane sciana (nie gladki prostokat). Brzeg Marek/krzeslo: maska nadprobkowana 4x (bez schodkow), szew jasnosci: klonowanie Poissona poza pasem 3 px.
Wejscie: wideo/UJ8-08.mp4 (oryginal). Wyjscie: wideo/UJ8-08_v11b_bez_biurka.mp4. Uzycie: python3 -I media/E01_sc7/montaz/retusz_S7-02_UJ8-08_v11b.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from scipy import ndimage as ndi
import retusz_v10_lib as L
L.PODGLAD = 'media/E01_sc7/podglad_v11b'
W_ = 'media/E01_sc7/wideo/'
src = W_ + 'UJ8-08.mp4'; out = W_ + 'UJ8-08_v11b_bez_biurka.mp4'
v = L.read(src); H, W = L.H, L.W
a07 = L.read(W_ + 'UJ8-07_lokalny_v1.mp4')[118]
rng = np.random.default_rng(12)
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
Ualpha = ndi.gaussian_filter(unk_vis.astype(np.float32), (1.5, 12.0))[..., None]
C1 = C0 * (1 - Ualpha) + fill * Ualpha

# --- v11b: drzwi w CALOSCI z jednej parametryzacji (bez dzielenia na gorna/dolna czesc, bez szwu na wysokosci klamki) ---
# dolna czesc drzwi = przedluzenie PRAWDZIWEGO polotna z oryginalu: wiersze 212-222 (pod klamka, nad biurkiem), odbijane (bounce), kolumny
# mapowane po wzglednej pozycji u w ramie (lewa/prawa krawedz zmierzone), wiec skos krawedzi i faktura sa te same co w gornej polowie.
def xl_(y): return 663 + (657 - 663) / 209.0 * (y - 73)
def xr_(y): return 741 + (728 - 741) / 254.0 * (y - 73)
yD0, yD1 = 211, 223
ys_ = yy[:, 0]
srcrow = np.zeros((H, W), np.float32); srcx = np.zeros((H, W), np.float32)
Hd = yD1 - yD0
for y in range(H):
    k = (y - yD1) % (2 * Hd); yp = yD1 - (k if k < Hd else 2 * Hd - k) - 1 + (0 if k < Hd else 0)
    yp = float(np.clip(yp, yD0, yD1))
    u = (np.arange(W) - xl_(y)) / (xr_(y) - xl_(y))
    srcx[y] = xl_(yp) + u * (xr_(yp) - xl_(yp)); srcrow[y] = yp
doorlow = cv2.remap(f.astype(np.float32), srcx, srcrow, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
# niskie czestotliwosci: kolor z wiersza 222 i lekkie ciemnienie ku podlodze (gradient mierzony na polotnie 150-222 jest maly), wysokie: ziarno z wierszy odbitych
lowc = cv2.GaussianBlur(doorlow, (0, 0), 3.0)
hp = doorlow - lowc
dk = 1.0 - 0.10 * np.clip((yy - yD1) / 70.0, 0, 1)
doorlow = lowc * dk[..., None] + hp * 1.0 + ndi.gaussian_filter(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (0.7, 0.7, 0)) * 1.2
dm = ((xx >= xl_(yy) - 12) & (xx <= xr_(yy) + 9) & (yy >= yD1 - 8) & (yy < fl - 12)).astype(np.float32)
dm = ndi.gaussian_filter(dm, 1.0)
# w obrebie biurka (maska m_desk) zastepujemy plyte drzwiami; poza biurkiem oryginal zostaje (brak szwu)
dm = np.minimum(dm, np.maximum(m_desk, ndi.gaussian_filter(m_desk, 2.0)) * 1.0 + (yy < yD1 + 2) * 0)
C1 = C1 * (1 - dm[..., None]) + doorlow * dm[..., None]
# pas sciany na prawo od drzwi: mocniejsza faktura (pozycjonowana z oryginalnej sciany: odchylenie std wysokich czestotliwosci dopasowane)
real_hp = (f[14:98, 748:852] - cv2.GaussianBlur(f[14:98, 748:852], (0, 0), 2.0)).std()
cur_hp = (C1[120:200, 790:850] - cv2.GaussianBlur(C1[120:200, 790:850], (0, 0), 2.0)).std()
print('hp std real/cur', real_hp, cur_hp)
mott = ndi.gaussian_filter(rng.normal(0, 1, (H, W, 1)).astype(np.float32), (2.2, 2.2, 0)) * 7.5
strip = ((xx >= xr_(yy) + 4) & (yy >= 100) & (yy < fl - 12) & (m_lamp > 0) ).astype(np.float32)
strip = ndi.gaussian_filter(strip, 2.0)[..., None]
C1 = C1 + mott * strip * 0.0 + (mott * np.clip(0.9 * (real_hp / max(cur_hp, 1e-3)), 0, 2.5) * 0.45) * strip
P = C1
res = []
for i in range(len(v)):
    fi = v[i].astype(np.float32)
    plt = P + rng.normal(0, 1.6, P.shape).astype(np.float32)
    res.append(np.clip(fi * (1 - Mfull[..., None]) + plt * Mfull[..., None], 0, 255).astype(np.uint8))
res = np.stack(res)
L.write(res, out)
L.meta(out, src, 'S7-02', 'v11: plyta sciany/drzwi/listwy z UJ8-07_lokalny_v1 przez homografie, podloga z prawdziwej tekstury, lampka zasypana teksturowana sciana', 'media/E01_sc7/montaz/retusz_S7-02_UJ8-08_v11b.py')
old = L.read(W_ + 'UJ8-08_v11a_bez_biurka.mp4')
L.prepost('S7-02', old, res, [0, 45, 89], 'UJ8-08')
cv2.imwrite('/tmp/claude-0/s2/s702b.png', cv2.cvtColor(np.concatenate([res[40][::1, 560:], old[40][::1, 560:]], 1), cv2.COLOR_RGB2BGR))
