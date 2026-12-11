# Montaż lokalny (0 USD): kadr + rozmycie tła z miękką maską eliptyczną. Uruchom: python3 -I montaz_UJ11-18-20-12.py
import os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.dirname(os.path.abspath(__file__))
# nazwa: (crop x0,y0,x1,y1 lub None, elipsa cx,cy,rx,ry w px źródła, promień rozmycia tła, feather)
JOBS = {
 "E01_SC10_UJ11-18_start_v1": ((507, 285, 2560, 1440), (2230, 860, 340, 470), 7, 70),
 "E01_SC10_UJ11-20_start_v1": ((542, 305, 2560, 1440), (2250, 890, 340, 470), 7, 70),
 "E01_SC10_UJ11-12_start_v2": (None, (1380, 770, 640, 740), 6, 90),
}
for name, (crop, (cx, cy, rx, ry), blur, feather) in JOBS.items():
    im = Image.open(os.path.join(D, name + ".png")).convert("RGB")
    W, H = im.size
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((cx-rx, cy-ry, cx+rx, cy+ry), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(feather))
    bg = im.filter(ImageFilter.GaussianBlur(blur))
    out = Image.composite(im, bg, m)
    if crop:
        out = out.crop(crop).resize((W, H), Image.LANCZOS)
    out.save(os.path.join(OUT, name + "_montaz.png"))
    print(name, out.size)
