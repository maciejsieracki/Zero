#!/usr/bin/env python3
"""ZERO-E01-MIKS-011 runda 2 (ECHO-199, Q34 = A): mowa w gotowych scenach podniesiona do poziomu sceny 5 (cel -20,5 LUFS
na odcinkach mowy), bez zmiany obrazu (strumien wideo kopiowany), muzyka wzgledem pliku bez zmian, tlo bez zmian
(sc. 2 i T-10: tlo -6 dB). Koszt 0.

Metoda (korekta stemu mowy, nie calego miksu):
 1. Stem kazdej kwestii odtworzony z PLIKU ZRODLOWEGO kwestii (lista ze skryptu montazu / osi sceny): wycinek pliku
    i tempo jak w montazu (atrim, atempo) - to jedyne operacje nieliniowe w czasie.
 2. Polozenie w gotowym miksie: korelacja znormalizowana w oknie +-1 s wokol startu z osi (sc. 4: cala scena).
 3. Filtry i glosnosc z montazu (EQ, pasmo telefonu/radia, volume) odtworzone pomiarem: funkcja przenoszenia H(f) (estymator
    Wienera ze STFT, osobno dla kanalow L/P) + wzmocnienie ramkowe 43 ms (kompresor radia, przyciecia) -> skladowa kwestii
    taka, jaka jest w gotowym miksie. Kwestie dopasowywane kolejno na reszcie (nakladajace sie kwestie).
 4. Nowy miks = miks obowiazujacy (z muzyka) + (G - 1) * suma skladowych kwestii; tlo sc. 2 / T-10: + (10^(-6/20) - 1) * skladowa
    tla (petla pliku tla z montazu, dopasowana tak samo). Muzyka i reszta miksu - probka w probke bez zmian.
 5. Audio przyciete/dopelnione do dlugosci obrazu; obraz -c:v copy; AAC 192k jak w podgladach.
 6. Pomiar po: metoda z rundy 1 (pomiar_poziomow_sc0-6.py) na GOTOWYM pliku; tlo i muzyka na nowej wersji bez muzyki
    (stara wersja bez muzyki + ta sama korekta). G korygowane raz po pierwszym pomiarze i obnizane, gdy TP > -1,0 dBTP.
Uzycie (z katalogu repozytorium): python3 media/miks_kontrola/korekta_mowy_runda2.py [1 2 3 T10 4 6]"""
import hashlib, json, os, re, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, 'narzedzia'); sys.path.insert(0, 'media/scena4/montaz')
F = 'media/E01_ADAM_sceny_finalne/'; P = 'media/muzyka/E01/podglad/'; M = 'media/muzyka/E01/'
TMP = tempfile.mkdtemp(prefix='mowa_r2_')
CEL = -20.5
src = open('media/miks_kontrola/pomiar_poziomow_sc0-6.py').read().replace('\nmain()\n', '\n')
R1 = {'__name__': 'r1'}; exec(src, R1)
R1_WYN = {d['id']: d for d in json.load(open('media/miks_kontrola/pomiar_poziomow_sc0-6.json'))}


def dec(p, sr, ch=2, a=None, b=None, tempo=1.0):
    f = []
    if a is not None: f.append(f'atrim={a}:{b},asetpts=PTS-STARTPTS')
    if tempo != 1.0: f.append(f'atempo={tempo}')
    f.append(f'aresample={sr}')
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0', '-af', ','.join(f), '-ac', str(ch), '-f', 'f32le', '-'])
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    return x.reshape(-1, ch) if ch > 1 else x


def sr_of(p): return int(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=sample_rate', '-of', 'csv=p=0', p]))
def vdur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=duration', '-of', 'csv=p=0', p]))
def md5v(p): return subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:v:0', '-c', 'copy', '-f', 'md5', '-']).decode().strip()


# ---------- listy kwestii (zrodla: skrypty montazu / osie) ----------
def kw_sc1():
    return [dict(id='VERA szept', plik='media/elevenlabs_nowe/E01_S03_vera_norweski/E01-S03-001_VERA_NO_szept.mp3', start=33.69)]


def kw_sc2():
    import zloz_audio_scena1_pod_wideo_v10 as V
    out = []
    for e in V.ev:
        if e.get('kind') != 'dialog': continue
        d = dict(id=f"{e['who']} {os.path.basename(e['path'])[:12]}", plik=e['path'], start=e['start'], tempo=e.get('tempo', 1.0))
        if e.get('trim'): d.update(a=0.0, b=e['trim'])
        out.append(d)
    return out


def kw_sc3():
    s = open('media/scena2/miks_podglad_scena2.py').read()
    blok = s[s.index('U = {'):s.index('\n}\n', s.index('U = {')) + 3]
    MED = 'media'; g = dict(os=os, EF=MED + '/elevenlabs_nowe/efekty', HI=MED + '/elevenlabs_historia', MED=MED,
                            MC=MED + '/elevenlabs_nowe/E01_S02_marta_czysta/izolowane')
    exec(blok, g); t = 0.0; out = []
    for k, (zap, dl, t0, ev) in g['U'].items():
        for p, vol, st, glos in ev:
            if glos: out.append(dict(id=f'{k} {os.path.basename(p)[:18]}', plik=p, start=t + st))
        t += dl
    return out


def kw_T10():
    d = json.load(open('media/wstawkaT10/montaz/T10_os_v7.json'))
    return [dict(id=f"{os.path.basename(k['plik'])[:10]} {k['plik_od_s']}-{k['plik_do_s']}", plik=k['plik'], a=k['plik_od_s'], b=k['plik_do_s'],
                 start=k['start_s']) for k in d['glos']['kawalki']]


def kw_sc4():
    import naloz_glos as N
    return [dict(id=k, plik=p, start=None) for k, (p, od) in N.Q.items()]


def kw_sc6():
    d = json.load(open('media/scena5/montaz/S6_os_v4.json'))
    return [dict(id=f"{z['id']}/{z['czesc']}", plik='media/elevenlabs_historia/' + z['plik'], a=z['czas_pliku_od_s'], b=z['czas_pliku_do_s'],
                 start=z['start_s']) for z in d['zdarzenia'] if z['rodzaj'] == 'kwestia']


T10_TLO = dict(plik='media/elevenlabs_projekt/tla/S6_tlo_studio_TV_2026-12-05T09-01-58.mp3')
SC2_TLO = dict(plik='media/elevenlabs_projekt/tla/S1_tlo_ulica_Warszawa_tramwaj_2026-11-27T14-20-08.mp3')

SCENY = {
 '1': dict(baza=P + 'E01_SCENA01_z_muzyka_podglad_v1.mp4', bez=F + 'E01_SCENA01_ADAM_Oslo_BSL4.mp4', wyj=F + 'E01_SCENA01_ADAM_Oslo_BSL4_v2',
           kw=kw_sc1, tlo=None, r1='1', z_muzyka=True),
 '2': dict(baza=P + 'E01_SCENA02_z_muzyka_podglad_v3.mp4', bez=F + 'E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina.mp4',
           wyj=F + 'E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2', kw=kw_sc2, tlo=SC2_TLO, r1='2', z_muzyka=True),
 '3': dict(baza=P + 'E01_SCENA03_z_muzyka_podglad_v2.mp4', bez=F + 'E01_SCENA03_ADAM_Centrum_PSE_Normalna_sroda.mp4',
           wyj=F + 'E01_SCENA03_ADAM_Centrum_PSE_Normalna_sroda_v2', kw=kw_sc3, tlo=None, r1='3', z_muzyka=True),
 'T10': dict(baza=F + 'E01_WSTAWKA_T10_ADAM_serwis_TV_v7.mp4', bez='media/wstawkaT10/montaz/T10_v7_bez_muzyki.mp4',
             wyj=F + 'E01_WSTAWKA_T10_ADAM_serwis_TV_v8', kw=kw_T10, tlo=T10_TLO, r1='T10', z_muzyka=True),
 '4': dict(baza=P + 'E01_SCENA04_z_muzyka_podglad_v2.mp4', bez=F + 'E01_SCENA04_ADAM_Szpital_Aga.mp4', wyj=F + 'E01_SCENA04_ADAM_Szpital_Aga_v2',
           kw=kw_sc4, tlo=None, r1='4', z_muzyka=True),
 '6': dict(baza=F + 'E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v4.mp4', bez='media/scena5/montaz/SCENA6_v4_bez_muzyki.mp4',
           wyj=F + 'E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v5', kw=kw_sc6, tlo=None, r1='6', z_muzyka=True),
}

# ---------- dopasowanie skladowej ----------
NF, HOP = 2048, 1024
WIN = np.sqrt(np.hanning(NF + 1)[:NF])


def stft(x):
    n = int(np.ceil(len(x) / HOP)) + 1; xp = np.zeros((n + 1) * HOP + NF); xp[NF // 2:NF // 2 + len(x)] = x
    idx = np.arange(NF)[None, :] + HOP * np.arange(n + 1)[:, None]
    return np.fft.rfft(xp[idx] * WIN, axis=1)


def istft(X, L):
    fr = np.fft.irfft(X, NF, axis=1) * WIN; out = np.zeros(HOP * len(X) + NF)
    for i, f in enumerate(fr): out[i * HOP:i * HOP + NF] += f
    return out[NF // 2:NF // 2 + L]


def lokalizuj(y, c, sr, start, zakres):
    """y mono miksu, c mono klipu; zwraca probke startu i wsp. korelacji znormalizowanej"""
    if start is None: i0, i1 = 0, len(y) - len(c)
    else: i0, i1 = max(0, int((start - zakres) * sr)), min(len(y) - len(c), int((start + zakres) * sr))
    seg = y[i0:i1 + len(c)]; n = len(seg) + len(c)
    nf = 1 << int(np.ceil(np.log2(n)))
    cc = np.fft.irfft(np.fft.rfft(seg, nf) * np.conj(np.fft.rfft(c, nf)), nf)[:i1 - i0 + 1]
    e = np.concatenate([[0], np.cumsum(seg ** 2)]); loc = e[len(c):len(c) + len(cc)] - e[:len(cc)]
    rho = cc / np.sqrt(np.maximum(loc, 1e-12) * np.dot(c, c)); k = int(np.argmax(rho))
    return i0 + k, float(rho[k])


def dopasuj(Y, clip, pos, sr, wygladz=1):
    """Y: reszta miksu (n,2); clip mono; pos: start. Zwraca skladowa (n,2) i miary jakosci."""
    n = len(Y); a = max(0, pos - int(0.1 * sr)); b = min(n, pos + len(clip) + int(0.3 * sr))
    out = np.zeros((n, 2)); q = {}; s0 = pos - a
    for ch in range(2):
        cl = clip[:, ch] if clip.ndim == 2 else clip
        x = np.zeros(b - a); x[s0:s0 + len(cl)] = cl[:len(x) - s0]
        X = stft(x); Ex = np.abs(X) ** 2
        Yc = stft(Y[a:b, ch])
        H = np.sum(np.conj(X) * Yc, 0) / (np.sum(Ex, 0) + 1e-3 * np.max(np.sum(Ex, 0)))
        S = X * H[None, :]
        es = np.sum(np.abs(S) ** 2, 1); g = np.real(np.sum(np.conj(S) * Yc, 1)) / np.maximum(es, 1e-20)
        wazne = es > 1e-4 * es.max(); gm = np.median(g[wazne]) if wazne.any() else 1.0
        g = np.where(wazne, np.clip(g, 0, 1.5), gm)
        if wygladz > 1: g = np.convolve(g, np.ones(wygladz) / wygladz, 'same')
        S *= g[:, None]
        s = istft(S, b - a); out[a:b, ch] = s
        r = Y[a:b, ch] - s; m = slice(s0, s0 + len(clip))
        q[f'wyjasniona_energia_{"LP"[ch]}'] = round(float(1 - np.sum(r[m] ** 2) / np.sum(Y[a:b, ch][m] ** 2)), 3)
    return out, q


def skladowe(Y, sr, kw):
    res = Y.copy(); suma = np.zeros_like(Y); lista = []
    ym = Y.mean(1)
    for k in kw:
        c = dec(k['plik'], sr, 1, k.get('a'), k.get('b'), k.get('tempo', 1.0))
        pos, rho = lokalizuj(res.mean(1), c, sr, k['start'], 1.0)
        s, q = dopasuj(res, c, pos, sr)
        res -= s; suma += s
        lista.append(dict(id=k['id'], plik=k['plik'], start_z_osi_s=k['start'], start_znaleziony_s=round(pos / sr, 3), korelacja=round(rho, 3),
                          poziom_skladowej_RMS_dBFS=round(float(10 * np.log10(np.mean(s[pos:pos + len(c)] ** 2) + 1e-20)), 1), **q))
    return suma, lista


def tlo_skladowa(Y, sr, plik, n, B):
    # petla jak w montazu: aloop na zdekodowanych probkach (Z.build) / -stream_loop (T-10, tu bez petli: 23,5 s < 30 s)
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', plik, '-af', f'aloop=loop=-1:size=2000000000,atrim=0:{n / sr + 0.1},aresample={sr}',
                                   '-ac', '2', '-f', 'f32le', '-'])
    c = np.frombuffer(raw, np.float32).astype(np.float64).reshape(-1, 2)
    # przesuniecie tla w miksie (T-10: ok. 5 ms): korelacja odcinka 0,5-3,0 s pliku tla z wersja bez muzyki w oknie +-0,2 s
    i0 = int(0.5 * sr); seg = c[i0:i0 + int(2.5 * sr)].mean(1)
    pos, rho = lokalizuj(B.mean(1), seg, sr, 0.5, 0.2); lag = pos - i0   # na wersji bez muzyki (w T-10 dzingiel 0-2,9 s)
    c = np.vstack([np.zeros((lag, 2)), c])[:n] if lag >= 0 else c[-lag:][:n]
    if len(c) < n: c = np.vstack([c, np.zeros((n - len(c), 2))])
    s, q = dopasuj(Y, c, 0, sr, wygladz=23)   # wzmocnienie ramkowe wygladzone ~0,5 s (tlo ma staly poziom poza fade)
    q.update(przesuniecie_tla_ms=round(1000 * lag / sr, 2), korelacja_odcinka=round(rho, 3))
    return s, q


def zapisz(path_mp4, baza, x, sr):
    w = os.path.join(TMP, 'a.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', w],
                   input=x.astype(np.float32).tobytes(), check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', baza, '-i', w, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '192k', '-movflags', '+faststart', path_mp4], check=True)


def wav_tmp(x, sr, name):
    w = os.path.join(TMP, name)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', w],
                   input=x.astype(np.float32).tobytes(), check=True)
    return w


def pomiar(scid, plik, bez_wav):
    """metoda rundy 1 (te same parametry okien); mowa na gotowym pliku, tlo i muzyka z nowej wersji bez muzyki"""
    cfg = next(z for z in R1['POZ'] if z['id'] == R1_WYN[scid]['id'])
    I, TP, LRA, _ = R1['ebur'](plik)
    _, _, _, Ms = R1['ebur'](plik)
    t_c = Ms[:, 0] - 0.2; w0, w1 = cfg['p1'] - 0.3, cfg['p2'] + 0.3
    okn = (t_c >= w0) & (t_c <= w1) & (Ms[:, 0] >= 0.4); Mw = Ms[okn, 1]
    thr = max(np.percentile(Mw, 10) + 10, np.percentile(Mw, 95) - 20); mow = okn & (Ms[:, 1] >= thr)
    mowa = R1['gated'](Ms[mow, 1])
    # tlo na wersji bez muzyki (ta sama regula)
    _, _, _, Mb = R1['ebur'](bez_wav); xb = R1['dec'](bez_wav); SR = R1['SR']
    tb = Mb[:, 0] - 0.2; oknb = (tb >= w0) & (tb <= w1) & (Mb[:, 0] >= 0.4); Mwb = Mb[oknb, 1]
    thb = max(np.percentile(Mwb, 10) + 10, np.percentile(Mwb, 95) - 20); mb = oknb & (Mb[:, 1] >= thb)
    mowa_bez = R1['gated'](Mb[mb, 1])
    tm = tb[mb]; kand = oknb & ~mb
    if len(tm): kand &= np.array([np.min(np.abs(tm - t)) for t in tb]) >= 0.5
    blk = int(0.4 * SR)
    rms = [R1['db'](np.sqrt(np.mean(xb[int((t - 0.2) * SR):int((t - 0.2) * SR) + blk] ** 2))) for t in tb[kand]]
    tlo = dict(blokow=len(rms), RMS_mediana_dBFS=round(float(np.median(rms)), 1), M_mediana_LUFS=round(float(np.median(Mb[kand, 1])), 1)) if len(rms) >= 5 else None
    # muzyka: regresja (gotowy plik - nowa wersja bez muzyki) wzgledem pliku muzyki, okna jak w rundzie 1
    if 'okna' in cfg: okna = cfg['okna']
    else:
        p1, p2 = cfg['p1'], cfg['p2']; T = len(xb) / SR
        okna = {'przed_pierwsza': (2.1, p1 - 0.6), 'pod_dialogiem': (p1 + 0.2, p2 - 0.2), 'po_ostatniej': (p2 + 0.6, T - 2.2)}
        okna.update(cfg.get('okna_dodatkowe', {}))
    reg, _, _ = R1['regresja'](plik, bez_wav, cfg['muz'], okna, cfg.get('dokl'))
    # tlo na TYCH SAMYCH blokach co przed (bloki ciszy wybrane na starej wersji bez muzyki, regula rundy 1)
    _, _, _, Mo = R1['ebur'](cfg['bez']); xo = R1['dec'](cfg['bez'])
    to = Mo[:, 0] - 0.2; okno_ = (to >= w0) & (to <= w1) & (Mo[:, 0] >= 0.4); Mwo = Mo[okno_, 1]
    tho = max(np.percentile(Mwo, 10) + 10, np.percentile(Mwo, 95) - 20); mo = okno_ & (Mo[:, 1] >= tho)
    ko = okno_ & ~mo
    if mo.any(): ko &= np.array([np.min(np.abs(to[mo] - t)) for t in to]) >= 0.5
    nn = min(len(xo), len(xb))
    rr = lambda x: [R1['db'](np.sqrt(np.mean(x[int((t - 0.2) * SR):int((t - 0.2) * SR) + blk] ** 2))) for t in to[ko] if int((t - 0.2) * SR) + blk <= nn]
    ro, rn = rr(xo), rr(xb)
    tlo_ts = dict(blokow=len(ro), RMS_mediana_przed_dBFS=round(float(np.median(ro)), 1), RMS_mediana_po_dBFS=round(float(np.median(rn)), 1),
                  roznica_mediana_dB=round(float(np.median(np.array(rn) - np.array(ro))), 2)) if len(ro) >= 5 else None
    return dict(calosc_I_LUFS=I, true_peak_dBTP=TP, mowa_LUFS=mowa, mowa_LUFS_wersja_bez_muzyki=mowa_bez, blokow_mowy=int(mow.sum()), tlo=tlo, tlo_te_same_bloki=tlo_ts,
                muzyka_dB_wzgl_pliku={k: (v['wzmocnienie_dB'] if v else None) for k, v in reg.items()},
                muzyka_R2={k: (v['R2'] if v else None) for k, v in reg.items()})


def scena(scid):
    c = SCENY[scid]; baza = c['baza']; sr = sr_of(baza)
    L = int(round(vdur(baza) * sr))
    Y = dec(baza, sr); B = dec(c['bez'], sr)
    def dl(x):
        return x[:L] if len(x) >= L else np.vstack([x, np.zeros((L - len(x), 2))])
    Y, B = dl(Y), dl(B)
    kw = c['kw']()
    S, lista = skladowe(Y, sr, kw)
    korekta_tla = np.zeros_like(Y); q_tla = None
    if c['tlo']:
        Tl, q_tla = tlo_skladowa(Y - S, sr, c['tlo']['plik'], L, B - S)
        korekta_tla = (10 ** (-6 / 20) - 1) * Tl
    r1 = R1_WYN[c['r1']]
    przed = r1['mowa']['mowa_LUFS_w_wersji_z_muzyka']
    G_dB = CEL - przed; historia = []
    for it in range(5):
        g = 10 ** (G_dB / 20)
        nowy = Y + (g - 1) * S + korekta_tla; nowy_bez = B + (g - 1) * S + korekta_tla
        out = c['wyj'] + '.mp4'; zapisz(out, baza, nowy, sr); bez_wav = wav_tmp(nowy_bez, sr, f'bez_{scid}.wav')
        m = pomiar(c['r1'], out, bez_wav); historia.append(dict(G_dB=round(G_dB, 2), mowa_LUFS=m['mowa_LUFS'], TP=m['true_peak_dBTP']))
        print(scid, historia[-1], flush=True)
        nG = G_dB
        if m['true_peak_dBTP'] > -1.0: nG = G_dB - (m['true_peak_dBTP'] + 1.0) - 0.15
        elif abs(m['mowa_LUFS'] - CEL) > 0.3 and it < 2: nG = G_dB + (CEL - m['mowa_LUFS'])
        if abs(nG - G_dB) < 0.05: break
        G_dB = nG
    pr = dict(calosc_I_LUFS=r1.get('calosc_wersja_z_muzyka', r1['calosc'])['I_LUFS'], true_peak_dBTP=r1.get('calosc_wersja_z_muzyka', r1['calosc'])['true_peak_dBTP'],
              mowa_LUFS=przed, tlo=r1['tlo'] and dict(RMS_mediana_dBFS=r1['tlo']['RMS_mediana_dBFS'], M_mediana_LUFS=r1['tlo']['M_mediana_LUFS']),
              muzyka_dB_wzgl_pliku={k: (v['wzmocnienie_dB'] if v else None) for k, v in r1['muzyka']['okna'].items()})
    md = dict(zrodlo=md5v(baza), wynik=md5v(out))
    j = dict(plik=os.path.basename(out), temat='ZERO-E01-MIKS-011 runda 2', decyzja='ECHO-199 (Q34 = A)',
             wersja_z_muzyka=c['z_muzyka'], baza_z_muzyka=baza, baza_bez_muzyki=c['bez'], skrypt='media/miks_kontrola/korekta_mowy_runda2.py',
             metoda='miks obowiazujacy + (G-1) x skladowe kwestii odtworzone z plikow zrodlowych (H(f) + wzmocnienie ramkowe); muzyka i reszta bez zmian',
             cel_mowy_LUFS=CEL, G_mowy_dB=round(G_dB, 2), tlo_dB=(-6.0 if c['tlo'] else 0.0), dopasowanie_tla=q_tla,
             iteracje=historia, kwestie=lista, dlugosc_obrazu_s=round(vdur(baza), 4), dlugosc_audio_s=round(L / sr, 4), czestotliwosc_Hz=sr,
             md5_obrazu=dict(md, zgodne=md['zrodlo'] == md['wynik']), przed=pr, po=m)
    if c['z_muzyka'] and scid in ('1', '2', '3', '4'):
        j['uwaga'] = 'wersja Z MUZYKA (ECHO-197 Q33 = A): baza = podglad z muzyka; zastepuje podglad i plik bez muzyki w sceny_finalne'
    json.dump(j, open(c['wyj'] + '.json', 'w'), ensure_ascii=False, indent=1)
    return j


if __name__ == '__main__':
    for s in (sys.argv[1:] or list(SCENY)):
        j = scena(s)
        print(json.dumps({k: j[k] for k in ('plik', 'G_mowy_dB', 'przed', 'po', 'md5_obrazu')}, ensure_ascii=False))
