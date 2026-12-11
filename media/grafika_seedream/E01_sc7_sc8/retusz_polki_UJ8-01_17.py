#!/usr/bin/env python3 -I
# Lokalny retusz polki tablicy (0 USD): UJ8-01 (ogryzek) i UJ8-17 (nadmiarowe kawalki kredy).
# Zrodla nie sa nadpisywane; wynik: wyniki/przejecie/<ID>_5.5_r3_lokalny.png + .meta.json
import hashlib, json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wyniki", "przejecie")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def poly_mask(size, poly):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).polygon([tuple(p) for p in poly], fill=255)
    return np.array(m) > 0

def patch(arr, mask, dx, dy, feather=0.0):
    # wypelnij piksele maski pikselami z przesuniecia (dx,dy); zrodlo nie moze byc w masce.
    # feather>0: miekkie krawedzie (alfa rozmyta w obrebie maski rozszerzonej o 2*feather px)
    if feather:
        m = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * int(feather) + 1))
        al = np.array(m.filter(ImageFilter.GaussianBlur(feather))).astype(float) / 255
        mask = al > 0.01
    ys, xs = np.nonzero(mask)
    sy, sx = ys + dy, xs + dx
    assert not mask[sy, sx].any(), "zrodlo zachodzi na maske"
    if feather:
        w = al[ys, xs][:, None]
        arr[ys, xs] = (arr[sy, sx] * w + arr[ys, xs] * (1 - w)).round().astype(np.uint8)
    else:
        arr[ys, xs] = arr[sy, sx]
    return mask

def run(id_, steps):
    src = os.path.join(D, f"{id_}_START_5.5_r3.png")
    out = os.path.join(D, f"{id_}_START_5.5_r3_lokalny.png")
    im = Image.open(src).convert("RGB")
    a0 = np.array(im)
    a = a0.copy()
    total = np.zeros(a.shape[:2], bool)
    for poly, dx, dy, *fe in steps:
        m = poly_mask(im.size, poly)
        m = patch(a, m, dx, dy, fe[0] if fe else 0)
        total |= m
    Image.fromarray(a).save(out)
    b = np.array(Image.open(out).convert("RGB"))
    diff = np.any(b != a0, axis=2)
    meta = {"zrodlo": os.path.relpath(src, D), "sha256_zrodla": sha(src),
            "wynik": os.path.basename(out), "sha256_wyniku": sha(out),
            "metoda": "lokalna kopia sasiednich pikseli polki (PIL/numpy), 0 USD",
            "poligony_maski": [s[0] for s in steps], "przesuniecia": [[s[1], s[2]] for s in steps],
            "pikseli_w_masce": int(total.sum()), "pikseli_zmienionych_poza_maska": int((diff & ~total).sum())}
    json.dump(meta, open(out[:-4] + ".meta.json", "w"), ensure_ascii=False, indent=1)
    print(id_, meta["pikseli_w_masce"], "poza maska:", meta["pikseli_zmienionych_poza_maska"])

# UJ8-01: szary ogryzek obok zoltej kredy (x1479-1510, y910-920) <- pasek z lewej
run("UJ8-01", [([(1479, 910), (1511, 910), (1511, 921), (1479, 921)], -34, 0)])

# UJ8-17: zostaje biala+zolta (x~2065-2130,y~922-970) i gabka; usuwane: kawalek srodkowy i grupa u gory
S17 = [
 # srodkowa biala kreda (+cien)
 ([(1913,811),(1950,825),(1968,833),(1984,844),(1982,849),(1942,842),(1934,838),(1913,820)], 72, 52, 2),
]
if "--17" in sys.argv:
    run("UJ8-17", S17)
