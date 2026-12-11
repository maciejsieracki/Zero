#!/usr/bin/env python3 -I
"""SC8 G1: retusz lokalny 0 USD (PIL/numpy/cv2). Nowe pliki *_lokalny.png, oryginaly nietkniete.
1) UJ9-03 START r1: mala biala kartka na styku konsol (karta: bez kartki) -> inpainting NS z otoczenia blatu.
2) UJ9-14 START r1 i KONIEC r2: szklane drzwi z klamkami w oknach z prawej (zakaz w prompcie) -> dolna czesc drzwi
   zastapiona skopiowana, rozciagnieta para paneli okna z lewej (to samo tlo rozmyte), te same operacje na obu klatkach.
Maska twarda, piora wewnatrz maski; poza maska zero zmian.
Uzycie: python3 -I retusz_SC8_G1.py [katalog_wyjsciowy_testowy]"""
import hashlib, json, os, sys
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
OUTD = sys.argv[1] if len(sys.argv) > 1 else D
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def bbox(m):
    yy, xx = np.nonzero(m)
    return [int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())] if len(yy) else None
def feather(m, r):
    d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 3)
    return np.clip(d / r, 0, 1).astype(np.float32)

def paper(a8):
    """kartka: wielokat + 3 px, wypelnienie = inpainting Navier-Stokes z otoczenia blatu; bez krzesla (x >= 1421)."""
    m = np.zeros(a8.shape[:2], np.uint8)
    cv2.fillPoly(m, [np.array([(1418, 866), (1470, 858), (1498, 876), (1494, 888), (1428, 890), (1418, 880)], np.int32)], 1)
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); m[:, :1421] = 0
    f = cv2.inpaint(a8, m, 5, cv2.INPAINT_NS).astype(np.float32)
    return f, m > 0

# (maska x0,y0,x1,y1 ; zrodlo x0,y0 ; szerokosc, wysokosc zrodla) we wspolrzednych pelnej klatki
DOOR = {"START": dict(dst=(1995, 292, 2150, 502), src=(1840, 298, 136, 204)),
        "KONIEC": dict(dst=(1993, 298, 2150, 508), src=(1840, 304, 136, 204))}
def door(a8, key):
    c = DOOR[key]; x0, y0, x1, y1 = c["dst"]; sx, sy, sw, sh = c["src"]
    patch = cv2.resize(a8[sy:sy+sh, sx:sx+sw], (x1-x0, y1-y0), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    m = np.zeros(a8.shape[:2], np.uint8); m[y0:y1, x0:x1] = 1
    full = a8.astype(np.float32).copy(); full[y0:y1, x0:x1] = patch
    return full, m > 0

def run(src_name, kind, key=None):
    SRC = os.path.join(D, src_name + ".png")
    OUT = os.path.join(OUTD, src_name + "_lokalny.png")
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje: " + OUT)
    a8 = np.array(Image.open(SRC).convert("RGB"))
    filled, m = paper(a8) if kind == "paper" else door(a8, key)
    w = feather(m, 4.0 if kind == 'door' else 2.5)
    out = np.clip(np.rint(a8 * (1 - w[..., None]) + filled * w[..., None]), 0, 255).astype(np.uint8)
    out[~m] = a8[~m]
    Image.fromarray(out).save(OUT)
    MASK = OUT[:-4] + "_maska.png"; Image.fromarray((m * 255).astype(np.uint8)).save(MASK)
    b = np.array(Image.open(OUT).convert("RGB")); diff = (b != a8).any(-1)
    meta = {"wejscie": os.path.relpath(SRC, HERE), "sha256_wejscia": sha(SRC),
            "wynik": os.path.relpath(OUT, HERE), "sha256_wyniku": sha(OUT),
            "maska": os.path.relpath(MASK, HERE), "sha256_maski": sha(MASK),
            "maska_px": int(m.sum()), "bbox_maski": bbox(m),
            "pikseli_zmienionych_lacznie": int(diff.sum()), "bbox_zmian": bbox(diff),
            "pikseli_zmienionych_poza_maska": int((diff & ~m).sum()), "koszt_usd": 0}
    json.dump(meta, open(OUT[:-4] + ".meta.json", "w"), indent=1, ensure_ascii=False)
    print(src_name, meta["maska_px"], meta["bbox_zmian"], meta["pikseli_zmienionych_poza_maska"])

if __name__ == "__main__":
    run("UJ9-03_START_5.5_r1", "paper")
    run("UJ9-14_START_5.5_r1", "door", "START")
    run("UJ9-14_KONIEC_5.5_r2", "door", "KONIEC")
