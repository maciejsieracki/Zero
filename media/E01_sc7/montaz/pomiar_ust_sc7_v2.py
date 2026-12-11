#!/usr/bin/env python3
"""Pomiar ruchu ust (0 USD, lokalnie): roznica kolejnych klatek w ROI ust minus ROI kontrolne (tlo/ramie, kompensacja dryfu kamery).
Uzycie: python3 -I pomiar_ust_sc7_v2.py KLIP x0 y0 x1 y1 [cx0 cy0 cx1 cy1] -> klatka po klatce (CSV na stderr z -v) i segmenty ruchu."""
import sys, cv2, numpy as np
def seria(p, roi, ctl=None):
    cap = cv2.VideoCapture(p); fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    prev, m, c, n = None, [], [], 0
    def cut(g, r): return g[r[1]:r[3], r[0]:r[2]]
    while True:
        ok, f = cap.read()
        if not ok: break
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
        g = cv2.GaussianBlur(g, (3, 3), 0)
        if prev is not None:
            m.append(float(np.abs(cut(g, roi) - cut(prev, roi)).mean()))
            c.append(float(np.abs(cut(g, ctl) - cut(prev, ctl)).mean()) if ctl else 0.0)
        prev = g; n += 1
    return np.array(m), np.array(c), fps, n
def segmenty(e, fps, prog_rel=0.35, luka_s=0.3, min_s=0.15):
    thr = max(prog_rel * np.percentile(e, 95), 0.3)
    akt = e > thr
    seg, i = [], 0
    while i < len(akt):
        if akt[i]:
            j = i
            while j + 1 < len(akt) and akt[j + 1]: j += 1
            seg.append([i, j]); i = j + 1
        else: i += 1
    zl = []
    for s in seg:
        if zl and (s[0] - zl[-1][1] - 1) / fps <= luka_s: zl[-1][1] = s[1]
        else: zl.append(s)
    return thr, [((a + 1) / fps, (b + 2) / fps) for a, b in zl if (b - a + 1) / fps >= min_s]
if __name__ == '__main__':
    p = sys.argv[1]; v = [int(x) for x in sys.argv[2:]]
    roi = tuple(v[:4]); ctl = tuple(v[4:8]) if len(v) >= 8 else None
    m, c, fps, n = seria(p, roi, ctl)
    e = np.clip(m - 0.5 * c, 0, None)
    thr, seg = segmenty(e, fps)
    print(p, 'klatek', n, 'prog', round(thr, 2))
    print('segmenty ruchu ust [s]:', ', '.join(f'{a:.2f}-{b:.2f}' for a, b in seg))
    if '-v' in sys.argv: pass
