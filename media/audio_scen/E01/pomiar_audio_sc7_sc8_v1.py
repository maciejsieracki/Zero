#!/usr/bin/env python3
"""ZERO-E01-AUDIO-016: pomiar GOTOWYCH plikow E01_SCENA07/08_audio_v1.flac (regula przeciw samooszukiwaniu).
Metody jak docs/produkcja/audio/POMIAR_poziomow_E01_sc0-6.md:
- calosc: ffmpeg ebur128 (I, true peak) na gotowym pliku;
- mowa: bloki M (400 ms co 100 ms) w oknie dialogu [pierwsza kwestia - 0,3; ostatnia + 0,3]; blok = mowa, gdy
  M >= max(P10 + 10 LU; P95 - 20 LU); calka BS.1770 po blokach mowy - na gotowym pliku I na wersji bez muzyki;
- muzyka: regresja gotowego pliku wzgledem [muzyka zrodlowa ulozona w czasie (0 dB), stem mowy, stem tla, stem efektow]
  w oknach przed / pod dialogiem / po -> wzmocnienie muzyki w dB wzgledem pliku muzyki + R^2;
- tlo: RMS i M blokow 400 ms bez mowy, >= 0,5 s od bloku mowy, w oknie dialogu, na wersji bez muzyki;
- przerwy: obwiednia stemu mowy (ramki 10 ms, szczyt, mowa = >= 3 ramki > -35 dBFS), odcinki przypisane do kwestii,
  przerwa = poczatek 1. odcinka odpowiedzi - koniec ostatniego odcinka pytania (NIE z osi);
- lista kwestii: tekst kazdej kwestii z osi odszukany w scenariuszu, kazdy ID dokladnie raz, mowa obecna w stemie.
Uruchamiac z katalogu repozytorium: python3 -I media/audio_scen/E01/pomiar_audio_sc7_sc8_v1.py"""
import json, os, re, sys, tempfile, unicodedata
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wspolne_audio as W
import zloz_audio_sc7_sc8_v1 as Z

SR = W.SR; TMP = tempfile.mkdtemp(prefix='p016_'); OUT = 'media/audio_scen/E01/'
SCEN = open('scenariusze/ZERO_mini_serial_E01_ADAM_rev.md', encoding='utf-8').read()


def norm(s):
    s = unicodedata.normalize('NFC', s).replace('—', '--').replace('…', '...')
    return re.sub(r'\s+', ' ', s).strip()


def m_blocks(x):
    p = os.path.join(TMP, 'b.wav'); W.write_wav(p, x, codec='pcm_f32le'); t, m = W.momentary(p); return t, m


def detektor_mowy(t, m, a, b):
    sel = (t >= a + 0.4) & (t <= b)
    mm = m[sel]; thr = max(np.percentile(mm, 10) + 10, np.percentile(mm, 95) - 20)
    return sel & (m >= thr), thr


def regresja(y, X, a, b):
    i, j = int(a * SR), int(b * SR); Y = y[i:j]; A = X[:, i:j].T
    c, *_ = np.linalg.lstsq(A, Y, rcond=None); res = Y - A @ c
    r2 = 1 - (res ** 2).sum() / ((Y - Y.mean()) ** 2).sum()
    return 20 * np.log10(abs(c[0]) + 1e-12), float(r2)


def pomiar(nr):
    base = OUT + f'E01_SCENA0{nr}_'; os_ = json.load(open(base + 'os_v1.json'))
    L = os_['dlugosc_s']; d0, d1 = os_['dialog_od_s'], os_['dialog_do_s']
    I, TP = W.ebur(base + 'audio_v1.flac')
    mixs = W.load(base + 'audio_v1.flac', mono=False); mix = mixs.mean(1)
    st = {k: W.load(base + f'stem_{k}_v1.flac') for k in ('mowa', 'tlo', 'efekty', 'muzyka')}
    n = min(len(mix), *[len(v) for v in st.values()]); mix = mix[:n]; st = {k: v[:n] for k, v in st.items()}
    # 1) muzyka: regresja gotowego pliku
    mref, _ = (Z.muzyka_s7 if nr == 7 else Z.muzyka_s8)(L)
    mr = np.zeros(n, np.float32); mr[:min(n, len(mref))] = mref[:n]
    X = np.stack([mr, st['mowa'], st['tlo'], st['efekty']])
    kon = L - (2.3 if nr == 8 else 4.0)   # sc. 8: zanik 2 s na koncu; sc. 7: wybrzmienie ostatniej nuty
    okna = dict(przed=(2.2, d0 - 0.6), pod=(d0 + 0.6, d1 - 0.6), po=(d1 + 0.6, kon))
    muz = {k: dict(zip(('dB_wzgl_pliku', 'R2'), [round(v, 3) for v in regresja(mix, X, a, b)]), okno_s=[round(a, 2), round(b, 2)])
           for k, (a, b) in okna.items()}
    # wersja "bez muzyki" = gotowy plik - stem muzyki; kontrola: gotowy plik - suma 4 stemow = reszta (dBFS)
    bez = mix - st['muzyka']
    reszta = float(20 * np.log10(np.abs(mix - st['mowa'] - st['tlo'] - st['efekty'] - st['muzyka']).max() + 1e-12))
    # 2) mowa: detektor blokow M na gotowym pliku i na wersji bez muzyki
    wyn_mowa = {}
    for nm, sig in (('gotowy_plik', mix), ('bez_muzyki', bez)):
        t, m = m_blocks(sig); sel, thr = detektor_mowy(t, m, d0 - 0.3, d1 + 0.3)
        wyn_mowa[nm] = dict(lufs=round(W.gated_lufs(m[sel]), 2), bloki=int(sel.sum()), prog_M=round(float(thr), 1))
    # 3) tlo: bloki bez mowy, >= 0,5 s od mowy, w oknie dialogu, na wersji bez muzyki
    t, m = m_blocks(bez); sel, _ = detektor_mowy(t, m, d0 - 0.3, d1 + 0.3)
    ts = t[sel]; cand = (t >= d0 - 0.3 + 0.4) & (t <= d1 + 0.3) & ~sel
    far = np.array([np.min(np.abs(ts - v)) >= 0.5 if len(ts) else True for v in t])
    tb = t[cand & far]; rms = []
    for v in tb:
        s = bez[int((v - 0.4) * SR):int(v * SR)]; rms.append(20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-12))
    tlo = dict(rms_mediana_dBFS=round(float(np.median(rms)), 1), rms_P10=round(float(np.percentile(rms, 10)), 1),
               rms_P90=round(float(np.percentile(rms, 90)), 1), M_mediana_LUFS=round(float(np.median(m[cand & far])), 1),
               bloki=int(len(tb)))
    tlo['mowa_minus_tlo_LU'] = round(wyn_mowa['bez_muzyki']['lufs'] - tlo['M_mediana_LUFS'], 1)
    # sam stem tla (bez efektow) - informacyjnie
    t2, m2 = m_blocks(st['tlo']); tlo['stem_tla_M_mediana_LUFS'] = round(float(np.median(m2[(t2 > 1) & (t2 < L - 1)])), 1)
    # 4) przerwy z obwiedni stemu mowy
    seg = W.speech_segments(st['mowa']); kw = os_['kwestie']; per = {}
    for k in kw:   # odcinek obwiedni przypisany do kwestii, ktorej plik go zawiera; przy nakladaniu plikow - wg okna mowy z osi
        s = [q for q in seg if k['start_pliku_s'] <= (q[0] + q[1]) / 2 <= k['koniec_pliku_s']]
        s = [q for q in s if not any(o is not k and o['mowa_od_s'] - 0.05 <= (q[0] + q[1]) / 2 <= o['mowa_do_s'] + 0.05
                                     and not (k['mowa_od_s'] - 0.05 <= (q[0] + q[1]) / 2 <= k['mowa_do_s'] + 0.05) for o in kw)]
        per[k['id']] = s
    przerwy = []
    for a, b in zip(kw[:-1], kw[1:]):
        sa, sb = per[a['id']], per[b['id']]
        g = round(sb[0][0] - sa[-1][1], 2) if sa and sb else None
        para = [a['id'], b['id']] in [list(p) for p in os_['pary_max_1s']]
        przerwy.append(dict(z=a['id'], do=b['id'], przerwa_s=g, wymog_max_1s=para, ok=(g is not None and g <= 1.0) if para else None,
                            koniec_A_s=sa[-1][1] if sa else None, poczatek_B_s=sb[0][0] if sb else None))
    # 5) lista kwestii vs scenariusz; poziom kazdej kwestii (stem mowy)
    ids = [k['id'] for k in kw]; lista = []
    for k in kw:
        txt = norm(k['tekst_scenariusza']); w_scen = norm(SCEN).count(txt)
        s = per[k['id']]; x = st['mowa'][int(k['mowa_od_s'] * SR):int(k['mowa_do_s'] * SR)]
        p = os.path.join(TMP, 'k.wav'); W.write_wav(p, np.concatenate([np.zeros(SR // 2, np.float32), x, np.zeros(SR // 2, np.float32)]), codec='pcm_f32le')
        lista.append(dict(id=k['id'], postac=k['postac'], ujecie=k['ujecie'], start_s=k['mowa_od_s'], koniec_s=k['mowa_do_s'],
                          plik=k['plik'], razy_w_osi=ids.count(k['id']), tekst_w_scenariuszu=w_scen >= 1,
                          mowa_w_stemie=len(s) > 0, lufs_kwestii=round(W.ebur(p)[0], 1), status=k['status']))
    # 6) TP stemow i rozmiary plikow
    tp_st = {k: round(W.ebur(base + f'stem_{k}_v1.flac')[1], 1) for k in st}
    rozm = {os.path.basename(p): round(os.path.getsize(p) / 1e6, 2) for p in
            [base + 'audio_v1.flac', base + 'audio_v1.mp3'] + [base + f'stem_{k}_v1.flac' for k in st]}
    I_mp3, TP_mp3 = W.ebur(base + 'audio_v1.mp3')
    # 7) szwy muzyki: RMS 50 ms w +-0,5 s wokol polaczen w muzyce ulozonej vs zrodlo (maks. skok miedzy sasiednimi ramkami)
    szwy = []
    src = W.load(os_['muzyka']['plik'])
    def rms50(x):
        k = SR // 20; m = len(x) // k; return 20 * np.log10(np.sqrt((x[:m * k].reshape(m, k) ** 2).mean(1)) + 1e-9)
    if nr == 7:
        t = 0.0; fr = os_['muzyka']['frazy_s']
        for i, (a, b) in enumerate(fr):
            if i:
                o = rms50(mref[int((t - 0.5) * SR):int((t + 0.5) * SR)]); z = rms50(src[int((a - 0.5) * SR):int((a + 0.5) * SR)])
                szwy.append(dict(czas_s=round(t, 2), fraza_od_s=a, rms_przed_atakiem_dB=round(float(o[:9].mean()), 1),
                                 zrodlo_przed_atakiem_dB=round(float(z[:9].mean()), 1),
                                 max_skok_ramka_dB=round(float(np.max(np.abs(np.diff(o[:10])))), 1),
                                 zrodlo_max_skok_ramka_dB=round(float(np.max(np.abs(np.diff(z[:10])))), 1)))
            t += b - a
    else:
        r = os_['muzyka']['powtorzenie']
        if r:
            b = r['skok_z_s']; o = rms50(mref[int((b - 3) * SR):int((b + 3) * SR)])
            a = r['na_s']; w0, w1 = b - 1.5, b + 1.5
            o = rms50(mref[int(w0 * SR):int(w1 * SR)]); sb = rms50(src[int(w0 * SR):int(w1 * SR)])
            sa = rms50(src[int((w0 - b + a) * SR):int((w1 - b + a) * SR)])
            k = min(len(o), len(sa), len(sb)); lo = np.minimum(sa[:k], sb[:k]); hi = np.maximum(sa[:k], sb[:k])
            szwy.append(dict(czas_s=b, na_s=a, przenikanie_s=[w0, w1],
                             max_ponizej_cichszego_zrodla_dB=round(float(np.max(lo - o[:k])), 1),
                             max_powyzej_glosniejszego_zrodla_dB=round(float(np.max(o[:k] - hi)), 1)))
    wynik = dict(scena=nr, plik=base + 'audio_v1.flac', dlugosc_s=round(n / SR, 3), calosc=dict(I_LUFS=I, TP_dBTP=TP),
                 reszta_mix_minus_stemy_dBFS=round(reszta, 1),
                 odsluch_mp3=dict(I_LUFS=I_mp3, TP_dBTP=TP_mp3), mowa=wyn_mowa, muzyka=muz, tlo=tlo, przerwy=przerwy,
                 kwestie=lista, tp_stemow=tp_st, rozmiary_MB=rozm, szwy_muzyki=szwy)
    kryt = dict(
        mowa_w_progu=all(abs(v['lufs'] + 20.5) <= 1.0 for v in wyn_mowa.values()),
        muzyka_przed_po=all(abs(muz[k]['dB_wzgl_pliku'] + 18.8) <= 0.5 for k in ('przed', 'po')),
        muzyka_pod=abs(muz['pod']['dB_wzgl_pliku'] + 23.2) <= 0.5,
        tp=TP <= -1.0, tp_mp3=TP_mp3 <= -1.0,
        tlo_cichy_szum=tlo['mowa_minus_tlo_LU'] >= 33.8,
        przerwy=all(p['ok'] for p in przerwy if p['wymog_max_1s']),
        kwestie=all(k['razy_w_osi'] == 1 and k['tekst_w_scenariuszu'] and k['mowa_w_stemie'] for k in lista),
        rozmiar=all(v <= 90 for v in rozm.values()))
    wynik['kryteria'] = kryt; wynik['wszystko'] = all(kryt.values())
    json.dump(wynik, open(base + 'pomiar_v1.json', 'w'), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(dict(scena=nr, calosc=wynik['calosc'], mp3=wynik['odsluch_mp3'], mowa=wyn_mowa, muzyka=muz, tlo=tlo,
                          przerwy=[(p['z'][-3:], p['do'][-3:], p['przerwa_s'], p['wymog_max_1s']) for p in przerwy],
                          kryteria=kryt, szwy=szwy, tp_stemow=tp_st, rozm=rozm), ensure_ascii=False, default=float))
    return wynik


if __name__ == '__main__':
    for nr in ([int(a) for a in sys.argv[1:]] or [7, 8]): pomiar(nr)
