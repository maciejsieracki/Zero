#!/usr/bin/env python3
"""ZERO-E01-MIKS-011: pomiar poziomow gotowych scen E01 (0-6 + T-10). Tylko odczyt plikow, nic nie renderuje.
Kazda liczba z wlasnego pomiaru: ffmpeg ebur128 (calosc LUFS, true peak, bloki 400 ms co 100 ms) + numpy (RMS, regresja).
Uruchom z katalogu repo: python3 media/miks_kontrola/pomiar_poziomow_sc0-6.py  -> media/miks_kontrola/pomiar_poziomow_sc0-6.json
Metody:
- calosc: ffmpeg ebur128=peak=true na pliku obowiazujacym (I LUFS, true peak dBTP).
- mowa: bloki 400 ms (krok 100 ms, M z ebur128) pliku BEZ muzyki w oknie dialogu [pierwsza-0,3; ostatnia+0,3] s;
  blok = mowa, gdy M >= max(P10_okna + 10, P95_okna - 20) LU (detektor energii, ta sama regula dla kazdej sceny);
  poziom mowy = calka BS.1770 (bramka -70 LUFS i -10 LU) po blokach mowy.
- tlo: RMS (dBFS, mono = srednia kanalow) blokow 400 ms pliku BEZ muzyki w oknie dialogu, ktore nie sa mowa i leza
  >= 0,5 s od srodka kazdego bloku mowy; mediana. Gdy takich blokow < 5 -> brak pomiaru.
- muzyka: regresja jak media/scena5/montaz/pomiar_muzyki_wzorzec_S5.py (z muzyka - bez muzyki wzgledem pliku muzyki,
  okna po fade-in: przed / pod dialogiem / po), plus R2 dopasowania i glosnosc samej skladowej muzyki (LUFS reszty)."""
import subprocess, json, re, sys
import numpy as np
SR = 48000
F = 'media/E01_ADAM_sceny_finalne/'
P = 'media/muzyka/E01/podglad/'
M = 'media/muzyka/E01/'
POZ = [
 dict(id='0', nazwa='czolowka', plik=F+'E01_SCENA00_ADAM_Czolowka.mp4', z_muz=None, bez=None, muz=None, p1=None, p2=None),
 dict(id='1', nazwa='Oslo BSL-4', plik=F+'E01_SCENA01_ADAM_Oslo_BSL4.mp4', z_muz=P+'E01_SCENA01_z_muzyka_podglad_v1.mp4',
      bez=F+'E01_SCENA01_ADAM_Oslo_BSL4.mp4', muz=M+'E01_M_scena01_TM03_BSL4_v1_CS04.mp3', p1=33.70, p2=34.86),
 dict(id='2', nazwa='Nowy Swiat', plik=F+'E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina.mp4', z_muz=P+'E01_SCENA02_z_muzyka_podglad_v3.mp4',
      bez=F+'E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina.mp4', muz=M+'E01_M_scena02_TM01_terazniejszosc_v1.mp3', p1=19.785, p2=70.641),
 dict(id='3', nazwa='Centrum PSE', plik=F+'E01_SCENA03_ADAM_Centrum_PSE_Normalna_sroda.mp4', z_muz=P+'E01_SCENA03_z_muzyka_podglad_v2.mp4',
      bez=F+'E01_SCENA03_ADAM_Centrum_PSE_Normalna_sroda.mp4', muz=M+'E01_M_scena03_TM01_poranek_PSE_v1.mp3', p1=12.051, p2=51.877),
 dict(id='T10', nazwa='wstawka T-10 v7', plik=F+'E01_WSTAWKA_T10_ADAM_serwis_TV_v7.mp4', z_muz=F+'E01_WSTAWKA_T10_ADAM_serwis_TV_v7.mp4',
      bez='media/wstawkaT10/montaz/T10_v7_bez_muzyki.mp4', muz=M+'E01_M_wstawkaT10_dzingiel_TV_v2a.mp3', p1=3.427, p2=22.0,
      okna={'dzingiel_przed_mowa': (0.05, 2.75)}),
 dict(id='4', nazwa='Szpital Aga', plik=F+'E01_SCENA04_ADAM_Szpital_Aga.mp4', z_muz=P+'E01_SCENA04_z_muzyka_podglad_v2.mp4',
      bez=F+'E01_SCENA04_ADAM_Szpital_Aga.mp4', muz=M+'E01_M_scena04_montaz_korytarz_sala_v2.mp3', p1=6.52, p2=66.45,
      okna_dodatkowe={'pod_dialogiem_korytarz': (6.72, 27.3), 'pod_dialogiem_sala': (30.0, 66.25)}),
 dict(id='5', nazwa='UW Vera v7 / podglad v8 (WZORZEC)', plik=P+'E01_SCENA05_z_muzyka_podglad_v8.mp4', z_muz=P+'E01_SCENA05_z_muzyka_podglad_v8.mp4',
      bez=F+'E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4', muz=M+'E01_M_scena05_TM02w1_przeszlosc_v1_amoll.mp3', p1=6.005, p2=95.475, dokl='1.0:95.75'),
 dict(id='6', nazwa='PSE Marta v4 (WZORZEC TLA)', plik=F+'E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v4.mp4', z_muz=F+'E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v4.mp4',
      bez='media/scena5/montaz/SCENA6_v4_bez_muzyki.mp4', muz=M+'E01_M_scena06_TM01_popoludnie_telefon_v1_CS05.mp3', p1=5.51, p2=56.905),
]
def dec(p, mono=True):
    a = ['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0'] + (['-ac', '1'] if mono else []) + ['-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.check_output(a), np.float32).astype(np.float64)
def ebur(p):
    """zwraca (I, TP, LRA, tablica [t_konca_bloku, M])"""
    r = subprocess.run(['ffmpeg', '-v', 'verbose', '-nostats', '-i', p, '-map', '0:a:0', '-af', 'ebur128=peak=true:framelog=verbose', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    ms = [(float(t), -200.0 if m == '-inf' else float(m)) for t, m in re.findall(r't:\s*([\d.]+)\s+TARGET:\S+ LUFS\s+M:\s*(-?[\d.]+|-inf)', r)]
    summ = r[r.rfind('Summary:'):]
    I = float(re.search(r'I:\s*(-?[\d.]+) LUFS', summ).group(1))
    LRA = float(re.search(r'LRA:\s*(-?[\d.]+) LU', summ).group(1))
    TP = re.search(r'Peak:\s*(-?[\d.]+|-inf) dBFS', summ).group(1)
    return I, float(TP), LRA, np.array(ms)
def gated(Mv):
    Mv = np.asarray(Mv); Mv = Mv[Mv > -70]
    if len(Mv) == 0: return None
    e = lambda x: -0.691 + 10 * np.log10(np.mean(10 ** ((x + 0.691) / 10)))
    rel = e(Mv) - 10; Mv = Mv[Mv > rel]
    return round(float(e(Mv)), 1)
def db(x): return 20 * np.log10(max(x, 1e-12))
def regresja(zm, bez, mus, okna, dokl=None):
    a, b, m = dec(zm), dec(bez), dec(mus); n = min(len(a), len(b)); r = a[:n] - b[:n]
    Mx = np.zeros(n); k = min(n, len(m)); Mx[:k] = m[:k]; regs = [Mx]
    if dokl:
        zr, sc = (float(v) for v in dokl.split(':')); i0, j0 = int(zr * SR), int(sc * SR)
        D = np.zeros(n); seg = m[i0:i0 + n - j0]; D[j0:j0 + len(seg)] = seg; regs.append(D)
    out = {}
    for name, (t0, t1) in okna.items():
        i, j = int(t0 * SR), int(min(t1, n / SR) * SR)
        if j - i < SR // 2: out[name] = None; continue
        X = np.stack([x[i:j] for x in regs], 1); g = np.linalg.lstsq(X, r[i:j], rcond=None)[0]
        res = r[i:j] - X @ g; R2 = 1 - np.sum(res ** 2) / max(np.sum(r[i:j] ** 2), 1e-20)
        out[name] = dict(okno_s=[round(t0, 2), round(t1, 2)], wzmocnienie_dB=[round(db(abs(x)), 2) for x in g], R2=round(float(R2), 4),
                         reszta_RMS_dBFS=round(db(np.sqrt(np.mean(r[i:j] ** 2))), 1))
    return out, r, n
def lufs_tablicy(x, t0, t1):
    """glosnosc zintegrowana fragmentu sygnalu (przez ffmpeg ebur128 na surowym strumieniu)"""
    seg = x[int(t0 * SR):int(t1 * SR)].astype(np.float32).tobytes()
    rr = subprocess.run(['ffmpeg', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'],
                        input=seg, capture_output=True).stderr.decode()
    s = rr[rr.rfind('Summary:'):]; v = re.search(r'I:\s*(-?[\d.]+) LUFS', s)
    return float(v.group(1)) if v else None
def main():
    wyn = []
    for z in POZ:
        print('==', z['id'], z['nazwa'], file=sys.stderr)
        I, TP, LRA, _ = ebur(z['plik'])
        d = dict(id=z['id'], nazwa=z['nazwa'], plik=z['plik'], calosc=dict(I_LUFS=I, true_peak_dBTP=TP, LRA_LU=LRA))
        if z['z_muz'] and z['z_muz'] != z['plik']:
            I2, TP2, LRA2, _ = ebur(z['z_muz']); d['calosc_wersja_z_muzyka'] = dict(plik=z['z_muz'], I_LUFS=I2, true_peak_dBTP=TP2)
        if z['bez'] and z['bez'] != z['plik']:
            I3, TP3, _, _ = ebur(z['bez']); d['calosc_wersja_bez_muzyki'] = dict(plik=z['bez'], I_LUFS=I3, true_peak_dBTP=TP3)
        # mowa i tlo
        if z['p1'] is None:
            d['mowa'] = None; d['mowa_powod'] = 'scena bez mowy (czolowka bez Lektora, REGENERACJA_sceny_0.md)'
            x = dec(z['plik']); _, _, _, Ms = ebur(z['plik'])
            blk = int(0.4 * SR); hop = int(0.1 * SR)
            rms = np.array([db(np.sqrt(np.mean(x[i:i + blk] ** 2))) for i in range(int(2 * SR), len(x) - int(2 * SR) - blk, hop)])
            d['tlo'] = None
            d['tlo_powod'] = 'brak wersji bez muzyki - tlo, fortepian i pad zmiksowane w jednym pliku; nie da sie oddzielic tla pomiarem pliku'
            d['informacyjnie_dolny_poziom_P10_RMS_dBFS_z_muzyka'] = round(float(np.percentile(rms, 10)), 1)
            d['informacyjnie_mediana_RMS_dBFS_z_muzyka'] = round(float(np.median(rms)), 1)
        else:
            src = z['bez']; x = dec(src); _, _, _, Ms = ebur(src)
            t_c = Ms[:, 0] - 0.2  # srodek bloku 400 ms
            w0, w1 = z['p1'] - 0.3, z['p2'] + 0.3
            okn = (t_c >= w0) & (t_c <= w1) & (Ms[:, 0] >= 0.4)
            Mw = Ms[okn, 1]
            p10, p95 = np.percentile(Mw, 10), np.percentile(Mw, 95); thr = max(p10 + 10, p95 - 20)
            mow = okn & (Ms[:, 1] >= thr)
            d['mowa'] = dict(zrodlo=src, okno_dialogu_s=[round(w0, 2), round(w1, 2)], prog_bloku_LUFS=round(float(thr), 1),
                             blokow_mowy=int(mow.sum()), blokow_w_oknie=int(okn.sum()), mowa_LUFS=gated(Ms[mow, 1]),
                             okno_dialogu_calosc_LUFS=gated(Mw))
            if z['z_muz']:
                _, _, _, Mz = ebur(z['z_muz']); nn = min(len(Mz), len(mow))
                d['mowa']['mowa_LUFS_w_wersji_z_muzyka'] = gated(Mz[:nn][mow[:nn], 1])
            # tlo: bloki nie-mowy >= 0,5 s od mowy
            tm = t_c[mow]
            kand = okn & ~mow
            if len(tm):
                odl = np.array([np.min(np.abs(tm - t)) for t in t_c]); kand &= odl >= 0.5
            blk = int(0.4 * SR)
            rms = [db(np.sqrt(np.mean(x[int((t - 0.2) * SR):int((t - 0.2) * SR) + blk] ** 2))) for t in t_c[kand]]
            if len(rms) >= 5:
                d['tlo'] = dict(zrodlo=src, blokow=len(rms), RMS_mediana_dBFS=round(float(np.median(rms)), 1),
                                RMS_P10_dBFS=round(float(np.percentile(rms, 10)), 1), RMS_P90_dBFS=round(float(np.percentile(rms, 90)), 1),
                                M_mediana_LUFS=round(float(np.median(Ms[kand, 1])), 1))
            else:
                d['tlo'] = None; d['tlo_powod'] = f'za malo blokow ciszy miedzy frazami ({len(rms)} < 5)'
                d['informacyjnie_RMS_blokow_nie_mowy'] = [round(float(v), 1) for v in rms]
                # zastepczo: tlo poza oknem dialogu (od 2 s do konca-2 s), bez blokow glosniejszych niz P10+10 LU (efekty)
                T = len(x) / SR; poza = (~okn) & (t_c >= 2.0) & (t_c <= T - 2.0) & (Ms[:, 0] >= 0.4)
                p10o = np.percentile(Ms[poza, 1], 10); poza &= Ms[:, 1] < p10o + 10
                rr = [db(np.sqrt(np.mean(x[int((t - 0.2) * SR):int((t - 0.2) * SR) + blk] ** 2))) for t in t_c[poza]]
                d['tlo_poza_oknem_dialogu'] = dict(zrodlo=src, blokow=len(rr), RMS_mediana_dBFS=round(float(np.median(rr)), 1),
                    RMS_P90_dBFS=round(float(np.percentile(rr, 90)), 1), M_mediana_LUFS=round(float(np.median(Ms[poza, 1])), 1))
        # muzyka
        if z['muz'] is None:
            d['muzyka'] = None
            d['muzyka_powod'] = 'muzyka (fortepian A4/Bb4 + pad a-moll) wpleciona w zaakceptowany miks; brak wersji bez muzyki -> regresja niemozliwa'
        else:
            if 'okna' in z: okna = z['okna']
            else:
                p1, p2 = z['p1'], z['p2']; T = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', z['z_muz']]))
                okna = {'przed_pierwsza': (2.1, p1 - 0.6), 'pod_dialogiem': (p1 + 0.2, p2 - 0.2), 'po_ostatniej': (p2 + 0.6, T - 2.2)}
                okna.update(z.get('okna_dodatkowe', {}))
            reg, r, n = regresja(z['z_muz'], z['bez'], z['muz'], okna, z.get('dokl'))
            for k, v in reg.items():
                if v: v['muzyka_skladowa_LUFS'] = lufs_tablicy(r, *v['okno_s'])
            d['muzyka'] = dict(z_muzyka=z['z_muz'], bez_muzyki=z['bez'], plik_muzyki=z['muz'], doklejka=z.get('dokl'), okna=reg)
        wyn.append(d)
    json.dump(wyn, open('media/miks_kontrola/pomiar_poziomow_sc0-6.json', 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(wyn, ensure_ascii=False, indent=1))
main()
