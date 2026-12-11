# Lokalne przyciecie 16:9 (0 USD). Uruchamiac: python3 -I montaz_UJ13-01_06.py (z dowolnego katalogu)
import os
from PIL import Image
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUTS = {
    "E01_SC09_UJ13-01_start_v1": (540, 500, 1940, 1287),  # 1400x787
    "E01_SC09_UJ13-06_start_v1": (300, 300, 1800, 1144),  # 1500x844
}
for n, box in CUTS.items():
    im = Image.open(os.path.join(D, n + ".png")).convert("RGB")
    c = im.crop(box)
    assert abs(c.width / c.height - 16 / 9) < 0.01
    s = 2560 / c.width
    assert s <= 2.0
    c = c.resize((2560, 1440), Image.LANCZOS)
    c.save(os.path.join(D, "montaz", n + "_przyciete.png"))
    print(n, box, "skala %.2f" % s)
