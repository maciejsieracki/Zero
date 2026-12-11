#!/usr/bin/env python3 -I
"""UJ8-09_START r2 -> droga (b), 0 USD: kadr samej Very z lewej czesci obrazu, Lanczos 1.5x.
Zrodlo nie jest nadpisywane. Uzycie: python3 -I retusz_UJ8-09.py"""
import hashlib, json, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "wyniki/przejecie/UJ8-09_START_5.5_r2.png")
OUT = os.path.join(HERE, "wyniki/przejecie/UJ8-09_START_5.5_r2_lokalny.png")
META = os.path.join(HERE, "wyniki/przejecie/UJ8-09_START_5.5_r2_lokalny.meta.json")
BOX = (0, 60, 1280, 780)  # 1280x720 -> 1920x1080 (1.5x)

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

if os.path.exists(OUT):
    raise SystemExit("wyjscie istnieje - nie nadpisuje")
im = Image.open(SRC).convert("RGB")
out = im.crop(BOX).resize((1920, 1080), Image.LANCZOS)
out.save(OUT)
meta = {"zrodlo": os.path.relpath(SRC, HERE), "sha256_zrodlo": sha(SRC),
        "wynik": os.path.relpath(OUT, HERE), "sha256_wynik": sha(OUT),
        "droga": "b (kadr Very, Lanczos 1.5x)", "kadr_px": BOX, "skala": 1.5, "koszt_usd": 0}
json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
print(meta)
