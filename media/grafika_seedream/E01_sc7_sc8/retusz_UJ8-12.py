#!/usr/bin/env python3 -I
"""UJ8-12 START, edycja lokalna 0 USD (PIL/numpy/cv2), bez sieci, bez generatora.
Wejscie: E01_SC07_UJ8-12_start_v3_native.png (1672x941, zamrozone, bez zmiany rozmiaru).
Zakres: FIX z FC_FIX_UJ8-12_korekta.md (664c160), wspolrzedne natywne:
  1. blat (wielokat) - jeden ciagly jasny cieplo-szary blat, przednia krawedz ciemniejsza cieplo-szara, bez wysp pomaranczowych (1a),
     z lagodna plama cieplego swiatla lampy (1b);
  2. styk sciana/blat: prosta linia (x 1310-1487, y 580-610);
  3. szew sciany (x 1248-1360, y 390-452): gladkie wypelnienie harmoniczne z otoczenia.
CHRONIONE (piksele identyczne): tablica+polka, klosz/ramie lampy, podstawa lampy, kabel, kartki, Vera (x<762), drzwi, kadr.
Wyjscia (nowe pliki, nic nie nadpisuje): native, HD 1920x1080 (Lanczos, jeden eksport), maska, .meta.json.
Uzycie: python3 -I retusz_UJ8-12.py"""
import hashlib, json, os, sys
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
SRC = os.path.join(ROOT, "media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_01/uj8_12_v3/E01_SC07_UJ8-12_start_v3_native.png")
D = os.path.join(HERE, "wyniki/przejecie")
OUT = os.path.join(D, "UJ8-12_START_v4_lokalny.png")
OUT_HD = os.path.join(D, "UJ8-12_START_v4_lokalny_HD.png")
MASK = os.path.join(D, "UJ8-12_START_v4_lokalny_maska.png")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

POLY = [(762, 531), (1465, 531), (1465, 566), (1487, 566), (1487, 678), (762, 614)]
PROT = [(1080, 300, 1255, 530), (1075, 530, 1170, 557)]  # x0,y0,x1,y1 (wlacznie): klosz/ramie lampy i trzon nad podstawa - w calosci
PODSTAWA = (1122, 571, 44, 13)    # elipsa podstawy lampy (srodek x,y, pol-osie): chroniona; tlo w ramce FC (586) poza nia edytowane
PROT_KART = (902, 558, 1060, 600)   # ramka kartek z FC: chroniony SAM STOS (wielokat), nie tlo wokol
PROT_KABEL = (1135, 575, 1185, 602) # ramka kabla z FC: chronione SAME PASMA kabla (ciemne), nie tlo wokol
STOS = [(908, 573), (975, 560), (1055, 572), (1056, 586), (1000, 598), (990, 599), (908, 587)]
JUNC = (1310, 580, 1487, 610)
SEAM = (1248, 390, 1360, 452)

def main():
    for p in (OUT, OUT_HD, MASK, OUT[:-4] + ".meta.json"):
        if os.path.exists(p): raise SystemExit("wyjscie istnieje - nie nadpisuje: " + p)
    a = np.array(Image.open(SRC).convert("RGB")); H, W = a.shape[:2]
    assert (W, H) == (1672, 941)
    af = a.astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    mx, mn = af.max(2), af.min(2)
    sat = (mx - mn) / np.maximum(mx, 1); lum = af.mean(2)

    # --- obszary dozwolone/chronione (twarde) ---
    poly = np.zeros((H, W), np.uint8); cv2.fillPoly(poly, [np.array(POLY, np.int32)], 1); poly = poly.astype(bool)
    prot = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in PROT: prot[y0:y1 + 1, x0:x1 + 1] = True
    # kartki: stos jako wielokat (+1 px), kabel: ciemne pasma wewnatrz ramki FC (+2 px)
    st = np.zeros((H, W), np.uint8); cv2.fillPoly(st, [np.array(STOS, np.int32)], 1)
    st = st.astype(bool)
    kx0, ky0, kx1, ky1 = PROT_KABEL
    kb = np.zeros((H, W), bool)
    kb[ky0:ky1 + 1, kx0:kx1 + 1] = (lum[ky0:ky1 + 1, kx0:kx1 + 1] < 118)
    kb = cv2.dilate(kb.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    kb &= (xx >= kx0 - 2) & (xx <= kx1 + 2) & (yy >= ky0 - 2) & (yy <= ky1 + 2)
    cx, cy, rx, ry = PODSTAWA
    prot |= (((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0)
    prot |= st & (xx >= 902) & (xx <= 1060) & (yy >= 558) & (yy <= 600)
    prot |= kb
    prot |= (xx >= 1466) & (yy <= 566)
    prot |= (xx >= 1489)
    prot |= (xx < 762)
    allowed = poly & ~prot

    # --- geometria blatu (dopasowana do pomiaru FC: jasna plaszczyzna, ciemna krawedz) ---
    yb = np.interp(xx, [762, 850, 930, 1000, 1075, 1195, 1320, 1400, 1487],
                   [537, 548, 556, 557, 558, 572, 589, 597, 603]).astype(np.float32)   # tyl blatu (styk ze sciana), zmierzony
    yf = 589 + 0.1162 * (xx - 890)                          # przod jasnej plaszczyzny
    ye = 613 + 0.0957 * (xx - 890)                          # dol ciemnej krawedzi
    surf = (yy >= yb - 0.5) & (yy <= yf)
    edge = (yy > yf) & (yy <= ye + 1.0)
    cov_s = np.clip(yy - yb + 0.5, 0, 1) * np.clip(yf - yy + 0.5, 0, 1)
    cov_e = np.clip(yy - yf + 0.5, 0, 1) * np.clip(ye + 1.5 - yy, 0, 1)

    # --- pole blatu: normalizowana konwolucja z czystych pikseli (bez wysp pomaranczowych) ---
    clean = surf & allowed & (sat < 0.30) & (lum > 70) & (yy >= yb + 3) & (yy <= yf - 3)
    clean = cv2.erode(clean.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    cf = clean.astype(np.float32)
    F = np.zeros_like(af); Wt = np.zeros((H, W), np.float32)
    for s in (14, 40, 110, 260):
        wc = cv2.GaussianBlur(cf, (0, 0), s)
        num = np.stack([cv2.GaussianBlur(af[..., c] * cf, (0, 0), s) for c in range(3)], -1)
        est = num / np.maximum(wc, 1e-6)[..., None]
        take = (Wt < 0.5) & (wc > 0.03)
        F[take] = est[take]; Wt[take] = 1.0
    # lekkie ocieplenie (blat bez niebieskoszarego tonu) + plama swiatla lampy (1b: x 980-1340, y 560-650)
    F *= np.array([1.025, 1.0, 0.95], np.float32)
    pool = np.exp(-(((xx - 1160) / 95.0) ** 2 + ((yy - 610) / 30.0) ** 2))
    F *= (1 + 0.07 * pool)[..., None] * (1 + np.array([0.035, 0.0, -0.045], np.float32) * pool[..., None])
    rng = np.random.RandomState(12)
    ref = af[clean]; sm = cv2.GaussianBlur(af, (0, 0), 2)
    sig = float((af - sm)[clean].std()) if clean.any() else 0.6
    F += rng.randn(H, W, 1).astype(np.float32) * sig * 0.8
    F = np.clip(F, 0, 255)

    # --- przednia krawedz: ciemniejsza cieplo-szara (tylko piksele niskiej saturacji; szafki brazowe nietkniete) ---
    wE = np.clip((0.33 - sat) / 0.08, 0, 1)
    E = af * np.array([1.12, 1.0, 0.84], np.float32)

    res = af.copy()
    # blat
    ms = cov_s * allowed
    # lagodne wejscie z lewej krawedzi wielokata (x 762-772), bez ostrej krawedzi maski
    ms *= np.clip((xx - 762) / 10.0, 0, 1)
    res = res * (1 - ms[..., None]) + F * ms[..., None]
    me = cov_e * allowed * wE
    me *= np.clip((xx - 762) / 10.0, 0, 1)
    res = res * (1 - me[..., None]) + E * me[..., None]

    # --- styk sciana/blat: prosta linia ---
    jx0, jy0, jx1, jy1 = JUNC
    jm = np.zeros((H, W), bool); jm[jy0:jy1 + 1, jx0:jx1 + 1] = True
    jm &= allowed & (yy <= yb + 0.5) & (yy >= 580)
    back = af[568:575, :, :].mean(0)                         # ton cokolu tuz nad pasem
    back = cv2.GaussianBlur(back[None], (0, 0), 6)[0]
    shade = 1.0 - 0.12 * np.clip((yy - (yb - 5)) / 5.0, 0, 1)  # cienka ciemniejsza linia przy styku
    jfill = back[None, :, :] * shade[..., None]
    mj = np.clip(yb + 0.5 - yy, 0, 1) * jm * allowed * np.clip((xx - 1310) / 40.0, 0, 1)
    res = res * (1 - mj[..., None]) + jfill * mj[..., None]

    # --- szew sciany: wypelnienie harmoniczne (Dirichlet z pierscienia) ---
    sx0, sy0, sx1, sy1 = SEAM
    sx0 = max(sx0, 1256)  # x 1248-1255 lezy w obszarze chronionym (ramie lampy)
    reg = np.zeros((H, W), bool); reg[sy0:sy1 + 1, sx0:sx1 + 1] = True
    reg &= ~prot
    sub = af[sy0 - 1:sy1 + 2, sx0 - 1:sx1 + 2].copy()
    rm = reg[sy0 - 1:sy1 + 2, sx0 - 1:sx1 + 2]
    g = sub.copy()
    for c in range(3):
        # start: interpolacja liniowa lewo-prawo
        for _ in range(4000):
            gp = np.pad(g[..., c], 1, mode="edge")
            nb = 0.25 * (gp[:-2, 1:-1] + gp[2:, 1:-1] + gp[1:-1, :-2] + gp[1:-1, 2:])
            g[..., c] = np.where(rm, nb, sub[..., c])
    fill = af.copy(); fill[sy0 - 1:sy1 + 2, sx0 - 1:sx1 + 2] = g
    mseam = cv2.GaussianBlur(reg.astype(np.float32), (0, 0), 1.5) * (~prot)
    mseam = np.where(reg, np.maximum(mseam, 0.0), mseam) * (~prot)
    # delikatne ziarno jak w otoczeniu sciany
    wsig = float((af - sm)[300:380, 1280:1400].std())
    fill = fill + (rng.randn(H, W, 1).astype(np.float32) * wsig * 0.8) * reg[..., None]
    res = res * (1 - mseam[..., None]) + fill * mseam[..., None]

    res = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    res[prot] = a[prot]                                       # chronione: piksel w piksel
    Image.fromarray(res).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1)
    Image.fromarray((diff * 255).astype(np.uint8)).save(MASK)
    ys_, xs_ = np.nonzero(diff)
    # eksport HD (jeden raz, Lanczos), jak w v3
    Image.open(OUT).resize((1920, 1080), Image.LANCZOS).save(OUT_HD)
    meta = {"zrodlo": os.path.relpath(SRC, ROOT), "sha256_zrodlo": sha(SRC),
            "skrypt": "media/grafika_seedream/E01_sc7_sc8/retusz_UJ8-12.py", "sha256_skryptu": sha(os.path.abspath(__file__)),
            "wynik": os.path.relpath(OUT, ROOT), "sha256_wynik": sha(OUT),
            "wynik_HD": os.path.relpath(OUT_HD, ROOT), "sha256_wynik_HD": sha(OUT_HD),
            "maska_zmian": os.path.relpath(MASK, ROOT), "sha256_maski": sha(MASK),
            "droga": "edycja lokalna 0 USD (PIL/numpy/cv2), bez sieci, bez generatora",
            "podstawa_zakresu": "media/grafika_api/2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/FC_FIX_UJ8-12_korekta.md (664c160)",
            "wielokat_blatu_nat": POLY, "chronione_prostokaty_nat": PROT, "styk_nat": list(JUNC), "szew_nat": list(SEAM),
            "pikseli_zmienionych": int(diff.sum()), "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "zmian_w_chronionych": int((diff & prot).sum()), "zmian_poza_dozwolonymi": int((diff & ~(poly | (jm | reg))).sum()),
            "koszt_usd": 0}
    json.dump(meta, open(OUT[:-4] + ".meta.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, indent=1, ensure_ascii=False))

if __name__ == "__main__":
    main()
