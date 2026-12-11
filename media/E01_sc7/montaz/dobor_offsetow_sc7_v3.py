#!/usr/bin/env python3
"""Dobor offsetow kwestii P2-002 (UJ8-04_r2) i P2-015 (UJ8-25_r2) z pomiaru ust (pomiar_ust_sc7_v3.json). 0 USD.
Kryteria: start mowy w +-0,2 s od pierwszego ruchu ust; mowa w klipie (UJ8-04 do klatki 210 = 8,7917 s; UJ8-25 do 5,1667 s) i bez
nakladania na sasiednie kwestie; przy spelnieniu - max pokrycie (czesc klatek mowy, w ktorych usta aktywne). Mowa aktywna = RMS klatki
w stemie mowy v6 > -45 dBFS. Offsety pozostalych kwestii (UJ8-10/12/13) jak v2. Zapis: offsety_kwestii_v3.json"""
import json, os, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR, FPS = 48000, 24
OS = json.load(open(os.path.join(H, '../../audio_scen/E01/E01_SCENA07_os_v6.json'), encoding='utf-8'))
KW = {k['id']: k for k in OS['kwestie']}; UJ = {u['ujecie']: u for u in OS['ujecia']}
PM = json.load(open(os.path.join(H, 'pomiar_ust_sc7_v3.json')))
m = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(H, '../../audio_scen/E01/E01_SCENA07_stem_mowa_v6.flac'),
                                  '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'], capture_output=True, check=True).stdout, '<f4')
def mowa_klatki(k):
    """Aktywnosc mowy na siatce 1/24 s od poczatku pliku kwestii (offset 0), jako tablica bool."""
    s = m[int(round(k['start_pliku_s'] * SR)):int(round(k['koniec_pliku_s'] * SR))]; n = SR // FPS
    db = np.array([20 * np.log10(np.sqrt((s[i:i + n] ** 2).mean()) + 1e-9) for i in range(0, len(s) - n + 1, n)])
    return db > -45
def pokrycie(akt_ust, mowa, start_pliku_w_klipie, off):
    """Frakcja klatek mowy z aktywnymi ustami; przesuniecie o off zaokraglone do klatki (wynik zalezy od siatki, wiec dobor na siatce klatek)."""
    p = int(round((start_pliku_w_klipie + off) * FPS)); ok = tot = 0
    for i, v in enumerate(mowa):
        if v:
            tot += 1; j = p + i
            ok += 1 if 0 <= j < len(akt_ust) and akt_ust[j] else 0
    return ok / tot, tot / FPS
def pierwszy(mowa): return int(np.argmax(mowa)) / FPS
def ostatni(mowa): return (len(mowa) - int(np.argmax(mowa[::-1]))) / FPS
# zapas = dlugosc dissolve na koncu klipu (UJ8-04: 6 klatek = 0,25 s; mowa ma sie skonczyc przed przenikaniem)
ZAD = [('E01-P2-002', 'UJ8-04', 'UJ8-04_r2.mp4', 211 / FPS, 'E01-P2-001', 6 / FPS), ('E01-P2-015', 'UJ8-25', 'UJ8-25_r2_lokalny_v1.mp4', 124 / FPS, 'E01-P2-014', 0.01)]
wyn = []
for kid, uj, plik, dl_klipu, poprz, zapas in ZAD:
    k, u, pm = KW[kid], UJ[uj], PM[plik]; mw = mowa_klatki(k)
    akt = np.zeros(pm['klatek'] + 1, bool)   # maska okien ruchu (odcinki po zlaniu luk <= 0,3 s)
    for a, b in pm['odcinki_aktywne_s']: akt[int(round(a * FPS)):int(round(b * FPS))] = True
    t0_pliku = k['start_pliku_s'] - u['start_s']          # poczatek pliku kwestii w czasie klipu przy offsecie 0
    p1, p2 = pierwszy(mw), ostatni(mw); odc = pm['odcinki_aktywne_s']; ust0 = odc[0][0]
    prev_end = KW[poprz]['mowa_do_s'] - u['start_s']       # koniec poprzedniej kwestii (czas klipu)
    nast = [x for x in OS['kwestie'] if x['id'] > kid][:1]
    kand = []
    for ii in range(-150, 60):
        off = ii / FPS; s, e = t0_pliku + off + p1, t0_pliku + off + p2
        if s < 0.1 or e > dl_klipu - zapas + 0.01 or s < prev_end + 0.2: continue
        if nast and e + u['start_s'] > nast[0]['mowa_od_s'] - 0.2: continue
        cov, _ = pokrycie(akt, mw, t0_pliku, off)
        kand.append((off, s, e, cov, s - ust0))
    ok = [c for c in kand if abs(c[4]) <= 0.2]
    best = max(ok, key=lambda c: (round(c[3], 3), -abs(c[4]))) if ok else None
    c0 = pokrycie(akt, mw, t0_pliku, 0.0)[0]
    sw_start = t0_pliku + p1; mowa_s = sum(mw) / FPS
    maxc = min(1.0, sum(b - a for a, b in odc if a < dl_klipu) / mowa_s)
    d = dict(id=kid, ujecie=uj, klip=plik, odcinki_ruchu_ust_klip_s=odc, mowa_dlugosc_s=round(mowa_s, 3),
             start_mowy_klip_offset0_s=round(sw_start, 3), pokrycie_offset0=round(c0, 3), pokrycie_max_teoretyczne=round(maxc, 3))
    if best:
        off, s, e, cov, dd = best
        d.update(offset_s=round(off, 3), start_mowy_klip_s=round(s, 3), koniec_mowy_klip_s=round(e, 3), roznica_start_mowa_ruch_s=round(dd, 3),
                 pokrycie_ruchem_ust=round(cov, 3), zakres_dopuszczalny_s=[round(min(c[0] for c in ok), 3), round(max(c[0] for c in ok), 3)])
    wyn.append(d)
    print(json.dumps(d, ensure_ascii=False))
json.dump(wyn, open(os.path.join(H, 'dobor_offsetow_sc7_v3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# ---- tabela offsetow v3 (czyta zloz_sc7_v3.py) ----
v2 = {t['id']: t for t in json.load(open(os.path.join(H, 'offsety_kwestii_v2.json'), encoding='utf-8'))['offsety']}
tab = []
for d in wyn:
    k = KW[d['id']]; off = d['offset_s']
    tab.append(dict(id=d['id'], ujecie=d['ujecie'], offset_s=off, zrodlo='pomiar v3 (dobor_offsetow_sc7_v3.py)',
                    mowa_od_v1_s=k['mowa_od_s'], mowa_do_v1_s=k['mowa_do_s'], mowa_od_v3_s=round(k['mowa_od_s'] + off, 3), mowa_do_v3_s=round(k['mowa_do_s'] + off, 3),
                    start_mowy_w_klipie_s=d['start_mowy_klip_s'], odcinki_ruchu_ust_klip_s=d['odcinki_ruchu_ust_klip_s'],
                    roznica_start_mowa_ruch_s=d['roznica_start_mowa_ruch_s'], pokrycie_ruchem_ust=d['pokrycie_ruchem_ust'],
                    pokrycie_offset0=d['pokrycie_offset0'], pokrycie_max_teoretyczne=d['pokrycie_max_teoretyczne'], zakres_dopuszczalny_s=d['zakres_dopuszczalny_s']))
for kid in ('E01-P2-007', 'E01-P2-008', 'E01-P2-009'):
    t = dict(v2[kid]); t['mowa_od_v3_s'], t['mowa_do_v3_s'] = t.pop('mowa_od_v2_s'), t.pop('mowa_do_v2_s'); t['zrodlo'] = 'jak v2 (bez zmian)'; tab.append(t)
tab.sort(key=lambda t: t['id'])
json.dump(dict(opis='Offsety audio kwestii v3 (os miksu; wideo bez zmian). P2-002 i P2-015: pomiar v3 klatka po klatce (pomiar_ust_sc7_v3.py, dobor_offsetow_sc7_v3.py); '
                    'P2-007/008/009 jak v2. Pozostale kwestie offset 0.',
               offsety=tab, mix='media/E01_sc7/montaz/E01_SCENA07_audio_v3_offsety.flac', stem_mowa='media/E01_sc7/montaz/E01_SCENA07_stem_mowa_v3_offsety.flac'),
          open(os.path.join(H, 'offsety_kwestii_v3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('zapisano offsety_kwestii_v3.json:', [(t['id'], t['offset_s']) for t in tab])
