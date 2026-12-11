#!/usr/bin/env python3
"""P23=A (ECHO-369): lokalne przemalowanie korpusow szafek i blatu na SZARE w klatkach referencyjnych (0 USD, bez sieci, tylko NOWE pliki _szare_v1).
Metoda: wielokat obejmujacy tylko mebel (blat, szafki, listwa przyscienna; bez sciany i podlogi), miekka maska (rozmycie 3 px), w Lab chroma a/b sciagnieta do neutralnej szarosci
(wspolczynnik 0,22; lekkie cieplo od lampy zostaje), jasnosc ciemnych drewnianych korpusow lekko podniesiona (0,18 do poziomu 36). Nie nadpisuje.
Uzycie: python3 -I media/E01_sc7/pokoje/klatki_scian_LAB_szare_P23.py"""
import os, sys, json, hashlib, cv2, numpy as np
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')) + '/'
PRZ = R + 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/'
JOBS = [
 (R + 'media/E01_sc7/pokoje/LAB_W4_gen_r1_lokalny_v1.png', R + 'media/E01_sc7/pokoje/LAB_W4_gen_r1_lokalny_v1_szare_v1.png', 2.0, (0, 0),
  [(175, 440), (222, 392), (800, 408), (770, 430), (1090, 438), (1122, 442), (1122, 665), (960, 700), (800, 690), (660, 685), (200, 655)]),
 (PRZ + 'UJ8-19_START_5.5_r2_lokalny.png', PRZ + 'UJ8-19_START_5.5_r2_lokalny_szare_v1.png', 1.0, (0, 900),
  [(0, 142), (90, 129), (155, 113), (358, 99), (428, 88), (434, 158), (682, 168), (686, 205), (662, 222), (662, 540), (0, 540)]),
 (PRZ + 'UJ8-11_START_5.5_r2.png', PRZ + 'UJ8-11_START_5.5_r2_szare_v1.png', 1.0, (2250, 540),
  [(58, 315), (250, 312), (310, 300), (310, 690), (155, 690), (155, 760), (122, 760), (122, 690), (85, 670), (70, 665), (70, 340)]),
]
F = 0.22
for src, out, sc, (ox, oy), pts in JOBS:
    if os.path.exists(out): print('pomijam (istnieje):', out); continue
    a = cv2.imread(src); H, W = a.shape[:2]
    P = np.array([(int(x * sc) + ox, int(y * sc) + oy) for x, y in pts], np.int32)
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [P], 255)
    m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 3)
    lab = cv2.cvtColor(a, cv2.COLOR_BGR2LAB).astype(np.float32)
    new = lab.copy()
    new[..., 1] = 129 + (lab[..., 1] - 129) * F
    new[..., 2] = 128 + (lab[..., 2] - 128) * F
    low = np.clip((36 * 255 / 100 - lab[..., 0]) / (36 * 255 / 100), 0, 1)
    new[..., 0] = lab[..., 0] + 0.18 * low * (36 * 255 / 100 - lab[..., 0])
    res = lab * (1 - m[..., None]) + new * m[..., None]
    res = cv2.cvtColor(np.clip(res, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    cv2.imwrite(out, res)
    json.dump(dict(id=os.path.basename(out)[:-4], typ='retusz lokalny (0 USD, bez generacji)', P23='A: korpusy szafek i blat szare (ECHO-369)', zrodlo=os.path.relpath(src, R),
        zrodlo_sha256=hashlib.sha256(open(src, 'rb').read()).hexdigest(), wynik_sha256=hashlib.sha256(open(out, 'rb').read()).hexdigest(), koszt_USD=0,
        skrypt='media/E01_sc7/pokoje/klatki_scian_LAB_szare_P23.py', uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'),
        open(out[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False)
    print('OK', out)
