#!/usr/bin/env python3
"""Plan gabinetu Dabrowskiego (scena 5, dawny P1) z gory -- JEDYNY obowiazujacy uklad (ECHO-128)."""
from PIL import Image, ImageDraw, ImageFont
W, H = 1150, 760; im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); b = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
x0, y0, x1, y1 = 150, 110, 750, 610
d.rectangle([x0, y0, x1, y1], outline='black', width=5)
d.rectangle([330, y0 - 6, 570, y0 + 6], fill='#7fb3ff'); d.text((385, y0 - 40), 'OKNO (pn.)', font=b, fill='blue')
d.rectangle([x0 - 6, 220, x0 + 6, 500], fill='#2e5e3a'); d.text((10, 340), 'TABLICA', font=b, fill='#2e5e3a'); d.text((10, 365), '(lewa ściana)', font=f, fill='#2e5e3a')
d.rectangle([x1 - 40, 160, x1, 560], fill='#a0703c'); d.text((x1 + 10, 330), 'REGAŁY', font=b, fill='#a0703c'); d.text((x1 + 10, 355), '(prawa ściana)', font=f, fill='#a0703c')
d.rectangle([560, y1 - 6, 690, y1 + 6], fill='white'); d.arc([560, y1 - 130, 690, y1 + 0], 0, 90, fill='black', width=2)
d.line([690, y1, 690, y1 - 125], fill='black', width=3); d.text((545, y1 + 15), 'DRZWI (pd.), klamka po lewej od korytarza,', font=f, fill='black')
d.text((545, y1 + 38), 'zawiasy po prawej, otwierają się do środka', font=f, fill='black')
d.rectangle([300, 210, 600, 300], fill='#c89b6d', outline='black', width=2); d.text((400, 245), 'BIURKO', font=b, fill='black')
d.ellipse([425, 150, 475, 195], fill='#3c8c50'); d.text((485, 160), 'zielony fotel D. (od okna)', font=f, fill='#3c8c50')
d.rectangle([330, 315, 375, 355], fill='#8b5a2b'); d.text((210, 360), 'krzesło gościa (od drzwi, z lewej)', font=f, fill='#8b5a2b')
d.ellipse([608, 212, 628, 232], fill='white', outline='black'); d.text((632, 205), 'kubek', font=f, fill='black')
d.line([600, 520, 410, 360], fill='#bbbbbb', width=14); d.text((450, 470), 'wolna droga', font=f, fill='#888888')
d.polygon([(450, 700), (430, 740), (470, 740)], fill='red'); d.text((480, 712), 'K1: kamera od drzwi (obraz 2) -- okno na wprost', font=f, fill='red')
d.polygon([(800, 250), (840, 230), (840, 270)], fill='purple'); d.text((560, 650), '', font=f)
d.text((20, 20), 'Gabinet Dąbrowskiego -- plan z góry (obowiązuje w KAŻDYM ujęciu)', font=b, fill='black')
d.text((20, 50), 'K2 (fiolet, przy regałach): widok z boku (obraz 3) -- tablica na wprost, okno PO PRAWEJ, drzwi PO LEWEJ', font=f, fill='purple')
im.save('plansze/S5_plan_gabinetu.jpg', quality=92); print('ok')
