#!/usr/bin/env python3 -I
# Lokalny kadr UJ8-04 START (0 USD): wyciecie 16:9 z r3 bez tablicy, polki, krzesel, lawki; Lanczos 1,23x.
import hashlib, json, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wyniki", "przejecie")
src = os.path.join(D, "UJ8-04_START_5.5_r3.png")
out = os.path.join(D, "UJ8-04_START_5.5_r3_lokalny.png")
assert not os.path.exists(out), "nie nadpisuje"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
box = (480, 0, 2560, 1170)
im = Image.open(src).convert("RGB").crop(box)
im = im.resize((2560, 1440), Image.LANCZOS)
im.save(out)
json.dump({"zrodlo": os.path.basename(src), "sha256_zrodla": sha(src), "wynik": os.path.basename(out),
 "sha256_wyniku": sha(out), "metoda": "kadr + Lanczos, 0 USD", "kadr_box": box,
 "skala": round(2560/2080, 3)}, open(out[:-4] + ".meta.json", "w"), indent=1)
