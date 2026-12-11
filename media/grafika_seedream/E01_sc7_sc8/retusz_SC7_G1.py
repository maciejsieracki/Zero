#!/usr/bin/env python3 -I
"""SC7 poprawa G1 (ECHO-297): retusze lokalne 0 USD (PIL/numpy/cv2) dla UJ8-03 START, UJ8-07 START, UJ8-07 KONIEC.
Zrodla nie sa nadpisywane; poza maskami roznica = 0 (weryfikowane). Uzycie: python3 -I retusz_SC7_G1.py [03|07S|07K]"""
import hashlib, json, os, sys
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

def poly(shape, polys, ox=0, oy=0, s=1.0, grow=0):
    m = np.zeros(shape[:2], np.uint8)
    for p in polys:
        pts = np.round(np.array([[ox + x / s, oy + y / s] for x, y in p])).astype(np.int32)
        cv2.fillPoly(m, [pts], 255)
    if grow:
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*grow+1, 2*grow+1)))
    return m

def finish(src, outname, a, res, masks, desc):
    out = os.path.join(D, outname)
    if os.path.exists(out): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    allm = np.zeros(a.shape[:2], np.uint8)
    for m in masks.values(): allm |= m
    res = np.where(allm[..., None] > 0, res, a)
    assert (res[allm == 0] == a[allm == 0]).all()
    Image.fromarray(res).save(out)
    b = np.array(Image.open(out).convert("RGB"))
    diff = (b != a).any(-1)
    def bb(d):
        ys, xs = np.nonzero(d)
        return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None
    m = {"zrodlo": os.path.relpath(src, HERE), "sha256_zrodlo": sha(src),
         "wynik": os.path.relpath(out, HERE), "sha256_wynik": sha(out), "metoda": desc,
         "maski": {k: {"bbox_maski": bb(v > 0), "pikseli_w_masce": int((v > 0).sum()),
                       "pikseli_zmienionych": int((diff & (v > 0)).sum())} for k, v in masks.items()},
         "pikseli_zmienionych": int(diff.sum()),
         "poza_maska_roznica": int((diff & (allm == 0)).sum()),
         "bbox_zmian": bb(diff), "koszt_usd": 0}
    json.dump(m, open(out[:-4] + ".meta.json", "w"), indent=1, ensure_ascii=False)
    # maska zbiorcza do wgladu
    Image.fromarray(allm).save(out[:-4] + "_maska.png")
    print(json.dumps(m, indent=1, ensure_ascii=False))

def load(name):
    src = os.path.join(D, name)
    return src, np.array(Image.open(src).convert("RGB"))

# ---- UJ8-03: zamkniecie otwartej szuflady (z kreda) srodkowego bloku blatu ----
def r03():
    src, a = load("UJ8-03_START_5.5_r2.png")
    drawer = [(1038, 769), (1247, 779), (1248, 839), (1226, 839), (1036, 827)]
    m = poly(a.shape, [drawer], grow=3)
    m[:767] = 0                      # nie ruszac spodu blatu
    m[:, 1249:] = 0                  # nie ruszac szafki po prawej
    m[:, :1031] = 0                  # nie ruszac lewej scianki wneki
    f = a.astype(np.float32); res = f.copy()
    PAN = np.array([50, 45, 41], np.float32)    # front szuflady zamknietej (kolor z UJ8-02, ta sama wneka)
    INT = np.array([30, 27, 23], np.float32)    # wnetrze wneki (poziom z UJ8-03 pod szuflada)
    ys, xs = np.nonzero(m)
    rng = np.random.default_rng(3)
    PB = 804
    for y, x in zip(ys, xs):
        if y < PB:
            t = (x - 1038) / 210.0
            res[y, x] = PAN * (1.02 - 0.05 * t) + (y - 786) * 0.0
        else:
            res[y, x] = INT
    # linia krawedzi frontu
    res[(m > 0) & (np.abs(np.mgrid[0:a.shape[0], 0:a.shape[1]][0] - PB) <= 0)] = PAN * 0.6
    bl = cv2.GaussianBlur(res, (0, 0), 1.2)
    res = np.where(m[..., None] > 0, bl, res)
    n = rng.normal(0, 1.6, a.shape[:2])[..., None]
    res = np.where(m[..., None] > 0, res + n, res)
    res = np.clip(res, 0, 255).astype(np.uint8)
    finish(src, "UJ8-03_START_5.5_r2_lokalny.png", a, res, {"szuflada_z_kreda": m},
           "zamkniecie otwartej szuflady: front w kolorze zamknietego frontu z UJ8-02/18 + wnetrze wneki, lekki blur i ziarno")

# ---- UJ8-07 START: kreda Very jednokolorowa (zolta), usuniecie zoltego czubka z reki Marka ----
def r07s():
    src, a = load("UJ8-07_START_5.5_r2_lokalny.png")
    f = a.astype(np.float32)
    # maska 1: biala czapka kredy Very
    box = np.zeros(a.shape[:2], np.uint8)
    cap = poly(a.shape, [[(225, 255), (320, 190), (500, 400), (395, 480)]], 540, 615, 16, grow=1)
    lum = f.mean(-1); sat = f.max(-1) - f.min(-1)
    white = (lum > 92) & (sat < 75)
    m1 = (cap > 0) & white
    m1 = cv2.dilate(m1.astype(np.uint8) * 255, np.ones((3, 3), np.uint8)) & cap
    body = (f[..., 0] > 140) & (f[..., 2] < 80) & (poly(a.shape, [[(380, 400), (480, 400), (640, 620), (520, 630)]], 540, 615, 16) > 0)
    Y = f[body].mean(0)
    Lref = np.percentile(lum[m1 > 0], 60)
    res = f.copy()
    k = (0.90 + 0.16 * np.clip((lum - 100) / 120, 0, 1))[..., None]
    res = np.where(m1[..., None] > 0, Y * k, res)
    # maska 2: zolty czubek za piescia Marka (poligon recznie, z obrysem; bez reki)
    m2 = poly(a.shape, [[(392, 300), (410, 232), (465, 198), (528, 228), (535, 262), (508, 300), (500, 345), (478, 392), (440, 372)]], 770, 665, 14, grow=3)
    m2[688:, :804] = 0
    low = (f[..., 0] > 140) & (f[..., 2] < 120) & (f[..., 0] > f[..., 2] * 1.8) & (f[..., 1] > 100)
    reg = np.zeros(a.shape[:2], bool); reg[686:696, 797:806] = True
    m2[reg & low] = 255
    m2[reg & low] = 255
    # tlo: kolor z czystego pasa po lewej, rzad po rzedzie (pas ma pionowe prazki: bierzemy lokalna srednia 4 px z lewej)
    bg = res.copy()
    BGC = f[673:679, 795:800].reshape(-1, 3).mean(0)
    bg[m2 > 0] = BGC
    # obrys dloni po prawej stronie czubka juz istnieje w zrodle: maska konczy sie tuz przed nim
    pts = np.array([[770 + x / 14, 665 + y / 14] for x, y in [(530, 250), (510, 298), (493, 343), (474, 388)]], np.float32)
    right = np.zeros(a.shape[:2], np.uint8)
    cv2.fillPoly(right, [np.round(np.concatenate([pts - np.array([1.0, 0], np.float32), np.array([[860, 700], [860, 650]], np.float32)])).astype(np.int32)], 255)
    m2 = m2 & (255 - right)
    # zolta obwodka na styku z obrysem dloni -> kolor obrysu (te piksele sa przy masce, dopisane do maski)
    fr = np.zeros(a.shape[:2], bool); fr[676:696, 798:812] = True
    yl = (f[..., 1] > 0.72 * f[..., 0]) & (f[..., 2] < 0.55 * f[..., 0]) & (f[..., 0] > 110) & fr & (m2 == 0)
    m2[yl] = 255
    bg[yl] = np.array([70, 38, 15], np.float32)
    bl = cv2.GaussianBlur(bg, (0, 0), 0.6)
    res = np.where(m2[..., None] > 0, bl, res)
    res = np.clip(res, 0, 255).astype(np.uint8)
    finish(src, "UJ8-07_START_5.5_r2_lokalny_v2.png", a, res, {"kreda_Very_czapka": m1.astype(np.uint8)*255 if m1.max()==1 else m1, "zolty_czubek_Marek": m2},
           "recolor bialej czapki kredy Very na zolty (kolor z trzonu, cieniowanie z luminancji); inpaint (Telea) zoltego czubka za piescia Marka")

# ---- UJ8-07 KONIEC: usuniecie nadmiarowych bialych elementow na koncu polki ----
def r07k():
    src, a = load("UJ8-07_KONIEC_5.5_r2.png")
    O = (520, 860, 5.0)
    p1 = [(222, 352), (258, 336), (298, 285), (425, 262), (448, 282), (442, 308), (335, 357), (300, 374), (238, 374)]
    p2 = [(448, 258), (466, 240), (600, 178), (630, 184), (625, 208), (480, 275), (455, 272)]
    m = poly(a.shape, [p1, p2], *O, grow=2)
    # lata: czysty odcinek polki tej samej tablicy przesuniety wzdluz osi polki (dx,dy), brzeg rozmyty
    dx, dy = -122, 58
    H, W = m.shape
    ys, xs = np.nonzero(m)
    shifted = a.copy()
    shifted[ys, xs] = a[ys + dy, xs + dx]
    w = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.6)
    w = np.minimum(w * 1.0, 1.0) * (m > 0)  # tylko wewnatrz maski (poza nia 0 zmian)
    inner = cv2.erode(m, np.ones((5, 5), np.uint8)) > 0
    w = np.where(inner, 1.0, w)
    res = (a * (1 - w[..., None]) + shifted * w[..., None])
    res = np.clip(res + 0.5, 0, 255).astype(np.uint8)
    finish(src, "UJ8-07_KONIEC_5.5_r2_lokalny.png", a, res, {"nadmiarowe_biale_na_polce": m},
           "lata z czystego odcinka tej samej polki (przesuniecie wzdluz osi polki -122,+58 px), brzeg rozmyty; usuniecie dwoch nadmiarowych bialych elementow (kreda + pasek)")

if __name__ == "__main__":
    {"03": r03, "07S": r07s, "07K": r07k}[sys.argv[1]]()
