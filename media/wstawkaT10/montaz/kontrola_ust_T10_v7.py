#!/usr/bin/env python3
"""Kontrola synchronizacji ust w GOTOWYM pliku wstawki T-10 v7 (ZERO-E01-T10-WIDEO-010). Bez kosztu.
Obraz: media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v7.mp4 (24 kl/s). Otwarcie ust jak pomiar_ust_T10.py (ROI 854x480).
Mowa: obwiednie plikow glosu (104 i WHO_T10_proba1) (RMS 10 ms, prog -35 dBFS, przerwy < 0,15 s scalane) przeniesiona na os wstawki wg T10_os_v7.json.
Dla kazdej frazy: poczatek ruchu ust = pierwsza klatka w [start-0,5; start+0,6] ponad lo + 0,5 x (p90 - lo) liczonym lokalnie (p90 zamiast maks: pojedyncze szerokie otwarcie nie zawyza progu)
(jak kontrola_ust_S6_v2.py); koniec ruchu ust = ostatnia klatka w [koniec-0,6; koniec+0,5] ponad tym progiem.
Niezgodnosc: najdluzszy ciagly odcinek, w ktorym mowa trwa, a usta zamkniete (otwarcie < lo + 0,2 x rozpietosc ujecia),
albo usta ruszaja sie (> lo + 0,35 x rozpietosc) w ciszy; rozpietosc = p95 - p10 otwarcia w ujeciu - w ujeciach z mowa. Kryteria: |poczatek| <= 0,15 s; niezgodnosc < 0,4 s;
UJ6-01 i UJ6-04: usta zamkniete (statystyka otwarcia + obejrzane klatki). Wynik: media/wstawkaT10/montaz/T10_v7_kontrola_ust.json"""
import json, subprocess, sys
import numpy as np
sys.path.insert(0, 'media/wstawkaT10/montaz')
from pomiar_ust_T10 import ROI, openness, sm, frames
FPS = 24; V = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v7.mp4'
OS = json.load(open('media/wstawkaT10/montaz/T10_os_v7.json'))
def env(p):
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-']), np.float32)
    m_ = len(x) // 480
    return 20 * np.log10(np.sqrt((x[:m_ * 480].reshape(m_, 480).astype(float) ** 2).mean(1)) + 1e-9)
DB = {k['plik']: env(k['plik']) for k in OS['glos']['kawalki']}
F = frames(V); n = len(F); t = np.arange(n) / FPS
sp = np.zeros(n, bool)                                     # mowa na osi wstawki (klatki)
for k in OS['glos']['kawalki']:
    a, b, st = k['plik_od_s'], k['plik_do_s'], k['start_s']; db = DB[k['plik']]; m_ = len(db)
    for i in range(n):
        fp = t[i] + 0.5 / FPS - st + a
        if a <= fp < b and int(fp * 100) < m_ and db[int(fp * 100)] >= -35: sp[i] = True
# scalanie przerw < 0,15 s
idx = np.where(sp)[0]
for i, j in zip(idx[:-1], idx[1:]):
    if 1 < j - i <= round(0.15 * FPS): sp[i:j] = True
def runs(mask):
    out = []; i = 0
    while i < len(mask):
        if mask[i]:
            j = i
            while j < len(mask) and mask[j]: j += 1
            out.append((i, j)); i = j
        else: i += 1
    return out
res = []
for u in OS['ujecia']:
    name = u['ujecie']; sel = (t >= u['od_s'] - 1e-6) & (t < u['do_s'] - 1e-6)
    m = np.zeros(n); m[sel] = sm(openness(F[sel], ROI[name][1]))
    lo, hi = float(np.percentile(m[sel], 10)), float(np.percentile(m[sel], 95))
    phr = [(i / FPS, j / FPS) for i, j in runs(sp & sel)]
    r = dict(ujecie=name, od_s=u['od_s'], do_s=u['do_s'], otwarcie_tlo=round(lo, 3), otwarcie_maks=round(hi, 3))
    if not phr:
        r.update(rodzaj='bez mowy: usta zamkniete', otwarcie_mediana=round(float(np.median(m[sel])), 3),
                 otwarcie_p95=round(float(np.percentile(m[sel], 95)), 3))
        res.append(r); continue
    out = []
    for S0, S1 in phr:
        if S1 - S0 < 0.15: continue
        w = (t >= S0 - 0.5) & (t <= S1 + 0.3) & sel
        l2, h2 = float(np.percentile(m[w], 10)), float(np.percentile(m[w], 90)); thr = l2 + 0.5 * (h2 - l2)
        c = np.where((t >= S0 - 0.5) & (t <= S0 + 0.6) & sel & (m > thr))[0]
        e = np.where((t >= S1 - 0.6) & (t <= S1 + 0.5) & sel & (m > thr))[0]
        on = float(t[c[0]]) if len(c) else None; off = float(t[e[-1]] + 1 / FPS) if len(e) else None
        out.append(dict(mowa_s=[round(S0, 3), round(S1, 3)], usta_s=[on, None if off is None else round(off, 3)],
                        delta_poczatek_s=None if on is None else round(on - S0, 3), delta_koniec_s=None if off is None else round(off - S1, 3)))
    closed = m < lo + 0.2 * (hi - lo); moving = m > lo + 0.35 * (hi - lo)
    a1 = max([(j - i) for i, j in runs(sp & closed & sel)] + [0]) / FPS
    rng = (t >= phr[0][0] - 0.3) & (t <= phr[-1][1] + 0.3)
    a2 = max([(j - i) for i, j in runs(~sp & moving & sel & rng)] + [0]) / FPS
    worst = max([abs(o['delta_poczatek_s']) for o in out if o["delta_poczatek_s"] is not None] or [9.0])
    r.update(rodzaj='mowa w kadrze', frazy=out, max_delta_poczatku_s=worst,
             najdluzsza_mowa_przy_zamknietych_ustach_s=round(a1, 3), najdluzszy_ruch_ust_w_ciszy_s=round(a2, 3),
             wynik='OK' if worst <= 0.15 and a1 < 0.4 and a2 < 0.4 else 'FAIL')
    res.append(r)
for r in res: print(json.dumps(r, ensure_ascii=False))
json.dump(dict(opis=__doc__.split('\n')[0], film=V, ujecia=res), open('media/wstawkaT10/montaz/T10_v7_kontrola_ust.json', 'w'), ensure_ascii=False, indent=1)
