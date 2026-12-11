# Montaz lokalny (0 USD): UJ13-02/-04/-11, UJ11-02/-10. Uruchom: python3 -I montaz_sc9_UJ11-02-10.py
import os
import numpy as np, cv2
from PIL import Image, ImageOps, ImageFilter, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)

def load(n): return Image.open(os.path.join(SRC, n + ".png")).convert("RGB")
def save(im, n): im.save(os.path.join(HERE, n + "_montaz.png"))

def poly_mask(size, pts, feather):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(feather)), np.float32)[..., None] / 255.0

def sat(a, k):
    g = a.mean(axis=2, keepdims=True)
    return g + (a - g) * k

# UJ13-02: czyszczenie kropek okna na pasku nad ekranem (inpaint), rozmiar bez zmian
n = "E01_SC09_UJ13-02_start_v2"
im = load(n); a = np.asarray(im)
m = np.zeros(a.shape[:2], np.uint8)
m[296:352, 462:620] = 255      # kropki lewe
m[296:352, 1960:2130] = 255    # kwadraciki prawe
out = cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA)
save(Image.fromarray(out), n)

# UJ13-04: ostry stos kartek (prawy gorny rog i prawy dolny) -> rozmycie i przygaszenie do tla
n = "E01_SC09_UJ13-04_start_v1"
im = load(n); a = np.asarray(im, np.float32)
bl = np.asarray(im.filter(ImageFilter.GaussianBlur(45)), np.float32)
dark = np.array([30, 38, 56], np.float32)
tgt = bl * 0.35 + dark * 0.65
mk = poly_mask(im.size, [(1800, 0), (2560, 0), (2560, 660), (2440, 650), (2230, 580), (1900, 380), (1800, 300)], 20)
mk2 = poly_mask(im.size, [(2560, 1060), (2560, 1440), (2000, 1440), (2040, 1360), (2300, 1100)], 20)
mm = np.clip(mk + mk2, 0, 1)
out = a * (1 - mm) + tgt * mm
save(Image.fromarray(out.clip(0, 255).astype(np.uint8)), n)

# UJ13-11: zmiekczenie odbicia ekranu: rozmycie, gradient zaniku, odsycenie i przygaszenie
n = "E01_SC09_UJ13-11_start_v2"
im = load(n); a = np.asarray(im, np.float32)
bl = np.asarray(im.filter(ImageFilter.GaussianBlur(28)), np.float32)
H, W = a.shape[:2]
mk = poly_mask(im.size, [(1440, 905), (1730, 935), (1700, 1130), (1420, 1150)], 40)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
grad = np.clip(1.0 - ((xx - 1440) / 300.0) * 0.6 - ((yy - 905) / 250.0) * 0.4, 0.15, 1.0)[..., None]
soft = sat(bl, 0.45) * np.array([0.78, 0.82, 0.90], np.float32)
alpha = mk * 0.8
out = a * (1 - alpha) + (soft * 0.6 + a * 0.4) * alpha
# dodatkowy gradient: dalszy zanik jasnosci odbicia
out = a * (1 - alpha * grad) + out * (alpha * grad)
save(Image.fromarray(out.clip(0, 255).astype(np.uint8)), n)

# UJ11-02: retusz drugiej kartki (x~1290-1460) + zbicie nasycenia, chlodniejsza biel, uniesione czernie
n = "E01_SC10_UJ11-02_start_v3"
im = load(n); a = np.asarray(im)
m = np.zeros(a.shape[:2], np.uint8)
m[808:852, 1285:1470] = 255
a2 = cv2.inpaint(a, m, 7, cv2.INPAINT_TELEA).astype(np.float32)
a2 = sat(a2, 0.6)
a2 = a2 * np.array([0.95, 1.0, 1.07], np.float32)
a2 = 18 + a2 * (1 - 18 / 255.0)
a2 = a2 * 0.97 + 255 * 0.03
save(Image.fromarray(a2.clip(0, 255).astype(np.uint8)), n)

# UJ11-10: odbicie lustrzane (okno po prawej, kredens po lewej wg K1; kierunek na Age)
n = "E01_SC10_UJ11-10_start_v2"
save(ImageOps.mirror(load(n)), n)
