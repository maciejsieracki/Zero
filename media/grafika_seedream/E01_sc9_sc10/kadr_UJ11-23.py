#!/usr/bin/env python3
"""Lokalne przyciecie UJ11-23 v3 -> _kadr (bez skalowania, 0 USD)."""
import hashlib, json, os, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(D, "E01_SC10_UJ11-23_start_v3.png")
OUT = os.path.join(D, "E01_SC10_UJ11-23_start_v3_kadr.png")
BOX = (700, 330, 1900, 1005)  # x0,y0,x1,y1
if len(sys.argv) == 5:
    BOX = tuple(int(a) for a in sys.argv[1:5])
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
im = Image.open(IN).convert("RGB")
c = im.crop(BOX)
c.save(OUT)
meta = {"wejscie": os.path.basename(IN), "wejscie_sha256": sha(IN),
        "wyjscie": os.path.basename(OUT), "wyjscie_sha256": sha(OUT),
        "rozmiar_wejscia": list(im.size), "kadr_x0y0x1y1": list(BOX),
        "rozdzielczosc_wyjscia": list(c.size), "skalowanie": "brak",
        "proporcje": round(c.size[0] / c.size[1], 4), "koszt_usd": 0}
json.dump(meta, open(OUT[:-4] + ".meta.json", "w"), indent=2, ensure_ascii=False)
print(meta)
