#!/usr/bin/env python3 -I
"""UJ8-09 START r3 lokalny: przyciemnienie/przebarwienie rozmytego, plaskiego bialego przedmiotu na dalekim koncu polki (czytal sie jak druga biala kreda); ksztalt zostaje, kolor jak drewno/gabka.
0 USD, PIL/numpy/cv2, bez sieci. Wejscie NIE jest nadpisywane. Jedna wada = jedna maska.
Uzycie: python3 -I retusz_UJ8-09_r3.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
D = os.path.join(HERE, "wyniki/przejecie")
SRC = os.path.join(D, "UJ8-09_START_5.5_r3.png")
OUT = os.path.join(D, "UJ8-09_START_5.5_r3_lokalny.png")
MASK = os.path.join(D, "UJ8-09_START_5.5_r3_lokalny_maska.png")
META = os.path.join(D, "UJ8-09_START_5.5_r3_lokalny.meta.json")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

# wielokat plaskiego bialego bloku (px pelnej rozdzielczosci), z ogledzin powiekszenia x3
POLY = np.array([(2040, 1099), (2062, 1090), (2136, 1121), (2137, 1134), (2104, 1134), (2056, 1117)], np.int32)

def main():
    for p in (OUT, MASK, META):
        if os.path.exists(p): raise SystemExit("wyjscie istnieje - nie nadpisuje: " + p)
    a = np.array(Image.open(SRC).convert("RGB")); H, W = a.shape[:2]
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [POLY], 255)
    m = cv2.dilate(m, np.ones((3, 3), np.uint8))
    # przyciemnienie i przebarwienie (kolor drewna polki): ksztalt i rozmycie przedmiotu zostaja, znika "biala kreda"
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv2 = hsv.copy()
    hsv2[..., 0] = 11.0                                   # odcien drewna (skala 0-180)
    hsv2[..., 1] = np.clip(hsv[..., 1] * 0.5 + 70, 0, 255)
    hsv2[..., 2] = hsv[..., 2] * 0.45 + 20
    dark = cv2.cvtColor(np.clip(hsv2, 0, 255).astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
    w = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 4.0)
    w = np.clip(w * 1.15, 0, 1)
    foot = w > 0.004   # stopa retuszu = miekka maska
    res = np.clip(np.rint(a * (1 - w[..., None]) + dark * w[..., None]), 0, 255).astype(np.uint8)
    Image.fromarray(res).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB")); diff = (b != a).any(-1)
    Image.fromarray((diff * 255).astype(np.uint8)).save(MASK)
    ys, xs = np.nonzero(diff)
    meta = {"wejscie": os.path.relpath(SRC, ROOT), "sha256_wejscia": sha(SRC),
            "skrypt": os.path.relpath(os.path.abspath(__file__), ROOT), "sha256_skryptu": sha(os.path.abspath(__file__)),
            "wynik": os.path.relpath(OUT, ROOT), "sha256_wynik": sha(OUT),
            "maska_zmian": os.path.relpath(MASK, ROOT), "sha256_maski": sha(MASK),
            "wada": "rozmyty plaski bialy przedmiot na koncu polki czytelny jak druga biala kreda",
                        "pikseli_zmienionych": int(diff.sum()), "bbox_zmian": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
            "zmian_poza_stopa_miekkiej_maski": int((diff & ~foot).sum()),
            "pikseli_wielokat_dylatowany": int((m > 0).sum()),
            "droga": "edycja lokalna 0 USD (PIL/numpy/cv2), bez sieci", "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, indent=1, ensure_ascii=False))

if __name__ == "__main__":
    main()
