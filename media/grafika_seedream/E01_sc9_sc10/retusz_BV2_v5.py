#!/usr/bin/env python3
"""ECHO-316 BV2 v5: z ORYGINALU BV2 r1 (nie z v4). Pipeline v4 (grading, kalibracja do celu v4 z meta) + lokalna,
miekka korekta scian: (1) zacieki w narozach (ciemne, odbarwione plamy) - podniesienie L i b* ku lokalnemu tlu
scian, tylko tam gdzie deficyt; (2) luk po plamie swiatla - splaszczenie niskich czestotliwosci L tylnej sciany
miekka maska (nie prostokatna). Podloga, meble, sufit bez zmian wzgledem v4. 0 USD, opencv/numpy.
Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_BV2_v5.py"""
import cv2, numpy as np, json, os, sys, importlib.util
D = 'media/grafika_seedream/E01_sc9_sc10/'
def load(n, f):
    s = importlib.util.spec_from_file_location(n, D+f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
v4 = load('v4', 'retusz_BV_wspolny_v4.py'); v3 = v4.v3
sstep, sha, blurn = v4.sstep, v4.sha, v4.blurn
N = 'E01_SC10_BV2_gabinet_Very_w_trakcie_r1'
OUT = D+N+'_lokalny_v5'
PAR = {"zacieki": {"zamkniecie": 121, "sigma_tlo": 70, "sila_L": 0.95, "sila_b": 0.95, "tekstura": 0.5, "prog_L": [2.0, 6.0], "rozmycie_maski": 10},
       "luk": {"sigma_niski": 9, "sigma_tlo": 140, "sila": 0.95, "sila_b": 0.9, "rozmycie_maski": 40}}
SCIANY_X = [(0, 650), (650, 1775), (1775, 2560)]  # lewa, tylna, prawa sciana (x w pelnej rozdzielczosci)
ZONY = [(540,150,840,340), (1660,190,1800,520), (1770,110,1930,420), (640,190,720,720), (640,690,840,940), (2380,1120,2560,1440)]  # narozniki z zaciekami (x0,y0,x1,y1)
EXTRA = [[(1100,640),(1380,640),(1380,830),(1100,830)], [(640,905),(1125,905),(1125,968),(640,968)],
         [(1830,985),(1995,1085),(1995,1150),(1830,1060)], [(2280,1280),(2545,1385),(2545,1440),(2290,1440)],
         [(520,355),(615,355),(615,495),(520,495)], [(1945,150),(2065,150),(2065,1200),(1945,1200)]]  # ramka obrazka, ościeżnica drzwi
DOOR = [(2180,190),(2330,110),(2350,330),(2345,1330),(2260,1420),(2135,1230),(2130,330)]  # skrzydlo drzwi BV2 (do wykluczenia)

def wall_fix(out_bgr, al, c, img_lab):
    """img_lab: Lab ORYGINALU (do wykrycia obszaru scian z zaciekami, ktore odpadaja z bramki koloru gradingu)."""
    lab = cv2.cvtColor(out_bgr.astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    L, A, B = [lab[..., i].copy() for i in range(3)]
    sh = lab.shape; z = PAR['zacieki']
    strict = (al['w'] > 0.5).astype(np.float32)
    ds = lambda ps, k: cv2.dilate(v3.fmask(sh, ps), np.ones((k, k), np.uint8)).astype(np.float32)/255 if ps else np.zeros(sh[:2], np.float32)
    ex = np.maximum.reduce([ds(c['shelf'], 15), ds(c['obj'], 15), ds(c['glass'], 15), ds(c['fex'], 15),
                            v3.fmask(sh, [c['ceil']]).astype(np.float32)/255, v3.fmask(sh, [c['corr']]).astype(np.float32)/255,
                            v3.fmask(sh, [c['floor']]).astype(np.float32)/255, ds(DOOR, 25), ds(EXTRA, 9)])
    Lo, Ao, Bo = img_lab[..., 0], img_lab[..., 1], img_lab[..., 2]
    gate = sstep(Lo, 8, 16)*(1-sstep(np.hypot(Ao-1.0, Bo-8.0), 9, 14))   # nie drewno/rama (b* wysokie, L niskie)
    K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (z['zamkniecie'], z['zamkniecie']))
    ext = cv2.morphologyEx(strict.astype(np.uint8), cv2.MORPH_CLOSE, K).astype(np.float32)
    zone = np.zeros(sh[:2], np.float32)
    for x0, y0, x1, y1 in ZONY: zone[y0:y1, x0:x1] = 1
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
    for x0, x1 in SCIANY_X:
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

def main(write=True):
    c = v3.CFG['BV2']
    img = cv2.imread(D+N+'.png')
    base, pa = v3.patch_third_rect(img, c['patch'], N)
    m4 = json.load(open(D+N+'_lokalny_v4.meta.json'))
    tg = m4['cel_kalibracji_Lab']; target = (tg['sciany'], tg['podloga'])
    out, al, mean_in, npx, sun, pre_cal = v4.run_grade(base, c, 'BV2', target)
    out2, wa, zm = wall_fix(out, al, c, cv2.cvtColor(base.astype(np.float32).clip(0,255)/255, cv2.COLOR_BGR2Lab))
    return img, pa, out, out2, al, wa, zm, target

if __name__ == '__main__':
    img, pa, out, out2, al, wa, zm, target = main()
    p_out, p_m, p_j = OUT+'.png', OUT+'_maska.png', OUT+'.meta.json'
    if '--probe' in sys.argv:
        cv2.imwrite(os.environ.get('PROBE', '/tmp/probe.png'), np.clip(out2+0.5, 0, 255).astype(np.uint8)); sys.exit(0)
    for p in (p_out, p_m, p_j): assert not os.path.exists(p), p
    res = np.clip(out2+0.5, 0, 255).astype(np.uint8)
    cv2.imwrite(p_out, res)
    surf = (al['w']+al['f']+al['s']+al['k']) > 0.004
    tone = (al['o'] > 0.004) & ~surf
    sup = np.zeros(img.shape[:2], np.uint8); sup[tone] = 128; sup[surf | (pa > 0.004)] = 255
    cv2.imwrite(p_m, sup)
    a = img.astype(np.int16); b = cv2.imread(p_out).astype(np.int16)
    ch = (np.abs(a-b).sum(2) > 0)
    ys, xs = np.where(sup > 0)
    # dE76 wzgledem BV1/BV3/BV4 v4 (te same stale probki co w v4)
    def lab_of(p): return cv2.cvtColor(cv2.imread(p).astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    ref = {k: v3.CFG[k]['n']+'_lokalny_v4.png' for k in ('BV1', 'BV3', 'BV4')}
    ref_al = {}
    for k in ref:
        cc = v3.CFG[k]; im = cv2.imread(D+cc['n']+'.png'); bs = im.astype(np.float32)
        if cc.get('patch'): bs, _ = v3.patch_third_rect(im, cc['patch'], cc['n'])
        ref_al[k] = v4.run_grade(bs, cc, k, target)[1]  # alfy powierzchni (grading v4 nie zmienia geometrii masek)
    me = {}; de = {}
    labs = lab_of(p_out)
    for setn, PT in (('A', v4.PATCH), ('B', v4.PATCHB), ('C_weryf', v4.PATCHC)):
        for si, nm in ((0, 'sciany'), (1, 'podloga')):
            t = 'w' if si == 0 else 'f'
            mine = np.nanmean(v4.pmean(labs, al[t], PT['BV2'][t]), 0)
            me[f'{nm} {setn}'] = [round(float(x), 2) for x in mine]
            for k in ref:
                r = np.nanmean(v4.pmean(lab_of(D+ref[k]), ref_al[k][t], PT[k][t]), 0)
                de[f'{nm} {setn} BV2v5-{k}v4'] = round(float(np.linalg.norm(mine-r)), 2)
    meta = {"klatka": N+'_lokalny_v5', "koszt_usd": 0, "generacja": False, "narzedzia": "opencv, numpy",
      "skrypt": D+"retusz_BV2_v5.py", "pipeline_bazowy": D+"retusz_BV_wspolny_v4.py",
      "opis": "BV2 v5 z oryginalu: grading v4 (cel Lab z meta v4) + lokalna miekka korekta scian: zacieki w narozach (podniesienie L i b* ku tlu, maska z deficytu L) i splaszczenie luku po plamie swiatla (niskie czestotliwosci L, miekka maska). Zamalowany 3. prostokat jak w v4. Meble bez zmian.",
      "wejscie": D+N+'.png', "wejscie_sha256": sha(D+N+'.png'),
      "wyjscie": p_out, "wyjscie_sha256": sha(p_out), "maska": p_m, "maska_sha256": sha(p_m),
      "maska_kodowanie": "255 = powierzchnie i obszar zamalowania; 128 = reszta kadru z lekkim tonem; 0 = bez zmian",
      "bbox_x0y0x1y1": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1],
      "piksele_maski_255": int((sup == 255).sum()), "piksele_maski_128": int((sup == 128).sum()),
      "piksele_poza_maska_0": int((sup == 0).sum()), "piksele_zmienione": int(ch.sum()),
      "zmienione_poza_maska": int((ch & (sup == 0)).sum()),
      "korekta_scian_piksele_alfa_gt_0_2": int((zm > 0.2).sum()),
      "parametry_v5": PAR, "cel_kalibracji_Lab": target,
      "srednia_Lab_probek_BV2_v5": me, "dE76_BV2v5_vs_BV1_BV3_BV4_v4": de,
      "dE76_max": max(de.values()), "rozmiar": [2560, 1440]}
    json.dump(meta, open(p_j, 'w'), indent=2, ensure_ascii=False)
    print(json.dumps(de, indent=0)); print('max', meta['dE76_max'], 'poza maska', meta['zmienione_poza_maska'])
