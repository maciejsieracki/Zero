"""Bramka platnej generacji wideo sc. 9 (dawna 8, Oslo, ujecia UJ13-01...12). Temat SC9-WIDEO-PRZYG, 0 USD.

Osobny modul (wzor: rozszerzenie sc. 7, ECHO-318 pkt 4; wspolny `media/E01_wspolne/bramka_klatek.py` NIE jest zmieniany,
tylko importowany jako biblioteka: rola z nazwy pliku, SHA-256, porownanie fragmentu SHA, blokady karty A0.2).
Klip przechodzi do zadania platnego tylko, gdy KAZDA klatka wejsciowa (START, a w trybie klatek tez KONIEC):
  (1) ma wpis w ODBIORY9, a rola wpisu == rola z nazwy pliku (`_start`/`_koniec`; brak lub obie role = ODMOWA);
  (2) ma wiersz w SC9_STAN.md (klatka, plik, werdykt): nazwa pliku zgodna, werdykt PASS/PWN/„przyjeta…”
      (FAIL, ZWROT, BRAK = odmowa), a kazde ECHO przywolane we wpisie istnieje jako naglowek w autobot/DECYZJE.md,
      razem z zamknieciem sceny (ECHO-312);
  (3) SHA-256 pliku na dysku == pelny SHA przypiety w ODBIORY9 == SHA zapisany w zrodle odbioru
      (meta.json: pole sha256/wyjscie_sha256; log jsonl: rekord o tym samym `plik`), nie tylko wystepujacy w tekscie;
  (4) zaden SHA nie powtarza sie w dwoch wpisach (jedna klatka nie moze byc odebrana dla dwoch rol/ujec);
  (5) karta (A0.2 KARTY_UJEC_scena8.md) nie blokuje ujecia i nie ma blokady twardej w kodzie.
Klatka spoza ODBIORY9, zmieniony plik, zla suma, FAIL w SC9_STAN albo brak ECHO = ODMOWA (kod 2) PRZED importem modulow
sieciowych. Modul tylko czyta pliki; nie wykonuje zadan sieciowych."""
import json, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(H, '..', '..'))
sys.path.insert(0, os.path.join(H, '..', 'E01_wspolne'))
import bramka_klatek as BR  # noqa: E402  (tylko odczyt: funkcje pomocnicze)

KARTA = 'docs/produkcja/wideo/KARTY_UJEC_scena8.md'
PREF = 'UJ13'
S = 'media/grafika_seedream/E01_sc9_sc10/'
STAN = S + 'SC9_STAN.md'
DECYZJE = 'autobot/DECYZJE.md'
ZAMKNIECIE = 'ECHO-312'          # zamkniecie sceny 9 (wszystkie klatki sc. 9 zatwierdzone)
LOG = S + 'log_wywolan.jsonl'

# Blokady twarde (kod): zdjecie wymaga zmiany kodu i zgody. Dzis: brak (UJ13-07/-09: warunek FA spelniony, ECHO-305/310).
BLOKADY_TWARDE = {}


def _w(etykieta, plik, sha256, zrodlo, echo=()):
    return dict(stan=etykieta, plik=S + plik, sha256=sha256, sha=sha256, zrodlo=zrodlo, echo=tuple(echo))


M = lambda p: S + p + '.meta.json'  # noqa: E731
ODBIORY9 = {
 ('UJ13-01', 'start'): _w('UJ13-01 START', 'E01_SC09_UJ13-01_start_v2.png', 'ca853c89b2738e75e78f8d942cde350449d5958695937885d0a414a3893d77c8', M('E01_SC09_UJ13-01_start_v2'), ('ECHO-304',)),
 ('UJ13-02', 'start'): _w('UJ13-02 START', 'E01_SC09_UJ13-02_start_v2_lokalny.png', 'f986d989fe5072e6566468ebe51568bae2f0f86b48503b36921fddef7a28b4d4', M('E01_SC09_UJ13-02_start_v2_lokalny'), ('ECHO-304',)),
 ('UJ13-03', 'start'): _w('UJ13-03 START', 'E01_SC09_UJ13-03_start_v2_lokalny.png', 'e443a20f6b7f26c795f1c87fc008957eb17cc5081eeb3d1fbc7f533dbbb5b508', M('E01_SC09_UJ13-03_start_v2_lokalny'), ('ECHO-292',)),
 ('UJ13-04', 'start'): _w('UJ13-04 START', 'E01_SC09_UJ13-04_start_v1_lokalny.png', '8b32097c59276169a81bb27be5a726f5d8b77e6898df5742599acbddd49a6611', M('E01_SC09_UJ13-04_start_v1_lokalny'), ('ECHO-304',)),
 ('UJ13-05', 'start'): _w('UJ13-05 START', 'E01_SC09_UJ13-05_start_v3.png', 'f8baadcfc2c2b97d7bf59632f207ad89b8f2c138ce27f3a549f64a644f48fa0f', LOG, ('ECHO-296',)),
 ('UJ13-06', 'start'): _w('UJ13-06 START', 'E01_SC09_UJ13-06_start_v2.png', 'a050297dfc39f12f54a3e8a2e89089f3c41fe67f6e433bb9cf8044e16d0052e6', M('E01_SC09_UJ13-06_start_v2'), ('ECHO-304',)),
 ('UJ13-07', 'start'): _w('UJ13-07 START', 'E01_SC09_UJ13-07_start_flash_v1_lokalny.png', 'dc69867a13d29f15427b2c1d4d312e6644ceee3841a94dd42b62a611f5be6f5b', M('E01_SC09_UJ13-07_start_flash_v1_lokalny'), ('ECHO-305', 'ECHO-310')),
 ('UJ13-08', 'start'): _w('UJ13-08 START', 'E01_SC09_UJ13-08_start_v2.png', 'f11fa8f38e46332697e0f1b2598946fad929eafb12693570c522bfd3f3bda655', LOG, ()),
 ('UJ13-09', 'start'): _w('UJ13-09 START', 'E01_SC09_UJ13-09_start_flash_v1_lokalny.png', 'c8dac4e3fc52930d3c45831689d105caa913944fe0265b5cd45080050611ddc1', M('E01_SC09_UJ13-09_start_flash_v1_lokalny'), ('ECHO-305', 'ECHO-310')),
 ('UJ13-10', 'start'): _w('UJ13-10 START', 'E01_SC09_UJ13-10_start_v1.png', 'ac10b975985bcde88f65dbd7bedbc8009710dbfb4b95401ff2f76766f75fa404', LOG, ('ECHO-304',)),
 ('UJ13-10', 'koniec'): _w('UJ13-10 KONIEC', 'E01_SC09_UJ13-10_koniec_v1.png', '815f4d8ad6086b757b794a1959be17ba98a0d8266e6cda7e97ccec90a38a9677', LOG, ('ECHO-290', 'ECHO-296')),
 ('UJ13-11', 'start'): _w('UJ13-11 START', 'E01_SC09_UJ13-11_start_v2_lokalny_v2.png', 'f5d87e3ce3a648800d757df77b3dac9e579eaca3dcece3dc56b869108fbfad08', M('E01_SC09_UJ13-11_start_v2_lokalny_v2'), ('ECHO-304',)),
 ('UJ13-12', 'start'): _w('UJ13-12 START', 'E01_SC09_UJ13-12_start_v1.png', '4adb40401ccb1bdd00892b7d037a330c7e444f24c30d0c381e3f2ebee2c056f9', LOG, ()),
}
ODBIORY9[('UJ13-05', 'start')]['zrodlo_uwaga'] = 'EVAL_UJ13-05_v3 = FAIL (3/3), przyjeta z zastrzezeniem decyzja ECHO-296 (wady pomijalne wg ECHO-290/291)'
ODBIORY9[('UJ13-10', 'koniec')]['zrodlo_uwaga'] = 'FC_SC9_r1 = ZWROT, przyjeta z zastrzezeniem decyzja ECHO-290, sprostowana w ECHO-296 (plik v1 = runda 2)'

WERDYKT_OK = re.compile(r'(PASS|PWN|przyjęta)', re.I)
WERDYKT_ZLY = re.compile(r'^(FAIL|ZWROT|BRAK|CZEKA|ODRZUC)', re.I)


def _txt(p):
    return BR._txt(p)


def naglowki_echo():
    return set(re.findall(r'^## (ECHO-\d+)\b', _txt(DECYZJE), re.M))


def wiersz_stanu(etykieta):
    """Komorki wiersza SC9_STAN.md o danej etykiecie klatki (np. 'UJ13-01 START') albo None."""
    for ln in _txt(STAN).splitlines():
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) >= 3 and ln.lstrip().startswith('|') and c[0] == etykieta:
            return c
    return None


def sha_w_zrodle(w):
    """None albo powod: SHA musi byc zapisany jako SHA TEGO pliku (nie tylko wystepowac w tekscie)."""
    zr, sha, plik = w['zrodlo'], w['sha256'], w['plik']
    if not os.path.isfile(os.path.join(REPO, zr)):
        return f'brak zrodla odbioru {zr}'
    if zr.endswith('.meta.json'):
        d = json.loads(_txt(zr))
        if sha not in (d.get('wyjscie_sha256'), d.get('sha256')):
            return f'SHA {sha[:12]}… nie jest SHA wyjscia w {zr}'
        return None
    if zr.endswith('.jsonl'):
        for ln in _txt(zr).splitlines():
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if r.get('plik') == plik and r.get('sha256') == sha:
                return None
        return f'brak rekordu plik={plik} sha256={sha[:12]}… w {zr}'
    return None if sha in _txt(zr) else f'SHA {sha[:12]}… nie wystepuje w {zr}'


def odbior(uid, rola):
    """(True, wpis) albo (False, powod). Liczone od nowa przy kazdym wywolaniu."""
    w = ODBIORY9.get((uid, rola))
    if not w:
        return False, f'{uid} {rola}: klatka bez odbioru w ODBIORY9'
    if rola not in BR.ROLE:
        return False, f'{uid} {rola}: nieznana rola klatki'
    rn = BR.rola_z_nazwy(w['plik'])
    if rn is None:
        return False, f'{uid} {rola}: brak jednoznacznej roli (_start/_koniec) w nazwie pliku {w["plik"]}'
    if rn != rola:
        return False, f'{uid} {rola}: rola wpisu != rola z nazwy pliku ({rn}) {w["plik"]}'
    if not w['stan'].endswith({'start': 'START', 'koniec': 'KONIEC'}[rola]):
        return False, f'{uid} {rola}: etykieta {w["stan"]} nie odpowiada roli'
    c = wiersz_stanu(w['stan'])
    if c is None:
        return False, f'{uid} {rola}: brak wiersza {w["stan"]!r} w {STAN}'
    if os.path.basename(w['plik']) != c[1].strip('`').strip():
        return False, f'{uid} {rola}: plik {os.path.basename(w["plik"])} != plik w {STAN} ({c[1]})'
    if WERDYKT_ZLY.match(c[2]) or not WERDYKT_OK.match(c[2]):
        return False, f'{uid} {rola}: werdykt {c[2]!r} w {STAN} nie jest odbiorem'
    echa = naglowki_echo()
    brak = [e for e in (ZAMKNIECIE,) + w['echo'] if e not in echa]
    if brak:
        return False, f'{uid} {rola}: brak wpisow {brak} w {DECYZJE}'
    if not os.path.isfile(os.path.join(REPO, w['plik'])):
        return False, f'{uid} {rola}: brak pliku {w["plik"]}'
    s = BR.sha256(w['plik'])
    if s != w['sha256']:
        return False, f'{uid} {rola}: SHA pliku {s} != pelny SHA odbioru {w["sha256"]}'
    pow_ = sha_w_zrodle(w)
    if pow_:
        return False, f'{uid} {rola}: {pow_}'
    inne = [k for k, v in ODBIORY9.items() if k != (uid, rola) and v['sha256'] == w['sha256']]
    if inne:
        return False, f'{uid} {rola}: ten sam sha256 w ODBIORY9 takze dla {inne}'
    return True, w


def bramka(clip):
    """Lista powodow odmowy dla klipu ze spec (pusta = przepuszcza). Liczona od nowa, nie z pola spec."""
    pow_ = []
    b = BR.blokady_karty(KARTA, PREF)
    uid = clip['id']
    if uid in b:
        pow_.append(f'{uid}: blokada karty ({b[uid]})')
    if uid in BLOKADY_TWARDE:
        pow_.append(f'{uid}: blokada twarda bramki ({BLOKADY_TWARDE[uid]})')
    role = ['start'] + (['koniec'] if clip.get('tryb_klatek') == 'pierwsza + ostatnia' else [])
    for r in role:
        ok, w = odbior(uid, r)
        if not ok:
            pow_.append(w)
    return pow_
