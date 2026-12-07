#!/usr/bin/env python3
"""Kontrola synchronizacji ust w GOTOWYM filmie sceny 6 v2 (ZERO-E01-S6-WIDEO-007). Bez kosztu.
Obraz: media/scena5/montaz/SCENA6_v2_bez_muzyki.mp4 (24 kl/s). Otwarcie ust = udzial pikseli ROI ust ciemniejszych od 0,6 x mediany
(wnetrze ust) albo jasniejszych od mediany + 50 (zeby); ROI z pomiar_ust_S6.py (te same wspolrzedne 854x480).
Mowa: segmenty z S6_kontrola_czasow.json (prog -35 dBFS) przeniesione na os v1 (S6_os_v2.json: start pliku + przesuniecie czesci).
Dla kazdego segmentu mowy: poczatek otwarcia ust = pierwsza klatka w [start-0,5; start+0,6] ponad progiem lo + 0,5 x (maks - lo)
liczonym lokalnie [start-0,5; koniec+0,3]; przesuniecie = usta - mowa (dodatnie = usta pozniej). Dla kwestii dodatkowo korelacja
wzajemna otwarcia z prostokatna obwiednia segmentow (+-0,5 s). Kryterium: |przesuniecie poczatku kwestii| <= 80 ms.
Wynik: media/scena5/montaz/S6_v2_kontrola_ust.json"""
import json, subprocess, sys
import numpy as np
sys.path.insert(0, 'media/scena5/montaz')
from pomiar_ust_S6 import ROI, openness, sm
FPS = 24; V = 'media/scena5/montaz/SCENA6_v2_bez_muzyki.mp4'
OS = json.load(open('media/scena5/montaz/S6_os_v2.json'))
KC = {k['id']: k for k in json.load(open('media/scena5/montaz/S6_kontrola_czasow.json'))['kwestie']}
A = {u['ujecie']: u for u in json.load(open('media/scena5/montaz/S6_audio_podglad_v2.json'))['ujecia']}
x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', V, '-vf', 'format=gray', '-f', 'rawvideo', '-']), np.uint8)
F = x.reshape(-1, 480, 854).astype(np.float32); n = len(F); t = np.arange(n) / FPS
uj = {r['ujecie']: r for r in OS['ujecia']}
res = []
for u, (f, rm, rc, kid) in ROI.items():
    uu = u.replace('UJ7-09-10', 'UJ7-09/10'); r0 = uj[uu]; a, b = r0['scena_od_s'], r0['scena_do_s']
    fi = np.arange(n); sel = (fi >= round(a * FPS)) & (fi < round(b * FPS)); m = np.zeros(n); m[sel] = sm(openness(F[sel], rm))
    if kid is None:
        res.append(dict(ujecie=uu, rodzaj='glos zza kadru albo bez mowy: usta zamkniete', otwarcie_maks=round(float(m[sel].max()), 3),
                        otwarcie_mediana=round(float(np.median(m[sel])), 3), otwarcie_p95=round(float(np.percentile(m[sel], 95)), 3)))
        continue
    k = KC[kid]; base = A[uu]['start_s'] - A[uu]['wejscie_w_klipie_s']
    parts = [e for e in OS['zdarzenia'] if e['rodzaj'] == 'kwestia' and e['id'] == kid]
    segs = []
    for s0, s1 in k['segmenty_K']:
        S0, S1 = base + s0, base + s1
        fpos = S0 - parts[0]['start_pliku_podglad_v2_s'] + KC[kid]['wyciecie_s']
        p = [q for q in parts if q['czas_pliku_od_s'] <= fpos + 1e-6][-1]
        sh = p['przesuniecie_czesci_s'] + p['przesuniecie_sceny_s']; segs.append((S0 + sh, S1 + sh))
    out = []
    for S0, S1 in segs:
        if S1 - S0 < 0.1: continue
        w = (t >= S0 - 0.5) & (t <= S1 + 0.3) & sel
        lo, hi = float(np.percentile(m[w], 10)), float(m[w].max()); thr = lo + 0.5 * (hi - lo)
        c = np.where((t >= S0 - 0.5) & (t <= S0 + 0.6) & sel & (m > thr))[0]
        on = float(t[c[0]]) if len(c) else None
        out.append(dict(mowa_S=[round(S0, 3), round(S1, 3)], usta_od_S=None if on is None else round(on, 3),
                        przesuniecie_ms=None if on is None else round((on - S0) * 1000), kontrast=round(hi - lo, 3)))
    env = np.zeros(n)
    for S0, S1 in segs: env[(t >= S0) & (t < S1)] = 1
    w = (t >= segs[0][0] - 0.6) & (t <= segs[-1][1] + 0.6) & sel; idx = np.where(w)[0]
    mm = (m - m[w].mean()) / (m[w].std() + 1e-9); ee = (env - env[w].mean()) / (env[w].std() + 1e-9)
    best = max(((L, float(np.mean(ee[idx] * mm[np.clip(idx + L, 0, n - 1)]))) for L in range(-12, 13)), key=lambda z: z[1])
    first = out[0]['przesuniecie_ms']
    res.append(dict(ujecie=uu, kwestia=kid, rodzaj='Marta mowi w kadrze', segmenty=out, przesuniecie_poczatku_kwestii_ms=first,
                    opoznienie_korelacja_ms=round(best[0] * 1000 / FPS), korelacja=round(best[1], 3),
                    wynik='OK' if first is not None and abs(first) <= 80 else 'FAIL'))
for r in res: print(r)
json.dump(dict(opis=__doc__.split('\n')[0], film=V, ujecia=res), open('media/scena5/montaz/S6_v2_kontrola_ust.json', 'w'), ensure_ascii=False, indent=1)
