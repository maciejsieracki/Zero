# Montaz lokalny (0 USD): przyciecie 16:9 + rozmycie tla z maska eliptyczna. Uruchom: python3 -I montaz_UJ11-11-13-19.py
import os
import numpy as np
from PIL import Image, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# nazwa: (x0,y0,x1,y1 w px oryginalu, elipsy [cx,cy,rx,ry] jako ulamki kadru (suma masek), blur px, feather px)
JOBS = {
 "E01_SC10_UJ11-11_start_v3": ((600,335,1800,1010), [(0.40,0.45,0.30,0.62),(0.62,0.88,0.45,0.28)], 7, 0.18),
 "E01_SC10_UJ11-13_start_v2": ((200,160,2440,1420), [(0.28,0.50,0.28,0.62),(0.55,0.88,0.50,0.30)], 7, 0.18),
 "E01_SC10_UJ11-19_start_v2": ((400,80,2480,1250), [(0.50,0.52,0.25,0.75),(0.40,0.96,0.55,0.22)], 7, 0.18),
}
for name,(box,ells,blur,feather) in JOBS.items():
    im = Image.open(os.path.join(D,name+".png")).convert("RGB")
    w0,h0 = box[2]-box[0], box[3]-box[1]
    assert abs(w0*9-h0*16) <= 16, (name,w0,h0)
    c = im.crop(box).resize((2560,1440), Image.LANCZOS)
    W,H = c.size
    sharp = np.asarray(c).astype(np.float32)
    bl = np.asarray(c.filter(ImageFilter.GaussianBlur(blur*2))).astype(np.float32)
    yy,xx = np.mgrid[0:H,0:W].astype(np.float32)
    m = np.zeros((H,W),np.float32)
    for (cx,cy,rx,ry) in ells:
        d = np.sqrt(((xx/W-cx)/rx)**2 + ((yy/H-cy)/ry)**2)   # 1 = brzeg elipsy
        e = np.clip((1.0+feather-d)/feather, 0, 1)            # 1 wewnatrz, miekki spadek na zewnatrz
        m = np.maximum(m, e*e*(3-2*e))
    out = sharp*m[...,None] + bl*(1-m[...,None])
    Image.fromarray(out.clip(0,255).astype(np.uint8)).save(os.path.join(D,"montaz",name+"_montaz.png"))
    print(name, box, "->", (W,H))
