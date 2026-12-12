#!/usr/bin/env python3
"""ECHO-393, 0 USD: G6 r5 -> kadrowanie do planu sredniego (wyciecie prawej krawedzi z monitorem tylem i lewego pasa), powiekszenie Lanczos do 2560x1440.
To nie retusz pikseli (brak maski): nowy kadr z tego samego obrazu. Uzycie (z korzenia repo): python3 -I media/E01_sc8/przebudowa/retusz/kadr_G6_r5.py"""
import hashlib, json, os
from PIL import Image
IN = 'media/E01_sc8/przebudowa/obrazy_C/G6_START_r5.png'
OUT = 'media/E01_sc8/przebudowa/obrazy_C/G6_START_r5_lokalny_v1.png'
BOX = (560, 330, 2200, 1253)
assert not os.path.exists(OUT), 'wynik istnieje (nie nadpisuje)'
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
im = Image.open(IN).convert('RGB')
c = im.crop(BOX).resize((2560, 1440), Image.LANCZOS)
c.save(OUT)
c.copy().resize((1280, 720), Image.LANCZOS).save(OUT.replace('G6_START', 'PODGLAD_G6_START'))
json.dump(dict(klatka='G6', zadanie='ECHO-393: kadr sredni z r5 (bez monitora tylem na prawej krawedzi)', metoda='kadrowanie + powiekszenie Lanczos (bez maski i bez zmiany tresci)',
               plik_wejscia=IN, sha256_wejscia=sha(IN), plik_wyjscia=OUT, sha256_wyjscia=sha(OUT), kadr_xyxy=BOX, powiekszenie=round(2560 / (BOX[2] - BOX[0]), 3),
               piksele_poza_maska='nie dotyczy (kadrowanie, nie retusz); rozdzielczosc 2560x1440 pochodna', koszt_usd=0.0,
               skrypt='media/E01_sc8/przebudowa/retusz/kadr_G6_r5.py',
               status_oceny='oczekuje na niezalezna ocene (Evaluator, FC); wlasna ocena operatora nie jest werdyktem'),
          open(OUT[:-4] + '.meta.json', 'x'), indent=1, ensure_ascii=False)
print(sha(OUT))
