#!/usr/bin/env python3
"""ETAP 2 (ZERO-E01-S6-WIDEO-007): pomiar ruchu ust w obrazie vs obwiednia mowy (scena 6).
Otwarcie ust = udzial pikseli w ROI ust wyraznie ciemniejszych (wnetrze ust, < 0,6 x mediana ROI) albo jasniejszych (zeby,
> mediana + 50) od skory - z klatek 24 kl/s; pomocniczo roznice klatek w ROI minus ROI kontrolny (ruch calej glowy). Mowa = obwiednia RMS miksu S6_audio_podglad_v2 w czasie klipu (K).
Opoznienie usta-mowa: korelacja wzajemna otwarcia ust i obwiedni mowy w oknie mowy +-0,6 s, przesuniecia +-1,2 s; dodatkowo
poczatek i koniec otwarcia (prog = tlo zamknietych ust + polowa rozpietosci). Dodatnie = usta PO dzwieku. Kontrola krzyzowa:
poczatek mowy w sciezce dzwiekowej wygenerowanej przez Seedance (generator synchronizuje ja z ustami; do montazu nie trafia).
ROI wyznaczone recznie na klatkach z siatka 50 px (854x480). Uzycie: python3 media/scena5/montaz/pomiar_ust_S6.py [przesuniecia.json]"""
import json, subprocess, sys
import numpy as np
W, Hh, FPS = 854, 480, 24
V = 'media/scena5/wideo/'
MIX = 'media/scena5/montaz/S6_audio_podglad_v2.mp3'
KC = json.load(open('media/scena5/montaz/S6_kontrola_czasow.json'))['kwestie']
A = json.load(open('media/scena5/montaz/S6_audio_podglad_v2.json'))
UJ = {u['ujecie'].replace('/', '-'): u for u in A['ujecia']}
# ujecie: (plik, ROI ust x0,x1,y0,y1, ROI kontrolny, kwestia Marty albo None)
ROI = {
 'UJ7-02': ('UJ7-02_v1', (462, 500, 155, 185), (462, 500, 120, 150), None),
 'UJ7-03': ('UJ7-03_v1', (480, 550, 140, 185), (480, 550, 95, 135), 'E01-S05-002'),
 'UJ7-05': ('UJ7-05_v1', (470, 560, 230, 295), (470, 560, 170, 225), 'E01-S05-003'),
 'UJ7-06': ('UJ7-06_v1', (450, 505, 185, 225), (450, 505, 150, 182), None),
 'UJ7-07': ('UJ7-07_v1', (435, 525, 270, 335), (435, 525, 215, 265), 'E01-S05-005'),
 'UJ7-08': ('UJ7-08_v1', (460, 520, 185, 225), (460, 520, 150, 182), None),
 'UJ7-09-10': ('UJ7-09-10_v1', (505, 625, 270, 335), (505, 625, 215, 265), 'E01-S05-007'),
 'UJ7-11': ('UJ7-11_v1', (465, 510, 100, 128), (465, 510, 72, 98), None),
 'UJ7-12': ('UJ7-12_v1', (475, 565, 235, 290), (475, 565, 180, 230), 'E01-S05-009'),
 'UJ7-13': ('UJ7-13_v1', (520, 560, 115, 145), (520, 560, 88, 112), None),
}
def openness(F, r):
    x0, x1, y0, y1 = r; c = F[:, y0:y1, x0:x1]
    med = np.median(c.reshape(len(c), -1), 1)[:, None, None]
    return ((c < 0.6 * med) | (c > med + 50)).mean((1, 2))
def gen_onsets(p):
    try:
        x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', '48000', '-f', 'f32le', '-']), np.float32)
    except subprocess.CalledProcessError:
        return None
    if len(x) == 0: return None
    n = 480; m = len(x) // n; db = 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9)
    on = db >= db.max() - 25; segs = []; i = 0
    while i < m:
        if on[i]:
            j = i
            while j < m and on[j]: j += 1
            if j - i >= 3: segs.append([round(i * 0.01, 2), round(j * 0.01, 2)])
            i = j
        else: i += 1
    out = []
    for a, b in segs:
        if out and a - out[-1][1] < 0.2: out[-1][1] = b
        else: out.append([a, b])
    return out
def frames(p):
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={W}:{Hh},format=gray', '-f', 'rawvideo', '-']), np.uint8)
    return x.reshape(-1, Hh, W).astype(np.float32)
def act(F, r):
    x0, x1, y0, y1 = r; c = F[:, y0:y1, x0:x1]
    return np.concatenate([[0], np.abs(np.diff(c, axis=0)).mean((1, 2))])
def sm(x, k=3): return np.convolve(x, np.ones(k) / k, 'same')
def speech_env(u, n):
    j = UJ[u]; s0 = j['start_s'] - j['wejscie_w_klipie_s']
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', MIX, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-']), np.float32)
    e = np.zeros(n); hop = 2000
    for i in range(n):
        a = int((s0 + i / FPS) * 48000)
        if a < 0 or a + hop > len(x): continue
        e[i] = np.sqrt((x[a:a + hop] ** 2).mean())
    return e
def main():
    shifts = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
    res = []
    for u, (f, rm, rc, kid) in ROI.items():
        F = frames(V + f + '.mp4'); n = len(F)
        dif = np.clip(sm(act(F, rm) - act(F, rc)), 0, None)
        m = sm(openness(F, rm))
        j = UJ[u]; cut = (j['wejscie_w_klipie_s'], j['wyjscie_w_klipie_s'])
        r = dict(ujecie=u, plik=f + '.mp4', roi_ust=rm, roi_kontrolny=rc, wycinek_K=cut)
        t = np.arange(n) / FPS
        if kid is None:
            inc = (t >= cut[0]) & (t < cut[1])
            r.update(rodzaj='glos zza kadru / bez mowy - usta maja byc zamkniete', otwarcie_srednia=round(float(m[inc].mean()), 3),
                     otwarcie_maks=round(float(m[inc].max()), 3), otwarcie_maks_K=round(float(t[inc][np.argmax(m[inc])]), 2),
                     otwarcie_min=round(float(m[inc].min()), 3), roznice_klatek_maks=round(float(dif[inc].max()), 2))
        else:
            k = next(x for x in KC if x['id'] == kid); s0, s1 = k['mowa_K_zmierzona']
            sh = shifts.get(u, 0.0)
            e = speech_env(u, n); e = sm(e)
            # przesuniecie dzwieku w montazu (sh > 0: dzwiek pozniej) -> obwiednia przesunieta
            if sh: e = np.interp(t - sh, t, e, left=0, right=0); s0, s1 = s0 + sh, s1 + sh
            w = (t >= s0 - 0.6) & (t <= s1 + 0.6)
            mm = (m - m[w].mean()) / (m[w].std() + 1e-9); ee = (e - e[w].mean()) / (e[w].std() + 1e-9)
            best = None
            for L in range(-29, 30):  # +-1,2 s
                idx = np.where(w)[0]; idx2 = idx + L; ok = (idx2 >= 0) & (idx2 < n)
                c = float(np.mean(ee[idx[ok]] * mm[idx2[ok]]))
                if best is None or c > best[1]: best = (L, c)
            zone = (t >= cut[0] - 0.5) & (t <= cut[1] + 0.5)
            lo, hi = float(np.percentile(m[zone], 10)), float(m[zone].max())
            thr = lo + 0.5 * (hi - lo)
            opn = m > thr; segs = []; i = 0
            while i < n:
                if opn[i]:
                    jj = i
                    while jj < n and opn[jj]: jj += 1
                    segs.append([round(i / FPS, 3), round(jj / FPS, 3)]); i = jj
                else: i += 1
            near = [sg for sg in segs if sg[1] >= s0 - 1.2]
            on = near[0][0] if near else None
            out_w = ((t >= cut[0]) & (t < s0 - 0.25)) | ((t > s1 + 0.25) & (t < cut[1]))
            r['otwarcie_prog'] = round(thr, 3); r['otwarcie_segmenty_K'] = segs
            r['mowa_segmenty_K'] = k['segmenty_K']
            r['mowa_generatora_segmenty_K'] = gen_onsets(V + f + '.mp4')
            r.update(rodzaj='Marta mowi w kadrze', kwestia=kid, przesuniecie_audio_s=sh, mowa_K=[round(s0, 2), round(s1, 2)],
                     opoznienie_korelacja_ms=round(best[0] * 1000 / FPS), korelacja=round(best[1], 3),
                     poczatek_ruchu_ust_K=None if on is None else round(on, 3),
                     opoznienie_poczatku_ms=None if on is None else round((on - s0) * 1000),
                     otwarcie_poza_oknem_maks=round(float(m[out_w].max()), 3) if out_w.any() else None,
                     otwarcie_w_oknie_srednia=round(float(m[(t >= s0) & (t <= s1)].mean()), 3),
                     otwarcie_poza_oknem_srednia=round(float(m[out_w].mean()), 3) if out_w.any() else None)
        res.append(r); print({k: v for k, v in r.items() if k not in ('roi_ust', 'roi_kontrolny')})
        np.save(f'/tmp/s6_ust_{u}.npy', np.stack([t, m, speech_env(u, n) if kid else np.zeros(n)]))
    json.dump(dict(opis='Pomiar ruchu ust (ROI, roznice klatek minus ROI kontrolny) vs obwiednia mowy, scena 6', ujecia=res),
              open('media/scena5/montaz/S6_pomiar_ust.json', 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    main()
