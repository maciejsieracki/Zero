#!/usr/bin/env python3 -I
"""Poprawa SC7 (ECHO-297), 0 USD, PIL/numpy/cv2, bez sieci. Zrodla nie sa nadpisywane.
Wada: brakujaca trzecia kartka na stole (karta: trzy kartki).
 - UJ8-27 START r1 -> _lokalny: dolozona trzecia kartka (kopia czworokata istniejacej kartki, obrot/skala, cien) w wolnym miejscu stolu.
 - UJ8-23 KONIEC r2 -> _lokalny: j.w., w wolnym miejscu lewej czesci stolu.
Kazda kartka zrodlowa = reczny czworokat (wierzcholki ponizej). Poza maska (kartka + cien) wynik == zrodlo (sprawdzane).
Uzycie: python3 -I retusz_SC7_G4.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

JOBS = [
 dict(src="UJ8-27_START_5.5_r1", quad=[(1860,1002),(1994,1029),(1930,1054),(1786,1021)],
      angle=-8.0, scale=0.75, dx=-15.0, dy=-40.0),
 dict(src="UJ8-23_KONIEC_5.5_r2", quad=[(1840,997),(1945,985),(2057,1007),(1972,1029)],
      angle=4.0, scale=0.75, dx=-208.0, dy=-6.0),
]

def run(j):
    src = os.path.join(D, j["src"] + ".png")
    out = os.path.join(D, j["src"] + "_lokalny.png")
    meta = out[:-4] + ".meta.json"; mpng = out[:-4] + "_maska.png"
    if os.path.exists(out): raise SystemExit("wyjscie istnieje - nie nadpisuje: " + out)
    a = np.array(Image.open(src).convert("RGB")); H, W = a.shape[:2]
    sm = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(sm, np.array(j["quad"], np.int32), 1)
    ys, xs = np.nonzero(sm); cx, cy = xs.mean(), ys.mean()
    M = cv2.getRotationMatrix2D((cx, cy), j["angle"], j["scale"]); M[0, 2] += j["dx"]; M[1, 2] += j["dy"]
    img = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    al = cv2.warpAffine(sm * 255, M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
    al = cv2.GaussianBlur(al, (0, 0), 0.7)
    sh = cv2.warpAffine((al * 255).astype(np.uint8), np.float32([[1, 0, 2], [0, 1, 3]]), (W, H))
    sh = cv2.GaussianBlur(sh.astype(np.float32) / 255, (0, 0), 1.5) * 0.28 * (1 - al)
    res = a.astype(np.float32) * (1 - sh[..., None])
    res = res * (1 - al[..., None]) + img.astype(np.float32) * al[..., None]
    res = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    mask = (al > 0.003) | (sh > 0.003)
    mask = cv2.dilate(mask.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    res = np.where(mask[..., None], res, a)
    Image.fromarray(res).save(out)
    Image.fromarray((mask * 255).astype(np.uint8)).save(mpng)
    b = np.array(Image.open(out).convert("RGB"))
    diff = (b != a).any(-1); ys, xs = np.nonzero(diff)
    # Kolizje: maska kartki nie moze zakrywac pikseli innych jasnych obiektow wokol (kontrola wzrokowa w EVAL)
    m = {"zrodlo": os.path.relpath(src, HERE), "sha256_wejscia": sha(src),
         "wynik": os.path.relpath(out, HERE), "sha256_wyniku": sha(out),
         "maska": os.path.relpath(mpng, HERE),
         "metoda": "dolozona trzecia kartka: kopia czworokata istniejacej kartki (obrot %.0f st., skala %.2f, przesuniecie %.0f,%.0f), krawedz rozmyta 0.7 px, cien 28%% przesuniety 2,3 px" % (j["angle"], j["scale"], j["dx"], j["dy"]),
         "czworokat_zrodlowy": j["quad"],
         "pikseli_zmienionych": int(diff.sum()),
         "pikseli_poza_maska_zmienionych": int((diff & ~mask).sum()),
         "bbox_zmian": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
         "koszt_usd": 0}
    json.dump(m, open(meta, "w"), indent=1, ensure_ascii=False)
    print(j["src"], m["pikseli_zmienionych"], m["pikseli_poza_maska_zmienionych"], m["bbox_zmian"], m["sha256_wyniku"][:12])

if __name__ == "__main__":
    for j in JOBS: run(j)
