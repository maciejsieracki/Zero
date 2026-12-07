#!/usr/bin/env python3
"""Diagnostyka korekty tla (sc. 2, T-10): w blokach ciszy z rundy 1 (stara wersja bez muzyki) - RMS starej wersji,
dopasowanej skladowej tla i skladowej kwestii (szum plikow kwestii miedzy frazami). Wynik: diag_tlo_runda2.json"""
import json, sys
import numpy as np
sys.argv = ['x']
g = {'__name__': 'k'}; exec(open('media/miks_kontrola/korekta_mowy_runda2.py').read(), g)
R1 = g['R1']; out = {}
for scid in ('2', 'T10'):
    c = g['SCENY'][scid]; sr = g['sr_of'](c['baza']); L = int(round(g['vdur'](c['baza']) * sr))
    Y = g['dec'](c['baza'], sr)[:L]; B = g['dec'](c['bez'], sr)
    B = B[:L] if len(B) >= L else np.vstack([B, np.zeros((L - len(B), 2))])
    if len(Y) < L: Y = np.vstack([Y, np.zeros((L - len(Y), 2))])
    S, _ = g['skladowe'](Y, sr, c['kw']()); Tl, q = g['tlo_skladowa'](Y - S, sr, c['tlo']['plik'], L, B - S)
    cfg = next(z for z in R1['POZ'] if z['id'] == scid)
    _, _, _, Mo = R1['ebur'](c['bez']); to = Mo[:, 0] - 0.2; w0, w1 = cfg['p1'] - 0.3, cfg['p2'] + 0.3
    ok = (to >= w0) & (to <= w1) & (Mo[:, 0] >= 0.4); Mw = Mo[ok, 1]
    th = max(np.percentile(Mw, 10) + 10, np.percentile(Mw, 95) - 20); mo = ok & (Mo[:, 1] >= th)
    ko = ok & ~mo; ko &= np.array([np.min(np.abs(to[mo] - t)) for t in to]) >= 0.5
    blk = int(0.4 * sr)
    def rms(x): return float(np.median([10 * np.log10(np.mean(x[int((t - 0.2) * sr):int((t - 0.2) * sr) + blk] ** 2) + 1e-20) for t in to[ko]]))
    out[scid] = dict(blokow=int(ko.sum()), stara_bez_muzyki_RMS_dBFS=round(rms(B), 1), skladowa_tla_RMS_dBFS=round(rms(Tl), 1),
                     skladowa_kwestii_RMS_dBFS=round(rms(S), 1), reszta_po_odjeciu_tla_i_kwestii_RMS_dBFS=round(rms(B - Tl - S), 1))
json.dump(out, open('media/miks_kontrola/diag_tlo_runda2.json', 'w'), ensure_ascii=False, indent=1); print(out)
