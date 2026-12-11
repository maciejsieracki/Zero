#!/usr/bin/env python3
"""ECHO-316: JEDEN wspolny grading BV1-BV4 (v3). Te same parametry dla czterech ORYGINALOW
(BV1 r2, BV2 r1, BV3 r2, BV4 r2). Grading obszarowy w Lab, osobne maski: sciany, podloga, sufit,
korytarz (swiatlo za drzwiami); reszta (meble, drzwi, szyba, polka, pudla, walizka, ramki, lampa)
dostaje tylko lekki, spojny ton (a*0,97 b*0,94, L bez zmian). 0 USD, opencv/numpy, bez API.
Dla BV2 i BV4: przed gradingiem zamalowanie trzeciego prostokata (jak w _lokalny; dla BV4 maska
z istniejacego pliku *_r2_lokalny_maska.png, tylko odczyt). Istniejace pliki nie sa nadpisywane.
Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_BV_wspolny_v3.py
Na koncu skryptu: pomiar sredniej Lab powierzchni i macierz dE76 miedzy obrazami."""
import cv2, numpy as np, json, hashlib, os, sys
D = 'media/grafika_seedream/E01_sc9_sc10/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def fmask(shape, polys, val=255):
    m = np.zeros(shape[:2], np.uint8)
    for p in polys: cv2.fillPoly(m, [np.array(p, np.int32)], val)
    return m
def X2(poly): return [(2*x, 2*y) for x, y in poly]
def sstep(x, e0, e1):
    t = np.clip((x-e0)/(e1-e0), 0, 1); return t*t*(3-2*t)

# ---------------- WSPOLNE PARAMETRY (identyczne dla wszystkich czterech) ----------------
P = {
 "sciany":   {"L_cel": 73.0, "L_przesuniecie_max": 10.0, "L_wyblaklosc": 0.92, "a_cel": 1.0, "b_cel": 9.5, "chroma_lokalna": 0.80, "b_min": 5.0},
 "podloga":  {"L_cel": 55.5, "L_przesuniecie_max": 10.0, "L_wyblaklosc": 0.90, "a_cel": 5.5, "b_cel": 13.0, "chroma_lokalna": 0.55, "a_min": 2.5, "b_min": 6.0},
 "sufit":    {"L_cel": 45.0, "L_przesuniecie_max": 14.0, "L_wyblaklosc": 1.00, "a_cel": 0.3, "b_cel": -0.5, "chroma_lokalna": 0.80, "b_min": -1.5},
 "korytarz": {"a_mnoznik": 0.90, "b_mnoznik": 0.85},
 "ton_reszty": {"a_mnoznik": 0.97, "b_mnoznik": 0.94},
}
# ---------------- GEOMETRIA (pelna rozdzielczosc 2560x1440) ----------------
FLOOR12 = [(215,1440),(300,1385),(325,1250),(680,965),(1120,962),(1850,1010),(1960,1125),
           (2010,1135),(2130,1215),(2270,1440)]
EXCL12 = [
 [(1100,1155),(1105,800),(1880,800),(1880,1040),(1855,1040),(1850,1140),(1810,1135),(1810,1040),
  (1765,1005),(1740,1010),(1700,955),(1600,948),(1480,975),(1385,1040),(1385,1158)],
 [(1478,1000),(1512,1000),(1508,1130),(1495,1180),(1472,1175)],
 [(1498,1055),(1625,1090),(1630,1112),(1498,1080)],
 [(1625,1000),(1665,1000),(1665,1180),(1650,1225),(1630,1222),(1622,1100)],
 [(1722,1000),(1762,1000),(1760,1150),(1752,1182),(1725,1175)],
 [(1590,1010),(1615,1010),(1612,1135),(1595,1135)],
 [(1660,1055),(1735,1065),(1735,1095),(1660,1085)],
 [(1765,750),(1790,770),(1765,1005),(1740,1010)],
 [(355,1120),(380,1050),(665,1040),(675,1100),(660,1260),(580,1285),(375,1275)],
 [(505,985),(530,965),(700,965),(730,1000),(735,1140),(700,1165),(675,1160),(520,1120)],
]
SHELF12 = [(0,40),(255,185),(262,300),(285,640),(312,1290),(300,1440),(0,1440)]
CEIL12 = [(300,0),(2150,0),(1775,200),(655,200)]
CORR12 = [(2044,270),(2172,250),(2132,1180),(2020,1140)]
OBJ12 = [[(1915,612),(1965,612),(1965,680),(1915,680)]]  # wlacznik (ramki: bramka koloru)
GLASS12 = [(2180,270),(2270,262),(2268,700),(2188,690)]
# BV3
FLOOR3 = [(0,1440),(0,1290),(670,1070),(1560,1000),(1840,1040),(2200,1076),(2560,1200),(2560,1440)]
EXCL3 = [
 [(640,904),(960,840),(1500,796),(1504,1000),(1480,1120),(1224,1280),(1224,1320),(1040,1424),(670,1380)],  # biurko
 [(844,720),(1100,720),(1096,900),(864,900)],   # pudlo na biurku
 [(1896,290),(2236,260),(2224,1170),(1896,1080)],  # skrzydlo drzwi
]
CEIL3 = [(480,0),(2560,0),(2560,40),(1120,200)]
CORR3 = [(1640,330),(1900,325),(1896,1060),(1630,1040)]
OBJ3 = [[(844,720),(1100,720),(1096,900),(864,900)],[(1530,610),(1560,610),(1560,670),(1530,670)]]
# BV4
FLOOR4 = X2([(150,720),(205,655),(212,622),(440,482),(600,480),(960,497),(1010,570),(1050,650),(1060,720)])
EXCL4 = [X2(p) for p in [
 [(588,385),(950,385),(982,435),(968,450),(960,490),(725,490),(722,585),(600,582),(603,430)],
 [(944,480),(968,480),(968,597),(944,597)],
 [(760,500),(840,408),(918,404),(900,600),(885,606),(870,560),(840,646),(822,646),(815,560),(775,560),(762,606)],
 [(235,545),(300,525),(388,528),(390,600),(320,646),(245,630)],
 [(330,497),(420,488),(431,582),(400,590),(335,548)],
 [(1040,610),(1060,720),(1280,720),(1280,0),(1135,95),(1020,600)]]]
SHELF4 = X2([(0,115),(145,135),(212,650),(150,720),(0,720)])
CEIL4 = X2([(70,0),(1090,0),(1008,60),(990,72),(440,96)])
CORR4 = [(2125,300),(2215,290),(2210,1250),(2090,1230)]
OBJ4 = [X2([(340,192),(397,192),(397,255),(340,255)]), X2([(1026,318),(1040,318),(1040,360),(1026,360)])]
GLASS4 = [(2180,350),(2270,340),(2250,790),(2190,760)]

CFG = {
 'BV1': dict(n='E01_SC10_BV1_gabinet_Very_przed_r2', floor=FLOOR12, fex=EXCL12, shelf=[SHELF12], ceil=CEIL12, corr=CORR12, obj=OBJ12, glass=[GLASS12]),
 'BV2': dict(n='E01_SC10_BV2_gabinet_Very_w_trakcie_r1', floor=FLOOR12, fex=EXCL12, shelf=[SHELF12], ceil=CEIL12, corr=CORR12, obj=OBJ12, glass=[GLASS12], patch='BV2'),
 'BV3': dict(n='E01_SC10_BV3_gabinet_Very_drzwi_r2', floor=FLOOR3, fex=EXCL3, shelf=[], ceil=CEIL3, corr=CORR3, obj=OBJ3, glass=[[(1970,370),(2150,370),(2150,670),(1970,670)]]),
 'BV4': dict(n='E01_SC10_BV4_gabinet_Very_z_boku_r2', floor=FLOOR4, fex=EXCL4, shelf=[SHELF4], ceil=CEIL4, corr=CORR4, obj=OBJ4, glass=[GLASS4], patch='BV4'),
}

def patch_third_rect(img, key, n):
    """Zamalowanie 3. (dolnego) prostokata: niskie czestotliwosci z inpaintingu, faktura z sasiedniego fragmentu sciany."""
    if key == 'BV2':
        core = fmask(img.shape, [[(419,493),(508,505),(513,642),(426,653)]])
    else:
        core = (cv2.imread(D+n+'_lokalny_maska.png', 0) > 0).astype(np.uint8)*255
    m = cv2.dilate(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
    f = img.astype(np.float32)
    low = cv2.inpaint(cv2.GaussianBlur(img, (0, 0), 3), m, 25, cv2.INPAINT_TELEA).astype(np.float32)
    low = cv2.GaussianBlur(low, (0, 0), 5)
    ys, xs = np.where(m > 0); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
    src = f[y0+195:y1+195, x0:x1]
    hf = src - cv2.GaussianBlur(src, (0, 0), 6)
    fill = low.copy(); fill[y0:y1, x0:x1] += hf*0.8
    a = np.clip(cv2.GaussianBlur(m.astype(np.float32)/255, (0, 0), 4)*1.6, 0, 1)
    return f*(1-a[..., None]) + fill*a[..., None], a

def masks(lab, c):
    """Alfy powierzchni (0..1): sciany, podloga, sufit, korytarz. Wielokaty + bramka kolorystyczna Lab."""
    sh = lab.shape
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    ds = lambda ps, k: cv2.dilate(fmask(sh, ps), np.ones((k, k), np.uint8)).astype(np.float32)/255 if ps else np.zeros(sh[:2], np.float32)
    shelf, obj, glass = ds(c['shelf'], 5), ds(c['obj'], 5), ds(c['glass'], 5)
    ceilR = fmask(sh, [c['ceil']]).astype(np.float32)/255
    corrR = fmask(sh, [c['corr']]).astype(np.float32)/255
    floorR = fmask(sh, [c['floor']]).astype(np.float32)/255
    fex = ds(c['fex'], 9)
    dw = np.hypot(A-1.3, B-12.5)
    wall = (1-sstep(dw, 7, 13))*sstep(B, 4, 8)*sstep(L, 42, 52)*(1-ceilR)*(1-corrR)*(1-shelf)*(1-obj)*(1-glass)*(L > 40)
    chroma = np.hypot(A-0.5, B-1.5)
    ceil = ceilR*(1-sstep(chroma, 4, 7))*(1-sstep(L, 62, 68))*(1-obj)
    corr = corrR*sstep(L, 70, 76)*(1-sstep(np.hypot(A, B), 7, 12))
    floor = floorR*(1-fex)*sstep(A, 1, 3)*sstep(B, 4, 8)*(1-sstep(L, 80, 90))
    out = []
    for m in (wall, floor, ceil, corr):
        out.append(cv2.GaussianBlur(np.clip(m, 0, 1).astype(np.float32), (0, 0), 1.5))
    w, f, s, k = out
    tot = w+f+s+k; sc = np.where(tot > 1, 1/np.maximum(tot, 1e-6), 1)
    return w*sc, f*sc, s*sc, k*sc

def wmean(lab, a, thr=0.9):
    m = a > thr
    return np.array([lab[..., i][m].mean() for i in range(3)]), int(m.sum())

def grade(bgr_f, c):
    lab = cv2.cvtColor(np.clip(bgr_f, 0, 255).astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    w, f, s, k = masks(lab, c)
    mean, npx, outs = {}, {}, {}
    for nm, a in (('sciany', w), ('podloga', f), ('sufit', s)):
        mean[nm], npx[nm] = wmean(lab, a)
    def surf(nm):
        p = P[nm]; m = mean[nm]
        sh = np.clip(p['L_cel']-m[0], -p['L_przesuniecie_max'], p['L_przesuniecie_max'])
        L2 = m[0]+sh + p['L_wyblaklosc']*(L-m[0])
        A2 = p['a_cel'] + p['chroma_lokalna']*(A-m[1])
        B2 = p['b_cel'] + p['chroma_lokalna']*(B-m[2])
        if 'a_min' in p: A2 = np.maximum(A2, p['a_min'])
        B2 = np.maximum(B2, p['b_min'])
        return np.dstack([L2, A2, B2])
    tone = np.dstack([L, A*P['ton_reszty']['a_mnoznik'], B*P['ton_reszty']['b_mnoznik']])
    corr = np.dstack([L, A*P['korytarz']['a_mnoznik'], B*P['korytarz']['b_mnoznik']])
    o = 1-(w+f+s+k)
    res = (w[..., None]*surf('sciany') + f[..., None]*surf('podloga') + s[..., None]*surf('sufit')
           + k[..., None]*corr + o[..., None]*tone)
    bgr = np.clip(cv2.cvtColor(res.astype(np.float32), cv2.COLOR_Lab2BGR), 0, 1)*255
    return bgr, dict(w=w, f=f, s=s, k=k, o=o), mean, npx

def measure(path, al):
    """Srednia Lab wyniku na TYCH SAMYCH maskach (alfy z wejscia, prog 0,9), co przy gradingu."""
    img = cv2.imread(path).astype(np.float32)
    lab = cv2.cvtColor(img/255, cv2.COLOR_BGR2Lab)
    w, f, s = al['w'], al['f'], al['s']
    r = {}
    for nm, a in (('sciany', w), ('podloga', f), ('sufit', s)):
        m, n = wmean(lab, a); r[nm] = [round(float(x), 2) for x in m]
    return r

if __name__ == '__main__':
    results = {}
    for key, c in CFG.items():
        n = c['n']; name = n+'_lokalny_v3'
        p_out, p_m, p_j = D+name+'.png', D+name+'_maska.png', D+name+'.meta.json'
        for p in (p_out, p_m, p_j): assert not os.path.exists(p), p
        img = cv2.imread(D+n+'.png')
        base = img.astype(np.float32); pa = np.zeros(img.shape[:2], np.float32)
        if c.get('patch'): base, pa = patch_third_rect(img, c['patch'], n)
        # bramki liczone na obrazie po zamalowaniu
        out, al, mean_in, npx = grade(base, c)
        cv2.imwrite(p_out, np.clip(out+0.5, 0, 255).astype(np.uint8))
        surf = (al['w']+al['f']+al['s']+al['k']) > 0.004
        tone = (al['o'] > 0.004) & ~surf
        sup = np.zeros(img.shape[:2], np.uint8)
        sup[tone] = 128; sup[surf | (pa > 0.004)] = 255
        cv2.imwrite(p_m, sup)
        a = img.astype(np.int16); b = cv2.imread(p_out).astype(np.int16)
        ch = (np.abs(a-b).sum(2) > 0)
        ys, xs = np.where(sup > 0)
        pr = pa > 0.004
        meta = {"klatka": name, "koszt_usd": 0, "generacja": False, "narzedzia": "opencv, numpy",
          "skrypt": D+"retusz_BV_wspolny_v3.py",
          "opis": "wspolny grading BV1-BV4 (te same parametry): sciany chlodny krem, podloga chlodny braz-szary, sufit neutralny; korytarz i reszta tylko lekki ton"
                  + ("; zamalowany trzeci prostokat (dwa jasniejsze prostokaty i jedna ramka zostaja)" if c.get('patch') else ""),
          "wejscie": D+n+'.png', "wejscie_sha256": sha(D+n+'.png'),
          "wyjscie": p_out, "wyjscie_sha256": sha(p_out), "maska": p_m, "maska_sha256": sha(p_m),
          "maska_kodowanie": "255 = powierzchnie (sciany, podloga, sufit, korytarz) i obszar zamalowania prostokata; 128 = reszta kadru z lekkim tonem (meble, drzwi, szyba, polka, pudla, walizka, ramki, lampa, listwy); 0 = bez zmian",
          "bbox_x0y0x1y1": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1],
          "piksele_maski_255": int((sup == 255).sum()), "piksele_maski_128": int((sup == 128).sum()),
          "piksele_poza_maska_0": int((sup == 0).sum()),
          "piksele_zmienione": int(ch.sum()), "zmienione_poza_maska": int((ch & (sup == 0)).sum()),
          "opis_pikseli_poza_maska": "maska 128 obejmuje cale dopelnienie powierzchni, wiec poza maska zostaja tylko piksele o zerowej zmianie (zaokraglenie 8 bit); zmienione_poza_maska powinno byc 0",
          "bbox_zamalowania_prostokata_x0y0x1y1": ([int(np.where(pr)[1].min()), int(np.where(pr)[0].min()), int(np.where(pr)[1].max())+1, int(np.where(pr)[0].max())+1] if pr.any() else None),
          "parametry_wspolne": P,
          "srednia_Lab_wejscie_po_zamalowaniu": {k2: [round(float(x), 2) for x in v] for k2, v in mean_in.items()},
          "piksele_powierzchni_pomiar": npx,
          "rozmiar": [int(a.shape[1]), int(a.shape[0])]}
        results[key] = (c, meta, p_j, al)
        print(name, meta['piksele_maski_255'], meta['piksele_maski_128'], meta['piksele_zmienione'], meta['zmienione_poza_maska'])
    # pomiar wynikow + macierz dE76
    meas = {k2: measure(D+c['n']+'_lokalny_v3.png', al) for k2, (c, m, pj, al) in results.items()}
    keys = list(meas)
    de = {}
    for s in ('sciany', 'podloga', 'sufit'):
        for i in range(4):
            for j in range(i+1, 4):
                de[f'{s} {keys[i]}-{keys[j]}'] = round(float(np.linalg.norm(np.array(meas[keys[i]][s])-np.array(meas[keys[j]][s]))), 2)
    for k2, (c, meta, pj, al) in results.items():
        meta["srednia_Lab_wynik"] = meas[k2]
        meta["dE76_miedzy_obrazami"] = de
        json.dump(meta, open(pj, 'w'), indent=2, ensure_ascii=False)
    for k2 in keys: print(k2, meas[k2])
    for k2, v in de.items(): print(k2, v)
    print('max dE', max(de.values()))
