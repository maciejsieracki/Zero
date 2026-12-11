#!/usr/bin/env python3
"""ECHO-316: BV2 lokalny v2. Zamalowanie 3. prostokata (jak _lokalny) + grading podlogi v2 (parametry BV1 v2) + lekkie ochlodzenie scian.
Oryginal: V2 (ECHO-315 B): chlodny braz-szary, bez mauve, cien bez blekitu. Tylko BV1.
Retusz lokalny 0 USD (bez generacji, bez API): BV1 r2 (chlodzenie podlogi/plamy swiatla)
oraz BV2 r1 (zamalowanie dolnego, trzeciego prostokata po ramce + ten sam grading).
Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_BV_lokalny.py
Oryginaly nie sa ruszane; wyjscia *_lokalny.png + _maska.png + .meta.json."""
import cv2, numpy as np, json, hashlib
D = 'media/grafika_seedream/E01_sc9_sc10/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

FLOOR = [(215,1440),(300,1385),(325,1250),(680,965),(1120,962),(1850,1010),(1960,1125),
         (2010,1135),(2130,1215),(2270,1440)]
EXCL = [
 [(1100,1155),(1105,800),(1880,800),(1880,1040),(1855,1040),(1850,1140),(1810,1135),(1810,1040),
  (1765,1005),(1740,1010),(1700,955),(1600,948),(1480,975),(1385,1040),(1385,1158)],  # biurko + siedzisko/oparcie krzesla
 [(1478,1000),(1512,1000),(1508,1130),(1495,1180),(1472,1175)],   # krzeslo: noga
 [(1498,1055),(1625,1090),(1630,1112),(1498,1080)],               # krzeslo: poprzeczka
 [(1625,1000),(1665,1000),(1665,1180),(1650,1225),(1630,1222),(1622,1100)],  # noga przednia
 [(1722,1000),(1762,1000),(1760,1150),(1752,1182),(1725,1175)],   # noga prawa
 [(1590,1010),(1615,1010),(1612,1135),(1595,1135)],               # noga tylna
 [(1660,1055),(1735,1065),(1735,1095),(1660,1085)],               # poprzeczka prawa
 [(1765,750),(1790,770),(1765,1005),(1740,1010)],                 # oparcie
 [(355,1120),(380,1050),(665,1040),(675,1100),(660,1260),(580,1285),(375,1275)],   # pudlo B
 [(505,985),(530,965),(700,965),(730,1000),(735,1140),(700,1165),(675,1160),(520,1120)],  # walizka
]
def fmask(shape, polys, val=255):
    m = np.zeros(shape[:2], np.uint8)
    for p in polys: cv2.fillPoly(m, [np.array(p, np.int32)], val)
    return m

def grade(img):
    """Chlodzenie podlogi i plamy swiatla; drzwi, biurko, pudla, sciany poza maska."""
    sh = img.shape
    reg = fmask(sh, [FLOOR]).astype(np.float32)/255
    ex = cv2.dilate(fmask(sh, EXCL), np.ones((9, 9), np.uint8)).astype(np.float32)/255
    a = cv2.GaussianBlur(reg*(1-ex), (0, 0), 3)
    lab = cv2.cvtColor(img.astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    lit = np.clip((cv2.GaussianBlur(L, (0, 0), 6) - 58)/20, 0, 1)   # jasna plama od korytarza
    k = 0.72 - 0.25*lit                                              # skala chromy
    k = 0.60 - 0.12*lit                      # v2: nizsza chroma, bez offsetow w strone fioletu/blekitu
    A2 = A*(k*0.88)
    B2 = B*(k*1.04) - 0.8*lit
    out = np.dstack([L, A2, B2])
    out = np.clip(cv2.cvtColor(out, cv2.COLOR_Lab2BGR), 0, 1)*255
    w = (a*0.92)[..., None]
    return img.astype(np.float32)*(1-w) + out*w, a

def write(name_in, name_out, out, support, opis, extra):
    p_out = D+name_out+'.png'; p_m = D+name_out+'_maska.png'; p_j = D+name_out+'.meta.json'
    import os
    for p in (p_out, p_m, p_j): assert not os.path.exists(p), p
    cv2.imwrite(p_out, np.clip(out+0.5, 0, 255).astype(np.uint8))
    cv2.imwrite(p_m, support)
    a = cv2.imread(D+name_in+'.png').astype(np.int16); b = cv2.imread(p_out).astype(np.int16)
    ch = (np.abs(a-b).sum(2) > 0)
    ys, xs = np.where(support > 0)
    meta = {"klatka": name_out, "koszt_usd": 0, "generacja": False, "narzedzia": "opencv, numpy",
        "skrypt": D+"retusz_BV1_lokalny_v2.py", "opis": opis,
        "wejscie": D+name_in+'.png', "wejscie_sha256": sha(D+name_in+'.png'),
        "wyjscie": p_out, "wyjscie_sha256": sha(p_out),
        "maska": p_m, "maska_sha256": sha(p_m),
        "bbox_x0y0x1y1": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1],
        "piksele_maski": int((support > 0).sum()), "piksele_zmienione": int(ch.sum()),
        "zmienione_poza_maska": int((ch & (support == 0)).sum()),
        "rozmiar": [int(a.shape[1]), int(a.shape[0])]}
    meta.update(extra)
    json.dump(meta, open(p_j, 'w'), indent=2, ensure_ascii=False)
    print(name_out, meta['piksele_maski'], meta['piksele_zmienione'], meta['zmienione_poza_maska'])


def wall_fill(img):
    """Zamalowanie dolnego prostokata: niskie czestotliwosci z inpaintingu otoczenia,
    wysokie (faktura sciany) z sasiedniego, nietknietego fragmentu sciany."""
    quad = [(419,493),(508,505),(513,642),(426,653)]
    m = fmask(img.shape, [quad])
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
    # prostokat jasniejszy ma tez ciemne krawedzie/srubki: maska z zapasem
    f = img.astype(np.float32)
    low = cv2.inpaint(cv2.GaussianBlur(img, (0, 0), 3), m, 25, cv2.INPAINT_TELEA).astype(np.float32)
    low = cv2.GaussianBlur(low, (0, 0), 5)
    ys, xs = np.where(m > 0); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
    dy = 195   # fragment sciany nizej, bez obiektow
    src = f[y0+dy:y1+dy, x0:x1]
    hf = src - cv2.GaussianBlur(src, (0, 0), 6)
    fill = low.copy(); fill[y0:y1, x0:x1] += hf*0.8
    a = cv2.GaussianBlur(m.astype(np.float32)/255, (0, 0), 4)
    a = np.clip(a*1.6, 0, 1)
    out = f*(1-a[..., None]) + fill*a[..., None]
    return out, a


WALLS = [
 [(335,0),(650,185),(660,920),(320,1190),(300,1100),(275,200),(270,100)],      # lewa sciana
 [(660,200),(1765,200),(1765,925),(680,925)],                                  # tylna sciana
 [(1775,200),(1985,270),(1985,1100),(1950,1085),(1845,1000),(1775,935)],       # prawa, przed drzwiami
 [(2350,125),(2560,0),(2560,1295),(2290,1160)],                                # prawa, za drzwiami
]
WEXCL = [
 [(532,365),(600,365),(600,487),(532,487)],                                    # ramka
 [(1148,675),(1365,675),(1368,790),(1148,790)],                                # pudlo A
 [(1100,790),(1400,750),(1640,742),(1790,742),(1830,790),(1880,800),(1880,1150),(1100,1150)],  # biurko+krzeslo
 [(1865,630),(1895,630),(1895,675),(1865,675)],                                # wlacznik
]
def grade_walls(img):
    """Lekkie ochlodzenie scian (Lab b*0.78): kremowe, bez szarosci (b ok. +11). Sufit, listwy, meble, drzwi poza maska."""
    sh = img.shape
    reg = fmask(sh, WALLS).astype(np.float32)/255
    ex = cv2.dilate(fmask(sh, WEXCL), np.ones((7, 7), np.uint8)).astype(np.float32)/255
    a = cv2.GaussianBlur(reg*(1-ex), (0, 0), 3)
    lab = cv2.cvtColor(img.astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    out = np.dstack([L, A*0.95, B*0.78])
    out = np.clip(cv2.cvtColor(out, cv2.COLOR_Lab2BGR), 0, 1)*255
    w = (a*0.95)[..., None]
    return img.astype(np.float32)*(1-w) + out*w, a

n2 = 'E01_SC10_BV2_gabinet_Very_w_trakcie_r1'
img = cv2.imread(D+n2+'.png')
o1, a1 = wall_fill(img)
o2, a2 = grade(o1)
o3, a3 = grade_walls(o2)
sup = (((a1 > 0.004) | (a2 > 0.004) | (a3 > 0.004))*255).astype(np.uint8)
m1 = a1 > 0.004
write(n2, n2+'_lokalny_v2', o3, sup,
  "drugi retusz BV2: zamalowany 3. prostokat (jak _lokalny) + podloga chlodny braz-szary bez fioletu (parametry BV1 v2) + sciany lekko ochlodzone (kremowe)",
  {"typ": "grading obszarowy (podloga + sciany, nie globalny) + zamalowanie prostokata; sufit, listwy, meble, drzwi, polka, ramka poza maska",
   "start": "oryginal r1, nie _lokalny; istniejace pliki nietkniete",
   "parametry_podlogi": "jak retusz_BV1_lokalny_v2.py: chroma 0,60 (w plamie 0,48), a*0,88k, b*1,04k, offset b -0,8 w plamie",
   "parametry_scian": "Lab a*0,95, b*0,78, L bez zmian, wielokaty scian z wylaczeniem ramki, pudla A, biurka/krzesla, wlacznika",
   "maska_prostokat_bbox_x0y0x1y1": [int(np.where(m1)[1].min()), int(np.where(m1)[0].min()), int(np.where(m1)[1].max())+1, int(np.where(m1)[0].max())+1]})
