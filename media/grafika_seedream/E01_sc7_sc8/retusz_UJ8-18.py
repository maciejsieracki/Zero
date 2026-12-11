#!/usr/bin/env python3 -I
"""UJ8-18 START r3 -> lokalny retusz 0 USD (PIL/numpy/cv2). Zrodla nie sa nadpisywane.
1) tablica: rysunek (schemat stanu B) z UJ8-17 KONIEC r2 przeniesiony jako warstwa kredy (jasne elementy ponad tlem
   po otwarciu morfologicznym), perspektywa z homografii SIFT+RANSAC na ramie/polce, swiatlo dopasowane ilorazem tla;
   maska = wnetrze tablicy (wielokat, erozja).
2) polka: zostaje 1 biala + 1 zolta kreda + gabka; 3 nadmiarowe elementy zamalowane tekstura polki
   przesunieta wzdluz polki (przesuniecie dobrane minimalizujac SSD pierscienia maski).
3) oczy Marka: prawe (z perspektywy widza) oko odbite poziomo w obrebie powieki -> zrenica ku lewej (ku Verze).
4) jasny pas na lewej nogawce Marka: piksele szare (niski nasycenie) w pasie x1508-1534 sciemnione do koloru nogawki.
Uzycie: python3 -I retusz_UJ8-18.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ8-18_START_5.5_r3.png")
DON = os.path.join(D, "UJ8-17_KONIEC_5.5_r2.png")
OUT = os.path.join(D, "UJ8-18_START_5.5_r3_lokalny.png")
META = OUT[:-4] + ".meta.json"

BOARD_POLY = np.array([(1768, 184), (2140, -10), (2430, -10), (2356, 1066), (1762, 655)], np.float32)
SHELF_POLYS = {
    "biala_ciemny_pret": [(1757, 662), (1770, 659), (1805, 674), (1824, 688), (1822, 697), (1808, 699), (1804, 706), (1795, 700), (1778, 692), (1764, 684), (1756, 674)],
    "biala_mala": [(1836, 732), (1850, 724), (1860, 728), (1874, 742), (1872, 750), (1858, 749), (1842, 742)],
    "zolta_z_biala": [(2071, 908), (2080, 904), (2098, 918), (2120, 932), (2138, 942), (2142, 955), (2124, 954), (2100, 944), (2072, 918)],
}

def poly_mask(shape, pts, feather=0.0, dil=0):
    m = np.zeros(shape[:2], np.uint8)
    cv2.fillPoly(m, [np.round(np.array(pts)).astype(np.int32)], 1)
    if dil: m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*dil+1, 2*dil+1)))
    m = m.astype(np.float32)
    if feather: m = cv2.GaussianBlur(m, (0, 0), feather)
    return m

def chalk_transfer(a, d):
    H, W = a.shape[:2]
    x0, y0, x1, y1 = 1700, 0, 2560, 1250
    ga = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY); gd = cv2.cvtColor(d, cv2.COLOR_RGB2GRAY)
    s = cv2.SIFT_create(4000)
    ka, da = s.detectAndCompute(ga[y0:y1, x0:x1], None); kd, dd = s.detectAndCompute(gd[y0:y1, x0:x1], None)
    mt = cv2.BFMatcher().knnMatch(dd, da, k=2)
    g = [m for m, n in mt if m.distance < 0.7 * n.distance]
    src = np.float32([kd[m.queryIdx].pt for m in g]); dst = np.float32([ka[m.trainIdx].pt for m in g])
    Hm, inl = cv2.findHomography(src, dst, cv2.RANSAC, 3.0)
    T = np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1]], np.float64)
    Hf = T @ Hm @ np.linalg.inv(T)
    dw = cv2.warpPerspective(d, Hf, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))
    bg_d = cv2.morphologyEx(dw, cv2.MORPH_OPEN, k).astype(np.float32)
    bg_a = cv2.morphologyEx(a, cv2.MORPH_OPEN, k).astype(np.float32)
    bg_d = cv2.GaussianBlur(bg_d, (0, 0), 3); bg_a = cv2.GaussianBlur(bg_a, (0, 0), 3)
    delta = np.clip(dw.astype(np.float32) - bg_d - 5.0, 0, None)
    gain = np.clip((cv2.GaussianBlur(bg_a, (0, 0), 25) + 10) / (cv2.GaussianBlur(bg_d, (0, 0), 25) + 10), 0.7, 1.4)
    out = a.astype(np.float32) + delta * gain
    m = poly_mask(a.shape, BOARD_POLY)
    m = cv2.erode(m, np.ones((9, 9), np.uint8))
    m = cv2.GaussianBlur(m, (0, 0), 2.0)
    res = a.astype(np.float32) * (1 - m[..., None]) + np.clip(out, 0, 255) * m[..., None]
    return res, m, Hf, int(inl.sum()), len(g)

def shelf_fill(res, a):
    """res float32 (modyfikowany w miejscu). Kolejnosc: male -> P1; zrodlem jest biezacy res (juz oczyszczone fragmenty).
    Przesuniecie tylko WZDLUZ polki (nachylenie 0.55-0.90), zeby zachowac jej przekroj."""
    H, W = a.shape[:2]
    keep = np.zeros((H, W), np.uint8)
    for box in [(1800, 692, 1850, 732), (1925, 795, 1985, 832), (2210, 930, 2300, 1030)]:  # zolta, biala, gabka (zostaja)
        keep[box[1]:box[3], box[0]:box[2]] = 1
    order = ["biala_mala", "zolta_z_biala", "biala_ciemny_pret"]
    info = {}
    done = []
    for name in order:
        p = SHELF_POLYS[name]
        m = poly_mask(a.shape, p, dil=3)
        mb = (m > 0)
        ys, xs = np.nonzero(mb)
        ring = cv2.dilate(mb.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & ~mb
        ry, rx = np.nonzero(ring)
        forb = keep.copy()
        for n2 in order:
            if n2 not in done: forb |= (poly_mask(a.shape, SHELF_POLYS[n2], dil=3) > 0).astype(np.uint8)
        forb = cv2.dilate(forb, np.ones((7, 7), np.uint8))
        best = (1e18, 0, 0)
        for dx in list(range(-220, -14)) + list(range(15, 221)):
            for sl in np.arange(0.55, 0.91, 0.01):
                for off in (-1, 0, 1):
                    dy = int(round(sl * dx)) + off
                    if ys.min()+dy < 0 or ys.max()+dy >= H or xs.min()+dx < 0 or xs.max()+dx >= W: continue
                    if forb[ys+dy, xs+dx].any() or forb[ry+dy, rx+dx].any(): continue
                    diff = res[ry+dy, rx+dx] - res[ry, rx]
                    e = float((diff**2).mean())
                    if e < best[0]: best = (e, dx, dy)
        e, dx, dy = best
        shifted = np.roll(np.roll(res, -dy, 0), -dx, 1)
        mf = np.maximum(cv2.GaussianBlur(m, (0, 0), 1.2), 0)
        mf[~cv2.dilate((m > 0).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)] = 0
        res[:] = res * (1 - mf[..., None]) + shifted * mf[..., None]
        done.append(name)
        info[name] = {"przesuniecie": [dx, dy], "rmse_pierscienia": round(e ** 0.5, 2)}
    return info

def eyes(res, a):
    x0, x1, y0, y1 = 1552, 1565, 371, 380
    patch = a[y0:y1, x0:x1].astype(np.float32)
    flip = patch[:, ::-1]
    m = np.zeros((y1 - y0, x1 - x0), np.float32); m[1:-1, 1:-1] = 1
    m = cv2.GaussianBlur(m, (0, 0), 0.7)
    res[y0:y1, x0:x1] = patch * (1 - m[..., None]) + flip * m[..., None]

def leg(res, a):
    x0, x1, y0, y1 = 1508, 1534, 612, 958
    box = a[y0:y1, x0:x1].astype(np.float32)
    hsv = cv2.cvtColor(a[y0:y1, x0:x1], cv2.COLOR_RGB2HSV).astype(np.float32)
    L = box.mean(-1)
    stripe = ((hsv[..., 1] < 55) & (L > 48) & (L < 150)).astype(np.float32)
    stripe = cv2.morphologyEx(stripe, cv2.MORPH_OPEN, np.ones((3, 1), np.uint8))
    # kolor nogawki z wiersza: mediana ciemnych pikseli (L<40) z pasa x1534-1556, wygladzona w pionie
    ref = a[y0:y1, 1536:1558].astype(np.float32)
    col = np.median(ref, axis=1)
    col = cv2.GaussianBlur(col.reshape(-1, 1, 3), (0, 0), 6).reshape(-1, 3)
    mf = cv2.GaussianBlur(stripe, (0, 0), 0.8)
    res[y0:y1, x0:x1] = box * (1 - mf[..., None]) + col[:, None, :] * mf[..., None]

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB")); d = np.array(Image.open(DON).convert("RGB"))
    assert a.shape == d.shape
    res, mb, Hf, ninl, nm = chalk_transfer(a, d)
    shelf = shelf_fill(res, a)
    eyes(res, a); leg(res, a)
    out = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    Image.fromarray(out).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1)
    ys, xs = np.nonzero(diff)
    meta = {"zrodlo": os.path.relpath(SRC, HERE), "sha256_zrodlo": sha(SRC),
            "dawca_schematu": os.path.relpath(DON, HERE), "sha256_dawca": sha(DON),
            "wynik": os.path.relpath(OUT, HERE), "sha256_wynik": sha(OUT),
            "metoda": "warstwa kredy z KONIEC r2 (homografia SIFT) + czyszczenie polki + odbicie zrenicy + sciemnienie pasa nogawki",
            "homografia": np.round(Hf, 6).tolist(), "dopasowania_sift_inliery": [ninl, nm],
            "polka": shelf,
            "pikseli_zmienionych": int(diff.sum()),
            "bbox_zmian": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(meta)

if __name__ == "__main__": main()
