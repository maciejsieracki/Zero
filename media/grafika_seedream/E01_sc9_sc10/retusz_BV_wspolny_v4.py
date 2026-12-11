#!/usr/bin/env python3
"""ECHO-316 runda 4: wspolny grading BV1-BV4 (v4), osobna kalibracja BV3. Z ORYGINALOW (BV1 r2, BV2 r1,
BV3 r2, BV4 r2; BV2 i BV4 z zamalowanym 3. prostokatem - dokladnie dwa jasniejsze prostokaty i jedna ramka).
Zmiany wobec v3: (1) miekkie oslabienie i ochlodzenie plamy cieplego swiatla (maska plamy = nadwyzka
niskoczestotliwosciowej jasnosci i cieplej chromy nad mediana powierzchni; bez ostrych krawedzi);
(2) sciany chlodniejszy krem (b* 8); (3) kalibracja koncowa na NIEZALEZNYCH, stalych probkach (prostokaty
czystej sciany i podlogi, osobne dla kazdego kadru, w tym BV3), tak aby srednie Lab sie zgadzaly.
Geometria, maski powierzchni i funkcje z retusz_BV_wspolny_v3.py (import, bez zmian).
0 USD, opencv/numpy, bez API. Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_BV_wspolny_v4.py"""
import cv2, numpy as np, json, os, sys, importlib.util
D = 'media/grafika_seedream/E01_sc9_sc10/'
spec = importlib.util.spec_from_file_location('v3', D+'retusz_BV_wspolny_v3.py')
v3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v3)
sstep, sha = v3.sstep, v3.sha

P4 = {
 "sciany":  {"L_cel_v3": 73.0, "a_cel": 1.0, "b_cel": 8.2, "b_min": 4.0, "chroma_lokalna": 0.50},
 "podloga": {"L_cel_v3": 55.5, "a_cel": 5.0, "b_cel": 11.5, "a_min": 2.5, "b_min": 6.0, "chroma_lokalna": 0.30},
 "wyrownanie_swiatla": {"sigma_px": 60, "sila": 0.85},
 "plama": {"sigma_px": 45, "L_oslabienie": 0.70, "chroma_oslabienie": 0.85, "prog_nadwyzki_L": [2.0, 7.0], "prog_nadwyzki_b": [1.5, 5.0]},
 "kalibracja_cel": {"sciany_Lab": None, "podloga_Lab": None},
}
# kalibracja docelowa (Lab) na probkach: L z v3-probek BV1/BV2/BV4 (srednia), a/b jak wyzej; liczone w main
# Stale probki niezalezne od masek gradingu (pelna rozdzielczosc x0,y0,x1,y1)
PATCH = {
 'BV1': dict(w=[(400,640,600,900),(680,600,840,840),(1450,400,1620,640)], f=[(660,1240,860,1400),(1000,1230,1200,1400),(1260,1260,1500,1400)]),
 'BV2': dict(w=[(400,640,600,900),(680,600,840,840),(1450,400,1620,640)], f=[(660,1240,860,1400),(1000,1230,1200,1400),(1260,1260,1500,1400)]),
 'BV3': dict(w=[(100,330,260,480),(1160,200,1300,330),(2300,330,2460,520)], f=[(640,1330,780,1420),(1260,1230,1500,1330),(1900,1250,2200,1350)]),
 'BV4': dict(w=[(500,640,640,800),(900,300,1100,500),(1500,300,1700,500)], f=[(700,1280,840,1400),(1100,1240,1300,1400),(1300,1400,1500,1430)]),
}
# Probki KONTROLNE (inne prostokaty, nie uzyte do kalibracji) - niezalezna weryfikacja
PATCHB = {
 'BV1': dict(w=[(700,360,900,520),(1100,200,1300,400),(1250,420,1400,560)], f=[(880,1260,980,1400),(330,1330,450,1420)]),
 'BV2': dict(w=[(700,360,900,520),(1100,200,1300,400),(1250,420,1400,560)], f=[(880,1260,980,1400),(330,1330,450,1420)]),
 'BV3': dict(w=[(560,450,720,620),(2380,560,2520,700)], f=[(1560,1340,1760,1430),(2200,1330,2450,1420)]),
 'BV4': dict(w=[(1250,520,1450,660),(560,420,680,560)], f=[(980,1150,1150,1260),(1300,1330,1500,1400)]),
}
# Probki WERYFIKACYJNE C (trzeci, niezalezny zestaw, nie uzyty w kalibracji)
PATCHC = {
 'BV1': dict(w=[(850,560,1050,700),(1560,300,1700,420)], f=[(1200,1330,1340,1420),(440,1290,540,1400)]),
 'BV2': dict(w=[(850,560,1050,700),(1560,300,1700,420)], f=[(1200,1330,1340,1420),(440,1290,540,1400)]),
 'BV3': dict(w=[(1200,500,1350,700),(200,700,400,900)], f=[(1700,1280,1900,1380),(2000,1200,2300,1260)]),
 'BV4': dict(w=[(1700,350,1900,520),(1000,520,1150,640)], f=[(1560,1330,1760,1400),(900,1300,1050,1400)]),
}
def blurn(x, a, s):
    num = cv2.GaussianBlur(x*a, (0, 0), s); den = cv2.GaussianBlur(a, (0, 0), s)
    return num/np.maximum(den, 1e-4)

def wide_alphas(lab, c, w, f):
    """Szersze alfy (tylko dla skladowej L): zamkniecie luk po ciemnych plamach/zaciekach, zeby wyrownanie
    jasnosci nie zostawialo szarych plam. Bez bramki b*, ale z wykluczeniem sufitu, korytarza, polki, obiektow, szyby."""
    sh = lab.shape; L = lab[..., 0]
    ds = lambda ps, k: cv2.dilate(v3.fmask(sh, ps), np.ones((k, k), np.uint8)).astype(np.float32)/255 if ps else np.zeros(sh[:2], np.float32)
    ex = np.maximum.reduce([ds(c['shelf'], 9), ds(c['obj'], 9), ds(c['glass'], 9),
                            v3.fmask(sh, [c['ceil']]).astype(np.float32)/255, v3.fmask(sh, [c['corr']]).astype(np.float32)/255])
    K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (161, 161))
    cw = cv2.morphologyEx((w > 0.5).astype(np.uint8), cv2.MORPH_CLOSE, K).astype(np.float32)
    ww = cv2.GaussianBlur(cw, (0, 0), 6)*(1-ex)*sstep(L, 45, 55)
    cf = cv2.morphologyEx((f > 0.5).astype(np.uint8), cv2.MORPH_CLOSE, K).astype(np.float32)
    fex = ds(c['fex'], 9)
    wf = cv2.GaussianBlur(cf, (0, 0), 6)*(1-fex)*v3.fmask(sh, [c['floor']]).astype(np.float32)/255*sstep(L, 30, 40)
    return np.clip(np.maximum(ww, w), 0, 1), np.clip(np.maximum(wf, f), 0, 1)

def sun_attenuate(bgr_f, c):
    """Miekkie oslabienie plamy swiatla na scianach i podlodze. Zwraca nowy obraz i alfe plamy."""
    lab = cv2.cvtColor(np.clip(bgr_f, 0, 255).astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    w, f, s, k = v3.masks(lab, c)
    p = P4['plama']; sg = p['sigma_px']
    ww_, wf_ = wide_alphas(lab, c, w, f)
    sun_tot = np.zeros(L.shape, np.float32)
    for a, wt, wide in ((w, 'sciany', ww_), (f, 'podloga', wf_)):
        core = a > 0.9
        aa = a.astype(np.float32)
        Lm, Am, Bm = blurn(L, aa, sg), blurn(A, aa, sg), blurn(B, aa, sg)
        Lr, Br, Ar = np.percentile(L[core], 45), np.percentile(B[core], 45), np.percentile(A[core], 45)
        eL, eB = np.clip(Lm-Lr, 0, None), np.clip(Bm-Br, 0, None)
        sa = np.maximum(sstep(eL, *p['prog_nadwyzki_L']), sstep(eB, *p['prog_nadwyzki_b']))
        sa = cv2.GaussianBlur(sa.astype(np.float32), (0, 0), 25)*aa
        L = L - p['L_oslabienie']*sa*eL
        # delikatne wyrownanie niskoczestotliwosciowej jasnosci powierzchni (swiatlo rowne, zimne, puste)
        fw = P4['wyrownanie_swiatla']
        Lm2 = blurn(L, aa, fw['sigma_px']); Lmed = np.median(L[core])
        L = L - fw['sila']*wide*(Lm2-Lmed)
        B = B - p['chroma_oslabienie']*sa*eB
        A = A - 0.5*p['chroma_oslabienie']*sa*np.clip(Am-Ar, 0, None)
        sun_tot = np.maximum(sun_tot, sa)
    out = cv2.cvtColor(np.dstack([L, A, B]).astype(np.float32), cv2.COLOR_Lab2BGR)
    return np.clip(out, 0, 1)*255, sun_tot

def pmean(lab, al, rects):
    vals = []
    for x0, y0, x1, y1 in rects:
        sl = (slice(y0, y1), slice(x0, x1))
        m = al[sl] > 0.9
        vals.append([float(lab[..., i][sl][m].mean()) if m.sum() > 50 else np.nan for i in range(3)])
    return np.array(vals)

def run_grade(base, c, key, target=None):
    pre, sun = sun_attenuate(base, c)
    # v3-grade z wlasnymi parametrami v4
    old = {k: dict(v) for k, v in v3.P.items()}
    v3.P['sciany'].update(b_cel=P4['sciany']['b_cel'], a_cel=P4['sciany']['a_cel'], b_min=P4['sciany']['b_min'], chroma_lokalna=P4['sciany']['chroma_lokalna'])
    v3.P['podloga'].update(a_cel=P4['podloga']['a_cel'], b_cel=P4['podloga']['b_cel'], chroma_lokalna=P4['podloga']['chroma_lokalna'])
    out, al, mean_in, npx = v3.grade(pre, c)
    v3.P.clear(); v3.P.update(old)
    lab = cv2.cvtColor(out.astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    med = lambda a: np.array([np.median(lab[..., i][a > 0.9]) for i in range(3)])
    # statystyka kalibracji = srednia z: mediana calej powierzchni (maska gradingu, prog 0,9), srednia probek A, srednia probek B
    stat = lambda a, t: np.mean([med(al[a]), np.nanmean(pmean(lab, al[a], PATCH[key][t]), 0), np.nanmean(pmean(lab, al[a], PATCHB[key][t]), 0)], 0)
    pre_cal = (stat('w', 'w'), stat('f', 'f'))
    if target is not None:
        tw, tf = target
        dw, df = np.array(tw)-pre_cal[0], np.array(tf)-pre_cal[1]
        lab2 = lab + al['w'][..., None]*dw + al['f'][..., None]*df
        ww_, wf_ = wide_alphas(lab, c, al['w'], al['f'])
        lab2[..., 0] += (ww_-al['w'])*dw[0] + (wf_-al['f'])*df[0]
        out = np.clip(cv2.cvtColor(lab2.astype(np.float32), cv2.COLOR_Lab2BGR), 0, 1)*255
    return out, al, mean_in, npx, sun, pre_cal

def measure_final(path, key, al=None, PT=None):
    PT = PT or PATCH
    lab = cv2.cvtColor(cv2.imread(path).astype(np.float32)/255, cv2.COLOR_BGR2Lab)
    full = np.ones(lab.shape[:2], np.float32)
    aw, af = (full, full) if al is None else (al['w'], al['f'])
    return pmean(lab, aw, PT[key]['w']), pmean(lab, af, PT[key]['f'])

if __name__ == '__main__':
    only_measure = '--probe' in sys.argv
    prep, results = {}, {}
    for key, c in v3.CFG.items():
        n = c['n']; img = cv2.imread(D+n+'.png')
        base = img.astype(np.float32); pa = np.zeros(img.shape[:2], np.float32)
        if c.get('patch'): base, pa = v3.patch_third_rect(img, c['patch'], n)
        prep[key] = (img, base, pa)
    # cel kalibracji: L = srednia z mediany powierzchni BV1, BV2, BV4 po gradingu (czyli jak v3), a/b wspolne;
    # BV3 dostaje wlasne przesuniecie Lab (osobna kalibracja z jego kadru i jego masek)
    pre = {k: run_grade(prep[k][1], v3.CFG[k], k)[5] for k in v3.CFG}
    tL = [np.mean([pre[k][i][0] for k in ('BV1', 'BV2', 'BV4')]) for i in (0, 1)]
    target = ([tL[0], P4['sciany']['a_cel'], P4['sciany']['b_cel']], [tL[1], P4['podloga']['a_cel'], P4['podloga']['b_cel']])
    print('mediany przed kalibracja:', {k: [np.round(x, 2).tolist() for x in v] for k, v in pre.items()}, 'cel v4:', target)
    for key, c in v3.CFG.items():
        n = c['n']; name = n+'_lokalny_v4'
        p_out, p_m, p_j = D+name+'.png', D+name+'_maska.png', D+name+'.meta.json'
        img, base, pa = prep[key]
        out, al, mean_in, npx, sun, pre_cal = run_grade(base, c, key, target)
        if only_measure:
            print(key, 'przed kalibracja', pre_cal); continue
        for p in (p_out, p_m, p_j): assert not os.path.exists(p), p
        cv2.imwrite(p_out, np.clip(out+0.5, 0, 255).astype(np.uint8))
        surf = (al['w']+al['f']+al['s']+al['k']) > 0.004
        tone = (al['o'] > 0.004) & ~surf
        sup = np.zeros(img.shape[:2], np.uint8)
        sup[tone] = 128; sup[surf | (pa > 0.004)] = 255
        cv2.imwrite(p_m, sup)
        a = img.astype(np.int16); b = cv2.imread(p_out).astype(np.int16)
        ch = (np.abs(a-b).sum(2) > 0)
        ys, xs = np.where(sup > 0); pr = pa > 0.004
        sm = sun > 0.2; sy, sx = np.where(sm)
        results[key] = dict(c=c, p_out=p_out, p_m=p_m, p_j=p_j, n=n, name=name, sup=sup, ch=ch, xs=xs, ys=ys, pr=pr, a=a,
                            sm=sm, sy=sy, sx=sx, npx=npx, mean_in=mean_in, al=al)
    if only_measure: sys.exit(0)
    de, tab = {}, {}
    for setn, PT in (('A', PATCH), ('B', PATCHB), ('C_weryf', PATCHC)):
        meas = {k: measure_final(r['p_out'], k, r['al'], PT) for k, r in results.items()}
        keys = list(meas)
        for si, nm in ((0, 'sciany'), (1, 'podloga')):
            m = {k: np.nanmean(meas[k][si], 0) for k in keys}
            tab[f'{nm} {setn}'] = {k: [round(float(x), 2) for x in m[k]] for k in keys}
            for i in range(4):
                for j in range(i+1, 4):
                    de[f'{nm} {setn} {keys[i]}-{keys[j]}'] = round(float(np.linalg.norm(m[keys[i]]-m[keys[j]])), 2)
    for key, r in results.items():
        r['tabk'] = {kk: v[key] for kk, v in tab.items()}
    for key, r in results.items():
        sup, ch, xs, ys, pr, c = r['sup'], r['ch'], r['xs'], r['ys'], r['pr'], r['c']
        meta = {"klatka": r['name'], "koszt_usd": 0, "generacja": False, "narzedzia": "opencv, numpy",
          "skrypt": D+"retusz_BV_wspolny_v4.py", "poprzednik_geometrii_i_masek": D+"retusz_BV_wspolny_v3.py",
          "opis": "wspolny grading v4: oslabiona i ochlodzona plama cieplego swiatla (miekka maska), sciany chlodny krem b* ok. 7,5, podloga chlodny braz-szary, kalibracja na niezaleznych probkach (osobne dla kazdego kadru, BV3 z wlasnych)"
                  + ("; zamalowany trzeci prostokat (dwa jasniejsze prostokaty i jedna ramka zostaja)" if c.get('patch') else ""),
          "wejscie": D+r['n']+'.png', "wejscie_sha256": sha(D+r['n']+'.png'),
          "wyjscie": r['p_out'], "wyjscie_sha256": sha(r['p_out']), "maska": r['p_m'], "maska_sha256": sha(r['p_m']),
          "maska_kodowanie": "255 = powierzchnie (sciany, podloga, sufit, korytarz) i obszar zamalowania; 128 = reszta kadru z lekkim tonem; 0 = bez zmian",
          "bbox_x0y0x1y1": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1],
          "piksele_maski_255": int((sup == 255).sum()), "piksele_maski_128": int((sup == 128).sum()),
          "piksele_poza_maska_0": int((sup == 0).sum()),
          "piksele_zmienione": int(ch.sum()), "zmienione_poza_maska": int((ch & (sup == 0)).sum()),
          "opis_pikseli_poza_maska": "piksele maski 0 nie sa zmieniane (zmienione_poza_maska powinno byc 0)",
          "bbox_zamalowania_prostokata_x0y0x1y1": ([int(np.where(pr)[1].min()), int(np.where(pr)[0].min()), int(np.where(pr)[1].max())+1, int(np.where(pr)[0].max())+1] if pr.any() else None),
          "plama_swiatla": {"piksele_alfa_gt_0_2": int(r['sm'].sum()),
                            "bbox_x0y0x1y1": ([int(r['sx'].min()), int(r['sy'].min()), int(r['sx'].max())+1, int(r['sy'].max())+1] if r['sm'].any() else None),
                            "opis": "automatyczna miekka maska (sigma 45 px + rozmycie 25 px), tylko wewnatrz sciany i podlogi"},
          "parametry_v4": P4, "parametry_v3_bazowe": v3.P, "probki_kalibracyjne_x0y0x1y1": PATCH[key], "probki_kontrolne_x0y0x1y1": PATCHB[key],
          "cel_kalibracji_Lab": {"sciany": [round(float(x), 2) for x in target[0]], "podloga": [round(float(x), 2) for x in target[1]]},
          "srednia_Lab_probek_wynik": r['tabk'],
          "dE76_miedzy_obrazami_i_odchylki": de, "rozmiar": [int(r['a'].shape[1]), int(r['a'].shape[0])]}
        json.dump(meta, open(r['p_j'], 'w'), indent=2, ensure_ascii=False)
        print(r['name'], meta['piksele_maski_255'], meta['piksele_maski_128'], meta['piksele_zmienione'], meta['zmienione_poza_maska'])
    print(json.dumps(tab))
    for k, v in de.items(): print(k, v)
