#!/usr/bin/env python3 -I
"""UJ8-21 START r3: retusz lokalny 0 USD (PIL/numpy/cv2). Nowy plik *_lokalny.png, oryginal nietkniety.
Dwie osobne wady, dwie osobne maski:
1) kuchenka: korpus bialy (baza M10 i klatki UJ8-23/24 maja ciemnoszara kuchenke). Przyciemnienie pikseli o niskim nasyceniu
   wzglednym (srel < 0,50, domkniecie morfologiczne) w obrebie wielokata kuchenki; garnek, czajnik, spirale palnikow (jasnosc < 62) i drewno
   (srel > 0,5) nie sa ruszane. Jasnosc: k = 1 - 0,6 * smoothstep(55, 150, L), chroma zachowana w 90 %.
2) luzne arkusze na blacie stolu obok kubka: wielokat wokol arkuszy, wypelnienie = inpainting TELEA (niskie czestotliwosci)
   + szum ziarna (std 3).
Uzycie: python3 -I retusz_UJ8-21.py [katalog_wyjsciowy_testowy]"""
import hashlib, json, os, sys
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
OUTD = sys.argv[1] if len(sys.argv) > 1 else D
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ8-21_START_5.5_r3.png")
OUT = os.path.join(OUTD, "UJ8-21_START_5.5_r3_lokalny.png")
META = OUT[:-4] + ".meta.json"
MASK = OUT[:-4] + "_maska.png"

STOVE_POLY = [(0, 852), (36, 850), (40, 872), (230, 868), (440, 868), (475, 866), (500, 900), (505, 1000), (506, 1440), (312, 1440),
              (322, 1100), (370, 1020), (372, 1004), (0, 1002)]
STOVE_EXCL = [(35, 780, 216, 906), (250, 725, 405, 884)]       # garnek, czajnik (x0, y0, x1, y1)
SHEET_POLY = [(1419, 921), (1428, 911), (1470, 907), (1548, 897), (1554, 898), (1614, 912), (1615, 925), (1613, 940),
              (1541, 944), (1490, 933), (1440, 927)]

def stove(a):
    H, W = a.shape[:2]
    pm = np.zeros((H, W), np.uint8); cv2.fillPoly(pm, [np.array(STOVE_POLY, np.int32)], 1)
    for x0, y0, x1, y1 in STOVE_EXCL: pm[y0:y1, x0:x1] = 0
    lum = a.mean(-1); mx = a.max(-1); srel = (mx - a.min(-1)) / np.maximum(mx, 1)
    reg = ((srel < 0.50) & (lum > 62) & (pm > 0)).astype(np.uint8)
    reg = cv2.morphologyEx(reg, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    reg = cv2.morphologyEx(reg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    w = cv2.GaussianBlur(reg.astype(np.float32), (0, 0), 1.0) * pm
    t = np.clip((lum - 55) / 95.0, 0, 1); ss = t * t * (3 - 2 * t)
    k = 1 - 0.6 * ss
    Ln = lum * k
    ratio = a / np.maximum(lum, 1)[..., None]
    new = Ln[..., None] * (1 + 0.9 * (ratio - 1))
    out = a * (1 - w[..., None]) + new * w[..., None]
    return out, (w > 0.02)

def sheet(a_u8):
    """wypelnienie stolu: skladowa niskoczestotliwosciowa z inpaintingu TELEA (kubek traktowany jako 'nieznany', zeby nie
    przenosil swojego koloru na stol) + szum ziarna (std 3)."""
    H, W = a_u8.shape[:2]
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array(SHEET_POLY, np.int32)], 1)
    mi = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    mi[:895] = 0; mi[:, 1613:] = 0     # nie ruszamy krawedzi stolu ani kubka
    src_mask = mi.copy(); src_mask[870:950, 1606:1690] = 1          # kubek wylaczony ze zrodel
    low = cv2.inpaint(a_u8, src_mask, 9, cv2.INPAINT_TELEA).astype(np.float32)
    low = cv2.GaussianBlur(low, (0, 0), 2.0)
    ys, xs = np.nonzero(mi)
    rng = np.random.default_rng(21)
    noise = cv2.GaussianBlur(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (0, 0), 1.0)
    noise *= 3.0 / noise.std()
    filled = low.copy()
    filled[ys, xs] = low[ys, xs] + noise[ys, xs]
    soft = cv2.GaussianBlur(mi.astype(np.float32), (0, 0), 0.8)
    soft[~cv2.dilate(mi, np.ones((3, 3), np.uint8)).astype(bool)] = 0
    return filled, soft, mi > 0

def bbox(m):
    yy, xx = np.nonzero(m)
    return [int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())] if len(yy) else None

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje: " + OUT)
    a8 = np.array(Image.open(SRC).convert("RGB"))
    a = a8.astype(np.float32)
    res, stove_mask = stove(a)
    stove8 = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    # arkusz liczony na wyniku po kuchence? maski rozlaczne; inpainting z oryginalu stolu (poza kuchenka)
    filled, soft, sheet_mask = sheet(a8)
    res = res * (1 - soft[..., None]) + filled * soft[..., None]
    out = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    Image.fromarray(out).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a8).any(-1)
    m_st = stove_mask; m_sh = cv2.dilate(sheet_mask.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    allm = m_st | m_sh
    mk = np.zeros(a8.shape[:2], np.uint8); mk[m_st] = 128; mk[sheet_mask] = 255
    Image.fromarray(mk).save(MASK)
    meta = {"wejscie": os.path.relpath(SRC, HERE), "sha256_wejscia": sha(SRC),
            "wynik": os.path.relpath(OUT, HERE), "sha256_wyniku": sha(OUT),
            "maska": os.path.relpath(MASK, HERE), "sha256_maski": sha(MASK),
            "maski": {"kuchenka_korpus": {"maska_px": int(m_st.sum()), "bbox_maski": bbox(m_st),
                                          "zmienionych_px": int((diff & m_st & ~m_sh).sum())},
                      "arkusz_na_stole": {"maska_px": int(sheet_mask.sum()), "bbox_maski": bbox(sheet_mask),
                                          "zmienionych_px": int((diff & m_sh).sum())}},
            "pikseli_zmienionych_lacznie": int(diff.sum()), "bbox_zmian": bbox(diff),
            "pikseli_zmienionych_poza_maska": int((diff & ~allm).sum()), "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, ensure_ascii=False))

if __name__ == "__main__": main()
