#!/usr/bin/env python3 -I
"""UJ8-17 START r3 i KONIEC r2: retusz lokalny 0 USD (PIL/numpy/cv2). Nowe pliki *_lokalny.png, oryginaly nietkniete.
START : wada = na polce tablicy ok. 4-5 kawalkow kredy (wymog: 1 biala + 1 zolta).
        Usuwamy lewe skupisko (biala, ciemna paleczka, zolta, plaski wiór) i srodkowy bialy kawalek z szara nasada;
        zostaje para biala+zolta przy gabce.
KONIEC: to samo na polce + jasny pas na prawej nogawce Very (zakaz z promptu).
Metoda polki: maska = pasmo polki (miedzy paskiem przy tablicy a jasna linia frontu, ta zostaje) na dwoch odcinkach x;
wypelnienie = interpolacja liniowa miedzy najblizszymi czystymi pikselami po obu stronach + szum ziarna.
Metoda nogawki: pas = piksele szare, jasniejsze od nogawki, od jej krawedzi do konturu; zastapione kolorem nogawki
(mediana z tego samego wiersza), maska wyznaczana po wierszach i wygladzona medianowo.
Wypelnienie polki idzie promieniami do punktu zbiegu linii polki (VP = przeciecie linii frontu i paska przy tablicy).
Uzycie: python3 -I retusz_UJ8-17.py [katalog_wyjsciowy_testowy]"""
import hashlib, json, os, sys
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
OUTD = sys.argv[1] if len(sys.argv) > 1 else D
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SLOPE = 0.73

# Linie polki dopasowane do czystych odcinkow (y = a*x + b): "hl" = jasna pomaranczowa linia frontu (zostaje nietknieta),
# "st" = jasny pasek przy dolnej krawedzi tablicy. Punkt zbiegu (VP) = przeciecie obu linii; wypelnienie idzie promieniami do VP.
CFG = {
 "START": {"src": "UJ8-17_START_5.5_r3.png", "out": "UJ8-17_START_5.5_r3_lokalny.png",
   "hl": (0.75934, -627.60), "st": (0.69059, -527.71), "VP": (1453.1, 475.8),
   "odcinki_x": {"kreda_lewa_i_wior": (1733, 1859), "kreda_srodek": (1908, 1992)}, "noga": False},
 "KONIEC": {"src": "UJ8-17_KONIEC_5.5_r2.png", "out": "UJ8-17_KONIEC_5.5_r2_lokalny.png",
   "hl": (0.78033, -687.59), "st": (0.71202, -587.81), "VP": (1460.6, 452.2), "gora_marg": 9,
   "odcinki_x": {"kreda_lewa_i_wior": (1757, 1880), "kreda_srodek": (1925, 2003)}, "noga": True},
}

GRAIN_STD = 3.0   # odchylenie szumu ziarna; wysokie czestotliwosci czystego drewna polki maja std ok. 5 (zmierzone), szum wygladzony wiec 3

def fill_vp(res, mask, VP):
    """interpolacja liniowa wzdluz promieni do punktu zbiegu miedzy najblizszymi czystymi pikselami po obu stronach."""
    H, W = mask.shape
    ys, xs = np.nonzero(mask)
    dx = xs - VP[0]; dy = ys - VP[1]
    n = np.hypot(dx, dy); ux = dx / n; uy = dy / n
    out = res.copy()
    def samp(px, py):
        return cv2.remap(res, px.astype(np.float32).reshape(-1, 1), py.astype(np.float32).reshape(-1, 1), cv2.INTER_LINEAR).reshape(-1, 3)
    def walk(sign):
        dist = np.full(len(xs), -1.0); pts = np.zeros((len(xs), 2)); alive = np.ones(len(xs), bool)
        for k in range(1, 300):
            px = xs + sign * k * ux; py = ys + sign * k * uy
            ix = np.clip(np.rint(px).astype(int), 0, W - 1); iy = np.clip(np.rint(py).astype(int), 0, H - 1)
            free = ~mask[iy, ix] & alive
            dist[free] = k; pts[free, 0] = px[free]; pts[free, 1] = py[free]
            alive &= ~free
            if not alive.any(): break
        return dist, pts
    da, pa = walk(-1); db, pb = walk(+1)
    def avg(pts, sign):
        acc = 0
        for j in (0, 2, 4):
            acc = acc + samp(pts[:, 0] + sign * j * ux, pts[:, 1] + sign * j * uy)
        return acc / 3.0
    A = avg(pa, -1); B = avg(pb, +1)
    wa = np.where(db > 0, db, 1e-6); wb = np.where(da > 0, da, 1e-6)
    val = (A * wa[:, None] + B * wb[:, None]) / (wa + wb)[:, None]
    val[da < 0] = B[da < 0]; val[db < 0] = A[db < 0]
    # ziarno: szum o odchyleniu zmierzonym na czystym odcinku polki (grain_ref), lekko wygladzony
    rng = np.random.default_rng(17)
    noise = cv2.GaussianBlur(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (0, 0), 0.9)
    noise *= (GRAIN_STD / max(noise.std(), 1e-6))
    out[ys, xs] = val + noise[ys, xs]
    return out

def maska_polki(a, c):
    H, W = a.shape[:2]
    m8 = np.zeros((H, W), np.uint8)
    for x0, x1 in c["odcinki_x"].values():
        for x in range(x0, x1):
            ya = int(round(c["st"][0] * x + c["st"][1])) - c.get("gora_marg", 3)
            yb = int(round(c["hl"][0] * x + c["hl"][1])) - 4
            m8[ya:yb, x] = 1
    return m8 > 0

def retusz_polki(a, c):
    res = a.astype(np.float32).copy()
    mask = maska_polki(a, c)
    filled = fill_vp(res, mask, c["VP"])
    soft = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 0.8)
    soft[~cv2.dilate(mask.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)] = 0
    out = res * (1 - soft[..., None]) + filled * soft[..., None]
    return out, mask

def maska_nogi(a):
    """jasny pas przy zewnetrznym (prawym w kadrze) konturze prawej nogawki Very.
    1) lewa krawedz pasa xL (przejscie nogawka <=37 -> pas >40, nastepne 4 px szare) szukana w kazdym wierszu od x=740;
    2) szerokosc pasa w wierszach z ciemnym konturem po prawej (kontur <46 z tlem >60 cztery px dalej) = xo - xL;
       w wierszach bez konturu (pas styka sie z ciemna podloga) szerokosc = mediana sasiednich wierszy;
    3) maska = [xL, xL + szerokosc) w kazdym wierszu; xL wygladzone medianowo po wierszach."""
    from scipy.signal import medfilt
    H, W = a.shape[:2]
    c = a.astype(np.float32)
    lum = c.mean(-1); sat = c.max(-1) - c.min(-1)
    ys_ = np.arange(690, 1325)
    xL = np.full(len(ys_), np.nan); wid = np.full(len(ys_), np.nan)
    for i, y in enumerate(ys_):
        row = lum[y]
        for x in range(740, 870):
            if row[x - 1] <= 37 and row[x] > 40 and (row[x:x + 4] > 40).all() and (sat[y, x:x + 4] < 30).all() and row[x:x + 4].max() < 125:
                xL[i] = x; break
        if np.isnan(xL[i]): continue
        x0 = int(xL[i])
        for x in range(x0 + 2, x0 + 24):
            if row[x] < 46 and row[x + 4] > 60:
                wid[i] = x - x0; break
    okL = ~np.isnan(xL)
    xL = np.interp(ys_, ys_[okL], xL[okL]); xLm = medfilt(xL, 15)
    xL = np.where(np.abs(xL - xLm) > 2, xLm, xL)
    okw = ~np.isnan(wid)
    w = np.interp(ys_, ys_[okw], wid[okw]); w = medfilt(w, 15)
    mask = np.zeros((H, W), bool)
    for i, y in enumerate(ys_):
        x0 = int(round(xL[i])); x1 = x0 + int(round(w[i]))
        seg = np.arange(x0, x1)
        sel = (lum[y, seg] > 38) & (lum[y, seg] < 125) & (sat[y, seg] < 30)
        mask[y, seg[sel]] = True
    return mask

def apply_noga(res, a, mask):
    out = res.copy()
    ys, xs = np.nonzero(mask)
    for y in np.unique(ys):
        xr = xs[ys == y]
        xa = xr.min()
        col = np.median(a[y, max(xa - 16, 0):max(xa - 4, 1)].astype(np.float32), axis=0)
        out[y, xr] = col
    sm = cv2.GaussianBlur(out, (0, 0), sigmaX=0.01, sigmaY=2.0)
    return np.where(mask[..., None], sm, out)

def bbox(m):
    yy, xx = np.nonzero(m)
    return [int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())] if len(yy) else None

def run(key):
    c = CFG[key]
    SRC = os.path.join(D, c["src"]); OUT = os.path.join(OUTD, c["out"]); META = OUT[:-4] + ".meta.json"
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje: " + OUT)
    a = np.array(Image.open(SRC).convert("RGB"))
    res, polka_mask = retusz_polki(a, c)
    masks = {"polka_kreda": polka_mask}
    if c["noga"]:
        nm = maska_nogi(a)
        res = apply_noga(res, a, nm)
        masks["nogawka_pas"] = nm
    out = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    Image.fromarray(out).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1)
    allmask = np.zeros_like(diff); parts = {}
    for n, m in masks.items():
        mm = cv2.dilate(m.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        allmask |= mm
        parts[n] = {"maska_px": int(m.sum()), "bbox_maski": bbox(m), "zmienionych_px_w_masce_z_marginesem": int((diff & mm).sum())}
    MASK = OUT[:-4] + "_maska.png"
    Image.fromarray((sum(m.astype(np.uint8) for m in masks.values()) > 0).astype(np.uint8) * 255).save(MASK)
    meta = {"wejscie": os.path.relpath(SRC, HERE), "sha256_wejscia": sha(SRC),
            "wynik": os.path.relpath(OUT, HERE), "sha256_wyniku": sha(OUT),
            "maska": os.path.relpath(MASK, HERE), "sha256_maski": sha(MASK),
            "metoda": "polka: interpolacja promieniami do punktu zbiegu linii polki + ziarno; " + ("nogawka: pas zastapiony kolorem nogawki" if c["noga"] else "bez nogawki"),
            "maski": parts, "pikseli_zmienionych_lacznie": int(diff.sum()), "bbox_zmian": bbox(diff),
            "pikseli_zmienionych_poza_maska_z_marginesem": int((diff & ~allmask).sum()), "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(key, json.dumps(meta, ensure_ascii=False))

if __name__ == "__main__":
    for k in CFG: run(k)
