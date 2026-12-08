#!/usr/bin/env python3
"""AUDIO sc. 7-8 runda 6: pomiar sc. 7 _v6 (porownanie z v5; zmieniona tylko muzyka od wejscia kuchni = ciecie - 4,0 s;
muzyka w oknach 3 s w CALEJ scenie). Metody jak runda 5.
--- opis z rundy 5: ---
AUDIO sc. 7-8 runda 5: pomiar sc. 7 _v5 (porownanie z v4; zmienione tylko P2-015, P2-017). Metody jak runda 4.
--- opis z rundy 4: ---
AUDIO sc. 7-8 runda 4: pomiar sc. 7 _v4 (porownanie z v3; muzyka w oknach 3 s do ostatniej sekundy; teksty wg ECHO-209).
--- opis z rundy 3: ---
AUDIO sc. 7-8 runda 3: pomiar GOTOWYCH plikow E01_SCENA07/08_audio_v3.flac (metody jak v2, tylko wariant A sc. 7).
Dodatkowo (runda 3): roznica v3 - v2 poza zmienionymi kwestiami, F0 kwestii dziecka, muzyka po cieciu 95,917 s,
mowa w tolerancji +-0,5 LU (zlecenie r3).
--- opis z v2: ---
ZERO-E01-AUDIO-016 runda 2: pomiar GOTOWYCH plikow E01_SCENA07/08_audio_v2.flac (+ wariant B sc. 7).
Zmiany wzgledem pomiar v1 (audyt P1/P9): WSZYSTKIE poziomy na pliku STEREO (jak wzorzec: ebur128 bez downmixu); wartosci mono
tylko pomocniczo; w kazdym przebiegu kontrola ta sama funkcja: mowa sc. 5 v7 (wzorzec -20,56) i tlo sc. 6 v4/v5 bez muzyki.
Metody (POMIAR_poziomow_E01_sc0-6.md): bloki M 400 ms co 100 ms w oknie dialogu [pierwsza kwestia - 0,3; ostatnia + 0,3];
blok = mowa, gdy M >= max(P10 + 10; P95 - 20); calka BS.1770 po blokach mowy. Muzyka: regresja gotowego pliku wzgledem
[muzyka ulozona w czasie 0 dB, stemy]. Tlo: mediana M blokow ciszy (>= 0,5 s od mowy) na wersji bez muzyki (stereo).
Kwestie: BS.1770 na odcinku mowy z osi, stereo (stem mowy na obu kanalach). Przerwy z obwiedni stemu mowy (nie z osi).
Dodatkowo: P5 efekty w ramkach mowy, P6 mapa uzycia zrodla muzyki, P7 pasmo < 200 Hz w stemie tla, P11 szczyty efektow.
Uruchamiac z katalogu repozytorium: python3 -I media/audio_scen/E01/pomiar_audio_sc7_sc8_v3.py"""
import json, os, re, sys, tempfile, unicodedata
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wspolne_audio as W
import zloz_audio_sc7_sc8_v6 as Z

SR = W.SR; TMP = tempfile.mkdtemp(prefix='p016v6_'); OUT = 'media/audio_scen/E01/'
SCEN = open('scenariusze/ZERO_mini_serial_E01_ADAM_rev.md', encoding='utf-8').read()
WZ5 = ('media/E01_ADAM_sceny_finalne/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4', 6.005, 95.475)   # okno jak pomiar_poziomow_sc0-6.py
ZMIENIONE = {7: []}   # runda 6: kwestie bez zmian; zmieniona muzyka od wejscia kuchni (maska ponizej)
# ECHO-209: teksty zmienione decyzja wlasciciela, scenariusz jeszcze ich nie zawiera (zmiana scenariusza poza allowlista)
TEKSTY_ECHO209 = {'Dlatego mówię.', 'Będę na ósmą. Dobranoc.'}
WZ6 = ('media/scena5/montaz/SCENA6_v4_bez_muzyki.mp4', 5.51, 56.905)                              # tlo v5 = tlo v4 (v5 json: tlo_dB 0)


def norm(s):
    s = unicodedata.normalize('NFC', s).replace('—', '--').replace('…', '...')
    return re.sub(r'\s+', ' ', s).strip()


def m_blocks(x):
    p = os.path.join(TMP, 'b.wav'); W.write_wav(p, x, codec='pcm_f32le'); return W.momentary(p)


def detektor_mowy(t, m, a, b):
    sel = (t >= a + 0.4) & (t <= b)
    mm = m[sel]; thr = max(np.percentile(mm, 10) + 10, np.percentile(mm, 95) - 20)
    return sel & (m >= thr), thr


def mowa_i_tlo(sig, d0, d1):
    """sig: [n] mono albo [n,2] stereo. -> mowa LUFS (bloki M), mediana M blokow ciszy >= 0,5 s od mowy."""
    t, m = m_blocks(sig); sel, thr = detektor_mowy(t, m, d0 - 0.3, d1 + 0.3)
    ts = t[sel]; cand = (t >= d0 - 0.3 + 0.4) & (t <= d1 + 0.3) & ~sel
    far = np.array([np.min(np.abs(ts - v)) >= 0.5 if len(ts) else True for v in t])
    return dict(mowa_LUFS=round(W.gated_lufs(m[sel]), 2), bloki_mowy=int(sel.sum()), prog_M=round(float(thr), 1),
                tlo_M_mediana_LUFS=round(float(np.median(m[cand & far])), 1) if (cand & far).any() else None,
                bloki_ciszy=int((cand & far).sum()))


def wzorce():
    x5 = W.load(WZ5[0], mono=False); x6 = W.load(WZ6[0], mono=False)
    return dict(sc5_v7_stereo=mowa_i_tlo(x5, *WZ5[1:]), sc5_v7_mono=mowa_i_tlo(x5.mean(1), *WZ5[1:]),
                sc6_v4_bez_muzyki_stereo=mowa_i_tlo(x6, *WZ6[1:]), sc6_v4_bez_muzyki_mono=mowa_i_tlo(x6.mean(1), *WZ6[1:]),
                pliki=dict(sc5=WZ5[0], sc6=WZ6[0]))


def regresja(y, X, a, b):
    i, j = int(a * SR), int(b * SR); Y = y[i:j]; A = X[:, i:j].T
    c, *_ = np.linalg.lstsq(A, Y, rcond=None); res = Y - A @ c
    r2 = 1 - (res ** 2).sum() / ((Y - Y.mean()) ** 2).sum()
    return 20 * np.log10(abs(c[0]) + 1e-12), float(r2)


def lufs_st(x):
    p = os.path.join(TMP, 'k.wav'); z = np.zeros(SR // 2, np.float32); y = np.concatenate([z, x, z])
    W.write_wav(p, np.stack([y, y], 1), codec='pcm_f32le'); return W.ebur(p)


def pasmo200(x):
    S = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR)
    return round(float(10 * np.log10(S[f > 200].sum() / S[(f > 20) & (f <= 200)].sum())), 1)


def pomiar(nr, WZ):
    base = OUT + f'E01_SCENA0{nr}_'; os_ = json.load(open(base + 'os_v6.json'))
    L = os_['dlugosc_s']; d0, d1 = os_['dialog_od_s'], os_['dialog_do_s']
    st = {k: W.load(base + f'stem_{k}_v6.flac') for k in ('mowa', 'tlo', 'efekty', 'muzyka')}
    warianty = [('A', '_v6')]
    wyn = dict(scena=nr, wzorce_ta_sama_funkcja=WZ, warianty={})
    for wa, suf in warianty:
        f = base + f'audio{suf}.flac'; I, TP = W.ebur(f); I3, TP3 = W.ebur(base + f'audio{suf}.mp3')
        mixs = W.load(f, mono=False); n = min(len(mixs), *[len(v) for v in st.values()]); mixs = mixs[:n]
        s = {k: v[:n] for k, v in st.items()}
        if suf != '_v6': s['muzyka'] = W.load(base + f'stem_muzyka{suf}.flac')[:n]
        bez = mixs - s['muzyka'][:, None]
        reszta = float(20 * np.log10(np.abs(mixs[:, 0] - s['mowa'] - s['tlo'] - s['efekty'] - s['muzyka']).max() + 1e-12))
        poz = dict(gotowy_stereo=mowa_i_tlo(mixs, d0, d1), bez_muzyki_stereo=mowa_i_tlo(bez, d0, d1),
                   gotowy_mono_pomocniczo=mowa_i_tlo(mixs.mean(1), d0, d1))
        # muzyka
        if nr == 7:
            mref, info = Z.muzyka_s7(L, wa, os_['muzyka']['ciecie_lab_kuchnia_s'])
        else:
            mref, info = Z.muzyka_s8(L)
        mr = np.zeros(n, np.float32); mr[:min(n, len(mref))] = mref[:n]
        X = np.stack([mr, s['mowa'], s['tlo'], s['efekty']])
        if nr == 8: okna = dict(przed=(2.2, d0 - 0.6), pod=(d0 + 0.6, d1 - 0.6), po=(d1 + 0.6, L - 2.3))
        else:
            tc = os_['muzyka']['ciecie_lab_kuchnia_s']
            okna = dict(przed=(2.2, d0 - 0.6), pod_laboratorium=(d0 + 0.6, tc - 0.8))
            if wa == 'A': okna.update(pod_kuchnia=(tc + 0.3, d1 - 0.6), po=(d1 + 0.6, d1 + 4.0))
        muz = {k: dict(zip(('dB_wzgl_pliku', 'R2'), [round(v, 3) for v in regresja(mixs[:, 0], X, a, b)]), okno_s=[round(a, 2), round(b, 2)])
               for k, (a, b) in okna.items()}
        wyn['warianty'][wa or '-'] = dict(plik=f, calosc=dict(I_LUFS=I, TP_dBTP=TP), mp3=dict(I_LUFS=I3, TP_dBTP=TP3),
                                          reszta_mix_minus_stemy_dBFS=round(reszta, 1), poziomy=poz, muzyka=muz, muzyka_info=info,
                                          rozmiar_MB=dict(flac=round(os.path.getsize(f) / 1e6, 2), mp3=round(os.path.getsize(base + f'audio{suf}.mp3') / 1e6, 2)))
    # kwestie (stereo, odcinek mowy z osi)
    kw = os_['kwestie']; seg = W.speech_segments(st['mowa']); per = {}
    for k in kw:
        q_ = [q for q in seg if k['start_pliku_s'] <= (q[0] + q[1]) / 2 <= k['koniec_pliku_s']]
        q_ = [q for q in q_ if not any(o is not k and o['mowa_od_s'] - 0.05 <= (q[0] + q[1]) / 2 <= o['mowa_do_s'] + 0.05
                                       and not (k['mowa_od_s'] - 0.05 <= (q[0] + q[1]) / 2 <= k['mowa_do_s'] + 0.05) for o in kw)]
        per[k['id']] = q_
    ids = [k['id'] for k in kw]; lista = []
    for k in kw:
        x = st['mowa'][int(k['mowa_od_s'] * SR):int(k['mowa_do_s'] * SR)]; l, tp = lufs_st(x)
        lista.append(dict(id=k['id'], postac=k['postac'], start_s=k['mowa_od_s'], koniec_s=k['mowa_do_s'], lufs_stereo=round(l, 2),
                          cel=k['cel_stereo_LUFS'], odchylka_LU=round(l - k['cel_stereo_LUFS'], 2), tp_dBTP=round(tp, 2),
                          razy_w_osi=ids.count(k['id']), tekst_w_scenariuszu=norm(SCEN).count(norm(k['tekst_scenariusza'])) >= 1 or k['tekst_scenariusza'] in TEKSTY_ECHO209,
                          mowa_w_stemie=len(per[k['id']]) > 0, status=k['status']))
    odch = [q['odchylka_LU'] for q in lista]
    przerwy = []
    for a, b in zip(kw[:-1], kw[1:]):
        sa, sb = per[a['id']], per[b['id']]; g = round(sb[0][0] - sa[-1][1], 2) if sa and sb else None
        para = [a['id'], b['id']] in [list(p) for p in os_['pary_max_1s']]
        wyj = [w['powod'] for w in os_.get('wyjatki_przerw_akcja', []) if (w['z'], w['do']) == (a['id'], b['id'])]
        przerwy.append(dict(z=a['id'], do=b['id'], przerwa_s=g, wymog_max_1s=para and not wyj,
                            wyjatek_akcja=wyj[0] if wyj else None, ok=(g is not None and g <= 1.0) if para and not wyj else None))
    # P5: efekty w ramkach mowy (20 ms)
    k20 = SR // 50; m_ = min(len(st['mowa']), len(st['efekty'])) // k20
    pm = 20 * np.log10(np.abs(st['mowa'][:m_ * k20]).reshape(m_, k20).max(1) + 1e-12)
    pe = 20 * np.log10(np.abs(st['efekty'][:m_ * k20]).reshape(m_, k20).max(1) + 1e-12)
    sp = pm > -35; tt = np.arange(m_) * 0.02
    lyz = np.zeros(m_, bool)
    for e in os_['efekty']:
        if e['maska_mowy']: lyz |= (tt >= e['start_s']) & (tt <= e['koniec_s'])
    nad = [(round(float(v), 2), round(float(pe[i]), 1)) for i, v in zip(np.where(sp & (pe > -45))[0], tt[sp & (pe > -45)])]
    efekty_w_mowie = dict(lyzka_max_dBFS_w_ramkach_mowy=round(float(pe[sp & lyz].max()), 1) if (sp & lyz).any() else None,
                          wszystkie_max_dBFS_w_ramkach_mowy=round(float(pe[sp].max()), 1), ramki_mowy=int(sp.sum()),
                          ramki_mowy_z_efektem_ponad_45=len(nad), przyklady=nad[:12])
    # P7: pasmo < 200 Hz w stemie tla (odcinki miejsc)
    tla = {}
    for t_ in os_['tla']:
        x = st['tlo'][int((t_['od_s'] + 1) * SR):int((t_['do_s'] - 1) * SR)]
        tla[t_['opis'][:40]] = dict(od_s=t_['od_s'], do_s=t_['do_s'], pasmo_ponad200_minus_pod200_dB=pasmo200(x), filtr=t_['filtr'])
    # P11: szczyty efektow
    szczyty = {e['opis']: e['szczyt_dBFS'] for e in os_['efekty']}
    wyn.update(kwestie=lista, rozrzut_kwestii_LU=round(max(odch) - min(odch), 2), przerwy=przerwy, efekty_w_mowie=efekty_w_mowie,
               tla_pasmo_200Hz=tla, szczyty_efektow_dBFS=szczyty,
               tp_stemow={k: round(W.ebur(base + f'stem_{k}_v6.flac')[1], 1) for k in st})
    # P6: mapa uzycia zrodla muzyki sc. 7 (odcinki > 6 s - ile razy)
    if nr == 7:
        cnt = {}   # biny 0,1 s zrodla (srodek binu w odcinku)
        for a, b in os_['muzyka']['laboratorium']['odcinki_zrodla_s']:
            for i in range(int(a * 10), int(np.ceil(b * 10))):
                if a <= (i + 0.5) / 10 < b: cnt[i] = cnt.get(i, 0) + 1
        wyn['muzyka_mapa'] = dict(max_uzyc_sekundy_zrodla_lab=max(cnt.values()),
                                  odcinki_zrodla_uzyte_2x_s=[[round(min(k for k, v in cnt.items() if v == 2) / 10, 1),
                                                              round((max(k for k, v in cnt.items() if v == 2) + 1) / 10, 1)]], ciecie_s=os_['muzyka']['ciecie_lab_kuchnia_s'],
                                  kuchnia_A=os_['muzyka']['kuchnia'])
    A = wyn['warianty']['A' if nr == 7 else '-']; P = A['poziomy']
    kryt = dict(
        mowa_stereo_w_progu=abs(P['gotowy_stereo']['mowa_LUFS'] + 20.5) <= 0.5 and abs(P['bez_muzyki_stereo']['mowa_LUFS'] + 20.5) <= 0.5,
        wzorzec_sc5=abs(WZ['sc5_v7_stereo']['mowa_LUFS'] + 20.56) <= 0.1,
        kwestie_rozrzut_2LU=wyn['rozrzut_kwestii_LU'] <= 2.0, kwestie_1LU=all(abs(v) <= 1.0 for v in odch),
        tp=all(v['calosc']['TP_dBTP'] <= -1.0 and v['mp3']['TP_dBTP'] <= -1.0 for v in wyn['warianty'].values()),
        tlo_jak_sc6=abs(P['bez_muzyki_stereo']['tlo_M_mediana_LUFS'] - WZ['sc6_v4_bez_muzyki_stereo']['tlo_M_mediana_LUFS']) <= 1.0,
        mowa_minus_tlo=P['bez_muzyki_stereo']['mowa_LUFS'] - P['bez_muzyki_stereo']['tlo_M_mediana_LUFS'] >= 33.8,
        muzyka=all(abs(v['dB_wzgl_pliku'] - (-18.8 if k in ('przed', 'po') else -23.2)) <= 0.5 for v_ in wyn['warianty'].values()
                   for k, v in v_['muzyka'].items()),
        przerwy=all(p['ok'] for p in przerwy if p['wymog_max_1s']),
        lyzka_nie_na_slowach=(efekty_w_mowie['lyzka_max_dBFS_w_ramkach_mowy'] or -99) <= -45,
        tla_200Hz=all(v['pasmo_ponad200_minus_pod200_dB'] >= 15 for v in tla.values()),
        kwestie=all(k['razy_w_osi'] == 1 and k['tekst_w_scenariuszu'] and k['mowa_w_stemie'] for k in lista),
        rozmiar=all(v['rozmiar_MB']['flac'] <= 90 for v in wyn['warianty'].values()))
    if nr == 7: kryt['muzyka_max_2x'] = wyn['muzyka_mapa']['max_uzyc_sekundy_zrodla_lab'] <= 2
    # --- runda 3 ---
    zm = ZMIENIONE[nr]; os2 = json.load(open(base + 'os_v5.json'))
    v2 = W.load(base + 'audio_v5.flac', mono=False); v3 = W.load(base + 'audio_v6.flac', mono=False); m = min(len(v2), len(v3))
    d = v3[:m] - v2[:m]; maska = np.ones(m, bool); okna = []
    for o in (os2, os_):
        for k in o['kwestie']:
            if k['id'] in zm:
                a, b = int((k['start_pliku_s'] - 0.05) * SR), int((k['koniec_pliku_s'] + 0.05) * SR); maska[max(0, a):b] = False
                okna.append([round(a / SR, 2), round(b / SR, 2)])
    wej = os_['muzyka']['kuchnia']['od_s']; maska[int(wej * SR):] = False; okna.append([round(wej, 2), round(m / SR, 2)])
    skok = os_['muzyka']['ciecie_lab_kuchnia_s'] + os_['muzyka']['kuchnia']['skok_z_s'] - 1.0   # muzyka zmienia sie od poczatku przenikania
    r_poza = float(20 * np.log10(np.abs(d[maska]).max() + 1e-12)); r_w = float(20 * np.log10(np.abs(d[~maska]).max() + 1e-12))
    f0 = {}
    for k in os_['kwestie']:
        if k['postac'] == 'AGA':
            x = st['mowa'][int(k['mowa_od_s'] * SR):int(k['mowa_do_s'] * SR)]; x = x / (np.abs(x).max() + 1e-9) * 0.5
            f = W.f0_yin(x, fmin=80, fmax=800); v = f[~np.isnan(f)]
            f0[k['id']] = dict(plik=k['plik'], F0_srednia_Hz=round(float(v.mean()), 1), F0_mediana_Hz=round(float(np.median(v)), 1),
                               ramek_dzwiecznych=int(len(v)))
    tc = os_['muzyka']['ciecie_lab_kuchnia_s'] if nr == 7 else None
    if nr == 7:
        mu = st['muzyka'][int(tc * SR):]; t_, mm = m_blocks(np.asarray(mu, np.float32))
        muz_po = dict(od_s=tc, stem_muzyki_M_mediana_LUFS=round(float(np.median(mm[mm > -70])), 1),
                      udzial_blokow_M_ponad_minus60=round(float(np.mean(mm > -60)), 3),
                      do_konca_muzyki_s=round(float(t_[mm > -60].max()) + tc, 2))
        # kryterium zlecenia r3: muzyka obecna po cieciu 95,917 s (bloki M stemu > -60 LUFS w pierwszych 10 s po cieciu);
        # pokrycie do konca sceny (udzial, koniec muzyki) - informacyjnie: plik kuchni wybrzmiewa ok. 38 s po cieciu (jak v2 wariant A)
        kryt['muzyka_po_cieciu'] = bool(np.all(mm[(t_ >= 0.5) & (t_ <= 10)] > -60))
        # runda 4 (ECHO-206): muzyka > -60 LUFS w kazdym oknie 3 s (krok 1 s) od ciecia do (koniec sceny - 1 s); stereo stemu
        mus = np.asarray(st['muzyka'], np.float32); okna3 = []
        for a3 in np.arange(tc, L - 1.0 - 3.0 + 1e-6, 1.0):
            x3 = mus[int(a3 * SR):int((a3 + 3) * SR)]; l3 = lufs_st(x3)[0]; okna3.append((round(float(a3), 1), round(l3, 1)))
        a3 = L - 1.0 - 3.0; okna3.append((round(a3, 2), round(lufs_st(mus[int(a3 * SR):int((L - 1.0) * SR)])[0], 1)))
        muz_po['okna_3s_LUFS_stereo_min'] = min(v for _, v in okna3); muz_po['okna_3s_ostatnie'] = okna3[-4:]
        t2, m2 = m_blocks(mus); muz_po['ostatnia_sekunda_M'] = [round(float(v), 1) for v in m2[(t2 >= L - 1.5)][::3]]
        kryt['muzyka_do_konca_okna_3s'] = muz_po['okna_3s_LUFS_stereo_min'] > -60
        # runda 6: okna 3 s (krok 0,5 s) w CALEJ scenie, od 0 s do konca sceny
        caly = []
        for a3 in np.arange(0.0, L - 3.0 + 1e-6, 0.5):
            caly.append((round(float(a3), 1), round(lufs_st(mus[int(a3 * SR):int((a3 + 3) * SR)])[0], 1)))
        caly.append((round(L - 3.0, 2), round(lufs_st(mus[int((L - 3.0) * SR):int(L * SR)])[0], 1)))
        mn = min(caly, key=lambda z: z[1])
        muz_po['cala_scena_okna_3s'] = dict(min_LUFS=mn[1], min_okno_od_s=mn[0], liczba_okien=len(caly),
                                            okna_92_97=[z for z in caly if 90 <= z[0] <= 97])
        # przejscie: skok poziomu probek stemu muzyki w oknie wejscia kuchni (klik = skok > 6 dB miedzy sasiednimi ramkami 5 ms)
        wej = os_['muzyka']['kuchnia']['od_s']; seg_ = mus[int((wej - 0.5) * SR):int((tc + 0.5) * SR)]
        fr = 20 * np.log10(np.abs(seg_[:len(seg_) // 240 * 240]).reshape(-1, 240).max(1) + 1e-9)
        muz_po['przejscie_max_skok_ramek_5ms_dB'] = round(float(np.max(np.diff(fr[fr > -80]))), 1) if (fr > -80).sum() > 2 else None
        kryt['muzyka_cala_scena_okna_3s'] = mn[1] > -60
        wyn['muzyka_po_cieciu'] = muz_po
    wyn['zmiany'] = dict(zmienione_kwestie=zm, okna_zmian_s=okna, roznica_wzgl_poprzedniej_poza_zmianami_dBFS=round(r_poza, 1),
                         roznica_wzgl_poprzedniej_w_zmianach_dBFS=round(r_w, 1), dlugosc_poprzedniej_s=round(len(v2) / SR, 3), dlugosc_nowej_s=round(len(v3) / SR, 3),
                         f0_dziecka=f0)
    kryt['reszta_jak_v2_ponizej_minus60'] = r_poza < -60 and len(v2) == len(v3)
    if f0: kryt['f0_dziecka_250'] = all(v['F0_srednia_Hz'] >= 250 for v in f0.values())
    wyn['kryteria'] = kryt; wyn['wszystko'] = all(kryt.values())
    json.dump(wyn, open(base + 'pomiar_v6.json', 'w'), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(dict(scena=nr, warianty={k: dict(calosc=v['calosc'], mp3=v['mp3'], poziomy=v['poziomy'], muzyka=v['muzyka'])
                                              for k, v in wyn['warianty'].items()},
                          rozrzut=wyn['rozrzut_kwestii_LU'], kwestie=[(q['id'][-3:], q['lufs_stereo'], q['odchylka_LU'], q['tp_dBTP']) for q in lista],
                          przerwy=[(p['z'][-3:], p['do'][-3:], p['przerwa_s'], p['wyjatek_akcja'] is not None) for p in przerwy
                                   if p['wymog_max_1s'] or p['wyjatek_akcja']],
                          efekty_w_mowie=efekty_w_mowie, tla=tla, zmiany=wyn['zmiany'], muzyka_po_cieciu=wyn.get('muzyka_po_cieciu'),
                          kryteria=kryt), ensure_ascii=False, default=float))
    return wyn


if __name__ == '__main__':
    WZ = wzorce(); print('WZORCE', json.dumps(WZ, ensure_ascii=False))
    for nr in ([int(a) for a in sys.argv[1:]] or [7]): pomiar(nr, WZ)
