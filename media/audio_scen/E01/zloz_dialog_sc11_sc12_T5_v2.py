#!/usr/bin/env python3
"""AUDIO-sc11-sc12-T5 runda 2 (ocena r1 U2 + "bardzo cicho"): zmiany wzgledem v1:
(1) S07-004 "(bardzo cicho)" -3,0 dB (v1: -1,5 jak "cicho"; sc. 7/8 nie maja precedensu "bardzo cicho") -> sc. 11 v2;
(2) T-5: kwestia W05-001 jednym ciaglym plikiem z naturalna pauza nagrania; UJ14-02 out 7,2083 s, UJ14-03 in 0,9583 s
    (plik 5,80 s trafia w 1,00 s klipu UJ14-03 jak w karcie) -> T-5 v2. Sc. 12 bez zmian (v1).
--- opis v1: ---
AUDIO-sc11-sc12-T5 runda 1 (ECHO-221: na razie TYLKO DIALOGI; efekty natywne z Seedance, muzyka poza zakresem).
Sciezki dialogowe trzech sekwencji: scena 11 (dawna 7, UJ12), scena 12 (dawna 9, UJ16), wstawka T-5 (UJ14).
Wzorzec: zloz_audio_sc7_sc8_v6.py (te same zasady mowy, bez tla, efektow i muzyki).

Zasady:
- ujecia i dlugosci klipow z kart (sek. 6), okna ust z A0.3 kart (start okna = otwarcie ust; dzwiek kwestii startuje
  w tej chwili); ciecia na pelnych klatkach 24 kl/s;
- ECHO-172/176: przerwa kwestia -> odpowiedz w wymianie zdan <= 1,0 s, skracana WYLACZNIE przez przyciecie zapasu klipow
  (koniec klipu pytania: 0,30 s po koncu mowy; poczatek klipu odpowiedzi tak, by przerwa = 0,8 s, a w 004->005 sc. 11 1,0 s). Ujecia bez dialogu, zapisana
  cisza (UJ12-06 "Cisza na polaczeniu", UJ16-03 "Marta nic nie mowi") i akcja (UJ16-08 przed mowa) - 1:1;
- dlugosc pliku = suma odcinkow klipow w montazu (in/out z osi, zapis w os_v2.json);
- mowa: kazda kwestia -20,5 LUFS stereo (= -23,5 LUFS mono na odcinku mowy), korekty zamierzone (cicho) jawnie; HPF 70 Hz;
  szczyt kwestii <= -1,2 dBTP wylacznie wzmocnieniem, bez limitera; miks bez normalizacji;
- miedzy kwestiami cisza cyfrowa (sama sciezka dialogowa).
Uruchamiac z katalogu repozytorium: python3 -I media/audio_scen/E01/zloz_dialog_sc11_sc12_T5_v2.py [11 12 T5]"""
import json, os, subprocess, sys, tempfile
import numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wspolne_audio as W

SR = W.SR; FPS = 24
OUT = 'media/audio_scen/E01/'
E = 'media/elevenlabs_nowe/E01/'
MOWA_LUFS = -20.5
STEREO_DB = 10 * np.log10(2)
MOWA_MONO = MOWA_LUFS - STEREO_DB
TP_KWESTII = -1.2
OGON_PYT = 0.30    # zapas po koncu mowy pytania (zamkniecie ust)
# przerwa docelowa w parze: 0,8 s (004->005 w sc. 11: 1,0 s); reszta po OGON_PYT = zapas klipu odpowiedzi przed mowa
TMP = tempfile.mkdtemp(prefix='dlg_sc11_')
ODSLUCH = 'czeka na odsluch wlasciciela'

# Ujecia: (ujecie, dlugosc klipu z karty [s]). in/out liczone z par dialogowych (funkcja os_z_par).
SEKW = {
 '11': dict(
    nazwa='E01_SCENA11', karta='docs/produkcja/wideo/KARTY_UJEC_scena7.md',
    uj=[('UJ12-01', 4), ('UJ12-02', 11), ('UJ12-03', 4), ('UJ12-04/05', 15), ('UJ12-06', 4), ('UJ12-07', 5), ('UJ12-08', 10),
        ('UJ12-09', 4), ('UJ12-10', 6), ('UJ12-11', 5), ('UJ12-12', 5), ('UJ12-13', 6)],
    # id, postac, plik, ujecie, start okna ust w klipie, wyciecie pliku (od, do) albo None, korekta [dB], status, tekst scenariusza
    kw=[('E01-S07-001', 'LEKARZ Z BERLINA', 'E01-S07-001.mp3', 'UJ12-02', 1.50, None, 0, None,
         'Śmiertelność wynosi już kilkadziesiąt procent wśród hospitalizowanych. Samo leczenie objawowe nie daje efektów.'),
        ('E01-S07-002', 'AGA', 'E01-S07-002_v2.mp3', 'UJ12-03', 1.50, None, 0, ODSLUCH + ' (Q25, glos Kingi)', 'Mechanizm?'),
        ('E01-S07-003', 'LEKARZ Z BERLINA', 'E01-S07-003.mp3', 'UJ12-04/05', 1.50, None, 0, None,
         'Chromosom Y. Wirus rozpoznaje specyficzną sekwencję na ramieniu krótkim i uruchamia kaskadę w komórkach '
         'odpornościowych. To nie jest mutacja naturalna. Nikt nie ewoluuje z taką precyzją.'),
        ('E01-S07-004', 'AGA', 'E01-S07-004.mp3', 'UJ12-07', 1.50, None, -3.0, None, 'Ktoś to zaprojektował.'),  # (bardzo cicho): -3,0 dB, wyraznie ponizej "(cicho)" -1,5
        ('E01-S07-005', 'LEKARZ Z BERLINA', 'E01-S07-005_v2.mp3', 'UJ12-08', 1.50, None, 0, ODSLUCH + ' ("wu-ha-o", WY-03 / S11-D6)',
         'Mechanizm wyklucza ewolucję naturalną. WHO i Interpol prowadzą śledztwo.')],
    # pary (pytanie, odpowiedz, docelowa przerwa [s]); 004->005: "po krotkim zatrzymaniu" ([BEAT] L78) -> maksimum 1,0 s
    pary=[('E01-S07-001', 'E01-S07-002', 0.8), ('E01-S07-002', 'E01-S07-003', 0.8), ('E01-S07-004', 'E01-S07-005', 1.0)],
    bez_skracania={'E01-S07-003 -> E01-S07-004': 'UJ12-06 "Cisza na polaczeniu." (scenariusz) - 1:1, ECHO-176'}),
 '12': dict(
    nazwa='E01_SCENA12', karta='docs/produkcja/wideo/KARTY_UJEC_scena9.md',
    uj=[('UJ16-01', 5), ('UJ16-02', 8), ('UJ16-03', 4), ('UJ16-04', 5), ('UJ16-05', 5), ('UJ16-06', 4), ('UJ16-07', 4),
        ('UJ16-08', 11), ('UJ16-09', 5), ('UJ16-10', 5), ('UJ16-11', 5), ('UJ16-12', 4), ('UJ16-13', 4), ('UJ16-14', 4)],
    kw=[('E01-S09-001', 'KAROLINA', 'E01-S09-001.mp3', 'UJ16-02', 1.50, None, 0, None,
         'Michał mówi, że jego tata jest w szpitalu od wczoraj.'),
        ('E01-S09-002', 'KAROLINA', 'E01-S09-002.mp3', 'UJ16-04', 1.50, None, 0, None, 'Mamo.'),
        ('E01-S09-003', 'MARTA', 'E01-S09-003.mp3', 'UJ16-05', 1.50, (0.38, 1.44), 0, None, 'Słyszę.'),   # wdech 0,09-0,27 s wyciety (karta A0.3 pkt 8, N1 r2)
        ('E01-S09-004', 'KAROLINA', 'E01-S09-004.mp3', 'UJ16-06', 1.50, 'zanik', 0, None, 'Czy to jest...'),   # urwanie w pliku
        ('E01-S09-005', 'MARTA', 'E01-S09-005_v2.mp3', 'UJ16-07', 1.50, None, 0, ODSLUCH + ' (Q25, glos Marty)', 'Nie wiem jeszcze.'),
        ('E01-S09-006', 'KAROLINA', 'E01-S09-006.mp3', 'UJ16-08', 4.50, None, -1.5, None,   # (cicho)
         'On jest zdrowy. Ma gorączkę, ale powiedzieli, że to nie...'),
        ('E01-S09-007', 'MARTA', 'E01-S09-007.mp3', 'UJ16-09', 1.50, 'zanik', 0, None, 'Karolina.'),
        ('E01-S09-008', 'KAROLINA', 'E01-S09-008_v2.mp3', 'UJ16-10', 1.50, (0.32, 1.12), 0,   # 0,08-0,27 s wyciete: STT calej sceny
         ODSLUCH + ' (Q25; poczatek 0,08-0,27 s wyciety - STT slyszal w nim drugie "Co?")', 'Co?'),   # slyszy tam drugie "Co?" (karta A0.3 pkt 8, N1 r2/N7 r3)
        ('E01-S09-009', 'MARTA', 'E01-S09-009_v2.mp3', 'UJ16-11', 1.50, None, 0,
         'nowe nagranie (stary plik: STT "Jest.") - ' + ODSLUCH, 'Jedz.')],
    pary=[('E01-S09-002', 'E01-S09-003', 0.8), ('E01-S09-003', 'E01-S09-004', 0.8), ('E01-S09-004', 'E01-S09-005', 0.8),
          ('E01-S09-006', 'E01-S09-007', 0.8), ('E01-S09-007', 'E01-S09-008', 0.8), ('E01-S09-008', 'E01-S09-009', 0.8)],
    bez_skracania={'E01-S09-001 -> E01-S09-002': 'UJ16-03 "Marta nic nie mowi." (scenariusz) - 1:1, ECHO-176',
                   'E01-S09-005 -> E01-S09-006': 'UJ16-08 0-4,5 s: Karolina patrzy na telefon, "Michal pisal. Teraz nie pisze." - akcja 1:1'}),
 'T5': dict(
    nazwa='E01_T5', karta='docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md',
    uj=[('UJ14-01', 4), ('UJ14-02', 8), ('UJ14-03', 8), ('UJ14-04', 5), ('UJ14-05', 8), ('UJ14-06/07', 11)],
    # r2 (ocena r1 U2): jedna kwestia jednym ciaglym plikiem - naturalna pauza z nagrania (5,50-5,80 s pliku) na cieciu
    kw=[('E01-W05-001', 'EPIDEMIOLOG', 'E01-W05-001_v2.mp3', 'UJ14-02', 1.50, None, 0, None,
         'Śmiertelność u mężczyzn -- we wszystkich udokumentowanych przypadkach -- jest bardzo wysoka. Wirus rozpoznaje '
         'sekwencję chromosomu Y. Nie mamy leczenia przyczynowego. Pracujemy.')],
    io={'UJ14-02': (0.0, 173 / 24), 'UJ14-03': (23 / 24, 8.0)},
    pary=[],
    bez_skracania={'E01-W05-001 (UJ14-02 -> UJ14-03)': 'monolog: naturalna pauza nagrania na cieciu (r2); UJ14-01, -04, -05, -06/07 1:1'}),
}


def filt(x, f):
    sos = {'hp70': butter(2, 70, 'hp', fs=SR, output='sos')}[f]
    return sosfilt(sos, x).astype(np.float32)


def fade(x, fi, fo):
    x = x.copy(); n = len(x)
    if fi > 0: k = min(n, int(fi * SR)); x[:k] *= np.linspace(0, 1, k)
    if fo > 0: k = min(n, int(fo * SR)); x[n - k:] *= np.linspace(1, 0, k)
    return x


def lufs_arr(x):
    p = os.path.join(TMP, 'm.wav'); pad = np.zeros(int(0.5 * SR), np.float32)
    W.write_wav(p, np.concatenate([pad, x, pad]), codec='pcm_f32le'); return W.ebur(p)[0]


def tp_arr(x):
    p = os.path.join(TMP, 't.wav'); W.write_wav(p, x, codec='pcm_f32le'); return W.ebur(p)[1]


def przygotuj(kw, split=False):
    """Kwestia -> (sygnal mono po HPF, zanikach i wzmocnieniu, poczatek mowy a, koniec mowy b [s w sygnale, wykrywane PO
    wzmocnieniu], wzmocnienie, info). Wzmocnienie: -23,5 LUFS mono na odcinku mowy calego pliku (dwa przebiegi: odcinek
    wykryty po wzmocnieniu), szczyt <= -1,2 dBTP. Zaniki: wejscie do 0,10 s (nie dalej niz do mowy), wyjscie do 0,10 s
    (min. 0,03 s; przy urwaniu w mowie 0,03 s) - bez naglego ciecia do ciszy."""
    k, who, f, u, w, crop, kor, status, txt = kw
    x = W.load(E + f); zanik = crop == 'zanik'
    full = filt(x, 'hp70'); g0 = 0.0
    przed = bool(crop) and not zanik and not split   # wyciecie wdechu (jedna wklejka) - poziom liczony juz na wycietym odcinku
    if przed: full = full[int(crop[0] * SR):int(crop[1] * SR)]
    for _ in range(2):
        sg = W.speech_segments(full * 10 ** (g0 / 20)); fa, fb = sg[0][0], sg[-1][1]
        lm = lufs_arr(full[int(fa * SR):int(fb * SR)])
        g0 = MOWA_MONO - lm + kor
    tp0 = tp_arr(full * 10 ** (g0 / 20))
    g = g0 - max(0.0, tp0 - TP_KWESTII)
    y = full * 10 ** (g / 20)
    if crop and not zanik and not przed: y = y[int(crop[0] * SR):int(crop[1] * SR)]
    s2 = W.speech_segments(y); a, b = s2[0][0], s2[-1][1]
    fi = max(0.005, min(0.10, a - 0.01)); fo = 0.03 if zanik else max(0.03, min(0.10, len(y) / SR - b))
    y = fade(y, fi, fo)
    return y, a, b, g, dict(lufs_mowy_pliku_mono=round(lm, 2), wzmocnienie_dB=round(g, 2), obnizenie_przez_szczyt_dB=round(g0 - g, 2),
                            korekta_zamierzona_dB=kor, zanik_wejscie_s=round(fi, 3), zanik_wyjscie_s=round(fo, 3))


def os_z_par(S, prep):
    """in/out kazdego klipu: domyslnie 0..L; w parach dialogowych przyciety koniec klipu pytania i poczatek klipu odpowiedzi."""
    io = {u: [0.0, float(L)] for u, L in S['uj']}
    for u, v in S.get('io', {}).items(): io[u] = list(v)
    kwu = {}
    for i, kw in enumerate(S['kw']):
        kwu.setdefault(kw[0], []).append(i)
    kolej = [u for u, _ in S['uj']]
    for p, q, cel in S['pary']:
        ip, iq = kwu[p][-1], kwu[q][0]
        up, uq = S['kw'][ip][3], S['kw'][iq][3]
        assert kolej.index(uq) == kolej.index(up) + 1, (p, q)
        _, ap, bp, _, _ = prep[ip]; _, aq, bq, _, _ = prep[iq]
        koniec_p = S['kw'][ip][4] + (bp - ap)                 # koniec mowy pytania w klipie
        start_q = S['kw'][iq][4]
        out = np.ceil((koniec_p + OGON_PYT) * FPS) / FPS
        zostaje = cel - (out - koniec_p)
        inn = np.ceil((start_q - zostaje) * FPS) / FPS
        io[up][1] = min(io[up][1], out); io[uq][0] = max(io[uq][0], inn)
    st = {}; t = 0.0; rows = []
    for u, L in S['uj']:
        a, b = io[u]; fa, fb = round(a * FPS), round(b * FPS)
        st[u] = (t, fa / FPS, fb / FPS)
        rows.append(dict(ujecie=u, dlugosc_klipu_karta_s=L, in_s=round(fa / FPS, 4), out_s=round(fb / FPS, 4), in_klatka=fa,
                         out_klatka=fb, start_s=round(t, 4), koniec_s=round(t + (fb - fa) / FPS, 4),
                         przyciete=(fa > 0 or fb < L * FPS)))
        t += (fb - fa) / FPS
    return st, t, rows


def at(st, u, tc):
    t0, a, b = st[u]; assert a - 1e-6 <= tc <= b + 1e-6, (u, tc, a, b)
    return t0 + tc - a


def sekwencja(kod):
    S = SEKW[kod]
    ile = {}
    for kw in S['kw']: ile[kw[0]] = ile.get(kw[0], 0) + 1
    prep = [przygotuj(kw, ile[kw[0]] > 1) for kw in S['kw']]   # split = jedna kwestia w kilku ujeciach
    st, L, rows = os_z_par(S, prep)
    n = int(round(L * SR)); mowa = np.zeros(n, np.float32); kw_os = []
    for kw, (x, a, b, g, info) in zip(S['kw'], prep):
        k, who, f, u, w, crop, kor, status, txt = kw
        t0 = at(st, u, w) - a
        i = int(round(t0 * SR)); assert i >= 0 and i + len(x) <= n, (k, t0)
        mowa[i:i + len(x)] += x
        kw_os.append(dict(id=k, postac=who, tekst_scenariusza=txt, plik=E + f, wyciecie_pliku_s=crop, ujecie=u,
                          start_pliku_s=round(t0, 3), koniec_pliku_s=round(t0 + len(x) / SR, 3),
                          mowa_od_s=round(t0 + a, 3), mowa_do_s=round(t0 + b, 3), okno_ust_w_klipie_s=[w, round(w + b - a, 2)],
                          miesci_sie_w_klipie=bool(w + b - a <= st[u][2] + 1e-6), cel_stereo_LUFS=round(MOWA_LUFS + kor, 1),
                          status=status or 'aktualna', **info))
    base = OUT + S['nazwa'] + '_dialog_v2'
    W.write_wav(base + '.flac', np.stack([mowa, mowa], 1), codec='flac')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base + '.flac', '-c:a', 'libmp3lame', '-b:a', '192k', base + '.mp3'], check=True)
    os_ = dict(opis=f'{S["nazwa"]}: sama sciezka dialogowa (ECHO-221), runda 2; os montazu przyszlego wideo',
               skrypt='media/audio_scen/E01/zloz_dialog_sc11_sc12_T5_v2.py', karta=S['karta'], fps=FPS, sr=SR,
               dlugosc_s=round(L, 4), suma_klipow_generowanych_s=sum(l for _, l in S['uj']),
               pliki=dict(mix=base + '.flac', odsluch=base + '.mp3'),
               zasady=dict(mowa_lufs_stereo=MOWA_LUFS, mowa_lufs_kwestii_mono=round(MOWA_MONO, 2), tp_kwestii_max_dBTP=TP_KWESTII,
                           limiter=False, normalizacja_miksu=False, ogon_pytania_s=OGON_PYT),
               pary_max_1s=[[p, q] for p, q, _ in S['pary']], bez_skracania=S['bez_skracania'], ujecia=rows, kwestie=kw_os)
    json.dump(os_, open(base.replace('_dialog_v2', '_dialog_os_v2') + '.json', 'w'), ensure_ascii=False, indent=1, default=float)
    print(S['nazwa'], 'dlugosc', round(L, 3), 's')
    return os_


if __name__ == '__main__':
    for kod in (sys.argv[1:] or ['11', 'T5']): sekwencja(kod)
