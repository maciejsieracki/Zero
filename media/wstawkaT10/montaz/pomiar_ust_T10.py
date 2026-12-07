#!/usr/bin/env python3
"""ETAP 3 (ZERO-E01-T10-WIDEO-010): pomiar ruchu ust prezenterki w klipach T-10 (jak pomiar_ust_S6.py). Bez kosztu.
Otwarcie ust = udzial pikseli ROI ust wyraznie ciemniejszych (< 0,6 x mediana) albo jasniejszych (> mediana + 50; zeby)
od skory, 24 kl/s, wygladzone 3 kl. ROI wyznaczone recznie na klatkach z siatka (854x480). Segmenty ruchu ust = otwarcie
> tlo zamknietych ust (10. percentyl) + 0,35 x rozpietosc, przerwy < 0,15 s scalane. Kontrola krzyzowa: segmenty dzwieku
wygenerowanego przez Seedance (tylko do porownania, do montazu nie trafia).
Uzycie: python3 media/wstawkaT10/montaz/pomiar_ust_T10.py [plik_wideo ujecie przesuniecie_s]  -> T10_pomiar_ust.json"""
import json, subprocess, sys
import numpy as np
W, Hh, FPS = 854, 480, 24
V = 'media/wstawkaT10/wideo/'
ROI = {'UJ6-01': ('UJ6-01_v1', (410, 436, 172, 196)),
       'UJ6-02': ('UJ6-02_v1', (416, 444, 159, 177)),
       'UJ6-03': ('UJ6-03_v1', (390, 465, 282, 318)),
       'UJ6-04': ('UJ6-04_v1', (495, 540, 190, 222))}
def frames(p, a=0, b=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={W}:{Hh},format=gray', '-f', 'rawvideo', '-']
    x = np.frombuffer(subprocess.check_output(cmd), np.uint8).reshape(-1, Hh, W).astype(np.float32)
    return x
def openness(F, r):
    x0, x1, y0, y1 = r; c = F[:, y0:y1, x0:x1]
    med = np.median(c.reshape(len(c), -1), 1)[:, None, None]
    return ((c < 0.6 * med) | (c > med + 50)).mean((1, 2))
def sm(x, k=3): return np.convolve(x, np.ones(k) / k, 'same')
def segs(mask, t, gap=0.15, mn=0.08):
    out = []; i = 0; n = len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j < n and mask[j]: j += 1
            out.append([t[i], t[j - 1] + 1 / FPS]); i = j
        else: i += 1
    res = []
    for a, b in out:
        if res and a - res[-1][1] < gap: res[-1][1] = b
        else: res.append([a, b])
    return [[round(a, 2), round(b, 2)] for a, b in res if b - a >= mn]
def curve(path, roi):
    F = frames(path); m = sm(openness(F, roi)); t = np.arange(len(m)) / FPS
    lo, hi = float(np.percentile(m, 10)), float(m.max())
    return t, m, lo, hi
if __name__ == '__main__':
    res = {}
    for u, (f, r) in ROI.items():
        t, m, lo, hi = curve(V + f + '.mp4', r)
        thr = lo + 0.35 * (hi - lo)
        res[u] = dict(plik=f + '.mp4', roi=r, tlo=round(lo, 3), maks=round(hi, 3), prog=round(thr, 3),
                      segmenty_ust_K=segs(m > thr, t), krzywa_co_0_1s=[round(float(v), 3) for v in m[::max(1, FPS // 10)]])
        print(u, 'tlo', round(lo, 3), 'maks', round(hi, 3), res[u]['segmenty_ust_K'])
    json.dump(dict(opis=__doc__.split('\n')[0], ujecia=res), open('media/wstawkaT10/montaz/T10_pomiar_ust.json', 'w'), ensure_ascii=False, indent=1)
