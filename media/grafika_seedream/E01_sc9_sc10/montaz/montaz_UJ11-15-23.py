# Montaz lokalny (0 USD): UJ11-15 i UJ11-23. Oryginalow nie nadpisuje.
from PIL import Image, ImageDraw, ImageFilter
import os
D = "media/grafika_seedream/E01_sc9_sc10"
O = D + "/montaz"

# UJ11-15: retusz klonowaniem (cienki przedmiot przy talerzu), potem przyciecie nad plytki
im = Image.open(f"{D}/E01_SC10_UJ11-15_start_v3.png").convert("RGB")
# maska wzdluz przedmiotu (linia ~ (827,924)-(991,904), +-8 px), zrodlo: czysty blat z prawej (dx=+190, dy=+16)
mask = Image.new("L", im.size, 0)
ImageDraw.Draw(mask).line([(827, 924), (991, 904)], fill=255, width=17)
mask = mask.filter(ImageFilter.GaussianBlur(2.5))
shifted = Image.new("RGB", im.size)
shifted.paste(im, (-190, -16))
im = Image.composite(shifted, im, mask)
c = im.crop((200, 0, 2360, 1215))    # 2160x1215 = 16:9
c = c.resize((2560, 1440), Image.LANCZOS)
c.save(f"{O}/E01_SC10_UJ11-15_start_v3_montaz.png")

# UJ11-23: przyciecie 1200x675 i Lanczos do 2560x1440
im = Image.open(f"{D}/E01_SC10_UJ11-23_start_v3.png").convert("RGB")
c = im.crop((700, 330, 1900, 1005)).resize((2560, 1440), Image.LANCZOS)
c.save(f"{O}/E01_SC10_UJ11-23_start_v3_montaz.png")
