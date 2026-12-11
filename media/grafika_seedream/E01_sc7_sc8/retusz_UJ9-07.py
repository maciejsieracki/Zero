#!/usr/bin/env python3 -I
"""UJ9-07 START 5.5 r2 -> _lokalny: usuniecie ramy drzwi ze szybami i drugiej rosliny w tle za Marta (x ok. 1490-1700, y ok. 375-558).
0 USD, PIL/numpy/cv2, bez sieci. Wypelnienie: gladka sciana z normalizowanej konwolucji kolorow z sasiedztwa (bez maski, bez glowy osoby w tle,
bez wlosow Marty), lekki gradient wynika z sasiedztwa, ziarno dopasowane do otoczenia, miekka maska. Glowa osoby w tle (elipsa) chroniona.
Zrodlo nie jest nadpisywane. Uzycie: python3 -I retusz_UJ9-07.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ9-07_START_5.5_r2.png")
OUT = os.path.join(D, "UJ9-07_START_5.5_r2_lokalny.png")
META = OUT[:-4] + ".meta.json"

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB")); H, W = a.shape[:2]
    af = a.astype(np.float32)
    # maska: rama drzwi + roslina (prostokaty), minus glowa osoby w tle
    m = np.zeros((H, W), np.float32)
    cv2.rectangle(m, (1556, 372), (1702, 556), 1.0, -1)   # rama z szybami
    cv2.rectangle(m, (1482, 468), (1566, 556), 1.0, -1)   # druga roslina
    head = np.zeros((H, W), np.float32)
    cv2.ellipse(head, (1648, 562), (26, 34), 0, 0, 360, 1.0, -1)  # glowa tla (gora ok. y 528)
    headp = cv2.dilate(head, np.ones((3, 3), np.uint8))
    m = m * (1 - headp)
    # miekka maska
    ms = cv2.GaussianBlur(m, (0, 0), 4.0)
    ms = np.minimum(ms, 1 - cv2.GaussianBlur(head, (0, 0), 1.5))          # nie wchodzi w glowe
    # wagi znanych pikseli: poza maska (zdylatowana), poza glowa, poza wlosami/dlonia (x>1735), poza biurkiem (y>556)
    known = (cv2.dilate(m, np.ones((25, 25), np.uint8)) < 0.5).astype(np.float32)
    known *= (1 - cv2.dilate(head, np.ones((25, 25), np.uint8)))
    known[:, 1735:] = 0
    known[556:, :] = 0
    known[:330, :] = 0
    known[:, :1400] = 0
    num = np.zeros_like(af); 
    s = 28
    kb = cv2.GaussianBlur(known, (0, 0), s)
    fill = np.zeros_like(af)
    for c in range(3):
        fill[..., c] = cv2.GaussianBlur(af[..., c] * known, (0, 0), s) / np.maximum(kb, 1e-6)
    # ziarno jak w sasiedztwie
    ref = af[400:520, 1420:1540, :]
    sig = float((ref - cv2.GaussianBlur(ref, (0, 0), 2)).std())
    rng = np.random.RandomState(9)
    fill = fill + cv2.GaussianBlur(rng.randn(H, W, 1).astype(np.float32), (0, 0), 0.8)[..., None] * 0 \
        + cv2.GaussianBlur(rng.randn(H, W).astype(np.float32), (0, 0), 0.9)[..., None] * sig * 1.6
    res = af * (1 - ms[..., None]) + fill * ms[..., None]
    res = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    res[ms < 0.004] = a[ms < 0.004]
    Image.fromarray(res).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1); ys_, xs_ = np.nonzero(diff)
    meta = {"zrodlo": os.path.relpath(SRC, HERE), "sha256_zrodlo": sha(SRC),
            "skrypt": "retusz_UJ9-07.py", "wynik": os.path.relpath(OUT, HERE), "sha256_wynik": sha(OUT),
            "droga": "retusz lokalny 0 USD (PIL/numpy/cv2), bez sieci",
            "metoda": "rama drzwi ze szybami i druga roslina w tle zastapione gladka sciana (normalizowana konwolucja kolorow sasiedztwa, ziarno dopasowane), miekka maska; Marta, osoby w tle i reszta bez zmian",
            "pikseli_zmienionych": int(diff.sum()),
            "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(meta)

if __name__ == "__main__": main()
