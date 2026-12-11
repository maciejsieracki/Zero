#!/usr/bin/env python3 -I
"""UJ8-19 START r2: usuniecie drzwi z lewej krawedzi - retusz lokalny 0 USD (PIL/numpy/cv2).
Pas lewej sciany z UJ8-01 r3_lokalny (ta sama kamera, 1:1, bez skalowania) wklejony z miekka maska;
niskoczestotliwosciowa korekta jasnosci/koloru dopasowana na pasie sasiadujacym (x 150-260, ta sama sciana w obu obrazach).
Zrodla nie sa nadpisywane; poza maska roznica = 0 (weryfikowane). Uzycie: python3 -I retusz_UJ8-19.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

SRC = os.path.join(D, "UJ8-19_START_5.5_r2.png")
DON = os.path.join(D, "UJ8-01_START_5.5_r3_lokalny.png")
OUT = os.path.join(D, "UJ8-19_START_5.5_r2_lokalny.png")
META = OUT[:-4] + ".meta.json"

X_FULL, X_END = 128, 168      # maska =1 do x=128, miekki spadek do 168
Y_FULL, Y_END = 1000, 1030    # maska =1 do y=1000, miekki spadek do 1030 (nad listwa/gniazdem)
REF = (150, 260)              # pas referencyjny do korekty koloru
SIG = 40

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB")); d = np.array(Image.open(DON).convert("RGB"))
    assert a.shape == d.shape
    H, W = a.shape[:2]
    af, df = a.astype(np.float32), d.astype(np.float32)
    # korekta: roznica niskich czestotliwosci (log-stosunek) z pasa referencyjnego, ekstrapolowana w lewo, zmienna w pionie
    ys = slice(0, Y_END)
    ra, rd = af[ys, REF[0]:REF[1]].mean(1), df[ys, REF[0]:REF[1]].mean(1)   # (Y,3)
    ratio = (ra + 8) / (rd + 8)
    ratio = cv2.GaussianBlur(ratio.reshape(-1, 1, 3), (0, 0), SIG).reshape(-1, 3)
    corr = np.ones((H, W, 3), np.float32); corr[:Y_END] = ratio[:, None, :]
    donc = np.clip((df + 8) * corr - 8, 0, 255)
    # maska
    mx = np.clip((X_END - np.arange(W)) / (X_END - X_FULL), 0, 1)
    my = np.clip((Y_END - np.arange(H)) / (Y_END - Y_FULL), 0, 1)
    m = (my[:, None] * mx[None, :]).astype(np.float32)
    m = m * m * (3 - 2 * m)
    res = af * (1 - m[..., None]) + donc * m[..., None]
    res = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    res[m == 0] = a[m == 0]
    Image.fromarray(res).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1)
    assert not diff[m == 0].any()
    ys_, xs_ = np.nonzero(diff)
    meta = {"zrodlo": os.path.relpath(SRC, HERE), "sha256_zrodlo": sha(SRC),
            "dawca_tekstury": os.path.relpath(DON, HERE), "sha256_dawca": sha(DON),
            "wynik": os.path.relpath(OUT, HERE), "sha256_wynik": sha(OUT),
            "metoda": "pas lewej sciany z UJ8-01 r3_lokalny (1:1) + korekta jasnosci/koloru z pasa x150-260 + miekka maska (x128-168, y1000-1030); bez drzwi",
            "pikseli_zmienionych": int(diff.sum()), "poza_maska_roznica": int((diff & (m == 0)).sum()),
            "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())], "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(meta)

if __name__ == "__main__": main()
