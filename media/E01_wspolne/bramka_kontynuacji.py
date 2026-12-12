"""Twarda bramka kontynuacji (ECHO-388): bez niej nic nie jest generowane. Modul tylko czyta/zapisuje pliki lokalne,
nie wykonuje zadan sieciowych.

Klip kontynuacyjny (scena i widok bez zmian) MA pierwsza klatke = OSTATNIA dobra klatka poprzedniego ujecia z zatwierdzonego
montazu. Rejestr KONTYNUACJE.json (klipy -> wpis) wskazuje dla klipu albo
  {"rodzaj": "kontynuacja", "poprzednie": "UJ8-01", "ostatnia_klatka_plik": "sciezka od korzenia repo",
   "ostatnia_klatka_sha256": "<64 hex>"}
albo {"rodzaj": "zmiana_sceny_widoku", "uzasadnienie": "<min. 20 znakow>"}.
Odmowa (powody != []) gdy: brak wpisu w rejestrze (domyslnie odmowa), brak pierwszej klatki, SHA pliku pierwszej klatki
!= SHA ostatniej klatki poprzedniego ujecia (liczone z pliku, nie z deklaracji), albo plik ostatniej klatki ma inny SHA niz
zapisany. Jedyne obejscie: jawny parametr zmiany sceny/widoku z uzasadnieniem (CLI: --zmiana-sceny-widoku "tekst"),
zapisany w logu WYJATKI_KONTYNUACJI.jsonl i wypisany. Nie zastepuje bramki odbioru/SHA (bramka_klatek.py, ECHO-263)."""
import hashlib, json, os, re, time

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(H, '..', '..'))
REJESTR = os.path.join(H, 'KONTYNUACJE.json')
LOG = os.path.join(H, 'WYJATKI_KONTYNUACJI.jsonl')
MIN_UZASADNIENIE = 20
HEX64 = re.compile(r'^[0-9a-f]{64}$')


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def wczytaj(rejestr=None):
    p = rejestr or REJESTR
    if not os.path.isfile(p):
        return {}
    return json.load(open(p, encoding='utf-8')).get('klipy', {})


def argument_zmiany(argv):
    """Wartosc po --zmiana-sceny-widoku albo None."""
    if '--zmiana-sceny-widoku' in argv:
        i = argv.index('--zmiana-sceny-widoku')
        return argv[i + 1] if i + 1 < len(argv) else ''
    return None


def _zmiana_ok(zmiana):
    return zmiana is not None and len(zmiana.strip()) >= MIN_UZASADNIENIE


def klip(cid, pierwsza_klatka, zmiana=None, rejestr=None, baza=REPO, repo=REPO):
    """-> (powody, wyjatek|None). pierwsza_klatka: sciezka pliku pierwszej klatki generacji (wzgl. baza) albo None."""
    if zmiana is not None:
        if not _zmiana_ok(zmiana):
            return [f'{cid}: --zmiana-sceny-widoku wymaga uzasadnienia (min. {MIN_UZASADNIENIE} znakow)'], None
        return [], {'id': cid, 'rodzaj': 'zmiana_sceny_widoku', 'uzasadnienie': zmiana.strip(), 'zrodlo': 'parametr'}
    w = wczytaj(rejestr).get(cid)
    if not w:
        return [f'{cid}: ECHO-388 brak wpisu w KONTYNUACJE.json (kontynuacja z SHA ostatniej klatki poprzedniego ujecia '
                f'albo jawna zmiana sceny/widoku z uzasadnieniem) - odmowa'], None
    if w.get('rodzaj') == 'zmiana_sceny_widoku':
        if not _zmiana_ok(w.get('uzasadnienie') or ''):
            return [f'{cid}: wpis zmiany sceny/widoku bez uzasadnienia (min. {MIN_UZASADNIENIE} znakow)'], None
        return [], {'id': cid, 'rodzaj': 'zmiana_sceny_widoku', 'uzasadnienie': w['uzasadnienie'], 'zrodlo': 'rejestr'}
    if w.get('rodzaj') != 'kontynuacja':
        return [f'{cid}: nieznany rodzaj wpisu {w.get("rodzaj")!r}'], None
    pow_ = []
    sha_ost = (w.get('ostatnia_klatka_sha256') or '').lower()
    if not w.get('poprzednie') or not HEX64.match(sha_ost):
        return [f'{cid}: wpis kontynuacji bez poprzedniego ujecia lub pelnego SHA-256 ostatniej klatki'], None
    pl = w.get('ostatnia_klatka_plik')
    if not pl or not os.path.isfile(os.path.join(repo, pl)):
        pow_.append(f'{cid}: brak pliku ostatniej klatki poprzedniego ujecia {w["poprzednie"]}')
    elif sha256(os.path.join(repo, pl)) != sha_ost:
        pow_.append(f'{cid}: plik ostatniej klatki {w["poprzednie"]} ma inny SHA niz zapisany w rejestrze')
    if not pierwsza_klatka or not os.path.isfile(os.path.join(baza, pierwsza_klatka)):
        pow_.append(f'{cid}: nie podano pierwszej klatki (ostatnia dobra klatka {w["poprzednie"]})')
    elif sha256(os.path.join(baza, pierwsza_klatka)) != sha_ost:
        pow_.append(f'{cid}: SHA pierwszej klatki != SHA ostatniej klatki poprzedniego ujecia {w["poprzednie"]}')
    return pow_, None


def start_zlecenia(uid, zmiana=None, rejestr=None):
    """Zlecenie obrazu '<ID>_START' (klatka startowa wygenerowana z referencji). Kontynuacja = start z ostatniej klatki,
    nie z generacji: odmowa. Dozwolone tylko przy zmianie sceny/widoku (wpis albo parametr)."""
    cid = uid[:-len('_START')] if uid.endswith('_START') else None
    if cid is None:
        return [], None
    if zmiana is not None:
        return klip(cid, None, zmiana)
    w = wczytaj(rejestr).get(cid)
    if w and w.get('rodzaj') == 'zmiana_sceny_widoku':
        return klip(cid, None, None, rejestr)
    return [f'{uid}: ECHO-388 klatka START z samych referencji/opisu dozwolona tylko przy zmianie sceny/widoku '
            f'(wpis w KONTYNUACJE.json albo --zmiana-sceny-widoku z uzasadnieniem); kontynuacja = ostatnia klatka poprzedniego ujecia'], None


def zapisz_wyjatki(wyjatki, log=None):
    """Zapis do logu (JSONL) i wydruk; wolac dopiero, gdy cala bramka przeszla."""
    for w in wyjatki:
        w = dict(w, czas=time.strftime('%Y-%m-%dT%H:%M:%S'))
        print('ECHO-388 WYJATEK zmiana sceny/widoku:', w['id'], '-', w['uzasadnienie'])
        with open(log or LOG, 'a', encoding='utf-8') as f:
            f.write(json.dumps(w, ensure_ascii=False) + '\n')


def bramka(klipy, zmiana=None, rejestr=None, baza=REPO, log=None):
    """klipy: lista (id, pierwsza_klatka). -> lista powodow; przy [] zapisuje wyjatki w logu."""
    pow_, wyj = [], []
    for cid, pk in klipy:
        p, w = klip(cid, pk, zmiana, rejestr, baza)
        pow_ += p
        if w:
            wyj.append(w)
    if not pow_:
        zapisz_wyjatki(wyj, log)
    return pow_
