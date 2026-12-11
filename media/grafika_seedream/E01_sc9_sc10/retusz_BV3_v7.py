#!/usr/bin/env python3
"""ECHO-316 BV3 v7 (retusz lokalny 0 USD, opencv/numpy, bez generatora, bez nadpisywania). Z ORYGINALU, pipeline v6 (grading v4 + korekta
zacieków scian i luku swiatla) z poprawiona maska podlogi.
PRZYCZYNA plam/szwow v6 (i zaciekow v4): alfa podlogi miala bramke koloru (b*,a*) -> w cieniu plamista (pod biurkiem, w rogach); v6 lataal tylko rogi
(geometria + bramka dla reszty), wiec brzeg lat dawal szew przy stopie drzwi i postrzepiony brzeg pod biurkiem.
POPRAWKA v7: alfa podlogi = CALY wielokat podlogi (FLOOR3) bez bramki koloru, z wylaczeniem (a) listwy przypodlogowej (geometria dolnej krawedzi),
(b) mebli: biurko (wykluczenie zmniejszone o 12 px i rozmyte), pudlo, skrzydlo drzwi (wlasny wielokat tuz przy skrzydle, rozmycie 3 px).
Dzieki temu grading podlogi jest gladki takze w cieniu (brak progow), a brzegi wykluczen leza na krawedziach mebli, nie na podlodze.
Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_BV3_v7.py"""
import cv2, numpy as np, json, os, importlib.util
D = 'media/grafika_seedream/E01_sc9_sc10/'
s = importlib.util.spec_from_file_location('v6', D+'retusz_BV3_v6.py'); v6 = importlib.util.module_from_spec(s); s.loader.exec_module(v6)
v3, v4, v5, sstep, sha, N, K, c = v6.v3, v6.v4, v6.v5, v6.sstep, v6.sha, v6.N, v6.K, v6.c
BASE_L = [(0,1350),(350,1220),(660,1117),(660,900),(0,900)]                      # obszar ponad dolna krawedzia listwy (lewy)
BASE_R = [(2195,1128),(2300,1141),(2400,1153),(2500,1168),(2560,1177),(2560,900),(2195,900)]   # (prawy)
DOOR = [(1896,290),(2236,260),(2203,1180),(1896,1100)]                           # skrzydlo drzwi, tuz przy krawedzi
def masks7(lab, cfg):
    w, f, s_, k = v6._masks0(lab, cfg)
    sh = lab.shape; L = lab[..., 0]; ex = cfg['fex']
    fr = v3.fmask(sh, [cfg['floor']]).astype(np.float32)/255
    bb = np.maximum(v3.fmask(sh, [BASE_L]), v3.fmask(sh, [BASE_R])).astype(np.float32)/255
    fr = fr*(1-cv2.GaussianBlur(bb, (0, 0), 1.5))
    def er(p, kk):
        m = cv2.erode(v3.fmask(sh, [p]), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*kk+1, 2*kk+1))).astype(np.float32)/255
        return cv2.GaussianBlur(m, (0, 0), kk*0.6+2)
    exs = np.maximum.reduce([er(ex[0], 12), er(ex[1], 5), cv2.GaussianBlur(v3.fmask(sh, [DOOR]).astype(np.float32)/255, (0, 0), 3)])
    geo = cv2.GaussianBlur(fr, (0, 0), 1.5)*(1-exs)*(1-sstep(L, 80, 90))
    f2 = np.maximum(f, geo); w2 = w*(1-geo)
    tot = w2+f2+s_+k; sc = np.where(tot > 1, 1/np.maximum(tot, 1e-6), 1)
    return w2*sc, f2*sc, s_*sc, k*sc
if __name__ == '__main__':
    v6.masks6 = masks7
    img, out, out2, al, wa, zm, target = v6.prep()
    OUT = D+N+'_lokalny_v7'; p_out, p_m, p_j = OUT+'.png', OUT+'_maska.png', OUT+'.meta.json'
    for p in (p_out, p_m, p_j): assert not os.path.exists(p), p
    res = np.clip(out2+0.5, 0, 255).astype(np.uint8); cv2.imwrite(p_out, res)
    surf = (al['w']+al['f']+al['s']+al['k']) > 0.004; tone = (al['o'] > 0.004) & ~surf
    sup = np.zeros(img.shape[:2], np.uint8); sup[tone] = 128; sup[surf | (wa > 0.004)] = 255; cv2.imwrite(p_m, sup)
    a = img.astype(np.int16); b = res.astype(np.int16); ch = (np.abs(a-b).sum(2) > 0); ys, xs = np.where(sup > 0)
    v4i = cv2.imread(D+N+'_lokalny_v4.png'); v6i = cv2.imread(D+N+'_lokalny_v6.png')
    lab7 = v6.labp(res); refs = {k: v6.labp(cv2.imread(D+v3.CFG[k]['n']+'_lokalny_v5.png')) for k in ('BV1', 'BV2', 'BV4')}
    rm = v6.rm; fl3 = [r for r in v6.FLOOR if r not in ((640,1330,780,1420), (1260,1230,1500,1330))]
    de = {}
    for rk in refs:
        vals = [float(np.linalg.norm(np.mean([rm(lab7, r) for r in S_[K]['w']], 0)-np.mean([rm(refs[rk], r) for r in S_[rk]['w']], 0))) for S_ in (v4.PATCH, v4.PATCHB, v4.PATCHC)]
        de[f'sciany BV3v7-{rk}v5 (mediana A/B/C)'] = round(float(np.median(vals)), 2)
        de[f'podloga BV3v7-{rk}v5 (czyste probki)'] = round(float(np.linalg.norm(np.mean([rm(lab7, r) for r in fl3], 0)-np.mean([rm(refs[rk], r) for S_ in (v4.PATCH, v4.PATCHB, v4.PATCHC) for r in S_[rk]['f']], 0))), 2)
    L4, L6 = v6.labp(v4i), v6.labp(v6i); L0 = v6.labp(img)
    zones = {"naroznik_prawy_1": (2300,1200,2540,1260), "naroznik_prawy_2": (2250,1280,2540,1360), "naroznik_lewy_1": (20,1370,300,1432), "naroznik_lewy_2": (60,1340,200,1380),
             "pod_biurkiem_y1395_1440": (650,1395,1000,1440), "stopa_drzwi": (2150,1120,2330,1200), "pas_pod_listwa_prawy": (2300,1141,2540,1175)}
    zm_ = {n: {"std_L_v7": round(float(lab7[r[1]:r[3], r[0]:r[2], 0].std()), 2), "std_L_v4": round(float(L4[r[1]:r[3], r[0]:r[2], 0].std()), 2),
               "std_L_v6": round(float(L6[r[1]:r[3], r[0]:r[2], 0].std()), 2), "std_L_oryginal": round(float(L0[r[1]:r[3], r[0]:r[2], 0].std()), 2)} for n, r in zones.items()}
    # szew: maks. gradient L wzdluz stopy drzwi (x 2200-2260, y 1130-1190), v7 vs oryginal
    def gmax(l): r = l[1130:1190, 2200:2260, 0]; return round(float(np.abs(np.diff(r, axis=1)).max()), 2)
    fm = v3.fmask(img.shape, v5.V5[K]['extra']+[v5.V5[K]['door']]+c['obj']+[c['glass'][0]]) > 0
    meta = {"klatka": N+'_lokalny_v7', "koszt_usd": 0, "generacja": False, "narzedzia": "opencv, numpy", "skrypt": D+"retusz_BV3_v7.py", "pipeline_bazowy": D+"retusz_BV3_v6.py",
      "opis": "z oryginalu: pipeline v6 + alfa podlogi = caly wielokat podlogi bez bramki koloru (poza listwa, biurkiem, pudlem, skrzydlem drzwi; gladkie rozmycia)",
      "wejscie": D+N+'.png', "wejscie_sha256": sha(D+N+'.png'), "wyjscie": p_out, "wyjscie_sha256": sha(p_out), "maska": p_m, "maska_sha256": sha(p_m),
      "maska_kodowanie": "255 = powierzchnie i korekta scian; 128 = lekki ton; 0 = bez zmian",
      "bbox_x0y0x1y1": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1],
      "piksele_maski_255": int((sup == 255).sum()), "piksele_maski_128": int((sup == 128).sum()), "piksele_poza_maska_0": int((sup == 0).sum()),
      "piksele_zmienione": int(ch.sum()), "zmienione_poza_maska": int((ch & (sup == 0)).sum()),
      "dE76_mediana_zestawow_ABC": de, "jednorodnosc_std_L_stref": zm_,
      "gradient_L_max_stopa_drzwi_v7_v4_oryginal": [gmax(lab7), gmax(L4), gmax(L0)],
      "srednia_zmiana_v7_wzgledem_v4_w_wykluczeniach_mebli": round(float(np.abs(b[fm]-v4i.astype(np.int16)[fm]).mean()), 3),
      "geometria": {"listwa_lewa": BASE_L, "listwa_prawa": BASE_R, "drzwi": DOOR}, "cel_kalibracji_Lab": target, "rozmiar": [2560, 1440]}
    json.dump(meta, open(p_j, 'w'), indent=2, ensure_ascii=False)
    print(json.dumps({k: meta[k] for k in ('dE76_mediana_zestawow_ABC', 'jednorodnosc_std_L_stref', 'gradient_L_max_stopa_drzwi_v7_v4_oryginal', 'zmienione_poza_maska', 'piksele_poza_maska_0', 'srednia_zmiana_v7_wzgledem_v4_w_wykluczeniach_mebli')}, ensure_ascii=False, indent=1))
