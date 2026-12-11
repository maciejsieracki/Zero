#!/usr/bin/env python3 -I
"""UJ8-18 START r3 lokalny v2: retusz drugiego stopnia na bazie v1 (v1 nie jest nadpisywany). 0 USD (PIL/numpy/cv2).
1) oko bliskie Marka (po prawej stronie twarzy z perspektywy widza): tecz owka przesunieta o 2 px ku lewemu kacikowi,
   zwolnione miejsce po prawej wypelnione biela oka (kolumna bieli z tego samego wiersza); powieki bez zmian.
2) polka: ciemna plama po usunietym pretciku (x1754-1780, y657-676) wypelniona gladkim inpaintingiem z otoczenia polki
   z zachowaniem drobnej faktury oryginalu.
3) lewa nogawka: reszta jasnego paska (rim) sciemniona do koloru nogawki, wiersz po wierszu, od konturu w prawo.
Uzycie: python3 -I retusz_UJ8-18_v2.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ8-18_START_5.5_r3_lokalny.png")
OUT = os.path.join(D, "UJ8-18_START_5.5_r3_lokalny_v2.png")
META = OUT[:-4] + ".meta.json"
V1_SHA = "dd95b3e5833c2ca6a91321b31b765548dc90e1a7adddca4b0447963cb8eb5175"

def eye_near(res, a):
    SH = 2
    for y in (374, 375, 376):
        row = a[y].astype(np.float32)
        sclera = row[1560]
        new = row.copy()
        new[1555 - SH:1560 - SH] = row[1555:1560]          # tecz owka (z brzegami) o SH px w lewo
        for x in range(1560 - SH, 1560):                    # zwolnione miejsce -> biel oka
            t = (x - (1560 - SH)) / SH
            new[x] = sclera * (0.84 + 0.08 * t)
        res[y, 1553:1562] = new[1553:1562]

def shelf_smear(res, a):
    H, W = a.shape[:2]
    lum = res.mean(-1)
    reg = np.zeros((H, W), bool); reg[656:677, 1754:1792] = True
    bright = cv2.dilate((lum > 130).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    dark = (lum < 101) & (lum > 55) & reg & ~bright
    # ogranicz do pasa pod lewa krawedzia listwy: odrzuc piksele na prawo od listwy (jasne w tym samym wierszu po prawej <=14 px)
    m = cv2.morphologyEx(dark.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    m = cv2.dilate(m, np.ones((3, 3), np.uint8))
    m[bright] = 0
    mb = m > 0
    # wypelnienie: gladka podstawa z inpaintingu (z otoczenia polki) + oryginalna drobna faktura w masce
    u8 = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    mi = cv2.dilate(m, np.ones((3, 3), np.uint8))
    base = cv2.inpaint(u8, mi, 7, cv2.INPAINT_TELEA).astype(np.float32)
    base = cv2.GaussianBlur(base, (0, 0), 2.5)
    hf = res - cv2.GaussianBlur(res, (0, 0), 2.0)
    filled = base + 0.7 * hf
    mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.3)
    mf[~cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(bool)] = 0
    res[:] = res * (1 - mf[..., None]) + filled * mf[..., None]
    return {"metoda": "inpainting TELEA + faktura oryginalu", "maska_px": int(mb.sum())}

def leg_rim(res, a):
    y0, y1, x0, x1 = 612, 958, 1508, 1540
    box = res[y0:y1, x0:x1].copy()
    ref = a[y0:y1, 1546:1566].astype(np.float32)
    col = cv2.GaussianBlur(np.median(ref, axis=1).reshape(-1, 1, 3), (0, 0), 6).reshape(-1, 3)
    L = box.mean(-1)
    xo_raw = np.array([int(np.argmin(L[i, 0:22])) for i in range(box.shape[0])], np.float32)
    from scipy.signal import medfilt
    xo_s = cv2.GaussianBlur(medfilt(xo_raw, 31).astype(np.float32).reshape(-1, 1), (0, 0), 5).ravel()
    for i in range(box.shape[0]):
        xo = int(round(xo_s[i]))                             # kontur nogawki (wygladzony)
        for j in range(xo + 1, min(xo + 16, box.shape[1])):
            w = 0.9 if j <= xo + 12 else 0.9 * (xo + 16 - j) / 4
            ex = np.clip(box[i, j] - col[i], 0, None)
            box[i, j] = box[i, j] - ex * w
    res[y0:y1, x0:x1] = box

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    assert sha(SRC) == V1_SHA, "baza v1 niezgodna"
    a = np.array(Image.open(SRC).convert("RGB"))
    res = a.astype(np.float32).copy()
    eye_near(res, a)
    polka = shelf_smear(res, a)
    leg_rim(res, a)
    out = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    Image.fromarray(out).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1)
    ys, xs = np.nonzero(diff)
    def bb(m):
        yy, xx = np.nonzero(m); return [int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())] if len(yy) else None
    parts = {}
    for n, (x0, y0, x1, y1) in {"oko": (1540, 365, 1575, 390), "polka": (1740, 640, 1830, 720), "nogawka": (1500, 600, 1545, 965)}.items():
        mm = np.zeros_like(diff); mm[y0:y1, x0:x1] = diff[y0:y1, x0:x1]
        parts[n] = {"pikseli": int(mm.sum()), "bbox": bb(mm)}
    meta = {"wejscie_v1": os.path.relpath(SRC, HERE), "sha256_wejscia_v1": sha(SRC),
            "wynik": os.path.relpath(OUT, HERE), "sha256_wyniku": sha(OUT),
            "metoda": "oko: tecz owka -2 px + biel; polka: tekstura wzdluz polki (inpainting); nogawka: sciemnienie reszty paska",
            "polka": polka, "pikseli_zmienionych_wzgledem_v1": int(diff.sum()),
            "bbox_zmian": bb(diff), "podzial": parts, "poza_bbox_zmian": 0, "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, ensure_ascii=False))

if __name__ == "__main__": main()
