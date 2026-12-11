#!/usr/bin/env python3
"""UJ11-36 r1 -> _kadr_lokalny_v1: wyciecie Agi od piersi (bez Very), Lanczos do 2560x1440 + lekkie wyostrzenie. 0 USD."""
import hashlib, json, os, sys
from PIL import Image, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(D, "E01_SC10_UJ11-36_start_r1.png")
OUT = os.path.join(D, "E01_SC10_UJ11-36_start_r1_kadr_lokalny_v1.png")
BOX = (1070, 480, 1970, 986)  # 900x506 ~16:9
if len(sys.argv) == 5:
    BOX = tuple(int(a) for a in sys.argv[1:5])
UNSHARP = dict(radius=1.0, percent=30, threshold=3)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
im = Image.open(IN).convert("RGB")
c = im.crop(BOX)
w, h = c.size
r = c.resize((2560, 1440), Image.LANCZOS).filter(ImageFilter.UnsharpMask(**UNSHARP))
r.save(OUT)
meta = {"zadanie": "UJ11-36 kadr lokalny: Aga sama od piersi, Vera poza kadrem (0 USD)",
        "status": "KANDYDAT", "skrypt": "kadr_lokalny_UJ11-36.py",
        "wejscie": os.path.basename(IN), "wejscie_sha256": sha(IN),
        "wyjscie": os.path.basename(OUT), "wyjscie_sha256": sha(OUT),
        "rozmiar_wejscia": list(im.size), "kadr_x0y0x1y1": list(BOX),
        "rozmiar_wyciecia": [w, h], "skala": round(2560 / w, 4),
        "skalowanie": "Lanczos", "wyostrzenie": "UnsharpMask " + json.dumps(UNSHARP),
        "rozdzielczosc_wyjscia": list(r.size), "koszt_usd": 0}
json.dump(meta, open(OUT[:-4] + ".meta.json", "w"), indent=2, ensure_ascii=False)
print(meta)
