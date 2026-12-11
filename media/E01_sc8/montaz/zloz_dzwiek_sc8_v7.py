#!/usr/bin/env python3
"""Dzwiek sceny 8 v7 (0 USD, bez API): jak v6 (v1-v6 nietkniete), z poprawkami montazu v4 wg EVAL v3:
(1) rytm 19,7-41,1 s: UJ9-05 start +8 kl., UJ9-06 start +18 kl. i koniec -34 kl. (razem -60 kl. = -2,5 s; w tych miejscach nie ma kwestii, kwestie
    kotwiczone w klipach jak dotad, wiec usta pasuja jak w v3); scena 77,04 s;
(2) poczatek: dodany cichy room tone (szum rozowy 100-4000 Hz, -52 dBFS RMS; ambient z pliku jest prawie niema, rzadkie piki) od 0 s, narastanie 0,3 s, opadanie 1,5-6 s;
    muzyka wchodzi wolniej (narastanie w dB 4 s zamiast liniowo 2 s), wiec pierwsza nuta nie jest skokiem z ciszy;
(3) koniec: muzyka 1:1 (plik 76,98 s ma wlasny zanik 72-76 s),  room tone w ostatnich ok. 9 s (narastanie L-9...L-4 s, zanik 0,35 s); ostatnie sekundy nie spadaja do -55...-70 dBFS.
Wynik: media/audio_scen/E01/E01_SCENA08_{audio,stem_*,os}_v7.*
Uzycie: python3 -I media/E01_sc8/montaz/zloz_dzwiek_sc8_v7.py"""
import json, os, subprocess, sys
import numpy as np
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
os.chdir(ROOT)
sys.path.insert(0, 'media/audio_scen/E01')
import zloz_audio_sc7_sc8_v3 as A   # noqa: E402  (funkcje i stale v3; import nie uruchamia budowania)
W, SR, FPS = A.W, A.SR, A.FPS
OUT = A.OUT
SUF = '_v7'
if os.path.exists(OUT + f'E01_SCENA08_audio{SUF}.flac'):
    sys.exit('E01_SCENA08_audio_v7.flac istnieje - nie nadpisuje (nowy numer _vN)')
f = lambda n: n / FPS
# ujecie, dlugosc klipu (karta), in [s], out [s]  (klatki: in/out = k/24)
UJ = [('UJ9-01', 4, f(7), 4.0), ('UJ9-02', 8, 0.0, f(95)), ('UJ9-03', 7, 0.0, 7.0), ('UJ9-04', 5, 0.0, 5.0),
      ('UJ9-05', 9, f(8), f(142)),            # klip lokalny UJ9-05_lokalny_v2 (142 kl., przenikanie 4 kl. na szwie), bez ruchu ust
      ('UJ9-06', 11, f(42), f(218)), ('UJ9-07', 6, 0.0, 6.0), ('UJ9-08', 5, 0.0, 5.0),   # UJ9-07 = klip _r2 (145 kl.), uzyte 144
      ('UJ9-09', 4, 0.0, f(70)),             # usta Tomka 2,25-2,72 s: wczesniej ciete w 2,417 s
      ('UJ9-10', 8, f(17), f(190)), ('UJ9-11/12', 7, 0.0, f(125)), ('UJ9-13', 6, f(53), 6.0),
      ('UJ9-14', 6, 0.0, 6.0), ('UJ9-15', 4, 0.0, 4.0), ('UJ9-16', 4, 1.5, 2.5), ('UJ9-17', 4, 0.0, f(80))]
E, N3, HIST = A.E, A.N3, A.HIST
# id, postac, plik, ujecie, otwarcie ust w klipie [s] (POMIAR), wyciecie, korekta dB, status, tekst
KW = [
    ('E01-S06-001', 'DYZURNA', N3 + 'E01-S06-001_v3.mp3', 'UJ9-02', 1.67, None, 0, None, 'Marta -- masz pilny na wewnętrznym. Numer trzy.'),
    ('E01-S06-002', 'MARTA', E + 'E01-S06-002_v2.mp3', 'UJ9-04', 2.96, None, 0, None, 'Kowalska, słucham.'),
    ('E01-S06-003', 'MARTA', E + 'E01-S06-003_v2.mp3', 'UJ9-06', 4.25, None, -1.5, None, 'Kiedy?'),
    ('E01-S06-004', 'MARTA', E + 'E01-S06-004.mp3', 'UJ9-07', 1.45, None, 0, None, 'Rozumiem. Przekażę dalej.'),
    ('E01-S06-005', 'TOMEK', E + 'E01-S06-005_v2.mp3', 'UJ9-09', 2.25, None, 0, None, 'Co?'),
    ('E01-S06-006', 'MARTA', E + 'E01-S06-006_v4.mp3', 'UJ9-10', 1.40, None, 0, None,
     'Ares IV milczy od czterdziestu ośmiu godzin. ESA nie ma kontaktu. Z Piotrem też.'),
    ('E01-S06-007', 'TOMEK', E + 'E01-S06-007.mp3', 'UJ9-11/12', 2.04, None, 0, None, 'Pewnie zakłócenia. Zdarzało się.'),
    ('E01-S06-008', 'MARTA', E + 'E01-S06-008.mp3', 'UJ9-13', 2.55, None, 0, None, 'Tak. Pewnie zakłócenia.'),
]
PARY = A.S8_PARY
CF = lambda opis, p, crop, u, tc, cel, flt, fo: (opis, p, crop, u, tc, cel, flt, fo, None)
EF = [
    CF('dlugopis odlozony na blat', A.FX + 'S8_dlugopis_na_blat_v1.mp3', (0.3, 0.75), 'UJ9-03', 3.0, ('peak', -34), None, 0.1),
    CF('krzeslo obrotowe: Marta wstaje', A.S6SFX + 'S6_krzeslo_obrotowe_skrzyp_v1.mp3', (0.0, 1.2), 'UJ9-03', 3.8, ('lufs', -42, -30), 'lp6k', 0.2),
    CF('sluchawka zdjeta z widelek (obraz: unosi sie ok. 1,3 s)', A.FX + 'S8_sluchawka_podniesienie_v1.mp3', None, 'UJ9-04', 1.3, ('peak', -30), None, 0.1),
    CF('sluchawka odlozona na widelki (obraz: ladowanie ok. 4,95 s)', A.FX + 'S8_sluchawka_odlozenie_v1.mp3', None, 'UJ9-07', 5.1, ('peak', -28), None, 0.1),
    CF('krzeslo obrotowe: Marta siada (obraz: siada ok. 3,6 s)', A.S6SFX + 'S6_krzeslo_obrotowe_skrzyp_v1.mp3', (0.0, 1.2), 'UJ9-14', 3.6, ('lufs', -42, -30), 'lp6k', 0.2),
    CF('klawisze - powrot do pracy (jak sc. 6)', A.BIURO, (9.0, 10.5), 'UJ9-17', 1.0, ('lufs', -46), 'hp120', 0.2),
]
TL, MUZ = A.S8_TLA, A.S8_MUZ
BED_RMS_DB = -52.0   # v7: cichy room tone (szum rozowy 100-4000 Hz, bez nowych nagran), tylko na poczatku i na koncu sceny
def bed(Ld):
    # szum rozowy: ksztalt widma 1/f w FFT, ziarno stale (powtarzalnosc); potem pasmo 100-4000 Hz i poziom RMS
    rng = np.random.default_rng(8); N = int(Ld * SR); X = np.fft.rfft(rng.standard_normal(N)); fr = np.fft.rfftfreq(N, 1 / SR)
    X[1:] /= np.sqrt(fr[1:]); y = np.fft.irfft(X, N).astype(np.float32)
    y = A.sosfilt(A.butter(2, 100, 'hp', fs=SR, output='sos'), y); y = A.sosfilt(A.butter(2, 4000, 'lp', fs=SR, output='sos'), y).astype(np.float32)
    y = y * (10 ** (BED_RMS_DB / 20) / np.sqrt(np.mean(y ** 2)))
    tt = np.arange(N) / SR; ease = lambda u: 0.5 - 0.5 * np.cos(np.pi * np.clip(u, 0, 1))
    lead = np.minimum(1.0, tt / 0.3) * (1 - ease((tt - 1.5) / 4.5))      # od 0 s (narastanie 0,8 s), opadanie 1,5-6 s
    tail = ease((tt - (Ld - 9.0)) / 5.0) * np.clip((Ld - tt) / 0.35, 0, 1)   # narastanie od L-9 s do L-4 s, trzymane, zanik 0,35 s
    return (y * np.maximum(lead, tail)).astype(np.float32)
TL = [(o_, p_, c_, ('UJ9-01', f(7)), ('UJ9-17', f(80)), *r_) for (o_, p_, c_, _a, _b, *r_) in TL]   # tlo od pierwszej do ostatniej klatki

st, L, rows = A.os_ujec(UJ); n = int(round(L * SR)) + 1
mowa = np.zeros(n, np.float32); tlo = np.zeros(n, np.float32); ef = np.zeros(n, np.float32)
kw_os = []; d0 = d1 = None
for k, who, p, u, w, crop, kor, status, txt in KW:
    x = A.seg(p, crop); x = A.filt(x, 'hp70'); x = A.fade(x, 0.005, 0.01)
    sg = W.speech_segments(x); a, b = sg[0][0], sg[-1][1]
    mg = []
    for a_, b_ in sg:   # frazy: scalanie przerw < 0,3 s
        if mg and a_ - mg[-1][1] < 0.3: mg[-1][1] = b_
        else: mg.append([a_, b_])
    sg = mg
    lm = A.lufs_arr(x[int(a * SR):int(b * SR)])
    g0 = A.MOWA_MONO - lm + kor; tp0 = A.tp_arr(x * 10 ** (g0 / 20))
    g = g0 - max(0.0, tp0 - A.TP_KWESTII); x = x * 10 ** (g / 20)
    an = sg[1][0] if (k == 'E01-S06-008' and len(sg) > 1) else a   # 008: na ruchu ust Marty ma byc "Pewnie zakłócenia." (druga fraza)
    t0 = A.at(st, u, w) - an
    if k == 'E01-S06-008' and len(sg) > 1:   # "Pewnie zakłócenia." +2 dB osobno od "Tak." (rampa 40 ms w srodku przerwy), TP <= TP_KWESTII
        mid = int(((sg[0][1] + sg[1][0]) / 2) * SR); r_ = int(0.04 * SR); b2, bt = 2.4, -5.0   # Pewnie +2,4 dB; "Tak." -5 dB (byla ok. 7 dB glosniejsza)
        pk2 = np.abs(x[mid:]).max()
        b2 = min(b2, 20 * np.log10(10 ** (A.TP_KWESTII / 20) / pk2)) if pk2 > 0 else b2
        gm = np.ones(len(x), np.float32); gm[:mid - r_ // 2] = 10 ** (bt / 20); gm[mid + r_ // 2:] = 10 ** (b2 / 20)
        gm[mid - r_ // 2:mid + r_ // 2] = 10 ** (np.linspace(bt, b2, r_) / 20)
        x = x * gm; boost008 = round(float(b2), 2)
    A.put(mowa, x, t0)
    fr = [[round(t0 + s_[0], 3), round(t0 + s_[1], 3)] for s_ in sg]
    kw_os.append(dict(id=k, postac=who, tekst_scenariusza=txt, plik=p, wyciecie_pliku_s=crop, ujecie=u,
                      start_pliku_s=round(t0, 3), koniec_pliku_s=round(t0 + len(x) / SR, 3),
                      mowa_od_s=round(t0 + a, 3), mowa_do_s=round(t0 + b, 3), okno_ust_w_klipie_s=[w, round(w + b - an, 2)],
                      otwarcie_ust_pomiar_s=w, zakotwiczenie_s=round(t0 + an, 3), frazy_s=fr, miesci_sie_w_klipie=bool(w + b - an <= st[u][2] + 1e-6),
                      lufs_mowy_pliku_mono=round(lm, 2), wzmocnienie_dB=round(g, 2), korekta_zamierzona_dB=kor,
                      cel_stereo_LUFS=round(A.MOWA_LUFS + kor, 1), tp_kwestii_dBTP=round(tp0 - (g0 - g), 2),
                      obnizenie_przez_szczyt_dB=round(g0 - g, 2), status='gotowa',
                      podbicie_drugiej_frazy_dB=(boost008 if k == 'E01-S06-008' else None)))
    d0 = t0 + a if d0 is None else min(d0, t0 + a); d1 = t0 + b if d1 is None else max(d1, t0 + b)
ef_os = []
for opis, p, crop, u, tc, cel, fl, fo, status in EF:
    typ, v = cel[0], cel[1]; cap = cel[2] if len(cel) > 2 else None
    x = A.filt(A.seg(p, crop), fl or 'hp70'); x = A.fade(x, 0.005, fo)
    on = A.onset(x); pk = 20 * np.log10(np.abs(x).max() + 1e-12)
    g = (v - A.lufs_arr(x)) if typ == 'lufs' else (v - pk)
    if cap is not None: g = min(g, cap - pk)
    g += A.EF_DB; x = x * 10 ** (g / 20)
    t0 = max(0.0, A.at(st, u, tc) - on)
    A.put(ef, x, t0)
    ef_os.append(dict(opis=opis, plik=p, wyciecie_pliku_s=crop, ujecie=u, moment_w_klipie_s=tc, start_s=round(t0, 3),
                      koniec_s=round(t0 + len(x) / SR, 3), szczyt_dBFS=round(float(20 * np.log10(np.abs(x).max() + 1e-12)), 1),
                      filtr=fl, status='gotowy'))
tl_os = []
for opis, p, crop, (u0, c0), (u1, c1), lu, fi, fo, fl in TL:
    a, b = A.at(st, u0, c0), A.at(st, u1, c1)
    x = A.filt(A.seg(p, crop), fl); x = A.petla(x, b - a, 1.0); x = x * 10 ** ((lu - A.lufs_arr(x)) / 20)
    x = x * 10 ** ((A.TLO_M_MED - A.mediana_M(x)) / 20)
    x = A.fade(x, fi, fo)
    A.put(tlo, x, a)
    tl_os.append(dict(opis=opis, plik=p, odcinek_petli_s=crop, od_s=round(a, 3), do_s=round(b, 3), filtr=fl,
                      poziom='mediana M %.1f LUFS stereo (jak v3)' % A.TLO_M_MED_STEREO))
_b = bed(L); tlo[:len(_b)] += _b[:len(tlo)]   # v7: room tone na poczatku i koncu
mz = W.load(A.S8_MUZ)[:int(L * SR)]   # v7: scena 77,04 s ~ plik 76,98 s: 1:1, bez powtorzenia i bez dodatkowego zaniku (plik ma wlasny zanik 72-76 s)
mz_info = dict(plik=A.S8_MUZ, metoda='1:1 (scena ~ dlugosc pliku), narastanie w dB 4 s', powtorzenie=None)
env = np.zeros(n, np.float32); env[:len(mz)] = A.obwiednia_muzyki(len(mz) / SR, d0, d1)
t_ = np.arange(len(mz)) / SR; fi_ = t_ < 4.0
env[:len(mz)][fi_] /= np.maximum(t_[fi_] / 2.0, 1e-6).clip(max=1.0)   # zdejmij liniowe narastanie 2 s z v6
env[:len(mz)][fi_] *= (10 ** (-30 * (1 - t_[fi_] / 4.0) / 20)) * np.minimum(1.0, t_[fi_] / 0.3)   # nowe: -30 dB -> 0 dB w 4 s (dB-liniowo)
mref = np.zeros(n, np.float32); mref[:len(mz)] = mz
muz = mref * env
mix = mowa + tlo + ef + muz
base = OUT + 'E01_SCENA08_'
for nm, x in (('mowa', mowa), ('tlo', tlo), ('efekty', ef), ('muzyka', muz)):
    W.write_wav(base + f'stem_{nm}{SUF}.flac', x, codec='flac')
W.write_wav(base + f'audio{SUF}.flac', np.stack([mix, mix], 1), codec='flac')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base + f'audio{SUF}.flac', '-c:a', 'libmp3lame', '-b:a', '192k',
                base + f'audio{SUF}.mp3'], check=True)
os_ = dict(opis='Scena 8: audio v7 (pod klipy z lokalnymi poprawkami i pomiarem ust; v1-v3 bez zmian); os montazu wideo',
           skrypt='media/E01_sc8/montaz/zloz_dzwiek_sc8_v7.py', fps=FPS, dlugosc_s=round(L, 4), sr=SR,
           klipy_lokalne={'UJ9-05': 'UJ9-05_lokalny_v2.mp4', 'UJ9-07': 'UJ9-07_r2.mp4', 'UJ9-10': 'UJ9-10_r3.mp4'},
           pliki=dict(mix=base + f'audio{SUF}.flac', odsluch=base + f'audio{SUF}.mp3',
                      stemy={k_: base + f'stem_{k_}{SUF}.flac' for k_ in ('mowa', 'tlo', 'efekty', 'muzyka')}),
           zasady=dict(mowa_lufs_stereo=A.MOWA_LUFS, mowa_lufs_kwestii_mono=round(A.MOWA_MONO, 2),
                       pomiar_kwestii='odcinek mowy (bez ciszy)', tp_kwestii_max_dBTP=A.TP_KWESTII, efekty_dB=round(A.EF_DB, 2),
                       tlo_mediana_M_stereo=A.TLO_M_MED_STEREO,
                       muzyka_dB_wzgl_pliku=dict(przed_po=A.MUZ_POZA, pod_dialogiem=A.MUZ_POD, rampa_s=0.5),
                       limiter=False, normalizacja_miksu=False),
           dialog_od_s=round(d0, 3), dialog_do_s=round(d1, 3), pary_max_1s=PARY,
           ujecia=rows, kwestie=kw_os, efekty=ef_os, tla=tl_os, muzyka=mz_info)
json.dump(os_, open(base + f'os{SUF}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=float)
print('dlugosc', round(L, 4), 's; dialog', round(d0, 2), '-', round(d1, 2))
for q in kw_os:
    print(q['id'], q['ujecie'], 'mowa', q['mowa_od_s'], '-', q['mowa_do_s'], 'gain', q['wzmocnienie_dB'], 'tp', q['tp_kwestii_dBTP'])
