#!/usr/bin/env python3
"""ECHO-316 BV1/BV3/BV4 v5: z ORYGINALOW (BV1 r2, BV3 r2, BV4 r2; BV4 z zamalowanym 3. prostokatem jak v4) - nie z v4.
Ta sama metoda co retusz_BV2_v5.py (grading v4 z celem Lab z meta v4 + lokalna miekka korekta scian: zacieki w narozach
podniesione ku tlu czystej sciany, luk po plamie swiatla splaszczony osobno na kazdej scianie), z dopasowaniem do kazdego
obrazu (strefy zaciekow, wykluczenia, podzial scian). Dodatkowa bramka L>21 wyklucza listwy i boazerie. Meble, drzwi, ramki,
podloga i sufit bez zmian wzgledem v4. 0 USD, opencv/numpy, bez generatora, bez zapisu nad istniejacymi plikami.
Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_BV134_v5.py [BV1 BV3 BV4]"""
import cv2, numpy as np, json, os, sys, importlib.util
D = 'media/grafika_seedream/E01_sc9_sc10/'
def load(n, f):
    s = importlib.util.spec_from_file_location(n, D+f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
v4 = load('v4', 'retusz_BV_wspolny_v4.py'); v3 = v4.v3
sstep, sha, blurn = v4.sstep, v4.sha, v4.blurn
PAR = {"zacieki": {"zamkniecie": 121, "sigma_tlo": 70, "sila_L": 0.95, "sila_b": 0.95, "tekstura": 0.5, "prog_L": [2.0, 6.0], "rozmycie_maski": 10},
       "luk": {"sigma_niski": 9, "sigma_tlo": 140, "sila": 0.95, "sila_b": 0.9, "rozmycie_maski": 40}, "bramka_L_min": [21, 26], "bramka_L_pas": [32, 38]}
R = lambda x0, y0, x1, y1: [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
BV2_ZONY = [(540,150,840,340), (1660,190,1800,520), (1770,110,1930,420), (640,190,720,720), (640,690,840,940), (2380,1120,2560,1440)]
BV2_EXTRA = [[(1100,640),(1380,640),(1380,830),(1100,830)], [(640,905),(1125,905),(1125,968),(640,968)],
         [(1830,985),(1995,1085),(1995,1150),(1830,1060)], [(2280,1280),(2545,1385),(2545,1440),(2290,1440)],
         [(1945,150),(2065,150),(2065,1200),(1945,1200)]]
DOOR12 = [(2180,190),(2330,110),(2350,330),(2345,1330),(2260,1420),(2135,1230),(2130,330)]
V5 = {
 'BV1': dict(pas_listwy=(8, 70), scx=[(0,650),(650,1775),(1775,2560)], door=DOOR12,
   zony=BV2_ZONY+[(0,0,300,130)],
   extra=BV2_EXTRA+[R(260,260,395,450), R(408,268,515,482), R(520,360,606,500)]),
 'BV3': dict(pas_listwy=(8, 70), scx=[(0,1120),(1120,2560)],
   door=[(1896,290),(2236,260),(2224,1170),(1896,1080)],
   zony=[(0,0,130,130),(200,150,420,320),(990,150,1640,500),(1960,80,2560,520),(2440,680,2560,860),(2250,650,2560,1180),(0,900,700,1300)],
   extra=[R(1585,265,1660,1100), R(1585,265,1965,335), R(1520,600,1570,680), R(830,700,900,790), R(2200,300,2290,1120)]),
 'BV4': dict(pas_listwy=(26, 70), scx=[(0,880),(880,2000),(2000,2560)],
   door=[(2125,265),(2350,185),(2360,530),(2290,1410),(2040,1410),(2030,1180)],
   zony=[(0,0,540,330),(780,150,900,500),(880,150,1250,420),(780,620,1060,940),(1700,140,2010,380),(1900,300,2030,680),(1990,0,2150,480),(2380,0,2560,200),(2250,1100,2560,1440)],
   extra=[R(1240,665,1475,840), R(665,370,810,525), R(270,270,400,400), R(420,255,530,410), R(2040,620,2100,730)]),
}

def wall_fix(out_bgr, al, c, img_lab, g):
    """img_lab: Lab ORYGINALU (do wykrycia obszaru scian z zaciekami, ktore odpadaja z bramki koloru gradingu)."""
    lab = cv2.cvtColor(out_bgr.astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    L, A, B = [lab[..., i].copy() for i in range(3)]
    sh = lab.shape; z = PAR['zacieki']
    strict = (al['w'] > 0.5).astype(np.float32)
    ds = lambda ps, k: cv2.dilate(v3.fmask(sh, ps), np.ones((k, k), np.uint8)).astype(np.float32)/255 if ps else np.zeros(sh[:2], np.float32)
    ex = np.maximum.reduce([ds(c['shelf'], 15), ds(c['obj'], 15), ds(c['glass'], 15), ds(c['fex'], 15),
                            v3.fmask(sh, [c['ceil']]).astype(np.float32)/255, v3.fmask(sh, [c['corr']]).astype(np.float32)/255,
                            v3.fmask(sh, [c['floor']]).astype(np.float32)/255, ds(g['door'], 25), ds(g['extra'], 9)])
    Lo, Ao, Bo = img_lab[..., 0], img_lab[..., 1], img_lab[..., 2]
    gate = sstep(Lo, *PAR['bramka_L_min'])*(1-sstep(np.hypot(Ao-1.0, Bo-8.0), 9, 14))   # nie drewno/rama (b* wysokie, L niskie)
    # listwy przysufitowe i przypodlogowe (L 15-29): w pasie przy suficie/podlodze bramka L wyzsza, poza pasem nizsza (ciemne zacieki w narozach)
    tb, bb = g['pas_listwy']
    sh2 = lab.shape[:2]
    band = np.maximum(cv2.dilate(v3.fmask(sh2, [c['ceil']]), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*tb+1, 2*tb+1))),
                      cv2.dilate(v3.fmask(sh2, [c['floor']]), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*bb+1, 2*bb+1)))).astype(np.float32)/255
    band = cv2.GaussianBlur(band, (0, 0), 2)
    g_lo = sstep(Lo, *PAR['bramka_L_min']); g_hi = sstep(Lo, *PAR['bramka_L_pas'])
    gate = (g_lo*(1-band) + g_hi*band)*(1-sstep(np.hypot(Ao-1.0, Bo-8.0), 9, 14))
    gate = gate*(1-cv2.dilate((Lo < PAR['bramka_L_min'][0]).astype(np.float32), np.ones((5, 5), np.uint8)))
    gate = np.maximum(gate, cv2.morphologyEx((gate > 0.5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((17, 17), np.uint8)).astype(np.float32))  # male wyspy (<17 px) w zaciekach
    K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (z['zamkniecie'], z['zamkniecie']))
    ext = cv2.morphologyEx(strict.astype(np.uint8), cv2.MORPH_CLOSE, K).astype(np.float32)
    zone = np.zeros(sh[:2], np.float32)
    for x0, y0, x1, y1 in g['zony']: zone[y0:y1, x0:x1] = 1
    ext = np.maximum(strict, np.maximum(ext, zone)*gate)*(1-ex)
    ext = (cv2.GaussianBlur(ext, (0, 0), 2) > 0.5).astype(np.float32)
    core = cv2.erode(ext, np.ones((7, 7), np.uint8))
    hole = np.clip(ext-strict, 0, 1)
    hole = cv2.dilate(hole, np.ones((9, 9), np.uint8))*ext
    # tlo scian z czystych pikseli (normalizowany blur wypelnia dziury)
    sg = cv2.erode(strict, np.ones((5, 5), np.uint8))
    bgL, bgA, bgB = [blurn(x, sg, z['sigma_tlo']) for x in (L, A, B)]
    Ll = blurn(L, core, 5)
    # maska: dziury (zacieki) + deficyt L wzgledem tla, miekka
    defi = np.clip(bgL-Ll, 0, None)
    m = np.maximum(hole, sstep(defi, *z['prog_L']))*ext
    m = np.clip(cv2.GaussianBlur(m, (0, 0), z['rozmycie_maski'])*1.6, 0, 1)*cv2.GaussianBlur(ext, (0, 0), 8)
    tex = L-Ll
    L = L + m*z['sila_L']*((bgL+z['tekstura']*tex)-L)
    A = A + m*z['sila_b']*(bgA-A)
    B = B + m*z['sila_b']*(bgB-B)
    # luk po plamie swiatla: splaszczenie niskich czestotliwosci L i b* na scianach, miekka maska
    k = PAR['luk']
    # osobno dla kazdej sciany (lewa, tylna, prawa), by blur nie mieszal ich jasnosci
    for x0, x1 in g['scx']:
        reg = np.zeros(sh[:2], np.float32); reg[:, x0:x1] = 1
        cr = core*reg
        mm = cv2.GaussianBlur(cr, (0, 0), k['rozmycie_maski'])
        for X, sil in ((L, k['sila']), (B, k['sila_b']), (A, k['sila_b'])):
            Xn = blurn(X, cr, k['sigma_niski']); Xb = blurn(X, cr, k['sigma_tlo'])
            X -= sil*np.clip(mm*1.5, 0, 1)*(Xn-Xb)*cr
    lab2 = np.dstack([L, A, B]).astype(np.float32)
    wa = cv2.GaussianBlur(core, (0, 0), 3)[..., None]
    lab_f = lab*(1-wa) + lab2*wa
    if os.environ.get('DBG'): cv2.imwrite(os.environ['DBG'], np.dstack([ext*255, m*255, strict*255]).astype(np.uint8)[::2, ::2])
    return np.clip(cv2.cvtColor(lab_f.astype(np.float32), cv2.COLOR_Lab2BGR), 0, 1)*255, wa[..., 0], m


def prep(k):
    c = v3.CFG[k]; N = c['n']
    img = cv2.imread(D+N+'.png')
    base, pa = (v3.patch_third_rect(img, c['patch'], N) if c.get('patch') else (img.astype(np.float32), np.zeros(img.shape[:2], np.float32)))
    m4 = json.load(open(D+N+'_lokalny_v4.meta.json'))
    tg = m4['cel_kalibracji_Lab']; target = (tg['sciany'], tg['podloga'])
    out, al, mean_in, npx, sun, pre_cal = v4.run_grade(base, c, k, target)
    out2, wa, zm = wall_fix(out, al, c, cv2.cvtColor(base.astype(np.float32).clip(0,255)/255, cv2.COLOR_BGR2Lab), V5[k])
    return N, img, pa, out, out2, al, wa, zm, target

def lab_of(p): return cv2.cvtColor(cv2.imread(p).astype(np.float32)/255, cv2.COLOR_BGR2Lab)

if __name__ == '__main__':
    keys = [a for a in sys.argv[1:] if a in V5] or list(V5)
    if '--probe' in sys.argv:
        for k in keys:
            r = prep(k); cv2.imwrite(os.environ.get('PROBE_DIR', '/tmp')+'/probe_%s.png' % k, np.clip(r[4]+0.5, 0, 255).astype(np.uint8))
        sys.exit(0)
    R_ = {k: prep(k) for k in keys}
    outs = {}
    for k, (N, img, pa, out, out2, al, wa, zm, target) in R_.items():
        OUT = D+N+'_lokalny_v5'
        p_out, p_m, p_j = OUT+'.png', OUT+'_maska.png', OUT+'.meta.json'
        for p in (p_out, p_m, p_j): assert not os.path.exists(p), p
        res = np.clip(out2+0.5, 0, 255).astype(np.uint8)
        cv2.imwrite(p_out, res)
        surf = (al['w']+al['f']+al['s']+al['k']) > 0.004
        tone = (al['o'] > 0.004) & ~surf
        sup = np.zeros(img.shape[:2], np.uint8); sup[tone] = 128; sup[surf | (pa > 0.004) | (wa > 0.004)] = 255
        cv2.imwrite(p_m, sup)
        outs[k] = (p_out, p_m, p_j, sup)
    # dE76: sciany i podloga, mediana srednich probek A/B/C, BV1/BV3/BV4 v5 + BV2 v5 (istniejacy plik) i v4
    allp = {k: (outs[k][0], R_[k][5]) for k in R_}
    for k in ('BV1', 'BV2', 'BV3', 'BV4'):
        if k not in allp:
            c = v3.CFG[k]; im = cv2.imread(D+c['n']+'.png'); bs = im.astype(np.float32)
            if c.get('patch'): bs, _ = v3.patch_third_rect(im, c['patch'], c['n'])
            m4 = json.load(open(D+c['n']+'_lokalny_v4.meta.json')); tg = m4['cel_kalibracji_Lab']
            allp[k] = (D+c['n']+('_lokalny_v5.png' if k == 'BV2' else '_lokalny_v4.png'), v4.run_grade(bs, c, k, (tg['sciany'], tg['podloga']))[1])
    labs = {k: lab_of(v[0]) for k, v in allp.items()}
    means = {}
    for setn, PT in (('A', v4.PATCH), ('B', v4.PATCHB), ('C', v4.PATCHC)):
        for t, nm in (('w', 'sciany'), ('f', 'podloga')):
            for k in allp: means[(nm, setn, k)] = np.nanmean(v4.pmean(labs[k], allp[k][1][t], PT[k][t]), 0)
    for k, (N, img, pa, out, out2, al, wa, zm, target) in R_.items():
        p_out, p_m, p_j, sup = outs[k]
        a = img.astype(np.int16); b = cv2.imread(p_out).astype(np.int16)
        ch = (np.abs(a-b).sum(2) > 0); ys, xs = np.where(sup > 0); pr = pa > 0.004
        de = {}; me = {}
        for (nm, setn, kk), v in means.items():
            if kk == k: me[f'{nm} {setn}'] = [round(float(x), 2) for x in v]
            elif kk != k: de[f'{nm} {setn} {k}v5-{kk}{"v5" if (kk == "BV2" or kk in R_) else "v4"}'] = round(float(np.linalg.norm(means[(nm, setn, k)]-v)), 2)
        de_med = {}
        for nm in ('sciany', 'podloga'):
            for kk in allp:
                if kk == k: continue
                de_med[f'{nm} {k}v5-{kk}'] = round(float(np.median([np.linalg.norm(means[(nm, s, k)]-means[(nm, s, kk)]) for s in 'ABC'])), 2)
        v4img = cv2.imread(D+N+'_lokalny_v4.png').astype(np.int16)
        meta = {"klatka": N+'_lokalny_v5', "koszt_usd": 0, "generacja": False, "narzedzia": "opencv, numpy",
          "skrypt": D+"retusz_BV134_v5.py", "pipeline_bazowy": D+"retusz_BV_wspolny_v4.py", "metoda_wzorcowa": D+"retusz_BV2_v5.py",
          "opis": "z oryginalu (nie z v4): grading v4 (cel Lab z meta v4) + lokalna miekka korekta scian: zacieki w narozach podniesione ku tlu czystej sciany, luk po plamie swiatla splaszczony osobno na kazdej scianie."
                  + (" Zamalowany 3. prostokat jak w v4." if v3.CFG[k].get('patch') else ""),
          "wejscie": D+N+'.png', "wejscie_sha256": sha(D+N+'.png'),
          "wyjscie": p_out, "wyjscie_sha256": sha(p_out), "maska": p_m, "maska_sha256": sha(p_m),
          "maska_kodowanie": "255 = powierzchnie, obszar zamalowania i korekty scian; 128 = reszta kadru z lekkim tonem; 0 = bez zmian",
          "bbox_x0y0x1y1": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1],
          "piksele_maski_255": int((sup == 255).sum()), "piksele_maski_128": int((sup == 128).sum()),
          "piksele_poza_maska_0": int((sup == 0).sum()), "piksele_zmienione": int(ch.sum()),
          "zmienione_poza_maska": int((ch & (sup == 0)).sum()),
          "korekta_scian_piksele_alfa_gt_0_2": int((zm > 0.2).sum()),
          "srednia_zmiana_v5_wzgledem_v4_w_wykluczeniach_mebli_drzwi_ramek": None,
          "parametry_v5": PAR, "geometria_v5": {kk: V5[k][kk] for kk in V5[k]}, "cel_kalibracji_Lab": target,
          "srednia_Lab_probek_v5": me, "dE76_wszystkie_probki": de, "dE76_mediana_ABC_vs_pozostale": de_med,
          "dE76_max_mediana": max(de_med.values()), "rozmiar": [2560, 1440]}
        c = v3.CFG[k]
        fm = np.maximum.reduce([v3.fmask(img.shape, [p]) for p in ([c['floor']] if False else []) ] + [v3.fmask(img.shape, V5[k]['extra']+[V5[k]['door']]+c['shelf']+c['obj']+[c['glass'][0]])]) > 0
        meta["srednia_zmiana_v5_wzgledem_v4_w_wykluczeniach_mebli_drzwi_ramek"] = round(float(np.abs(b[fm]-v4img[fm]).mean()), 3)
        json.dump(meta, open(p_j, 'w'), indent=2, ensure_ascii=False)
        print(k, json.dumps(de_med), 'poza maska', meta['zmienione_poza_maska'], 'meble', meta["srednia_zmiana_v5_wzgledem_v4_w_wykluczeniach_mebli_drzwi_ramek"])
