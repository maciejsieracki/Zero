#!/usr/bin/env python3 -I
"""UJ8-12 START v5: lokalny retusz 0 USD (PIL/numpy/cv2) na bazie v4 (v4 NIE jest nadpisywany).
Zakres: (1) usuniecie pomaranczowej poswiaty (obrys) wokol kabla, podstawy lampy i dolnych krawedzi kartek -
tylko piksele tla (nasycone, nie nalezace do stosu/kabla/lampy) zastapione kolorem blatu; (2) wygladzenie sladu szwu x~1256;
(3) wyprostowanie linii styku sciana/blat (x 1200-1487) miekka poprawka w obrebie maski v4.
Bez zmian: Vera (x<762), tablica z polka, klosz i ramie lampy, stos kartek, ciemne pasma kabla, podstawa lampy.
Uzycie: python3 -I retusz_UJ8-12_v5.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
D = os.path.join(HERE, "wyniki/przejecie")
SRC = os.path.join(D, "UJ8-12_START_v4_lokalny.png")
SRC3 = os.path.join(ROOT, "media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_01/uj8_12_v3/E01_SC07_UJ8-12_start_v3_native.png")
OUT = os.path.join(D, "UJ8-12_START_v5_lokalny.png")
OUT_HD = os.path.join(D, "UJ8-12_START_v5_lokalny_HD.png")
MASK = os.path.join(D, "UJ8-12_START_v5_lokalny_maska.png")
META = os.path.join(D, "UJ8-12_START_v5_lokalny.meta.json")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

STOS = [(908, 573), (975, 560), (1055, 572), (1056, 586), (1000, 598), (990, 599), (908, 587)]
PODSTAWA = (1122, 571, 44, 13)
KABEL_BOX = (1135, 575, 1185, 602)
OBSZAR_OBRYSU = (895, 553, 1200, 607)   # x0,y0,x1,y1 (wlacznie): tylko tu usuwamy poswiate
SAT_THR = 0.38

def main():
    for p in (OUT, OUT_HD, MASK, META):
        if os.path.exists(p): raise SystemExit("wyjscie istnieje - nie nadpisuje: " + p)
    a = np.array(Image.open(SRC).convert("RGB")); H, W = a.shape[:2]
    a3 = np.array(Image.open(SRC3).convert("RGB"))
    af = a.astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    mx, mn = af.max(2), af.min(2)
    sat = (mx - mn) / np.maximum(mx, 1); lum = af.mean(2)
    v4mask = (a != a3).any(-1)                      # maska zmian v4 wzgledem v3

    # --- obiekty chronione (piksel w piksel) ---
    st = np.zeros((H, W), np.uint8); cv2.fillPoly(st, [np.array(STOS, np.int32)], 1); st = st.astype(bool)
    cx, cy, rx, ry = PODSTAWA
    base = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0
    kx0, ky0, kx1, ky1 = KABEL_BOX
    cable = np.zeros((H, W), bool); cable[ky0:ky1 + 1, kx0:kx1 + 1] = lum[ky0:ky1 + 1, kx0:kx1 + 1] < 118
    # ciemny rdzen lampy/podstawy/kabla (lum<118) w obszarze obrysu = obiekt
    ox0, oy0, ox1, oy1 = OBSZAR_OBRYSU
    box = np.zeros((H, W), bool); box[oy0:oy1 + 1, ox0:ox1 + 1] = True
    dark = (lum < 118) & box
    obj = st | base | cable | dark
    prot = obj.copy()
    prot |= (xx < 762)
    prot |= (xx >= 1075) & (xx <= 1255) & (yy <= 557)            # klosz/ramie lampy + trzon
    prot |= (xx >= 1080) & (xx <= 1255) & (yy <= 530)
    prot |= (xx >= 1466) & (yy <= 566) | (xx >= 1489)
    # tablica z polka: wszystko ponad blatem w lewej czesci (y<531, x<1075) - nietkniete
    prot |= (yy < 531) & (xx < 1256)

    res = af.copy()

    # === 1. pomaranczowa poswiata wokol kabla/lampy/kartek ===
    near = cv2.dilate(obj.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))).astype(bool)
    # blat (czyste piksele): niskie nasycenie, daleko od obiektow, w pasie blatu
    yb = np.interp(xx, [762, 850, 930, 1000, 1075, 1195, 1320], [537, 548, 556, 557, 558, 572, 589])
    yf = 589 + 0.1162 * (xx - 890)
    clean = box & ~near & (sat < SAT_THR) & (yy >= yb + 8) & (yy <= yf - 6) & (lum > 135)
    cf = clean.astype(np.float32)
    F = np.zeros_like(af); Wt = np.zeros((H, W), np.float32)
    for s in (6, 14, 40):
        wc = cv2.GaussianBlur(cf, (0, 0), s)
        num = np.stack([cv2.GaussianBlur(af[..., c] * cf, (0, 0), s) for c in range(3)], -1)
        est = num / np.maximum(wc, 1e-6)[..., None]
        take = (Wt < 0.5) & (wc > 0.04)
        F[take] = est[take]; Wt[take] = 1.0
    sm = cv2.GaussianBlur(af, (0, 0), 2)
    sig = float((af - sm)[clean].std())
    rng = np.random.RandomState(5)
    F += rng.randn(H, W, 1).astype(np.float32) * sig * 0.8
    # kandydaci: nasycone piksele tla w poblizu obiektow, tylko w pasie blatu (bez przedniej krawedzi - ponizej yf+2)
    objd = obj
    chroma = af[..., 0] - af[..., 2]; chromaF = F[..., 0] - F[..., 2]
    excess = chroma - chromaF
    cand = box & near & ~objd & ~prot & (excess > 5) & (yy >= yb + 8) & (yy <= yf + 0.5)
    cand &= (Wt > 0.5)
    cm = cv2.GaussianBlur(cand.astype(np.float32) * np.clip((excess - 4) / 16.0, 0.35, 1), (0, 0), 0.8)
    cm = np.clip(cm * 1.8, 0, 1) * (~prot) * (~obj) * (yy >= yb + 8) * (yy <= yf + 0.5) * box
    res = res * (1 - cm[..., None]) + F * cm[..., None]

    # === 2. slad szwu x~1256 (lewa strona x<=1255 chroniona): dopasowanie prawej strony do lewej + wygladzenie ===
    sy0, sy1 = 412, 456
    for_rows = np.arange(sy0 - 10, sy1 + 13)
    left = af[for_rows, 1252:1256].mean(1); right = af[for_rows, 1256:1260].mean(1)
    delta = cv2.GaussianBlur((left - right)[:, None, :], (0, 0), 2.5)[:, 0, :]
    dmap = np.zeros((H, W, 3), np.float32)
    dmap[for_rows, :, :] = delta[:, None, :]
    wx = np.exp(-np.clip(xx - 1256, 0, None) / 8.0) * (xx >= 1256) * (xx <= 1300)
    wy = np.clip(np.minimum(yy - (sy0 - 10), (sy1 + 12) - yy) / 10.0, 0, 1)
    res = res + dmap * (wx * wy)[..., None] * (~prot)[..., None]
    blur = cv2.GaussianBlur(res, (0, 0), 5)
    gr = rng.randn(H, W, 1).astype(np.float32) * float((af - sm)[300:380, 1280:1400].std()) * 0.8
    wx2 = np.clip((xx - 1259) / 6.0, 0, 1) * np.clip(1 - (xx - 1259) / 22.0, 0, 1)
    ms = wx2 * wy * (~prot) * 0.7
    res = res * (1 - ms[..., None]) + (blur + gr) * ms[..., None]

    # === 3. linia styku sciana/blat (x 1200-1487) ===
    jx = np.arange(1200, 1488)
    yb_cur = []
    for x in jx:
        g = np.diff(af[560:625, x, 2]); yb_cur.append(560 + int(np.argmax(g)))
    yb_cur = np.array(yb_cur, float)
    # odporny dopasowany prosty odcinek (Huber przez iteracyjne odrzucanie odstajacych)
    k = np.ones_like(jx, bool)
    for _ in range(5):
        p = np.polyfit(jx[k], yb_cur[k], 1)
        r = yb_cur - np.polyval(p, jx); k = np.abs(r) < max(1.5, 2 * r[k].std())
    yline = np.polyval(p, xx[0, :])                   # dla kazdego x (tablica W)
    wall = np.zeros((W, 3), np.float32); tab = np.zeros((W, 3), np.float32)
    for x in range(1200, 1488):
        yl = int(round(yline[x]))
        wall[x] = af[yl - 14:yl - 9, x].mean(0); tab[x] = af[yl + 10:yl + 15, x].mean(0)
    for arr in (wall, tab):
        arr[1200:1488] = cv2.GaussianBlur(arr[1200:1488][None], (0, 0), 8)[0]
    jm = (xx >= 1200) & (xx <= 1487) & (np.abs(yy - yline[None, :]) <= 10) & ~prot
    t = np.clip((yy - yline[None, :] + 0.5) / 1.6 + 0.5, 0, 1)  # 0 sciana -> 1 blat, przejscie ~1.6 px
    # lekka ciemniejsza linia styku (jak w v4: cienka krawedz)
    line = np.exp(-((yy - yline[None, :] - 0.5) / 1.2) ** 2)
    fill = wall[None, :, :] * (1 - t[..., None]) + tab[None, :, :] * t[..., None]
    fill *= (1 - 0.06 * line)[..., None]
    fill += rng.randn(H, W, 1).astype(np.float32) * sig * 0.6
    edgew = np.clip(1 - (np.abs(yy - yline[None, :]) - 6.5) / 3.0, 0, 1)     # miekkie wejscie na brzegu pasa
    mj = jm * edgew * np.clip((xx - 1200) / 20.0, 0, 1)
    res = res * (1 - mj[..., None]) + fill * mj[..., None]

    res = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    res[prot] = a[prot]                              # chronione: piksel w piksel z v4
    Image.fromarray(res).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1)
    Image.fromarray((diff * 255).astype(np.uint8)).save(MASK)
    Image.open(OUT).resize((1920, 1080), Image.LANCZOS).save(OUT_HD)
    ys_, xs_ = np.nonzero(diff)
    meta = {"wejscie_v4": os.path.relpath(SRC, ROOT), "sha256_wejscia_v4": sha(SRC),
            "skrypt": "media/grafika_seedream/E01_sc7_sc8/retusz_UJ8-12_v5.py", "sha256_skryptu": sha(os.path.abspath(__file__)),
            "wynik": os.path.relpath(OUT, ROOT), "sha256_wynik": sha(OUT),
            "wynik_HD": os.path.relpath(OUT_HD, ROOT), "sha256_wynik_HD": sha(OUT_HD),
            "maska_zmian_vs_v4": os.path.relpath(MASK, ROOT), "sha256_maski": sha(MASK),
            "pikseli_zmienionych_vs_v4": int(diff.sum()), "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "zmian_w_chronionych": int((diff & prot).sum()),
            "zmian_w_Verze_x_lt_762": int(diff[:, :762].sum()),
            "linia_styku_fit": [float(p[0]), float(p[1])],
            "droga": "edycja lokalna 0 USD (PIL/numpy/cv2), bez sieci", "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, indent=1, ensure_ascii=False))

if __name__ == "__main__":
    main()
