#!/usr/bin/env python3
"""Pomiar ruchu ust v3 (0 USD, lokalnie, klatka po klatce) dla UJ8-04_r2 i UJ8-25_r2_lokalny_v1.
Dwa sygnaly w ROI ust: (a) ruch = roznica kolejnych klatek minus 0,5 x ROI kontrolne (tlo); (b) rozwarcie = liczba pikseli wnetrza ust
(czerwien/ciemny róż, u UJ8-04 tez biel zebow). Ruch sam nie widzi ust otwartych i nieruchomych, dlatego razem.
Klatka aktywna = ruch > prog_ruch LUB rozwarcie > prog_rozw; luki <= 0,3 s zlewane, odcinki < 0,15 s odrzucane.
Uzycie: python3 -I pomiar_ust_sc7_v3.py  ->  pomiar_ust_sc7_v3.json"""
import json, os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, '..', 'wideo')
ZAD = {'UJ8-04_r2.mp4': dict(roi=(290, 270, 430, 350), ctl=(640, 40, 840, 300), prog_ruch=0.8, prog_rozw=200, tryb='czerwien+biel', od_s=1.0),
       'UJ8-25_r2_lokalny_v1.mp4': dict(roi=(620, 270, 790, 380), ctl=(440, 100, 580, 250), prog_ruch=3.0, prog_rozw=850, tryb='czerwien', od_s=0.0)}
def seria(p, z):
    cap = cv2.VideoCapture(p); fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    x0, y0, x1, y1 = z['roi']; c0, d0, c1, d1 = z['ctl']; prev = None; en, ro = [], []
    while True:
        ok, f = cap.read()
        if not ok: break
        g = cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32), (3, 3), 0)
        r = f[y0:y1, x0:x1].astype(int); B, G, R = r[..., 0], r[..., 1], r[..., 2]
        if z['tryb'] == 'czerwien+biel':
            ro.append(int(((R > 90) & (G < 95) & (R - G > 35)).sum() + ((R > 225) & (G > 225) & (B > 215)).sum()))
        else:
            ro.append(int(((R > 120) & (G < 105) & (B < 120) & (R - G > 50)).sum()))
        if prev is None: en.append(0.0)
        else:
            m = float(np.abs(g[y0:y1, x0:x1] - prev[y0:y1, x0:x1]).mean()); c = float(np.abs(g[d0:d1, c0:c1] - prev[d0:d1, c0:c1]).mean())
            en.append(max(m - 0.5 * c, 0.0))
        prev = g
    return np.array(en), np.array(ro), fps
def odcinki(akt, fps, luka=0.3, minimum=0.15):
    seg, i = [], 0
    while i < len(akt):
        if akt[i]:
            j = i
            while j + 1 < len(akt) and akt[j + 1]: j += 1
            seg.append([i, j]); i = j + 1
        else: i += 1
    zl = []
    for s in seg:
        if zl and (s[0] - zl[-1][1] - 1) / fps <= luka: zl[-1][1] = s[1]
        else: zl.append(s)
    return [[a / fps, (b + 1) / fps] for a, b in zl if (b - a + 1) / fps >= minimum]
if __name__ == '__main__':
    wyn = {}
    for nazwa, z in ZAD.items():
        en, ro, fps = seria(os.path.join(W, nazwa), z)
        akt = (en > z['prog_ruch']) | (ro > z['prog_rozw'])
        akt[:int(round(z['od_s'] * fps))] = False   # UJ8-04: 0-1 s usta zamkniete (obejrzane), ruch = dryf glowy, nie mowa
        seg = odcinki(akt, fps)
        wyn[nazwa] = dict(klatek=len(en), fps=fps, **{k: z[k] for k in ('roi', 'ctl', 'prog_ruch', 'prog_rozw', 'od_s')},
                          odcinki_aktywne_s=[[round(a, 3), round(b, 3)] for a, b in seg],
                          aktywne_klatki=[int(x) for x in akt], ruch=[round(float(x), 2) for x in en], rozwarcie=[int(x) for x in ro])
        print(nazwa, 'klatek', len(en), 'odcinki ruchu/rozwarcia [s]:', ', '.join(f'{a:.2f}-{b:.2f}' for a, b in seg))
    json.dump(wyn, open(os.path.join(H, 'pomiar_ust_sc7_v3.json'), 'w'), separators=(',', ':'))
