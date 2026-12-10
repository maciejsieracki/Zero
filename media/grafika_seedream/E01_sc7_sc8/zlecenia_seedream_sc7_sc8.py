#!/usr/bin/env python3
"""Zlecenia Seedream 5.5 dla wadliwych klatek E01 sc7-sc8 (temat KLATKI-sc7-sc8-SEEDREAM-PRZYG, ECHO-253).

Uzycie (z katalogu glownego repo):
  python3 -I media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_sc7_sc8.py            DRY-RUN (domyslnie, 0 zadan sieciowych)
  python3 -I media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_sc7_sc8.py --zapisz   DRY-RUN + zapis ZLECENIA_sc7_sc8.json
  python3 -I ... --generuj --limit-usd N --tylko UJ8-02_START[,...]                     PLATNE (wymaga zgody Q96)

Zasady:
- Poprawki (FIX) sa czytane DOSLOWNIE z linii plikow sesji weryfikacyjnej (STATUS/FC). Kazdy punkt ma plik, numer linii
  i kotwice; dry-run sprawdza, ze kotwica nadal stoi w tej linii. Skrypt nie dopisuje poprawek od siebie.
- Referencje: tylko pliki z zapisanym odbiorem (plik i linia odbioru w REFERENCJE).
- Bez --generuj skrypt nie importuje modulow sieciowych; hak audytu liczy proby polaczen (wynik: 0).
- --generuj bez --limit-usd albo bez --tylko: kod 2, zanim cokolwiek zaimportuje z sieci.
"""
import hashlib, json, os, re, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc7_sc8/'
JSON_OUT = TU + 'ZLECENIA_sc7_sc8.json'
W = 'media/grafika_wyniki/E01_sc7_sc8/'
A = 'media/grafika_api/'
ST = A + 'STATUS_WERYFIKACJI_2026-12-10.md'
INW = A + 'INWENTARZ_KLATEK_sc7_sc8.md'
FCb, FCc, FCd = ('docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_%s.md' % x for x in 'bcd')
EVd = 'docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_P01_d_r1.md'
K12 = A + '2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/FC_FIX_UJ8-12_korekta.md'
R3 = A + '2026-12-10_weryfikacja_UJ9-17_R3/FC.md'
BR = 'media/E01_wspolne/bramka_klatek.py'
DEC = 'autobot/DECYZJE.md'

# --- Parametry API Seedream 5.5 (zrodla w repo: plik i linia) ---
API = {
    'endpoint': 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations',
    'endpoint_zrodlo': 'media/scena5/klatki/gen_obrazy_S6_r6c.py:12; narzedzia/zero_gen/seedance_client.py:33',
    'model': 'dola-seedream-5-5-261028',
    'model_zrodlo': 'media/scena5/klatki/gen_obrazy_S6_r6c.py:13; narzedzia/zero_gen/seedream_client.py:48',
    'wiele_obrazow': 'pole "image" = lista data-URL w kolejnosci (seedream_client.py:114-125)',
    'size': '2560x1440',
    'size_zrodlo': '16:9; zakres pikseli [1280x720, 2880x2880] seedream_client.py:21-22,61-62; README zero_gen:271-273',
    'limit_referencji': 10,
    'limit_zrodlo': 'narzedzia/zero_gen/seedream_client.py:14 i :57; README zero_gen:190-191 (docs BytePlus, odczyt 2026-12-05)',
    'negatyw': 'API nie ma pola negative (seedream_client.py:114-125); negatyw dopisany na koncu promptu jako "Avoid:"',
    'cena_usd_wyjscie_min': 0.02, 'cena_usd_wyjscie_max': 0.035, 'cena_usd_wejscie': 0.008,
    'cena_zrodlo': 'narzedzia/zero_gen/budget_guard.py:108-110 (NIEPOTWIERDZONE, zalozenie ECHO-075); '
                   'por. stawka 0,04 USD/obraz w media/scena5/klatki/gen_obrazy_S6_r6c.py:14',
    'klucz': 'Bearer proxy-injected',
}

# --- Referencje z odbiorem: (sciezka, sha_z_odbioru lub None, [(plik, linia, kotwica)]) ---
REFERENCJE = {
    'UJ8-10_START': (W + 'eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png',
                     'eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474',
                     [(A + '2026-12-10_weryfikacja_UJ8-10_eksport/FC_r3.md', 9, 'eed8e95ee368'), (ST, 25, 'GRAF-API-014 r3')]),
    'UJ8-22_START': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png', 'a6eba878…1470', [(BR, 22, 'UJ8-22')]),
    'UJ8-25_START': (W + 'poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png', '18ef01cd…', [(BR, 25, 'UJ8-25')]),
    'UJ8-26_START': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png', 'a4c39a0c…630b', [(BR, 28, 'UJ8-26')]),
    'UJ8-30_START': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png', '4e9895fa…f920', [(BR, 31, 'UJ8-30')]),
    'UJ9-15_START': (W + 'poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png', '67fca974…87486e', [(BR, 34, 'UJ9-15')]),
    'AGA_A': ('media/referencje/postacie/AGA_P2_mala_glowny.png', None,
              [('media/referencje/postacie/AGA_P2_mala_zatwierdzenie.md', 5, 'AGA_P2_mala_glowny.png'), (DEC, 1272, '341bb68')]),
    'AGA_B': ('media/referencje/postacie/AGA_P2_mala_sylwetka.png', None,
              [('media/referencje/postacie/AGA_P2_mala_zatwierdzenie.md', 6, 'AGA_P2_mala_sylwetka.png'), (DEC, 1272, '341bb68')]),
    'AGA_C': ('media/referencje/postacie/AGA_P2_mala_3_4_lewo.png', None,
              [('media/referencje/postacie/AGA_P2_mala_zatwierdzenie.md', 7, 'AGA_P2_mala_3_4_lewo.png'), (DEC, 1272, '341bb68')]),
    'AGA_D': ('media/referencje/postacie/AGA_P2_mala_ekspresja.png', None,
              [('media/referencje/postacie/AGA_P2_mala_zatwierdzenie.md', 8, 'AGA_P2_mala_ekspresja.png'), (DEC, 1272, '341bb68')]),
    'SALA_PSE': ('media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg', None,
                 [(DEC, 926, 'REF_sala_pelna_FINAL_do_akceptacji')]),
}
LOK = {'lab': ['UJ8-10_START'], 'kuchnia': ['UJ8-22_START', 'UJ8-25_START', 'UJ8-26_START', 'UJ8-30_START'],
       'sala': ['UJ9-15_START', 'SALA_PSE']}
AGA4 = ['AGA_A', 'AGA_B', 'AGA_C', 'AGA_D']

# --- Klatki: etykieta z inwentarza, obraz, lokacja, FIX [(plik, linia, kotwica)], negatyw, nadpisanie referencji ---
NEG_ALL = [(ST, 11, 'Retusz maską')]
NEG_AGA = [(ST, 14, 'Mała Aga')]
K = [
 ('UJ8-01 START', 'poprawki_paczka_01/E01_SC07_UJ8-01_start_v3.png', 'lab', [(ST, 99, 'Pełna regeneracja klatki')], [], None),
 ('UJ8-02 START', 'poprawki_paczka_02/E01_SC07_UJ8-02_start_v2.png', 'lab',
  [(ST, 54, 'Vera po LEWEJ'), (ST, 55, 'Geografia kamery K1')], [(ST, 56, 'Nie robić')], None),
 ('UJ8-03 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-03_start.png', 'lab', [(ST, 139, 'drugą białą kredę')], [], None),
 ('UJ8-04 START', 'poprawki_paczka_01/uj8_04_v2/E01_SC07_UJ8-04_start_v2.png', 'lab',
  [(ST, 81, 'Widoczne ślady maski'), (ST, 82, 'Proporcja filar/okno')], [], None),
 ('UJ8-05/06 START', 'poprawki_paczka_02/uj8_05_06_v2/E01_SC07_UJ8-05-06_start_v2.png', 'lab',
  [(ST, 124, 'Układ sali z kamery K1'), (ST, 125, 'Dwa puste krzesła')], [(ST, 126, 'Nie robić')], None),
 ('UJ8-08 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-08_start.png', 'lab', [(ST, 140, 'Krzesło Very tuż obok')], [], None),
 ('UJ8-09 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-09_start_1920x1080.png', 'lab', [(ST, 141, 'Usunąć puste krzesło Marka')], [], None),
 ('UJ8-11 START', 'poprawki_paczka_01/uj8_11_v2/E01_SC07_UJ8-11_start_v2.png', 'lab',
  [(ST, 63, 'Pełna regeneracja'), (ST, 64, 'Drzwi: futryna'), (ST, 65, 'co w v2 jest TRUE')], [], None),
 ('UJ8-12 START', 'poprawki_paczka_01/uj8_12_v3/E01_SC07_UJ8-12_start_v3.png', 'lab',
  [(K12, 22, 'Worktop'), (K12, 23, 'HD (875,609)'), (K12, 25, 'One continuous light warm-grey'), (K12, 26, 'Orange islands'),
   (K12, 27, 'lamp-light pool'), (K12, 28, 'Backsplash/worktop junction'), (K12, 29, 'Wall seam')],
  [(K12, 31, 'Blackboard + shelf'), (K12, 32, 'Lamp shade/arm'), (K12, 33, 'Sheets'), (K12, 34, 'Vera: everything left'),
   (K12, 35, 'do NOT touch the door')], None),
 ('UJ8-13 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-13_start.png', 'lab', [(ST, 142, 'puste oparcie krzesła Very')], [], None),
 ('UJ8-14 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-14_start.png', 'lab', [], [], None),
 ('UJ8-15 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-15_start.png', 'lab', [(ST, 143, 'Dodać stolik z lampką')], [], None),
 ('UJ8-16 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-16_start.png', 'lab', [(ST, 144, 'Krzesła ok. 1,5 m od ściany')], [], None),
 ('UJ8-17 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-17_start.png', 'lab', [(ST, 145, 'dwa okna zamiast trzech')], [], None),
 ('UJ8-18 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-18_start.png', 'lab', [(ST, 146, 'brązową, schodkową łatę')], [], None),
 ('UJ8-20 START', 'poprawki_paczka_01/E01_SC07_UJ8-20_start_v2.png', 'kuchnia', [], [], None),
 ('UJ8-21 START', 'poprawki_paczka_02/E01_SC07_UJ8-21_start_v2.png', 'kuchnia', [(ST, 109, 'Marek ma siedzieć na TYLNYM')], [], None),
 ('UJ8-23 START', 'poprawki_paczka_01/E01_SC07_UJ8-23_start_v2.png', 'kuchnia', [(ST, 114, 'Marek patrzy na kartki')], [], None),
 ('UJ8-23 KONIEC', 'paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_koniec.png', 'kuchnia',
  [(FCb, 42, 'noga-duch'), (FCb, 43, 'Krzesło stoi dosunięte'), (FCb, 44, 'KONIEC od nowa')], [], None),
 ('UJ8-24 START', 'paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png', 'kuchnia',
  [(FCb, 47, 'oparcie wystaje nad stołem'), (FCb, 48, 'Krzesło jest dosunięte'), (FCb, 49, 'pełne, puste krzesło z 4 nogami')], [], None),
 ('UJ8-27 START', 'klatki_d2_do_weryfikacji/uj8_27_r8/E01_SC07_UJ8-27_start_r8.png', 'kuchnia',
  [(ST, 89, 'Aga jako young child'), (ST, 90, 'talerz na podkładce'), (ST, 91, 'bez śladu usuniętego krzesła')],
  [(ST, 92, 'Nie robić')] + NEG_AGA, ['UJ8-22_START', 'UJ8-25_START', 'UJ8-26_START', 'UJ8-30_START', 'AGA_B', 'AGA_A']),
 ('UJ8-29 START', 'paczka_01_21_do_weryfikacji/E01_SC07_UJ8-29_start.png', 'kuchnia',
  [(FCc, 37, 'opuścić prawą rękę Very'), (FCc, 38, '3 puste luźne kartki'), (FCc, 39, 'wydruk zostawić'), (FCc, 40, 'reszty nie zmieniać')],
  NEG_AGA, LOK['kuchnia'] + AGA4),
 ('UJ9-01 START', 'poprawki_paczka_02/uj9_01_v2/E01_SC08_UJ9-01_start_v2.png', 'sala',
  [(ST, 72, 'Czarny długopis'), (ST, 73, 'usunąć przewód'), (ST, 74, 'Słuchawki, smartfon i mysz')], [], None),
 ('UJ9-02 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-02_start.png', 'sala',
  [(FCd, 24, 'wszyscy operatorzy przodem'), (FCd, 25, 'fragment biurka dyżurnej'), (FCd, 26, 'usunąć oparcie'),
   (FCd, 27, 'przemalować'), (FCd, 28, 'eksport 1920')], [], None),
 ('UJ9-03 START', 'paczka_02_16_do_weryfikacji/E01_SC08_UJ9-03_start_1920x1080.png', 'sala', [(ST, 147, 'Marta z krzesłem na wprost')], [], None),
 ('UJ9-04 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-04_start.png', 'sala',
  [(FCd, 33, 'jak u Evaluatora'), (EVd, 30, 'rzędy biurek przodem do telebimu')], [], None),
 ('UJ9-05 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-05_start.png', 'sala',
  [(FCd, 37, 'jak u Evaluatora'), (EVd, 34, 'pokaż palce prawej dłoni')], [], None),
 ('UJ9-06 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-06_start.png', 'sala',
  [(FCd, 41, 'jak u Evaluatora'), (EVd, 41, 'duże zbliżenie twarzy')], [], None),
 ('UJ9-07 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-07_start.png', 'sala', [(FCd, 50, 'aparat jak w UJ9-04')], [], None),
 ('UJ9-10 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-10_start.png', 'sala',
  [(FCd, 55, 'eksport 1920'), (EVd, 50, 'Marta lekko w prawo')], [], None),
 ('UJ9-16 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-16_start.png', 'sala',
  [(FCd, 68, 'ta sama szafa z przodu-prawej'), (FCd, 69, 'wąski pas prawego boku'), (FCd, 70, 'górna krawędź lekko opada w lewo'),
   (FCd, 71, 'roślina z lewej')], [], None),
 ('UJ9-17 START', 'poprawki_paczka_02/UJ9-17_START_R3/E01_SC08_UJ9-17_start_v3.png', 'sala',
  [(R3, 35, 'Right eye (frame-right) lower-lid'), (R3, 36, 'Optional, N-1')], [(R3, 37, 'Do NOT touch')], ['UJ9-15_START']),
]
# Klatki bez FIX obrazu (WAIT procesowy) - zrodlo stanu:
BEZ_FIX = {'UJ8-14 START': (ST, 31, 'Obraz OK'), 'UJ8-20 START': (ST, 105, 'przejdzie bez ponownej oceny obrazu')}
# Obraz nowszy niz w tabeli inwentarza (STATUS ma pierwszenstwo):
NADPISANE = {'UJ9-17 START': (ST, 160, 'UJ9-17 START R3')}
# Klatki przyjete wg STATUS mimo stanu w tabeli inwentarza:
PRZYJETE_STATUS = {'UJ8-10 START': (ST, 25, 'CLEAR (FC GRAF-API-014 r3)')}
# Odwolania do referencji wskazanych przez FIX, ktore nie maja zapisanego odbioru (nie dolaczane):
BEZ_ODBIORU = ['media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg', 'M10_mirrored.png (brak na Git)',
               'media/referencje/postacie/VERA_P2_35_*', 'media/referencje/postacie/DABROWSKI_P2_41_*',
               'media/referencje/postacie/MARTA_38_*', 'media/scena5/klatki/UJ7-01_start_v5.jpg']

WRAP = ('Image 1 is a defective anime-style storyboard frame. The following images are accepted references of the same '
        'location and characters. Redraw image 1 as a 16:9 frame and apply ONLY these corrections from the verification '
        'session (coordinates are for a 1920x1080 frame unless marked native); everything else stays as in image 1:')


def linia(plik, nr):
    with open(os.path.join(REPO, plik), encoding='utf-8') as f:
        L = f.read().split('\n')
    return L[nr - 1] if 0 < nr <= len(L) else ''


def tekst(plik, nr, kotwica):
    s = linia(plik, nr)
    if kotwica not in s:
        raise ValueError(f'{plik}:{nr}: brak kotwicy "{kotwica}"')
    s = s.strip()
    if s.startswith('|'):
        s = [c for c in s.strip('|').split('|') if c.strip()][-1]
    return re.sub(r'^[-*\d.\s]+(?=\S)', '', s.replace('**', '')).strip()


def sha256(p):
    h = hashlib.sha256()
    with open(os.path.join(REPO, p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def sha_zgodne(pelny, frag):
    if frag is None:
        return True
    if '…' in frag:
        a, b = frag.split('…')
        return pelny.startswith(a) and pelny.endswith(b)
    return pelny == frag


def rozmiar(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        d = f.read(32)
    if d[:8] == b'\x89PNG\r\n\x1a\n':
        return int.from_bytes(d[16:20], 'big'), int.from_bytes(d[20:24], 'big')
    return None


def inwentarz():
    """Wiersze tabeli inwentarza: etykieta -> (linia, sciezka lub None, stan)."""
    out = {}
    with open(os.path.join(REPO, INW), encoding='utf-8') as f:
        for i, s in enumerate(f, 1):
            if s.startswith('| UJ'):
                c = [x.strip() for x in s.strip().strip('|').split('|')]
                m = re.search(r'`([^`]+\.png)`', c[2])
                out[c[0]] = (i, m.group(1) if m else None, c[3])
    return out


# --- JEDYNE miejsce czytania FIX: przelacznik zrodla ---
# 'CD' = STATUS sek. C/D + wskazane FC (stan rundy 1). 'F' = STATUS sek. F (GRAF-API-016, po jej FC); wlaczenie:
# ZRODLO_FIX = 'F' albo flaga --fix-z F. Generacja czeka na sekcje F i jej FC.
ZRODLO_FIX = 'CD'


def _sekcja_f():
    """Tabela sekcji F STATUS: etykieta klatki -> (nr linii, {naglowek: komorka})."""
    with open(os.path.join(REPO, ST), encoding='utf-8') as f:
        L = f.read().split('\n')
    start = next((i for i, s in enumerate(L) if re.match(r'^#{2,3}\s*F\b', s)), None)
    if start is None:
        raise ValueError(f'{ST}: brak sekcji F (GRAF-API-016)')
    nagl, out = None, {}
    for i in range(start + 1, len(L)):
        s = L[i].strip()
        if re.match(r'^#{1,2}\s', s):
            break
        if not s.startswith('|') or re.match(r'^\|[\s:|-]+\|$', s):
            continue
        c = [x.strip() for x in s.strip('|').split('|')]
        if nagl is None:
            nagl = c
            continue
        out[c[0].replace('*', '')] = (i + 1, dict(zip(nagl, c)))
    return out


def fixy(lab, fix_cd, neg_cd):
    """Zwraca (fix, negatyw) jako listy {tekst, zrodlo}. Zrodlo wg ZRODLO_FIX."""
    if ZRODLO_FIX == 'F':
        tab = _sekcja_f()
        klucz = next((k for k in tab if lab.split()[0] in k and lab.split()[1].lower() in k.lower()), None) \
            or next((k for k in tab if lab.split()[0] in k), None)
        if klucz is None:
            raise ValueError(f'{lab}: brak wiersza w sekcji F')
        nr, w = tab[klucz]
        kol = lambda wz: [v for h, v in w.items() if re.search(wz, h, re.I) and v]
        fx = [{'tekst': v.replace('**', ''), 'zrodlo': f'{ST}:{nr}'} for v in kol(r'poprawk|FIX')]
        ng = [{'tekst': tekst(a, n, kot), 'zrodlo': f'{a}:{n}'} for a, n, kot in NEG_ALL] + \
             [{'tekst': v.replace('**', ''), 'zrodlo': f'{ST}:{nr}'} for v in kol(r'nie rusza|nie zmienia')]
        return fx, ng
    fx = [{'tekst': tekst(a, n, kot), 'zrodlo': f'{a}:{n}'} for a, n, kot in fix_cd]
    ng = [{'tekst': tekst(a, n, kot), 'zrodlo': f'{a}:{n}'} for a, n, kot in NEG_ALL + neg_cd]
    return fx, ng


def buduj():
    inw = inwentarz()
    refs = {}
    for k, (p, frag, odb) in REFERENCJE.items():
        refs[k] = {'plik': p, 'sha256': sha256(p), 'sha_w_odbiorze': frag,
                   'odbior': [f'{a}:{n}' for a, n, kot in odb if kot in linia(a, n)]}
    zl = []
    for lab, obraz, lok, fix, neg, nadp in K:
        sciezka = W + obraz
        r = nadp if nadp is not None else LOK[lok]
        fx, ng = fixy(lab, fix, neg)
        prompt = WRAP + '\n' + '\n'.join(f'{i}. {x["tekst"]}' for i, x in enumerate(fx, 1))
        if not fx:
            prompt += '\n(brak FIX obrazu w STATUS: WAIT procesowy)'
        prompt += '\nAvoid: ' + ' | '.join(x['tekst'] for x in ng)
        il, ip, stan = inw.get(lab, (None, None, None))
        zl.append({'klatka': lab, 'id': lab.replace(' ', '_').replace('/', '-'),
                   'obraz_wadliwy': {'plik': sciezka, 'sha256': sha256(sciezka), 'rozmiar': rozmiar(sciezka)},
                   'inwentarz': f'{INW}:{il}', 'stan_w_inwentarzu': stan,
                   'nadpisanie_obrazu': (f'{NADPISANE[lab][0]}:{NADPISANE[lab][1]}' if lab in NADPISANE else None),
                   'bez_fix_obrazu': (f'{BEZ_FIX[lab][0]}:{BEZ_FIX[lab][1]}' if lab in BEZ_FIX else None),
                   'referencje': [dict(id=x, plik=refs[x]['plik'], sha256=refs[x]['sha256'], odbior=refs[x]['odbior']) for x in r],
                   'liczba_obrazow_wejsciowych': 1 + len(r),
                   'fix': fx, 'negatyw': ng, 'prompt': prompt, 'size': API['size'], 'model': API['model']})
    return {'temat': 'KLATKI-sc7-sc8-SEEDREAM-PRZYG', 'zrodlo_fix': ZRODLO_FIX, 'api': API, 'referencje': refs, 'bez_odbioru_niedolaczone': BEZ_ODBIORU,
            'zlecenia': zl}


def koszt(n_wej, wariant='max'):
    out = API['cena_usd_wyjscie_max'] if wariant == 'max' else API['cena_usd_wyjscie_min']
    return out + API['cena_usd_wejscie'] * n_wej


def kontrola(d):
    bledy = []
    inw = inwentarz()
    oczek = {k for k, (_, p, st) in inw.items() if p and not st.startswith('PRZYJĘTA')}
    for lab, (a, n, kot) in PRZYJETE_STATUS.items():
        if kot in linia(a, n):
            oczek.discard(lab)
        else:
            bledy.append(f'{lab}: brak potwierdzenia przyjecia {a}:{n}')
    mam = {z['klatka'] for z in d['zlecenia']}
    if mam != oczek:
        bledy.append(f'zbior klatek != inwentarz/STATUS: brak {sorted(oczek - mam)}, nadmiar {sorted(mam - oczek)}')
    for k, (p, frag, odb) in REFERENCJE.items():
        r = d['referencje'][k]
        if not sha_zgodne(r['sha256'], frag):
            bledy.append(f'referencja {k}: SHA {r["sha256"][:8]} niezgodne z odbiorem {frag}')
        if len(r['odbior']) != len(odb):
            bledy.append(f'referencja {k}: kotwica odbioru nie stoi w linii')
    for z in d['zlecenia']:
        lab = z['klatka']
        _, ip, _ = inw[lab]
        if lab in NADPISANE:
            a, n, kot = NADPISANE[lab]
            if kot not in linia(a, n):
                bledy.append(f'{lab}: nadpisanie obrazu bez zrodla')
        elif z['obraz_wadliwy']['plik'] != W + ip:
            bledy.append(f'{lab}: obraz inny niz w inwentarzu ({ip})')
        if not z['fix'] and lab not in BEZ_FIX:
            bledy.append(f'{lab}: brak FIX')
        if z['liczba_obrazow_wejsciowych'] > API['limit_referencji']:
            bledy.append(f'{lab}: {z["liczba_obrazow_wejsciowych"]} obrazow > limit {API["limit_referencji"]}')
        if re.search(r'\b\d+\s*(-?\s*years?\b|-year|lat\b|l\.\s)', z['prompt']):
            bledy.append(f'{lab}: wiek liczba w prompcie (ECHO-223)')
        w, h = map(int, z['size'].split('x'))
        if w * 9 != h * 16:
            bledy.append(f'{lab}: size nie 16:9')
        for x in z['fix'] + z['negatyw']:
            if not x['zrodlo'] or not x['tekst']:
                bledy.append(f'{lab}: punkt bez zrodla')
    return bledy


def dry_run(zapisz):
    proby = []
    sys.addaudithook(lambda ev, a: proby.append(ev) if ev in ('socket.connect', 'socket.getaddrinfo', 'urllib.Request') else None)
    d = buduj()
    bledy = kontrola(d)
    if zapisz:
        with open(os.path.join(REPO, JSON_OUT), 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write('\n')
    else:
        try:
            with open(os.path.join(REPO, JSON_OUT), encoding='utf-8') as f:
                if json.load(f) != json.loads(json.dumps(d, ensure_ascii=False)):
                    bledy.append(f'{JSON_OUT} nieaktualny (uruchom z --zapisz)')
        except FileNotFoundError:
            bledy.append(f'brak {JSON_OUT}')
    n = len(d['zlecenia'])
    kmin = sum(koszt(z['liczba_obrazow_wejsciowych'], 'min') for z in d['zlecenia'])
    kmax = sum(koszt(z['liczba_obrazow_wejsciowych']) for z in d['zlecenia'])
    print('DRY-RUN (bez --generuj): nic nie wyslano')
    for z in d['zlecenia']:
        print(f"  {z['id']:<16} wej={z['liczba_obrazow_wejsciowych']:>2} fix={len(z['fix'])} neg={len(z['negatyw'])} "
              f"sha={z['obraz_wadliwy']['sha256'][:8]} {'(WAIT procesowy, bez FIX obrazu)' if z['bez_fix_obrazu'] else ''}")
    print(f'Zlecen: {n}; obrazow wejsciowych lacznie: {sum(z["liczba_obrazow_wejsciowych"] for z in d["zlecenia"])}')
    print(f'Koszt 1 podejscie: {kmin:.3f}-{kmax:.3f} USD; 3 podejscia: {3*kmin:.3f}-{3*kmax:.3f} USD '
          f'(cena NIEPOTWIERDZONA: {API["cena_zrodlo"]})')
    print(f'Bledy kompletnosci: {len(bledy)}')
    for b in bledy:
        print('  BLAD', b)
    print(f'Zadania sieciowe: {len(proby)}')
    return 0 if not bledy and not proby else 1


def generuj(argv):
    lim = tylko = None
    if '--limit-usd' in argv and argv.index('--limit-usd') + 1 < len(argv):
        try:
            lim = float(argv[argv.index('--limit-usd') + 1])
        except ValueError:
            lim = None
    if '--tylko' in argv and argv.index('--tylko') + 1 < len(argv):
        tylko = [x for x in argv[argv.index('--tylko') + 1].split(',') if x]
    if not lim or lim <= 0 or not tylko:
        print('ODMOWA: --generuj wymaga jawnego --limit-usd N (>0) i --tylko ID[,ID] (zgoda Q96). Nic nie wyslano.')
        return 2
    if ZRODLO_FIX != 'F':
        print('ODMOWA: generacja czeka na STATUS sek. F (GRAF-API-016) i jej FC; uruchom z --fix-z F. Nic nie wyslano.')
        return 2
    d = buduj()
    if kontrola(d):
        print('ODMOWA: zlecenia niekompletne (uruchom dry-run).')
        return 2
    wyb = [z for z in d['zlecenia'] if z['id'] in tylko]
    if len(wyb) != len(set(tylko)):
        print('ODMOWA: nieznane ID w --tylko.')
        return 2
    suma = sum(koszt(z['liczba_obrazow_wejsciowych']) for z in wyb)
    if suma > lim + 1e-9:
        print(f'ODMOWA: szacunek {suma:.3f} USD > limit {lim} USD.')
        return 3
    import base64, urllib.request  # dopiero tu: siec tylko w sciezce platnej
    wyj = os.path.join(REPO, TU, 'wyniki')
    os.makedirs(wyj, exist_ok=True)
    for z in wyb:
        pl = [z['obraz_wadliwy']['plik']] + [r['plik'] for r in z['referencje']]
        img = []
        for p in pl:
            mime = 'png' if p.endswith('.png') else 'jpeg'
            with open(os.path.join(REPO, p), 'rb') as f:
                img.append(f'data:image/{mime};base64,' + base64.b64encode(f.read()).decode())
        body = {'model': z['model'], 'prompt': z['prompt'], 'size': z['size'], 'response_format': 'b64_json',
                'watermark': False, 'output_format': 'png', 'image': img}
        req = urllib.request.Request(API['endpoint'], data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json',
                                              'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
        out = os.path.join(wyj, z['id'] + '_seedream.png')
        with open(out, 'wb') as f:
            f.write(base64.b64decode(r['data'][0]['b64_json']))
        print(out, sha256(os.path.relpath(out, REPO)))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--fix-z' in a and a.index('--fix-z') + 1 < len(a):
        ZRODLO_FIX = a[a.index('--fix-z') + 1].upper()
    if '--generuj' in a:
        sys.exit(generuj(a))
    sys.exit(dry_run('--zapisz' in a))
