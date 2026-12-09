#!/usr/bin/env python3
"""AUDIO sc. 10 v4 (temat AUDIO-sc10-v4-ECHO231, ECHO-231 / Q46 A: rozmowa w gabinecie Very po polsku).
sc. 10 _v4 = v3 + dwie nowe polskie kwestie w oknach zarezerwowanych dotad cisza (BLOKADA Q-05):
  E01-P3-015 VERA "Tak." (UJ11-30) i E01-P3-022 AGA "Co?" (UJ11-38).
Nagranie: glos, model i ustawienia jak pozostale kwestie sc. 10 (spec_tts_E01_brakujace.json, seria ECHO-104;
DOGRANIA_sc7_sc8_runda1.md sek. 1): POST /v1/text-to-speech/{voice_id}, eleven_v4, language_code pl, stability 0.5,
similarity_boost 0.75, mp3_44100_128, bez previous/next_text (odstepstwo z dogran r1: z kontekstem ucina koncowke).
Tekst: pole TEKST DO WKLEJENIA, WARIANT PL (E01_elevenlabs_kwestie.txt). Klucz wstrzykuje proxy.
Os montazu i zasady miksu bez zmian wzgledem v3 (te same pary <= 1 s, te same zapasy); zmienia sie tylko dlugosc mowy
P3-015 i P3-022, wiec koniec klipow UJ11-30 i UJ11-38 (zapas 0,4 s po mowie, wyrownanie do klatki).
Podkomendy (uruchamiac z katalogu repozytorium, python3 -I):
  tts <ID> <N>  - proba N nagrania -> media/elevenlabs_nowe/E01/<ID>_v2_probaN.mp3 + STT + log kosztu
  zloz          - E01_SCENA10_dialog_v4.flac/.mp3 + E01_SCENA10_dialog_os_v4.json
  pomiar        - ebur128 plikow koncowych, przerwy pytanie->odpowiedz i skoki probek na stykach -> pomiar_v4.json
  okna          - okna ust (silencedetect -35/-40 dB, d=0,2) -> stdout (tabela do OKNA_UST_sc10_v4.md)"""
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
TMP = tempfile.mkdtemp(prefix='dlg_sc10v4_')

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
    ('E01-P3-015', 'VERA', 'E01-P3-015_v2.mp3', 'UJ11-30', 1.00, False, None, 'Tak.'),
    ('E01-P3-016', 'AGA', 'E01-P3-016.mp3', 'UJ11-31', 1.00, False, None, 'Do Norwegii.'),
    ('E01-P3-017', 'VERA', 'E01-P3-017.mp3', 'UJ11-32', 1.00, False, None, 'Jest projekt w Oslo. Dostałam finansowanie.'),
    ('E01-P3-018', 'AGA', 'E01-P3-018.mp3', 'UJ11-33', 1.50, False, None, 'To nie dlatego.'),
    ('E01-P3-019', 'VERA', 'E01-P3-019.mp3', 'UJ11-34', 1.80, False, None, 'Nie tylko dlatego.'),
    ('E01-P3-020', 'AGA', 'E01-P3-020.mp3', 'UJ11-36', 1.00, False, None, 'Nie musisz uciekać. To ty powinnaś zostać. On powinien wyjść.'),
    ('E01-P3-021', 'VERA', 'E01-P3-021.mp3', 'UJ11-37', 1.00, True, None, 'Aga.'),
    ('E01-P3-022', 'AGA', 'E01-P3-022_v2.mp3', 'UJ11-38', 1.00, False, None, 'Co?'),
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
# v4: wybrane proby -> E01-P3-015_v2.mp3 = proba 4 ('[flat, guarded, brief] Tak.', STT 'Tak.'), E01-P3-022_v2.mp3 = proba 2
# ('[short, challenging] Co?', STT 'Co?'). Oba pliki maja w ostatniej ramce 10 ms skok (-40 / -47 dBFS) po ciszy (-60..-80 dBFS)
# -> wyciecie w dolinie ciszy przed nim, zanik 30 ms (jak P3-012/P3-010)
CROP.update({'E01-P3-015': (0.0, 0.78), 'E01-P3-022': (0.0, 0.75)})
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


def stt_v1_nieuzywane():   # z v3 (zapisywalo E01_SCENA10_stt_v1.json) - w v4 nie uruchamiane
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
                         tp_kwestii_dBTP=None if q['x'] is None else round(q['tp'], 2),
                         plik_od_s=None if q['x'] is None else round(mow_od - q['a'], 4),
                         plik_do_s=None if q['x'] is None else round(mow_od - q['a'] + len(q['x']) / SR, 4)))
    przerwy = []
    for A, Bk, typ in S10_PARY:
        ma = next(m for m in mapa if m['id'] == A); mb = next(m for m in mapa if m['id'] == Bk)
        przerwy.append(dict(z=A, do=Bk, przerwa_s=round(mb['mowa_od_s'] - ma['mowa_do_s'], 3), typ=typ,
                            ok_1s=bool(mb['mowa_od_s'] - ma['mowa_do_s'] <= 1.0 + 1e-6) if typ != 'pauza' else 'wyjatek: pauza w scenariuszu'))
    base10 = OUT + 'E01_SCENA10_dialog_v4'
    assert not os.path.exists(base10 + '.flac'), 'v4 istnieje'
    zapis(base10, mowa)
    base9 = OUT + 'E01_SCENA09_dialog_v1'; base7 = OUT + 'E01_T7_dialog_v1'   # r2: bez zmian
    os_ = dict(opis='Sc. 10 (blok P3): sciezka dialogowa v4 = v3 + P3-015 i P3-022 po polsku (ECHO-231), os montazu przyszlego wideo',
               skrypt='media/audio_scen/E01/zloz_dialog_sc10_v4.py', poprzednia='media/audio_scen/E01/E01_SCENA10_dialog_os_v3.json', fps=FPS, sr=SR,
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


V4 = OUT + 'E01_SCENA10_dialog_v4'; V3 = OUT + 'E01_SCENA10_dialog_v3'


def silences(path, thr):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', f'silencedetect=noise={thr}dB:d=0.2', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    st = [float(v) for v in re.findall(r'silence_start: (-?[\d.]+)', o)]; en = [float(v) for v in re.findall(r'silence_end: ([\d.]+)', o)]
    return list(zip(st, en + [None] * (len(st) - len(en))))


def sygnal_okna(path, o):
    """Okna mowy kwestii z sygnalu (kanal L; L=R). Odcinki mowy = >= 3 ramki 10 ms > prog (-35 / -40 dBFS); odcinek nalezy
    do kwestii, jesli jego srodek lezy miedzy granicami (polowa odstepu do sasiednich kwestii wg osi - pozycje z JSON sluza
    tylko do przypisania). Koniec = poczatek ciszy silencedetect (d=0,2) po ostatnim odcinku kwestii (gdy cisza krotsza niz
    0,2 s i silencedetect jej nie widzi przed nastepna kwestia - koniec ostatniej ramki > progu); obowiazuje pozniejszy z -35/-40. Start = poczatek
    pierwszego odcinka przy -40 (podany tez -35)."""
    x = W.load(path, mono=False)[:, 0]; res = []; ks = o['kwestie']
    sil = {thr: silences(path, thr) for thr in (-35, -40)}
    seg = {thr: W.speech_segments(x, thr=float(thr)) for thr in (-35, -40)}
    for i, q in enumerate(ks):
        lo = 0.5 * (ks[i - 1]['mowa_do_s'] + q['mowa_od_s']) if i else 0.0
        hi = 0.5 * (q['mowa_do_s'] + ks[i + 1]['mowa_od_s']) if i + 1 < len(ks) else len(x) / SR
        r = dict(id=q['id'])
        for thr in (-35, -40):
            mine = [g for g in seg[thr] if lo <= 0.5 * (g[0] + g[1]) < hi]
            if not mine: r[f'start_{-thr}'] = r[f'koniec_{-thr}'] = None; continue
            # r2 (OCENA r1, P3-013): bez gornej granicy e+0,05 - pierwszy silence_start po ostatnim odcinku kwestii; jedyne
            # ograniczenie: przed pierwszym odcinkiem nastepnej kwestii (inaczej przy przerwie < 0,2 s wzialby cisze po niej)
            nxt = [g[0] for g in seg[thr] if 0.5 * (g[0] + g[1]) >= hi]; lim = nxt[0] if nxt else len(x) / SR
            e = mine[-1][1]; cand = [a_ for a_, b_ in sil[thr] if e - 0.02 <= a_ < lim]
            r[f'start_{-thr}'] = round(mine[0][0], 3); r[f'koniec_{-thr}'] = round(cand[0] if cand else e, 3)
            r[f'koniec_{-thr}_zrodlo'] = 'silencedetect' if cand else 'ramki (cisza < 0,2 s)'
        r['start'] = r['start_40']; r['koniec'] = max(r['koniec_35'], r['koniec_40']) if r['koniec_35'] is not None else None
        res.append(r)
    return res, x


def styki(x, o):
    """Skok probki (|x[n]-x[n-1]|, maks.) w +-20 ms wokol poczatku i konca kazdej wklejonej kwestii oraz maks. w calym pliku."""
    d = np.abs(np.diff(x)); out = []
    for q in o['kwestie']:
        for nm, t in (('wejscie', q['plik_od_s']), ('wyjscie', q['plik_do_s'])):
            i = int(t * SR); a, b = max(0, i - int(0.02 * SR)), min(len(d), i + int(0.02 * SR))
            out.append(dict(id=q['id'], styk=nm, t_s=round(t, 3), skok_max=float(round(d[a:b].max(), 5)),
                             probka_przy_styku=float(round(np.abs(x[max(0, i - 2):i + 2]).max(), 5))))
    return out, float(d.max())


def pomiar():
    o = json.load(open(OUT + 'E01_SCENA10_dialog_os_v4.json')); wyn = {}
    for ext in ('.flac', '.mp3'):
        f = V4 + ext; x = W.load(f, mono=False); I, tp = W.ebur(f)   # stereo; pomiary probek na kanale L (L=R)
        r = dict(plik=f, dlugosc_s=round(len(x) / SR, 4), rozmiar_MB=round(os.path.getsize(f) / 1e6, 2), kanaly=x.shape[1],
                 L_rowne_R=bool(np.array_equal(x[:, 0], x[:, 1])), I_LUFS_caly_plik=I, TP_dBTP=tp)
        ok, xm = sygnal_okna(f, o)
        segs = [xm[int(k['start'] * SR):int(k['koniec'] * SR)] for k in ok]
        pth = os.path.join(TMP, 's.wav'); W.write_wav(pth, np.stack([np.concatenate(segs)] * 2, 1), codec='pcm_f32le')   # L=R jak w pliku
        r['I_LUFS_odcinki_mowy_stereo'] = W.ebur(pth)[0]
        sk, dmax = styki(xm, o); r['skok_probki_max_caly_plik'] = round(dmax, 5); r['styki'] = sk
        r['szczyty_kwestii_dBFS'] = {k['id']: round(float(20 * np.log10(np.abs(xm[int(k['start'] * SR):int(k['koniec'] * SR)]).max())), 1) for k in ok}
        okd = {k['id']: k for k in ok}
        r['przerwy_w_parach_sygnal'] = [dict(z=p['z'], do=p['do'], typ=p['typ'],
                                            przerwa_35=round(okd[p['do']]['start_35'] - okd[p['z']]['koniec_35'], 3),
                                            przerwa_40=round(okd[p['do']]['start_40'] - okd[p['z']]['koniec_40'], 3))
                                       for p in o['przerwy_w_parach']]
        wyn[ext] = r
        print(ext, {k: v for k, v in r.items() if k not in ('styki',)})
    json.dump(wyn, open(OUT + 'E01_SCENA10_dialog_pomiar_v4.json', 'w'), ensure_ascii=False, indent=1, default=float)


def okna():
    o4 = json.load(open(OUT + 'E01_SCENA10_dialog_os_v4.json')); o3 = json.load(open(OUT + 'E01_SCENA10_dialog_os_v3.json'))
    w4, _ = sygnal_okna(V4 + '.flac', o4); w3, _ = sygnal_okna(V3 + '.flac', o3)
    u4 = {u['ujecie']: u for u in o4['ujecia']}; w3d = {w['id']: w for w in w3}
    rows = []
    for w, q in zip(w4, o4['kwestie']):
        u = u4[q['ujecie']]; k = lambda t: round(t - u['start_s'] + u['in_s'], 3)
        v3 = w3d[w['id']]
        rows.append(dict(id=w['id'], ujecie=q['ujecie'], start_40=w['start_40'], start_35=w['start_35'], koniec_35=w['koniec_35'],
                         koniec_40=w['koniec_40'], okno_scena=[w['start'], w['koniec']], okno_klip=[k(w['start']), k(w['koniec'])],
                         ujecie_os=[u['start_s'], u['in_s'], u['out_s']],
                         v3=[v3['start'], v3['koniec']] if q['id'] not in ('E01-P3-015', 'E01-P3-022') else None,
                         przesuniecie_vs_v3=round(w['start'] - v3['start'], 3) if q['id'] not in ('E01-P3-015', 'E01-P3-022') else None))
    print(json.dumps(rows, ensure_ascii=False, indent=0))
    print('ujecia v4 vs v3:', [(a['ujecie'], round(a['start_s'] - b['start_s'], 4), round((a['out_s'] - a['in_s']) - (b['out_s'] - b['in_s']), 4))
                               for a, b in zip(o4['ujecia'], o3['ujecia']) if a['start_s'] != b['start_s'] or a['out_s'] != b['out_s']])
    print('dlugosc v4', o4['dlugosc_s'], 'v3', o3['dlugosc_s'])


LOG = OUT + 'E01_SCENA10_koszt_log_v4.json'
LIMIT = 150   # budzet tematu AUDIO-sc10-v4-ECHO231
# Glosy i tekst: spec_tts_E01_brakujace.json (Vera P3 = Luiza, Aga 19 = Kinga), TEKST DO WKLEJENIA wariant PL
# P3-015 proby 1-2 z '[brief, level, packing]' -> STT 'Tak, tak, tak.' (potrojenie); proba 3: tekst z argumentu (w logu),
# znaczniki jak przyjete P3-004_v2 Very ('Tak.' w kuchni) bez 'packing'
TTS = {'E01-P3-015': ('C8ZVSJxcymeT86xT429O', '[brief, level, packing] Tak.', 'Tak.'),
       'E01-P3-022': ('hq1SDzCP9HutY7Ea9PAW', '[short, challenging] Co?', 'Co?')}


def tts(lid, n, text=None):
    vid, t0, kanon = TTS[lid]; text = text or t0; out = E + f'{lid}_v2_proba{n}.mp3'
    if os.path.exists(out): print('STOP: plik istnieje', out); sys.exit(4)
    log = json.load(open(LOG)) if os.path.exists(LOG) else dict(temat='AUDIO-sc10-v4-ECHO231', limit=LIMIT, wywolania=[])
    u0 = licznik(); log.setdefault('licznik_start', u0)
    if u0 - log['licznik_start'] + len(text) > LIMIT: print('STOP: limit'); sys.exit(3)
    body = json.dumps({'text': text, 'model_id': 'eleven_v4', 'language_code': 'pl',
                       'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75}}).encode()
    audio = req(f'/v1/text-to-speech/{vid}?output_format=mp3_44100_128', body, 'application/json')
    open(out, 'wb').write(audio); time.sleep(3); u1 = licznik()
    s = stt_one(out); time.sleep(2); u2 = licznik()
    x = W.load(out); ost = float(20 * np.log10(np.abs(x[-int(0.01 * SR):]).max() + 1e-12)); sg = W.speech_segments(x)
    sg40 = W.speech_segments(x, thr=-40.0)
    r = dict(id=lid, proba=int(n), plik=out, tekst=text, voice_id=vid, model='eleven_v4', stability=0.5, similarity_boost=0.75,
             kontekst_prev_next=False, stt=s, zgodne_slowo_po_slowie=norm(s) == norm(kanon), ostatnie_10ms_dBFS=round(ost, 1),
             dlugosc_pliku_s=round(len(x) / SR, 3), mowa_w_pliku_s=[sg[0][0], sg[-1][1]] if sg else None, odcinki_35=sg, odcinki_40=sg40,
             koszt_tts=u1 - u0, koszt_stt=u2 - u1, licznik_po=u2)
    log['wywolania'].append(r); log['razem'] = u2 - log['licznik_start']
    json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1); print(json.dumps(r, ensure_ascii=False))


if __name__ == '__main__':
    if sys.argv[1] == 'tts': tts(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    else: {'zloz': zloz, 'pomiar': pomiar, 'okna': okna}[sys.argv[1]]()
