#!/usr/bin/env python3
"""AUDIO sc. 9, T-7, sc. 10 (ECHO-221: tylko dialogi) - runda 3 (Final Control FAIL: P3-004->005 5,4 s ciszy, scenariusz
L1507-1511 bez pauzy): sc. 10 _v3 = v2 + (1) UJ11-10 konczy sie 0,4 s po koncu mowy P3-004 (decyzja orkiestratora; nalewanie
UJ11-11 zostaje); (2) P3-010: ogon pliku wyciety do 0,96 s (dolina -45 dBFS) z zanikiem 30 ms - usuwa stuk 0,98-1,00 s
pliku (-34 dBFS szczyt); mowa 0,08-0,78 s bez zmian. Reszta jak v2.
--- opis z rundy 2: ---
AUDIO sc. 9, T-7, sc. 10 (ECHO-221: tylko dialogi) - runda 2 (OCENA_AUDIO_sc9_T7_sc10_r1.md, FAIL ECHO-172):
sc. 10 _v2 = v1 + dwie pary <= 1 s pominiete w karcie A0.3: P3-006->007 (zapas, 0,7 s) i P3-010->011 ("przerywa mu",
karta sek. 4 UJ11-19 -> zapas krotszy: 0,2 s po mowie + 0,1 s przed oknem, przerwa ok. 0,3 s). Sc. 9 i T-7 bez zmian (v1).
--- opis z rundy 1: ---
AUDIO sc. 9, T-7, sc. 10 (ECHO-221: tylko dialogi) - runda 1.
Nowe numery scen (NUMERACJA_SCEN_E01.md): sc. 9 = dawna 8 (UJ13), T-7 = UJ10, sc. 10 = blok P3 (UJ11).
Podkomendy:
  stt     - kontrola STT (ElevenLabs scribe_v1, pol) wszystkich plikow kwestii sc. 10 -> E01_SCENA10_stt_v1.json
            (koszt liczony z licznika konta /v1/user/subscription przed i po; klucz wstrzykuje proxy)
  zloz    - sciezki dialogowe: E01_SCENA09_dialog_v1, E01_T7_dialog_v1, E01_SCENA10_dialog_v1 (.flac/.mp3) + os_v1.json
  pomiar  - pomiar plikow koncowych (ffmpeg ebur128) -> E01_SCENA10_dialog_pomiar_v1.json
Zasady miksu jak zloz_audio_sc7_sc8_v6.py (sama mowa): kazda kwestia mono -23,5 LUFS na odcinku mowy (= -20,5 LUFS
stereo po rozlozeniu na 2 kanaly), HPF 70 Hz, TP kwestii <= -1,2 dBTP przez obnizenie wzmocnienia (bez limitera),
miedzy kwestiami cyfrowa cisza. Os montazu: klipy z karty (sek. 6) w kolejnosci; zapas przed/po mowie wycinany tylko
w parach z wymogiem <= 1,0 s (karta P3 A0.3 / ECHO-172/176), reszta 1:1. Uruchamiac z katalogu repozytorium:
  python3 -I media/audio_scen/E01/zloz_dialog_sc9_T7_sc10_v3.py zloz|pomiar"""
import json, os, re, subprocess, sys, tempfile, time, unicodedata, uuid, urllib.request, urllib.error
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
PRZED = 0.3   # zapas przed otwarciem ust w klipie odpowiedzi (para <= 1 s)
PO = 0.4      # zapas po koncu mowy w klipie pytania (para <= 1 s) -> przerwa 0,7 s
PO_PRZ, PRZED_PRZ = 0.2, 0.1   # r2: przerwanie (UJ11-19 "przerywa mu") - Vera wchodzi tuz po urwanym "Vera --"
TMP = tempfile.mkdtemp(prefix='dlg_sc10_')

# Klipy sc. 10 z karty KARTY_UJEC_P3.md sek. 6 (dlugosc generowana = dlugosc w montazu, suma 255 s)
S10_KLIPY = [('UJ11-01', 5), ('UJ11-02', 5), ('UJ11-03', 5), ('UJ11-04', 4), ('UJ11-05', 6), ('UJ11-06', 7), ('UJ11-07', 7),
             ('UJ11-08a', 6), ('UJ11-08b', 7), ('UJ11-09', 4), ('UJ11-10', 5), ('UJ11-11', 7), ('UJ11-12', 6), ('UJ11-13', 5),
             ('UJ11-14', 5), ('UJ11-15', 6), ('UJ11-16', 4), ('UJ11-17', 5), ('UJ11-18', 7), ('UJ11-19', 8), ('UJ11-20', 4),
             ('UJ11-21', 7), ('UJ11-22', 4), ('UJ11-23', 7), ('UJ11-24', 4), ('UJ11-25', 4), ('UJ11-26', 5), ('UJ11-27', 4),
             ('UJ11-28', 4), ('UJ11-29', 6), ('UJ11-30', 5), ('UJ11-31', 5), ('UJ11-32', 7), ('UJ11-33', 5), ('UJ11-34', 5),
             ('UJ11-35', 6), ('UJ11-36', 12), ('UJ11-37', 5), ('UJ11-38', 5), ('UJ11-39', 10), ('UJ11-40', 4), ('UJ11-41', 6),
             ('UJ11-42', 7), ('UJ11-43', 4), ('UJ11-44', 6)]
# Kwestie: id, postac, plik (None = BLOKADA), ujecie, start okna ust w klipie [s] (karta A0.3), zanik konca (mowa do konca
# pliku, B-128), dlugosc mowy z karty dla blokady [s], tekst scenariusza (SCENA 10, L1468-L1620)
S10_KW = [
    ('E01-P3-001', 'AGA', 'E01-P3-001.mp3', 'UJ11-06', 1.00, True, None, 'Mamo, jest coś do jedzenia? Byłam na wykładzie do ósmej.'),
    ('E01-P3-002', 'VERA', 'E01-P3-002.mp3', 'UJ11-07', 1.00, False, None, 'Zupa w garnku. Podgrzej.'),
    ('E01-P3-003', 'AGA', 'E01-P3-003_v2.mp3', 'UJ11-09', 1.00, False, None, 'Wszystko dobrze?'),
    ('E01-P3-004', 'VERA', 'E01-P3-004_v2.mp3', 'UJ11-10', 1.00, False, None, 'Tak.'),
    ('E01-P3-005', 'AGA', 'E01-P3-005.mp3', 'UJ11-11', 2.00, False, None, 'Tata dzwonił. Pyta, czy przyjdę w sobotę na obiad.'),
    ('E01-P3-006', 'VERA', 'E01-P3-006.mp3', 'UJ11-12', 1.50, False, None, 'Idź, jeśli chcesz.'),
    ('E01-P3-007', 'AGA', 'E01-P3-007.mp3', 'UJ11-13', 1.00, True, None, 'Mamo.'),
    ('E01-P3-008', 'VERA', 'E01-P3-008.mp3', 'UJ11-14', 1.00, True, None, 'Aga. Zjedz zupę.'),
    ('E01-P3-009', 'VERA', 'E01-P3-009.mp3', 'UJ11-17', 1.00, True, None, 'Wiem o Kaśce.'),
    ('E01-P3-010', 'DABROWSKI', 'E01-P3-010.mp3', 'UJ11-18', 3.00, False, None, 'Vera --'),
    ('E01-P3-011', 'VERA', 'E01-P3-011.mp3', 'UJ11-19', 1.00, False, None, 'Nie chcę wyjaśnień. Chcę wiedzieć, czy to już koniec.'),
    ('E01-P3-012', 'DABROWSKI', 'E01-P3-012_v4.mp3', 'UJ11-21', 2.50, False, None, 'Nie wiem.'),
    ('E01-P3-013', 'VERA', 'E01-P3-013.mp3', 'UJ11-23', 1.00, False, None, 'To ja wiem.'),
    ('E01-P3-014', 'AGA', 'E01-P3-014.mp3', 'UJ11-29', 1.00, False, None, 'Naprawdę wyjeżdżasz.'),
    ('E01-P3-015', 'VERA', None, 'UJ11-30', 1.00, False, 0.60, 'Tak.'),
    ('E01-P3-016', 'AGA', 'E01-P3-016.mp3', 'UJ11-31', 1.00, False, None, 'Do Norwegii.'),
    ('E01-P3-017', 'VERA', 'E01-P3-017.mp3', 'UJ11-32', 1.00, False, None, 'Jest projekt w Oslo. Dostałam finansowanie.'),
    ('E01-P3-018', 'AGA', 'E01-P3-018.mp3', 'UJ11-33', 1.50, False, None, 'To nie dlatego.'),
    ('E01-P3-019', 'VERA', 'E01-P3-019.mp3', 'UJ11-34', 1.80, False, None, 'Nie tylko dlatego.'),
    ('E01-P3-020', 'AGA', 'E01-P3-020.mp3', 'UJ11-36', 1.00, False, None, 'Nie musisz uciekać. To ty powinnaś zostać. On powinien wyjść.'),
    ('E01-P3-021', 'VERA', 'E01-P3-021.mp3', 'UJ11-37', 1.00, True, None, 'Aga.'),
    ('E01-P3-022', 'AGA', None, 'UJ11-38', 1.00, False, 0.72, 'Co?'),
    ('E01-P3-023', 'VERA', 'E01-P3-023.mp3', 'UJ11-39', 1.00, False, None,
     'Muszę wyjechać. To było moje. Ten projekt, ta praca. Muszę to zrobić sama, bez -- bez tego wszystkiego.'),
    ('E01-P3-024', 'AGA', 'E01-P3-024.mp3', 'UJ11-41', 1.00, False, None, 'Wrócisz?'),
    ('E01-P3-025', 'VERA', 'E01-P3-025.mp3', 'UJ11-42', 3.00, True, None, 'Zadzwonię, kiedy dojadę.'),
]
# Pary <= 1,0 s (karta P3 A0.3): (kwestia A, kwestia B, wyciac zapas przed B?). Przy 17->18 i 41->42 cisza w klipie B jest
# zapisana w scenariuszu ("nie odwraca sie od razu", "milczy przez chwile") - wycinamy tylko 1 s zapasu klipu, pauza zostaje.
S10_PARY = [('E01-P3-001', 'E01-P3-002', 'zapas'), ('E01-P3-003', 'E01-P3-004', 'zapas'), ('E01-P3-007', 'E01-P3-008', 'zapas'),
            ('E01-P3-006', 'E01-P3-007', 'zapas'), ('E01-P3-009', 'E01-P3-010', 'pauza'), ('E01-P3-010', 'E01-P3-011', 'przerwanie'), ('E01-P3-014', 'E01-P3-015', 'zapas'), ('E01-P3-015', 'E01-P3-016', 'zapas'),
            ('E01-P3-016', 'E01-P3-017', 'zapas'), ('E01-P3-020', 'E01-P3-021', 'zapas'), ('E01-P3-021', 'E01-P3-022', 'zapas'),
            ('E01-P3-022', 'E01-P3-023', 'zapas'), ('E01-P3-024', 'E01-P3-025', 'pauza')]
# Wyciecie z pliku [s]: P3-012_v4 konczy sie poczatkiem wdechu (ostatnie 10 ms -48,1 dBFS) -> do doliny 1,20 s (-60 dBFS), zanik 30 ms
CROP = {'E01-P3-012': (0.0, 1.20), 'E01-P3-010': (0.0, 0.96)}   # r3: P3-010 stuk w ogonie
KONIEC_PO_MOWIE = ['E01-P3-004']   # r3: klip tej kwestii konczy sie PO s po koncu mowy (bez pary - kolejna kwestia ma akcje)
SC9_L = 57.0   # KARTY_UJEC_scena8.md sek. 6: dlugosc po montazu 57 s, brak kwestii (KP1 = opcja Q-02)
T7_L = 38.0    # KARTY_UJEC_wstawka_T7.md sek. 6: 38 s, brak kwestii (T04-V = opcja Q-11)

# ---------------------------------------------------------------- STT
B = 'https://api.elevenlabs.io'; KEY = 'proxy-injected'


def req(path, body=None, ctype=None):
    h = {'xi-api-key': KEY}
    if ctype: h['Content-Type'] = ctype
    r = urllib.request.Request(B + path, data=body, headers=h, method='POST' if body is not None else 'GET')
    with urllib.request.urlopen(r, timeout=300) as f: return f.read()


def licznik():
    for k in range(5):
        try: return json.loads(req('/v1/user/subscription'))['character_count']
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(5 * (k + 1))


def norm(s):
    s = unicodedata.normalize('NFC', s.lower()).replace('--', ' ').replace('—', ' ')
    return re.sub(r'[^\wąćęłńóśźż ]', ' ', s).split()


def stt_one(path):
    bnd = uuid.uuid4().hex; parts = []
    for k, v in (('model_id', 'scribe_v1'), ('language_code', 'pol'), ('tag_audio_events', 'false')):
        parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()
                 + open(path, 'rb').read() + b'\r\n')
    parts.append(f'--{bnd}--\r\n'.encode())
    return json.loads(req('/v1/speech-to-text', b''.join(parts), f'multipart/form-data; boundary={bnd}')).get('text', '')


def stt():
    u_start = licznik(); wyn = []
    for k, who, p, u, w, zan, dl, txt in S10_KW:
        if p is None:
            wyn.append(dict(id=k, plik=None, tekst_scenariusza=txt, stan='BLOKADA (Q-05)')); continue
        s = stt_one(E + p); ok = norm(s) == norm(txt)
        wyn.append(dict(id=k, plik=E + p, tekst_scenariusza=txt, stt=s, zgodne_slowo_po_slowie=ok))
        print(k, ok, '|', s)
    time.sleep(3); u_end = licznik()
    json.dump(dict(opis='Kontrola STT kwestii sc. 10 (blok P3), scribe_v1 pol; porownanie slow po normalizacji (male litery, bez interpunkcji)',
                   licznik_konta_przed=u_start, licznik_konta_po=u_end, koszt_kredytow=u_end - u_start, kwestie=wyn),
              open(OUT + 'E01_SCENA10_stt_v1.json', 'w'), ensure_ascii=False, indent=1)
    print('koszt', u_end - u_start)


# ---------------------------------------------------------------- miks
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


def fr(t): return round(t * FPS) / FPS


def zapis(base, x):
    W.write_wav(base + '.flac', np.stack([x, x], 1), codec='flac')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base + '.flac', '-c:a', 'libmp3lame', '-b:a', '192k', base + '.mp3'], check=True)


def wolna(nazwa):
    for v in range(1, 100):
        if not any(os.path.exists(OUT + f'{nazwa}_v{v}{e}') for e in ('.flac', '.mp3')): return f'{nazwa}_v{v}'


def zloz():
    # 1) kwestie: wczytanie, mowa w pliku, poziom
    kw = {}
    for k, who, p, u, w, zan, dl, txt in S10_KW:
        if p is None:
            kw[k] = dict(id=k, postac=who, ujecie=u, w=w, dl=dl, x=None, tekst=txt); continue
        x = W.load(E + p)
        if k in CROP: x = fade(x[int(CROP[k][0] * SR):int(CROP[k][1] * SR)], 0.0, 0.03)
        x = sosfilt(butter(2, 70, 'hp', fs=SR, output='sos'), x).astype(np.float32)
        x = fade(x, 0.005, 0.08 if zan else 0.01)
        sg = W.speech_segments(x); a, b = sg[0][0], sg[-1][1]
        lm = lufs_arr(x[int(a * SR):int(b * SR)]); g0 = MOWA_MONO - lm; tp0 = tp_arr(x * 10 ** (g0 / 20))
        g = g0 - max(0.0, tp0 - TP_KWESTII); x = x * 10 ** (g / 20)
        kw[k] = dict(id=k, postac=who, ujecie=u, w=w, dl=b - a, a=a, b=b, x=x, tekst=txt, plik=E + p, lm=lm, g=g,
                     tp=tp0 - (g0 - g), zanik=zan)
    # 2) os montazu: in/out klipow
    L = dict(S10_KLIPY); cut = {u: [0.0, float(l)] for u, l in S10_KLIPY}
    for A, Bk, typ in S10_PARY:
        ka, kb = kw[A], kw[Bk]
        po, przed = (PO_PRZ, PRZED_PRZ) if typ == 'przerwanie' else (PO, PRZED)
        cut[ka['ujecie']][1] = min(cut[ka['ujecie']][1], fr(ka['w'] + ka['dl'] + po))
        cut[kb['ujecie']][0] = max(cut[kb['ujecie']][0], fr(kb['w'] - przed) if typ != 'pauza' else fr(kb['w'] - 2.0))
    for k_ in KONIEC_PO_MOWIE:
        q_ = kw[k_]; cut[q_['ujecie']][1] = min(cut[q_['ujecie']][1], fr(q_['w'] + q_['dl'] + PO))
    st = {}; t = 0.0; rows = []
    for u, l in S10_KLIPY:
        a, b = cut[u]; st[u] = (t, a, b)
        rows.append(dict(ujecie=u, dlugosc_klipu_karta_s=l, in_s=round(a, 4), out_s=round(b, 4), start_s=round(t, 4),
                         koniec_s=round(t + b - a, 4), przyciete=bool(a > 0 or b < l)))
        t += b - a
    Ltot = t; n = int(round(Ltot * SR)) + 1; mowa = np.zeros(n, np.float32); mapa = []
    for k, *_ in S10_KW:
        q = kw[k]; t0u, a, b = st[q['ujecie']]; assert a - 1e-6 <= q['w'] <= b, (k, a, q['w'], b)
        mow_od = t0u + q['w'] - a; mow_do = mow_od + q['dl']
        assert mow_do <= t0u + (b - a) + 1e-6, (k, 'mowa poza klipem')
        if q['x'] is not None:
            i = int(round((mow_od - q['a']) * SR)); j = min(n, i + len(q['x'])); mowa[i:j] += q['x'][:j - i]
        mapa.append(dict(id=k, postac=q['postac'], tekst=q['tekst'], ujecie=q['ujecie'], plik=q.get('plik'),
                         stan='BLOKADA Q-05 (cisza, okno zarezerwowane wg karty)' if q['x'] is None else 'w sciezce',
                         mowa_od_s=round(mow_od, 3), mowa_do_s=round(mow_do, 3),
                         okno_ust_w_klipie_s=[q['w'], round(q['w'] + q['dl'], 2)],
                         lufs_mowy_pliku_mono=None if q['x'] is None else round(q['lm'], 2),
                         wzmocnienie_dB=None if q['x'] is None else round(q['g'], 2),
                         tp_kwestii_dBTP=None if q['x'] is None else round(q['tp'], 2)))
    przerwy = []
    for A, Bk, typ in S10_PARY:
        ma = next(m for m in mapa if m['id'] == A); mb = next(m for m in mapa if m['id'] == Bk)
        przerwy.append(dict(z=A, do=Bk, przerwa_s=round(mb['mowa_od_s'] - ma['mowa_do_s'], 3), typ=typ,
                            ok_1s=bool(mb['mowa_od_s'] - ma['mowa_do_s'] <= 1.0 + 1e-6) if typ != 'pauza' else 'wyjatek: pauza w scenariuszu'))
    base10 = OUT + wolna('E01_SCENA10_dialog'); zapis(base10, mowa)
    base9 = OUT + 'E01_SCENA09_dialog_v1'; base7 = OUT + 'E01_T7_dialog_v1'   # r2: bez zmian
    os_ = dict(opis='Sc. 10 (blok P3): sciezka dialogowa (ECHO-221), runda 3 (UJ11-10 skrocone, stuk P3-010), os montazu przyszlego wideo',
               skrypt='media/audio_scen/E01/zloz_dialog_sc9_T7_sc10_v3.py', fps=FPS, sr=SR,
               dlugosc_s=round(Ltot, 4), suma_klipow_karty_s=sum(L.values()),
               pliki=dict(scena10=base10 + '.flac', scena9=base9 + '.flac', t7=base7 + '.flac'),
               zasady=dict(mowa_lufs_stereo=MOWA_LUFS, mowa_lufs_kwestii_mono=round(MOWA_MONO, 2), tp_kwestii_max_dBTP=TP_KWESTII,
                           zapas_przed_s=PRZED, zapas_po_s=PO, przerwanie_po_s=PO_PRZ, przerwanie_przed_s=PRZED_PRZ, limiter=False, normalizacja_miksu=False),
               przerwy_w_parach=przerwy, ujecia=rows, kwestie=mapa,
               sc9=dict(dlugosc_s=SC9_L, kwestie=0, uwaga='cisza cyfrowa; KP1 tylko przy Q-02 B/C'),
               t7=dict(dlugosc_s=T7_L, kwestie=0, uwaga='cisza cyfrowa; T04-V (glos Michala) tylko przy Q-11'))
    json.dump(os_, open(base10.replace('_dialog_', '_dialog_os_') + '.json', 'w'), ensure_ascii=False, indent=1, default=float)
    print('sc10', round(Ltot, 3), 's; suma klipow', sum(L.values()), base10, base9, base7)
    for p in przerwy: print(p)


def pomiar():
    o = json.load(open(OUT + 'E01_SCENA10_dialog_os_v3.json')); wyn = {}
    for nm, p in o['pliki'].items():
        for ext in ('.flac', '.mp3'):
            f = p.replace('.flac', ext); x = W.load(f, mono=False)
            I, tp = W.ebur(f)
            r = dict(plik=f, dlugosc_s=round(len(x) / SR, 3), rozmiar_MB=round(os.path.getsize(f) / 1e6, 2), I_LUFS=I, TP_dBTP=tp)
            if nm == 'scena10':
                # LUFS samej mowy: sklejone odcinki kwestii (mowa_od..mowa_do z osi) z pliku koncowego
                segs = [x[int(m['mowa_od_s'] * SR):int(m['mowa_do_s'] * SR)] for m in o['kwestie'] if m['stan'] == 'w sciezce']
                pth = os.path.join(TMP, 's.wav'); W.write_wav(pth, np.concatenate(segs), codec='pcm_f32le')
                r['LUFS_mowy_odcinki'] = W.ebur(pth)[0]
                # mowa poza oknami? (szczyt w ramkach 10 ms > -50 dBFS poza [mowa_od-0,4, mowa_do+0,4])
                m = np.ones(len(x), bool)
                for q in o['kwestie']:
                    m[max(0, int((q['mowa_od_s'] - 0.4) * SR)):int((q['mowa_do_s'] + 0.4) * SR)] = False
                r['szczyt_poza_oknami_dBFS'] = round(float(20 * np.log10(np.abs(x[m]).max() + 1e-12)), 1)
            wyn[f'{nm}{ext}'] = r; print(nm, ext, r)
    json.dump(wyn, open(OUT + 'E01_SCENA10_dialog_pomiar_v3.json', 'w'), ensure_ascii=False, indent=1, default=float)


LOG = OUT + 'E01_SCENA10_koszt_log_v1.json'
LIMIT = 1300
# Nowe nagrania (eleven_v4, pl, stability 0.5, similarity 0.75, bez previous/next_text); voice_id jak wczesniejsze pliki
# roli (spec_tts_E01_brakujace.json: DABROWSKI P3 = Matt jGk1sjruA9wQTyWDbhL9)
TTS = {'E01-P3-012': ('jGk1sjruA9wQTyWDbhL9', '[helpless, honest, flat] Nie wiem.', 'Nie wiem.')}
# podejscie 1 (_v2): tekst jak wyzej -> STT 'Nie wiem, nie wiem.' (powtorzenie); podejscia 2-3: tekst z argumentu (w logu)


def tts(lid, ver, text=None):
    vid, t0, kanon = TTS[lid]; text = text or t0; out = E + f'{lid}_{ver}.mp3'
    if os.path.exists(out): print('STOP: plik istnieje', out); sys.exit(4)
    log = json.load(open(LOG)) if os.path.exists(LOG) else dict(temat='AUDIO-sc9-T7-sc10 runda 1', limit=LIMIT, wywolania=[])
    u0 = licznik(); log.setdefault('licznik_start', u0)
    if u0 - log['licznik_start'] + len(text) > LIMIT: print('STOP: limit'); sys.exit(3)
    body = json.dumps({'text': text, 'model_id': 'eleven_v4', 'language_code': 'pl',
                       'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75}}).encode()
    audio = req(f'/v1/text-to-speech/{vid}?output_format=mp3_44100_128', body, 'application/json')
    open(out, 'wb').write(audio); time.sleep(3); u1 = licznik()
    s = stt_one(out); time.sleep(2); u2 = licznik()
    x = W.load(out); ost = float(20 * np.log10(np.abs(x[-int(0.01 * SR):]).max() + 1e-12)); sg = W.speech_segments(x)
    r = dict(id=lid, plik=out, tekst=text, voice_id=vid, stt=s, zgodne_slowo_po_slowie=norm(s) == norm(kanon),
             ostatnie_10ms_dBFS=round(ost, 1), mowa_w_pliku_s=[sg[0][0], sg[-1][1]] if sg else None, odcinki=sg,
             koszt_tts=u1 - u0, koszt_stt=u2 - u1, licznik_po=u2)
    log['wywolania'].append(r); log['razem'] = u2 - log['licznik_start']
    json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1); print(json.dumps(r, ensure_ascii=False))


if __name__ == '__main__':
    if sys.argv[1] == 'tts': tts(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    else: {'stt': stt, 'zloz': zloz, 'pomiar': pomiar}[sys.argv[1]]()
