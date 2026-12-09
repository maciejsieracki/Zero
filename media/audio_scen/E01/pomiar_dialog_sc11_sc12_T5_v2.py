#!/usr/bin/env python3
"""Pomiar sciezek dialogowych runda 2: sc. 11 v2, T-5 v2 (sc. 12 = v1 bez zmian; pomiar v1) - na PLIKACH KONCOWYCH (flac i mp3).
- mowa: ebur128 stereo calego pliku (bramka BS.1770; miedzy kwestiami cisza cyfrowa) + kazda kwestia osobno na swoim
  odcinku mowy wycietym z gotowego pliku stereo;
- TP flac / mp3 (ebur128 peak=true);
- mapa kwestii: start/koniec mowy (ramki 10 ms > -35 dBFS, scalenie przerw < 0,25 s) w oknie przypisanym kwestii;
- przerwy w parach dialogowych (<= 1,0 s), dlugosc pliku = suma odcinkow klipow z osi, kontrola sumy klipow.
Uruchamiac z katalogu repozytorium: python3 -I media/audio_scen/E01/pomiar_dialog_sc11_sc12_T5_v2.py"""
import json, os, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wspolne_audio as W

SR = W.SR; OUT = 'media/audio_scen/E01/'; TMP = tempfile.mkdtemp(prefix='pom_dlg_')
NAZWY = ['E01_SCENA11', 'E01_T5']


def ebur_arr(x):
    p = os.path.join(TMP, 'a.wav'); pad = np.zeros((int(0.5 * SR), 2), np.float32)
    W.write_wav(p, np.concatenate([pad, x, pad]), codec='pcm_f32le'); return W.ebur(p)


def mapa(mono, od, do):
    """Odcinek mowy w oknie [od, do] gotowego pliku."""
    i, j = int(od * SR), int(do * SR); s = W.speech_segments(mono[i:j])
    if not s: return None
    return round(od + s[0][0], 3), round(od + s[-1][1], 3)


def pomiar(nazwa):
    os_ = json.load(open(OUT + nazwa + '_dialog_os_v2.json'))
    f = OUT + nazwa + '_dialog_v2.flac'; m = OUT + nazwa + '_dialog_v2.mp3'
    st = W.load(f, mono=False); mono = st.mean(1)
    I, tp_f = W.ebur(f); _, tp_m = W.ebur(m)
    dl = len(st) / SR
    suma_odc = sum(r['out_s'] - r['in_s'] for r in os_['ujecia'])
    kw = []
    for k in os_['kwestie']:
        od, do = k['start_pliku_s'], k['koniec_pliku_s']
        mp = mapa(mono, od, do)
        Lk, tpk = ebur_arr(st[int(mp[0] * SR):int(mp[1] * SR)])
        kw.append(dict(id=k['id'], postac=k['postac'], ujecie=k['ujecie'], tekst=k['tekst_scenariusza'], mowa_od_s=mp[0], mowa_do_s=mp[1],
                       lufs_stereo=round(Lk, 2), cel=k['cel_stereo_LUFS'], tp_dBTP=round(tpk, 2), status=k['status']))
    przerwy = []
    idx = {}
    for i, k in enumerate(kw): idx.setdefault(k['id'], []).append(i)
    for p, q in os_['pary_max_1s']:
        a, b = kw[idx[p][-1]], kw[idx[q][0]]
        przerwy.append(dict(z=p, do=q, przerwa_s=round(b['mowa_od_s'] - a['mowa_do_s'], 3)))
    inne = []
    for i in range(1, len(kw)):
        inne.append(dict(z=kw[i - 1]['id'], do=kw[i]['id'], przerwa_s=round(kw[i]['mowa_od_s'] - kw[i - 1]['mowa_do_s'], 3)))
    # nagla cisza na granicach: pierwsze / ostatnie 10 ms kazdego wklejonego pliku kwestii w gotowym miksie
    gran = []
    for k in os_['kwestie']:
        i, j = int(round(k['start_pliku_s'] * SR)), int(round(k['koniec_pliku_s'] * SR))
        d = lambda s: round(float(20 * np.log10(np.abs(s).max() + 1e-12)), 1)
        gran.append(dict(id=k['id'], ujecie=k['ujecie'], pierwsze_10ms_dBFS=d(mono[i:i + 480]), ostatnie_10ms_dBFS=d(mono[j - 480:j]),
                         urwanie_w_pliku=k['wyciecie_pliku_s'] == 'zanik'))
    kryt = dict(
        mowa_plik_lufs_w_tolerancji=bool(abs(I - (-20.5)) <= 0.5),
        kwestie_na_celu_0_2LU=bool(all(abs(k['lufs_stereo'] - k['cel']) <= 0.2 for k in kw)),
        tp_flac_le_minus1=bool(tp_f <= -1.0), tp_mp3_le_minus1=bool(tp_m <= -1.0),
        dlugosc_rowna_sumie_odcinkow_klipow=bool(abs(dl - suma_odc) < 1 / SR * 2 + 1e-3),
        pary_le_1s=bool(all(p['przerwa_s'] <= 1.0 for p in przerwy)),
        granice_wklejek_ponizej_minus50_poza_urwaniem=bool(all(max(g['pierwsze_10ms_dBFS'], g['ostatnie_10ms_dBFS']) < -50 for g in gran if not g['urwanie_w_pliku'])),
        rozmiar_ponizej_90MB=bool(os.path.getsize(f) < 90e6 and os.path.getsize(m) < 90e6))
    return dict(plik=f, mp3=m, dlugosc_s=round(dl, 4), suma_odcinkow_klipow_s=round(suma_odc, 4),
                suma_klipow_generowanych_s=os_['suma_klipow_generowanych_s'], mowa_plik_LUFS_stereo=round(I, 2),
                tp_flac_dBTP=tp_f, tp_mp3_dBTP=tp_m, rozmiar_B=[os.path.getsize(f), os.path.getsize(m)],
                kwestie=kw, pary=przerwy, przerwy_kolejne=inne, granice_wklejek=gran, kryteria=kryt)


if __name__ == '__main__':
    wyn = {n: pomiar(n) for n in NAZWY}
    for n, r in wyn.items():
        json.dump(r, open(OUT + n + '_dialog_pomiar_v2.json', 'w'), ensure_ascii=False, indent=1, default=float)
        print(n, r['dlugosc_s'], 'I', r['mowa_plik_LUFS_stereo'], 'TP', r['tp_flac_dBTP'], r['tp_mp3_dBTP'], r['kryteria'])
        for k in r['kwestie']: print('  ', k['id'], k['ujecie'], k['mowa_od_s'], k['mowa_do_s'], k['lufs_stereo'], k['cel'], k['tp_dBTP'])
        print('  pary', r['pary']); print('  kolejne', [(p['z'][-3:], p['do'][-3:], p['przerwa_s']) for p in r['przerwy_kolejne']])
