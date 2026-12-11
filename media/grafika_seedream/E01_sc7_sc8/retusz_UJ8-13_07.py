#!/usr/bin/env python3 -I
"""UJ8-13 (but) i UJ8-07 (krzda, kredka, znaki na tablicy): retusze lokalne 0 USD (PIL/numpy/cv2).
Zrodla nie sa nadpisywane; poza maska roznica = 0 (weryfikowane). Uzycie: python3 -I retusz_UJ8-13_07.py [13|07]"""
import hashlib, json, os, sys
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

def poly_mask(shape, polys, ox=0, oy=0, s=1.0, grow=0):
    m = np.zeros(shape[:2], np.uint8)
    for p in polys:
        pts = np.array([[ox + x / s, oy + y / s] for x, y in p], np.int32)
        cv2.fillPoly(m, [pts], 255)
    if grow:
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*grow+1, 2*grow+1)))
    return m

def run(name, mask_fn, desc):
    src = os.path.join(D, f"{name}_START_5.5_r2.png")
    out = os.path.join(D, f"{name}_START_5.5_r2_lokalny.png")
    meta = out[:-4] + ".meta.json"
    if os.path.exists(out): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(src).convert("RGB"))
    mask, res = mask_fn(a)
    res = np.where(mask[..., None] > 0, res, a)
    assert (res[mask == 0] == a[mask == 0]).all()
    Image.fromarray(res).save(out)
    b = np.array(Image.open(out).convert("RGB"))
    diff = (b != a).any(-1)
    ys, xs = np.nonzero(diff)
    m = {"zrodlo": os.path.relpath(src, HERE), "sha256_zrodlo": sha(src),
         "wynik": os.path.relpath(out, HERE), "sha256_wynik": sha(out),
         "metoda": desc, "pikseli_zmienionych": int(diff.sum()),
         "poza_maska_roznica": int(((b != a).any(-1) & (mask == 0)).sum()),
         "bbox_zmian": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], "koszt_usd": 0}
    json.dump(m, open(meta, "w"), indent=1, ensure_ascii=False)
    print(m)

def inp(a, mask, r=6):
    return cv2.inpaint(a, mask, r, cv2.INPAINT_TELEA)

# ---- UJ8-13: but przy nodze krzesla ----
def m13(a):
    O = (450, 1250, 3.0)
    shoe = [(285,440),(300,350),(340,310),(400,290),(470,290),(485,330),(490,372),(570,372),(650,415),(695,480),(690,525),(610,545),(450,540),(330,495)]
    mask = poly_mask(a.shape, [shoe], *O, grow=3)
    leg = [(480,0),(595,0),(590,372),(560,372),(490,372)]
    legm = poly_mask(a.shape, [leg], *O, grow=2)
    mask[poly_mask(a.shape, [leg], *O) > 0] = 0
    ox, oy, s = O
    f = a.astype(np.float32)
    res = f.copy()
    BB = f[int(oy + 330 / s):int(oy + 380 / s), int(ox + 210 / s):int(ox + 280 / s)].reshape(-1, 3).mean(0)
    H, W = mask.shape
    for y in range(H):
        xs = np.nonzero(mask[y])[0]
        if len(xs) == 0: continue
        runs = np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1)
        for r in runs:
            x0, x1 = r[0], r[-1]
            L, R = f[y, x0 - 1], f[y, x1 + 1]
            if legm[y, x1 + 1] > 0: R = L
            if legm[y, x0 - 1] > 0: L = R
            for x in r:
                zx = (x - ox) * s
                yb = oy + (465 - 0.5 * (zx - 180)) / s
                if y < yb and zx < 590:
                    res[y, x] = BB
                else:
                    u = (x - x0 + 1) / (x1 - x0 + 2)
                    res[y, x] = (1 - u) * L + u * R
    bl = cv2.GaussianBlur(res, (0, 0), 3.0)
    inner = cv2.erode(mask, np.ones((3, 3), np.uint8)) > 0
    res[inner] = bl[inner]
    rng = np.random.default_rng(7)
    n = int((mask > 0).sum())
    res[mask > 0] += rng.normal(0, 1.2, (n, 3))
    return mask, np.clip(res, 0, 255).astype(np.uint8)

# ---- UJ8-07 ----
def march_fill(a, mask, d, maxlen=90):
    """Wypelnia piksele maski interpolacja wzdluz kierunku d=(dx,dy) miedzy najblizszymi pikselami spoza maski."""
    H, W = mask.shape
    f = a.astype(np.float32)
    out = f.copy()
    d = np.array(d, np.float32); d /= np.linalg.norm(d)
    def samp(x, y):
        x = min(max(x, 0), W - 1.001); y = min(max(y, 0), H - 1.001)
        x0, y0 = int(x), int(y); fx, fy = x - x0, y - y0
        return (f[y0, x0] * (1-fx) * (1-fy) + f[y0, x0+1] * fx * (1-fy) + f[y0+1, x0] * (1-fx) * fy + f[y0+1, x0+1] * fx * fy)
    for y, x in zip(*np.nonzero(mask)):
        ends = []
        for sg in (1, -1):
            t = 0.0
            while t < maxlen:
                t += 0.5
                px, py = x + sg * d[0] * t, y + sg * d[1] * t
                ix, iy = int(round(px)), int(round(py))
                if 0 <= ix < W and 0 <= iy < H and not mask[iy, ix]:
                    break
            ends.append((t, samp(px - sg * d[0] * 0, py)))
        (t1, c1), (t2, c2) = ends
        u = t1 / (t1 + t2)
        out[y, x] = u * c2 + (1 - u) * c1
    return out

def m07(a):
    res = a.copy()
    R, G, B = [a[..., i].astype(int) for i in range(3)]
    H, W = R.shape
    def box(x0, y0, x1, y1):
        b = np.zeros((H, W), bool); b[y0:y1, x0:x1] = True; return b
    def Z(ox, oy, sc, x0, y0, x1, y1):
        return (int(ox + x0 / sc), int(oy + y0 / sc), int(ox + x1 / sc), int(oy + y1 / sc))
    bright = np.minimum(np.minimum(R, G), B) > 105
    yellow = ((R - B) > 55) & (G > 85) & (R > 110)
    # (1) tablica (crop (380,500) x4): zolty ptaszek + biala strzalka; chroniona cala linia pionowa
    tb = box(*Z(380, 500, 4, 170, 170, 400, 420))
    tm = ((tb & (bright | yellow))).astype(np.uint8) * 255
    prot = poly_mask(a.shape, [[(244,140),(262,140),(219,545),(201,545)]], 380, 500, 4)
    tm = cv2.dilate(tm, np.ones((3, 3), np.uint8), iterations=2)
    # poprzeczka i poswiata strzalki na linii: maskujemy takze tam, linie odtwarzamy z wierszy nizej
    # poswiata/poprzeczka strzalki przy linii: maskujemy caly prostokat, linia pozostaje wasnym korytarzem +-1.6 px
    tm[prot > 0] = 0
    hb = box(430, 536, 456, 574)
    tm[hb] = 255                      # caly prostokat (z linia) -> tlo bez poswiaty
    board = inp(a, tm, 6)
    # linie odtwarzamy kopia z wierszy 40 px nizej (poza strzalka), przesunieta o nachylenie linii
    for Y in range(536, 574):
        Xc = 380 + (252 - 0.1063 * (4 * (Y - 500) - 145)) / 4.0
        Ys = Y + 40
        Xs = Xc - 0.1063 * 40
        for xd in range(int(Xc) - 3, int(Xc) + 5):
            xs_f = xd - Xc + Xs                      # podpiksel: zachowuje gladki przebieg linii
            x0_ = int(np.floor(xs_f)); fx = xs_f - x0_
            v = (1 - fx) * a[Ys, x0_].astype(np.float32) + fx * a[Ys, x0_ + 1].astype(np.float32)
            wgt = 1.0 if abs(xd - Xc) <= 2.5 else 0.5
            board[Y, xd] = np.clip(wgt * v + (1 - wgt) * board[Y, xd], 0, 255).astype(np.uint8)
    # (2) zolta kreda na polce (crop (380,930) x6) - interpolacja wzdluz nachylenia polki
    shelf = poly_mask(a.shape, [[(318,385),(355,362),(520,280),(575,280),(578,322),(430,398),(325,410)]], 380, 930, 6, grow=2)
    sf = march_fill(a, shelf > 0, (1.0, -0.49))
    sf = np.where(shelf[..., None] > 0, cv2.GaussianBlur(sf, (0, 0), 1.2), sf)
    rng = np.random.default_rng(11)
    sf = np.clip(sf + rng.normal(0, 1.4, sf.shape) * (shelf[..., None] > 0), 0, 255).astype(np.uint8)
    # (3) kreda w opuszczonej rece (crop (790,920) x12)
    x0, y0, x1, y1 = Z(790, 920, 12, 570, 330, 745, 505)
    hm = np.zeros((H, W), np.uint8)
    hm[y0:y1, x0:x1] = bright[y0:y1, x0:x1].astype(np.uint8) * 255
    hm = cv2.dilate(hm, np.ones((3, 3), np.uint8), iterations=2)
    ring = cv2.dilate(hm, np.ones((21, 21), np.uint8)) > 0
    dark = (a.sum(-1) < 150) & ((R - B) < 25) & ring & (hm == 0)
    black = np.median(a[dark], axis=0)
    X0, Y0, X1, Y1 = Z(790, 920, 12, 500, 500, 580, 580)
    skin = np.median(a[Y0:Y1, X0:X1].reshape(-1, 3), axis=0)
    om = np.zeros((H, W), np.uint8)
    for bx in [(590, 465, 725, 550), (165, 650, 235, 710)]:
        x0, y0, x1, y1 = Z(790, 920, 12, *bx)
        om[y0:y1, x0:x1] = (((R - B) > 90) & (R > 150) & (G > 90))[y0:y1, x0:x1].astype(np.uint8) * 255
    om = cv2.dilate(om, np.ones((3, 3), np.uint8))
    hand = a.copy()
    hand[hm > 0] = np.clip(black + rng.normal(0, 0.8, (int((hm > 0).sum()), 3)), 0, 255).astype(np.uint8)
    hand[(om > 0) & (hm == 0)] = skin.astype(np.uint8)
    mask = np.maximum.reduce([tm, shelf, hm, om])
    res = np.where(tm[..., None] > 0, board, res)
    res = np.where(shelf[..., None] > 0, sf, res)
    res = np.where(((hm > 0) | (om > 0))[..., None], hand, res)
    return mask, res

if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    if w in ("13", "all"): run("UJ8-13", m13, "maska wielokatna; wypelnienie interpolacja wierszowa podlogi/listwy + lekkie rozmycie wewnatrz maski")
    if w in ("07", "all"): run("UJ8-07", m07, "maski kolorowe/wielokatne; tablica i polka cv2.inpaint TELEA; reka: kolor spodni/skory; wygladzenie wewnatrz maski")
