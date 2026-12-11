#!/usr/bin/env python3
"""BV4 r2 lokalny v2 (ECHO-316): zamalowanie trzeciego prostokata + SLABY grading tylko w podlodze/cieniach
(parametry jak BV1 v2: chroma 0,60 / 0,48 w plamie, a*0,88, b*1,04, offset b -0,8). Sciany, meble, drzwi, regal poza maska.
0 USD, opencv/numpy, bez API. Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_BV4_lokalny_v2.py"""
import cv2, numpy as np, json, hashlib, os
D = 'media/grafika_seedream/E01_sc9_sc10/'
N = 'E01_SC10_BV4_gabinet_Very_z_boku_r2'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def fmask(shape, polys):
    m = np.zeros(shape[:2], np.uint8)
    for p in polys: cv2.fillPoly(m, [np.array(p, np.int32)], 255)
    return m

# wielokaty zapisane w ukladzie 1280x720, skalowane x2 do 2560x1440
def X2(poly): return [(2*x, 2*y) for x, y in poly]
FLOOR = X2([(150,720),(205,655),(212,622),(440,482),(600,480),(960,497),(1010,570),(1050,650),(1060,720)])
EXCL = [X2(p) for p in [
 [(588,385),(950,385),(982,435),(968,450),(960,490),(725,490),(722,585),(600,582),(603,430)],        # biurko + szafka
 [(944,480),(968,480),(968,597),(944,597)],                                                          # prawa noga biurka
 [(760,500),(840,408),(918,404),(900,600),(885,606),(870,560),(840,646),(822,646),(815,560),(775,560),(762,606)],  # krzeslo
 [(235,545),(300,525),(388,528),(390,600),(320,646),(245,630)],                                      # pudlo
 [(330,497),(420,488),(431,582),(400,590),(335,548)],                                                # walizka
 [(1040,610),(1060,720),(1280,720),(1280,0),(1135,95),(1020,600)],                                   # drzwi
 [(0,115),(145,135),(212,650),(150,720),(0,720)],                                                    # regal
]]
def retusz(img):
    m = np.array(cv2.imread(D+N+'_lokalny_maska.png', 0))   # obrys 3. prostokata z BV4 v1
    core = (m > 0).astype(np.uint8)*255
    f = img.astype(np.float32)
    md = cv2.dilate(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
    low = cv2.inpaint(cv2.GaussianBlur(img, (0, 0), 3), md, 25, cv2.INPAINT_TELEA).astype(np.float32)
    low = cv2.GaussianBlur(low, (0, 0), 5)
    ys, xs = np.where(md > 0); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
    src = f[y0+195:y1+195, x0:x1]
    hf = src - cv2.GaussianBlur(src, (0, 0), 6)
    fill = low.copy(); fill[y0:y1, x0:x1] += hf*0.8
    a = np.clip(cv2.GaussianBlur(md.astype(np.float32)/255, (0, 0), 4)*1.6, 0, 1)
    return f*(1-a[..., None]) + fill*a[..., None], a
def grade(img):
    sh = img.shape
    reg = fmask(sh, [FLOOR]).astype(np.float32)/255
    ex = cv2.dilate(fmask(sh, EXCL), np.ones((9, 9), np.uint8)).astype(np.float32)/255
    a = cv2.GaussianBlur(reg*(1-ex), (0, 0), 3)
    lab = cv2.cvtColor(img.astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    lit = np.clip((cv2.GaussianBlur(L, (0, 0), 6) - 58)/20, 0, 1)
    k = 0.60 - 0.12*lit
    out = np.dstack([L, A*(k*0.88), B*(k*1.04) - 0.8*lit])
    out = np.clip(cv2.cvtColor(out, cv2.COLOR_Lab2BGR), 0, 1)*255
    w = (a*0.92)[..., None]
    return img.astype(np.float32)*(1-w) + out*w, a
if __name__ == '__main__':
    img = cv2.imread(D+N+'.png')
    o1, a1 = retusz(img)
    o2, a2 = grade(o1)
    sup = (((a1 > 0.004) | (a2 > 0.004))*255).astype(np.uint8)
    name = N+'_lokalny_v2'
    p_out, p_m, p_j = D+name+'.png', D+name+'_maska.png', D+name+'.meta.json'
    for p in (p_out, p_m, p_j): assert not os.path.exists(p), p
    cv2.imwrite(p_out, np.clip(o2+0.5, 0, 255).astype(np.uint8)); cv2.imwrite(p_m, sup)
    a = img.astype(np.int16); b = cv2.imread(p_out).astype(np.int16)
    ch = (np.abs(a-b).sum(2) > 0)
    ys, xs = np.where(sup > 0)
    sup_r = (a1 > 0.004)
    yr, xr = np.where(sup_r)
    meta = {"klatka": name, "koszt_usd": 0, "generacja": False, "narzedzia": "opencv, numpy",
      "skrypt": D+"retusz_BV4_lokalny_v2.py",
      "opis": "drugi retusz: zamalowany trzeci prostokat + slaby grading tylko w podlodze i cieniach (parametry BV1 v2); sciany, meble, drzwi, regal poza maska",
      "wejscie": D+N+'.png', "wejscie_sha256": sha(D+N+'.png'),
      "wyjscie": p_out, "wyjscie_sha256": sha(p_out), "maska": p_m, "maska_sha256": sha(p_m),
      "bbox_x0y0x1y1": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1],
      "bbox_retuszu_prostokata_x0y0x1y1": [int(xr.min()), int(yr.min()), int(xr.max())+1, int(yr.max())+1],
      "piksele_maski": int((sup > 0).sum()), "piksele_zmienione": int(ch.sum()),
      "zmienione_poza_maska": int((ch & (sup == 0)).sum()),
      "typ": "maska = zamalowanie prostokata na scianie + obszar gradingu podlogi (nie globalny); grading nie dotyka scian",
      "rozmiar": [int(a.shape[1]), int(a.shape[0])]}
    json.dump(meta, open(p_j, 'w'), indent=2, ensure_ascii=False)
    print(name, meta['piksele_maski'], meta['piksele_zmienione'], meta['zmienione_poza_maska'])
