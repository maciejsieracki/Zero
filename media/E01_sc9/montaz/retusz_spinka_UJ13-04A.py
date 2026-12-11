#!/usr/bin/env python3
"""Lokalny retusz (0 USD): usuniecie malej papierowej spinki ze stosu A w klatce UJ13-04A (r1). Maska: wielokat wokol spinki (ok. 897,1128), inpainting TELEA;
0 pikseli zmienionych poza maska (weryfikowane). Wynik: <wejscie>_lokalny_v1.png + .meta.json; r1 nie jest nadpisywany. Uzycie (z korzenia repo): python3 -I media/E01_sc9/montaz/retusz_spinka_UJ13-04A.py"""
import os, json, hashlib, numpy as np, cv2
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
D = 'media/grafika_seedream/E01_sc9_sc10/'
IN = D + 'E01_SC09_UJ13-04A_plan_ogolny_start_r1.png'; OUT = D + 'E01_SC09_UJ13-04A_plan_ogolny_start_r1_lokalny_v1.png'
MASK = D + 'E01_SC09_UJ13-04A_plan_ogolny_start_r1_lokalny_v1_maska.png'
sha = lambda p: hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
im = cv2.imread(os.path.join(REPO, IN)); m = np.zeros(im.shape[:2], np.uint8)
cv2.fillConvexPoly(m, np.array([[884, 1119], [892, 1116], [912, 1134], [908, 1141], [900, 1141], [882, 1124]], np.int32), 255)
m = cv2.dilate(m, np.ones((3, 3), np.uint8))
out = cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA)
out[m == 0] = im[m == 0]
cv2.imwrite(os.path.join(REPO, OUT), out); cv2.imwrite(os.path.join(REPO, MASK), m)
chg = np.any(out != im, axis=2)
meta = dict(klatka='UJ13-04A_plan_ogolny_r1', koszt_usd=0, generacja=False, narzedzia='opencv, numpy', skrypt='media/E01_sc9/montaz/retusz_spinka_UJ13-04A.py',
            opis='usunieta mala papierowa spinka na stosie A (okolica 897,1128); inpainting TELEA, maska maly wielokat', wejscie=IN, wejscie_sha256=sha(IN), wyjscie=OUT, wyjscie_sha256=sha(OUT),
            maska=MASK, maska_sha256=sha(MASK), bbox_x0y0x1y1=[int(x) for x in (np.argwhere(m)[:, 1].min(), np.argwhere(m)[:, 0].min(), np.argwhere(m)[:, 1].max(), np.argwhere(m)[:, 0].max())],
            piksele_maski=int((m > 0).sum()), piksele_zmienione=int(chg.sum()), zmienione_poza_maska=int((chg & (m == 0)).sum()), rozmiar=[im.shape[1], im.shape[0]])
json.dump(meta, open(os.path.join(REPO, OUT[:-4] + '.meta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(meta['piksele_maski'], meta['piksele_zmienione'], meta['zmienione_poza_maska'])
