#!/usr/bin/env python3
"""ECHO-316 BV3 v6: z ORYGINALU (nie z v5). Metoda v5 (grading v4 + korekta zacieków scian i luku swiatla), ale z poprawka podlogi.
PRZYCZYNA plam v5/v4: alfa podlogi w v3.masks ma bramke koloru sstep(B,4,8)*sstep(A,1,3); w cieniu w narozach (prawy przy drzwiach,
lewy dolny) oryginal ma B 1-7 i L 20-33, wiec alfa jest plamista (0-1) i grading dziala tylko na czesci pikseli -> kałuze.
POPRAWKA tylko dla BV3: w strefach naroznikow podloga = max(alfa v3, geometryczna maska ponizej dolnej krawedzi listwy przypodlogowej
(linie z pomiaru obrazu), bez bramki koloru; miekkie rozmycie), wykluczenia mebli/drzwi bez zmian. Korekta scian v5 nie dotyka tej maski
(wynik scian wraca do gradingu w obrebie podlogi). Meble nietknięte. 0 USD, opencv/numpy, bez generatora, bez nadpisywania plikow.
Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_BV3_v6.py"""
import cv2, numpy as np, json, os, sys, importlib.util
D = 'media/grafika_seedream/E01_sc9_sc10/'
s = importlib.util.spec_from_file_location('v5', D+'retusz_BV134_v5.py'); v5 = importlib.util.module_from_spec(s); s.loader.exec_module(v5)
v3, v4, sstep, sha = v5.v3, v5.v4, v5.sstep, v5.sha
K = 'BV3'; c = v3.CFG[K]; N = c['n']
# dolna krawedz listwy przypodlogowej (pomiar na obrazie), +5 px zapasu w dol; osobno lewy i prawy narozn
LEFT = [(0,1350),(350,1220),(660,1117),(660,1440),(0,1440)]
RIGHT = [(2195,1128),(2300,1141),(2400,1153),(2500,1168),(2560,1177),(2560,1440),(2195,1440)]
_masks0 = v3.masks
def masks6(lab, cfg):
    w, f, s_, k = _masks0(lab, cfg)
    sh = lab.shape; L = lab[..., 0]
    fex = cv2.dilate(v3.fmask(sh, cfg['fex']), np.ones((9, 9), np.uint8)).astype(np.float32)/255
    geo = np.maximum(v3.fmask(sh, [LEFT]), v3.fmask(sh, [RIGHT])).astype(np.float32)/255
    geo = cv2.GaussianBlur(geo, (0, 0), 1.5)*(1-fex)*(1-sstep(L, 80, 90))
    f2 = np.maximum(f, geo)
    w2 = w*(1-geo)
    tot = w2+f2+s_+k; sc = np.where(tot > 1, 1/np.maximum(tot, 1e-6), 1)
    return w2*sc, f2*sc, s_*sc, k*sc
def prep():
    v3.masks = masks6
    try:
        img = cv2.imread(D+N+'.png'); base = img.astype(np.float32)
        m4 = json.load(open(D+N+'_lokalny_v4.meta.json')); tg = m4['cel_kalibracji_Lab']; target = (tg['sciany'], tg['podloga'])
        out, al, mean_in, npx, sun, pre_cal = v4.run_grade(base, c, K, target)
        out2, wa, zm = v5.wall_fix(out, al, c, cv2.cvtColor(base.clip(0, 255)/255, cv2.COLOR_BGR2Lab), v5.V5[K])
    finally:
        v3.masks = _masks0
    fl = (cv2.GaussianBlur(al['f'], (0, 0), 2) > 0.02).astype(np.float32)
    fl = cv2.GaussianBlur(cv2.dilate(fl, np.ones((5, 5), np.uint8)), (0, 0), 2)[..., None]
    out2 = out2*(1-fl) + out*fl      # w obrebie podlogi: tylko grading, bez korekty scian
    wa = wa*(1-fl[..., 0])
    return img, out, out2, al, wa, zm, target
def labp(img): return cv2.cvtColor(img.astype(np.float32)/255, cv2.COLOR_BGR2Lab)
# prostokaty pomiarowe (bez masek; czysta sciana / podloga) - zestawy A/B/C z v4 + narozniki podlogi
WALL = v4.PATCH[K]['w']+v4.PATCHB[K]['w']+v4.PATCHC[K]['w']
FLOOR = v4.PATCH[K]['f']+v4.PATCHB[K]['f']+v4.PATCHC[K]['f']
CORN = {"podloga_prawy_naroznik_1": (2300,1200,2540,1260), "podloga_prawy_naroznik_2": (2250,1280,2540,1360), "podloga_prawy_naroznik_3": (2330,1170,2520,1215),
        "podloga_lewy_dol_1": (20,1370,300,1432), "podloga_lewy_dol_2": (60,1340,200,1380)}
def rm(lab, r): x0, y0, x1, y1 = r; return np.median(lab[y0:y1, x0:x1].reshape(-1, 3), 0)
if __name__ == '__main__':
    img, out, out2, al, wa, zm, target = prep()
    OUT = D+N+'_lokalny_v6'; p_out, p_m, p_j = OUT+'.png', OUT+'_maska.png', OUT+'.meta.json'
    for p in (p_out, p_m, p_j): assert not os.path.exists(p), p
    res = np.clip(out2+0.5, 0, 255).astype(np.uint8); cv2.imwrite(p_out, res)
    surf = (al['w']+al['f']+al['s']+al['k']) > 0.004; tone = (al['o'] > 0.004) & ~surf
    sup = np.zeros(img.shape[:2], np.uint8); sup[tone] = 128; sup[surf | (wa > 0.004)] = 255
    cv2.imwrite(p_m, sup)
    a = img.astype(np.int16); b = res.astype(np.int16); ch = (np.abs(a-b).sum(2) > 0); ys, xs = np.where(sup > 0)
    lab6 = labp(res); refs = {k: labp(cv2.imread(D+v3.CFG[k]['n']+'_lokalny_v5.png')) for k in ('BV1', 'BV2', 'BV4')}
    refs['BV3v5'] = labp(cv2.imread(D+N+'_lokalny_v5.png')); refs['BV3v4'] = labp(cv2.imread(D+N+'_lokalny_v4.png'))
    def med_set(lab, key, t):
        PT = {'w': v4.PATCH, 'f': v4.PATCH}
        return [np.median([rm(lab, r) for r in (v4.PATCH[key][t], )][0:1], 0)]
    de = {}
    # sciany: mediana zestawow A/B/C; podloga: srednia czystych (oswietlonych) probek - BV3 bez 2 probek w cieniu biurka (A: 640,1330 i 1260,1230)
    fl3 = [r for r in FLOOR if r not in ((640,1330,780,1420), (1260,1230,1500,1330))]
    for rk in ('BV1', 'BV2', 'BV4'):
        vals = []
        for S in (v4.PATCH, v4.PATCHB, v4.PATCHC):
            m3 = np.mean([rm(lab6, r) for r in S[K]['w']], 0); mr = np.mean([rm(refs[rk], r) for r in S[rk]['w']], 0)
            vals.append(float(np.linalg.norm(m3-mr)))
        de[f'sciany BV3v6-{rk}v5 (mediana zestawow A/B/C)'] = round(float(np.median(vals)), 2)
        m3 = np.mean([rm(lab6, r) for r in fl3], 0); mr = np.mean([rm(refs[rk], r) for S in (v4.PATCH, v4.PATCHB, v4.PATCHC) for r in S[rk]['f']], 0)
        de[f'podloga BV3v6-{rk}v5 (srednia czystych probek, bez cienia biurka)'] = round(float(np.linalg.norm(m3-mr)), 2)
    # naroznik: a*b* i pelny Lab wzgledem czystej (swietlonej) podlogi BV3 oraz wzgledem v5 / oryginalu; plus jednorodnosc (odch. std L,b w rogu)
    ref_floor = np.mean([rm(lab6, r) for r in v4.PATCH[K]['f']], 0)
    corners = {}
    for n_, r in CORN.items():
        x0, y0, x1, y1 = r; seg = lab6[y0:y1, x0:x1].reshape(-1, 3)
        m6 = rm(lab6, r); m5 = rm(refs['BV3v5'], r); m0 = rm(labp(img), r)
        corners[n_] = {"Lab_v6": [round(float(x), 1) for x in m6], "Lab_v5": [round(float(x), 1) for x in m5], "Lab_oryginal": [round(float(x), 1) for x in m0],
                       "std_Lab_v6": [round(float(x), 2) for x in seg.std(0)], "std_Lab_v5": [round(float(x), 2) for x in refs['BV3v5'][y0:y1, x0:x1].reshape(-1, 3).std(0)],
                       "dE76_v6_vs_oryginal_(mapowanie cienia: roznica L)": round(float(np.linalg.norm(m6-m0)), 2),
                       "dab_v6_vs_czysta_podloga_BV3": round(float(np.hypot(m6[1]-ref_floor[1], m6[2]-ref_floor[2])), 2)}
    # ten sam naroznik w BV1/BV4 v5 (cien porownawczy): ΔE a*b* v6 naroznik vs mediana a*b* czystej podlogi BV1/BV2/BV4 v5
    refab = np.mean([np.mean([rm(refs[k], r) for r in v4.PATCH[k]['f']], 0) for k in ('BV1', 'BV2', 'BV4')], 0)
    refLab = np.mean([np.mean([rm(refs[k], r) for S in (v4.PATCH, v4.PATCHB, v4.PATCHC) for r in S[k]['f']], 0) for k in ('BV1', 'BV2', 'BV4')], 0)
    for n_ in corners: corners[n_]["dE76_Lab_v6_vs_podloga_BV1_2_4_v5"] = round(float(np.linalg.norm(np.array(corners[n_]["Lab_v6"])-refLab)), 2)
    for n_ in corners: corners[n_]["dab_v6_vs_podloga_BV1_2_4_v5"] = round(float(np.hypot(corners[n_]["Lab_v6"][1]-refab[1], corners[n_]["Lab_v6"][2]-refab[2])), 2)
    fm = np.maximum.reduce([v3.fmask(img.shape, v5.V5[K]['extra']+[v5.V5[K]['door']]+c['obj']+[c['glass'][0]])]) > 0
    meta = {"klatka": N+'_lokalny_v6', "koszt_usd": 0, "generacja": False, "narzedzia": "opencv, numpy",
      "skrypt": D+"retusz_BV3_v6.py", "pipeline_bazowy": D+"retusz_BV134_v5.py",
      "opis": "z oryginalu (nie z v5): metoda v5 (zacieki scian, luk swiatla) + poprawka podlogi: alfa podlogi w narozach bez bramki koloru B/A (przyczyna plam: plamista alfa w cieniu), w obrebie podlogi tylko grading",
      "wejscie": D+N+'.png', "wejscie_sha256": sha(D+N+'.png'), "wyjscie": p_out, "wyjscie_sha256": sha(p_out), "maska": p_m, "maska_sha256": sha(p_m),
      "maska_kodowanie": "255 = powierzchnie i korekta scian; 128 = reszta kadru z lekkim tonem; 0 = bez zmian",
      "bbox_x0y0x1y1": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1],
      "piksele_maski_255": int((sup == 255).sum()), "piksele_maski_128": int((sup == 128).sum()), "piksele_poza_maska_0": int((sup == 0).sum()),
      "piksele_zmienione": int(ch.sum()), "zmienione_poza_maska": int((ch & (sup == 0)).sum()),
      "geometria_naroznikow_podlogi": {"lewy": LEFT, "prawy": RIGHT}, "cel_kalibracji_Lab": target,
      "dE76_mediana_zestawow_ABC": de, "naroznik_podlogi_pomiar": corners,
      "srednia_zmiana_v6_wzgledem_v4_w_wykluczeniach_mebli_drzwi_ramek": round(float(np.abs(b[fm]-cv2.imread(D+N+'_lokalny_v4.png').astype(np.int16)[fm]).mean()), 3),
      "rozmiar": [2560, 1440]}
    json.dump(meta, open(p_j, 'w'), indent=2, ensure_ascii=False)
    print(json.dumps(de, ensure_ascii=False)); print(json.dumps(corners, ensure_ascii=False, indent=1)); print('poza maska', meta['zmienione_poza_maska'], 'meble', meta['srednia_zmiana_v6_wzgledem_v4_w_wykluczeniach_mebli_drzwi_ramek'])
