"""Bramka platnej generacji wideo sc. 7-8 (temat WIDEO-SHA-KLATEK; warunek FC d044ab4, ECHO-245).

Klip przechodzi do zadania platnego tylko, gdy:
  (1) kazda klatka wejsciowa (START, a w trybie klatek tez KONIEC) ma odbior: wpis w ODBIORY, ktorego rola == rola
      z nazwy pliku (`_start`/`_koniec`, bez wielkosci liter; brak roli w nazwie = ODMOWA; DT-BRAMKA-ROLA), a w chwili
      uruchomienia (a) STATUS sek. A ma wiersz z ID w PIERWSZEJ komorce (albo status_wpis); rola podana tam jawnie
      ("ID START") musi byc ta sama, (b) plik zrodla odbioru (EVAL/FC) zawiera zapisany SHA-256 (fragment jak w zrodle);
  (2) SHA-256 pliku klatki zgadza sie z SHA zapisanym w odbiorze (pelny albo poczatek…koniec, poczatek >= 8 znakow hex);
  (3) ujecie nie jest zablokowane w karcie: blokady czytane z sekcji A0.2 pliku karty (punkty z „nie generować UJ…”),
      z numerem wiersza; blokada dotyczy tez trybu --audio-echo218.
Modul tylko czyta pliki; nie wykonuje zadan sieciowych.
"""
import hashlib, os, re

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
STATUS = 'media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md'
W = 'media/grafika_wyniki/E01_sc7_sc8/'
A = 'media/grafika_api/'

# Jedyna lista odbiorow (sciezki wzgledem repo). sha = fragment DOKLADNIE jak w pliku zrodla odbioru.
ODBIORY = {
 ('UJ8-22', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png', sha='a6eba878…1470',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_d.md', sha256='a6eba8784608a11927c6b3fe687ce2c0d9949d76c824f33e1bdd533c2e1d1470',
                          opis='STATUS sek. A (eksporty HD ab355d7); FC zalegle_1434: CLEAR; SHA w EVAL_d w. 16'),
 ('UJ8-25', 'start'): dict(plik=W + 'poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png', sha='18ef01cd…',
                          zrodlo=A + '2026-12-10_weryfikacja_D2_eksporty/EVAL_a.md', sha256='18ef01cd62324d4ea55da805c46d82853e8fc37f721f636f0f463345073e3149',
                          opis='STATUS sek. A (UJ8-25 START v2); FC D2_eksporty: CLEAR; SHA w EVAL_a w. 9 (tylko poczatek)'),
 ('UJ8-26', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png', sha='a4c39a0c…630b',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_d.md', sha256='a4c39a0cf887a460a7c6fb3fc982da6c0ae79ca403c76978742df039c61e630b',
                          opis='STATUS sek. A (eksporty HD ab355d7); FC zalegle_1434: CLEAR; SHA w EVAL_d w. 16'),
 ('UJ8-30', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png', sha='4e9895fa…f920',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_d.md', sha256='4e9895fa1f5640b0e389d6846a1ab6e4a135434c10d05947bd92442d3995f920',
                          opis='STATUS sek. A (eksporty HD ab355d7); FC zalegle_1434: CLEAR; SHA w EVAL_d w. 16'),
 ('UJ9-15', 'start'): dict(plik=W + 'poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png', sha='67fca974…87486e',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_c.md', sha256='67fca97492100d0f007ec154de94ab245082c48727a550bd2021957db087486e',
                          opis='STATUS sek. A (UJ9-15 START v2); FC GRAF-API-012: CLEAR; SHA w EVAL_c w. 11'),
 ('UJ8-10', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png',
                          sha='eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474',
                          sha256='eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474',
                          zrodlo=A + '2026-12-10_weryfikacja_UJ8-10_eksport/FC_r3.md',
                          status_wpis='Eksport UJ8-10 v2: **CLEAR (FC GRAF-API-014 r3)**',
                          opis='STATUS sek. A w. 25 (wiersz eksportow HD, komorka 3: CLEAR FC GRAF-API-014 r3); '
                               'FC_r3 w. 5 CLEAR, SHA w FC_r3 w. 9; bilans 78b97fe (STATUS w. 372)'),
 ('UJ8-20', 'start'): dict(plik=W + 'poprawki_paczka_02/UJ8-20_START_R3/E01_SC07_UJ8-20_start_v3.png', sha='7d3b8421760fc8d9f55ac47fd94fe9f62cbc59d77ff794311f14add132904af8',
                          zrodlo=A + '2026-12-10_odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md', sha256='7d3b8421760fc8d9f55ac47fd94fe9f62cbc59d77ff794311f14add132904af8',
                          opis='STATUS sek. A (UJ8-20 START v3, DT-STATUS-A-WPIS); FC a9c44f8 ODBIOR-GRAFIK-5 r1: PRZYJETA; SHA w FC'),
 ('UJ9-17', 'start'): dict(plik=W + 'poprawki_paczka_02/UJ9-17_START_R4/E01_SC08_UJ9-17_start_v4.png', sha='7858145ebbfb00d3d255741698fcc186aff0c7a01c6a72b73475d4342ba4ada0',
                          zrodlo=A + '2026-12-10_odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md', sha256='7858145ebbfb00d3d255741698fcc186aff0c7a01c6a72b73475d4342ba4ada0',
                          opis='STATUS sek. A (UJ9-17 START R4, DT-STATUS-A-WPIS); FC a9c44f8 ODBIOR-GRAFIK-5 r1: PRZYJETA; SHA w FC'),
}
# sha256 = pelny SHA-256 policzony z pliku na dysku (BRAMKA-ODBIORY-SYNC r1); bramka wymaga rownosci z plikiem.
# status_wpis (opcjonalnie): gdy ID nie stoi w PIERWSZEJ komorce wiersza STATUS sek. A, wymagany jest wiersz sek. A
# zawierajacy ID ORAZ dokladnie ten tekst (UJ8-10: komorka 3 wiersza eksportow HD).
# Rola (DT-BRAMKA-ROLA): klucz ODBIORY (ID, rola) musi zgadzac sie z rola w nazwie pliku; gdy wiersz STATUS sek. A
# podaje role jawnie ("ID START" / "ID KONIEC"), musi zgadzac sie takze z nia. MANIFEST dostawcy NIE jest zrodlem
# odbioru (lekcja GRAF-API-014).
# BRAMKA-ROLA-SHA: ODMOWA, gdy sha256 wpisu wystepuje w ODBIORY takze dla innej roli tego ID albo plik ma sha256
# rowny plikowi innej roli tego ID; nazwa z obiema rolami = brak roli; rola jawna w STATUS tylko z granica z lewej.
ROLE = ('start', 'koniec')


def rola_z_nazwy(plik):
    """'start' / 'koniec' z nazwy pliku (`_start` / `_koniec`, bez wielkosci liter) albo None (brak lub obie).
    Obie role w nazwie w dowolnym zapisie (`_start_koniec`, `_start-koniec`, `startkoniec`, ...) = None (BRAMKA-ROLA-SHA)."""
    stem = os.path.splitext(os.path.basename(plik))[0]
    if 'start' in stem.lower() and 'koniec' in stem.lower():
        return None
    r = {m.lower() for m in re.findall(r'_(start|koniec)(?=[_.\-]|$)', stem + '.', re.I)}
    return r.pop() if len(r) == 1 else None


def role_jawne_status(uid, wiersze):
    """Role podane jawnie po ID w wierszach STATUS sek. A ("UJ8-25 START")."""
    rx = r'(?<![\w-])' + re.escape(uid) + r'(?![0-9])\s+(START|KONIEC)\b'
    return {m.lower() for ln in wiersze for m in re.findall(rx, ln, re.I)}


def _txt(p):
    with open(os.path.join(REPO, p), encoding='utf-8') as f:
        return f.read()


def sha256(p):
    h = hashlib.sha256()
    with open(os.path.join(REPO, p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def sha_zgodny(pelny, frag):
    frag = frag.replace('...', '…').strip('`').lower()
    if '…' not in frag:
        return pelny == frag
    a, b = frag.split('…', 1)
    return len(a) >= 8 and re.fullmatch(r'[0-9a-f]*', a + b) is not None and pelny.startswith(a) and pelny.endswith(b)


def status_sek_a_wiersze():
    """Pelne wiersze tabeli sekcji A STATUS (czytane przy kazdym uruchomieniu)."""
    t = _txt(STATUS)
    sek = t.split('## A.', 1)[1].split('\n## ', 1)[0] if '## A.' in t else ''
    return [ln for ln in sek.splitlines()
            if ln.startswith('|') and not ln.startswith('|---') and not ln.startswith('| Klatka')]


def odbior(uid, rola):
    """(True, wpis) albo (False, powod)."""
    w = ODBIORY.get((uid, rola))
    if not w:
        return False, f'{uid} {rola}: klatka bez odbioru w STATUS/FC'
    if rola not in ROLE:
        return False, f'{uid} {rola}: nieznana rola klatki'
    rn = rola_z_nazwy(w['plik'])
    if rn is None:
        return False, f'{uid} {rola}: brak jednoznacznej roli (_start/_koniec) w nazwie pliku {w["plik"]}'
    if rn != rola:
        return False, f'{uid} {rola}: rola wpisu ODBIORY != rola z nazwy pliku ({rn}) {w["plik"]}'
    rx = re.escape(uid) + r'(?![0-9])'
    wiersze = status_sek_a_wiersze()
    if w.get('status_wpis'):
        wiersze = [ln for ln in wiersze if re.search(rx, ln) and w['status_wpis'] in ln]
        if not wiersze:
            return False, f'{uid} {rola}: brak wiersza odbioru w {STATUS} sek. A z tekstem {w["status_wpis"]!r}'
    else:
        wiersze = [ln for ln in wiersze if re.search(rx, ln.strip().strip('|').split('|')[0])]
        if not wiersze:
            return False, f'{uid} {rola}: brak wiersza odbioru w {STATUS} sek. A'
    rj = role_jawne_status(uid, wiersze)
    if rj and rola not in rj:
        return False, f'{uid} {rola}: rola != rola podana jawnie w {STATUS} sek. A ({", ".join(sorted(rj))})'
    if w['sha'] not in _txt(w['zrodlo']):
        return False, f'{uid} {rola}: SHA {w["sha"]} nie wystepuje w zrodle odbioru {w["zrodlo"]}'
    if not os.path.isfile(os.path.join(REPO, w['plik'])):
        return False, f'{uid} {rola}: brak pliku {w["plik"]}'
    s = sha256(w['plik'])
    if not sha_zgodny(s, w['sha']):
        return False, f'{uid} {rola}: SHA pliku {s} != SHA w odbiorze {w["sha"]} ({w["zrodlo"]})'
    if s != w.get('sha256'):
        return False, f'{uid} {rola}: SHA pliku {s} != pelny SHA odbioru {w.get("sha256")}'
    for inna in ROLE:   # BRAMKA-ROLA-SHA: jedna klatka nie moze byc odebrana dla dwoch rol tego samego ID
        w2 = ODBIORY.get((uid, inna))
        if inna == rola or not w2:
            continue
        if w2.get('sha256') == w.get('sha256'):
            return False, f'{uid} {rola}: ten sam sha256 w ODBIORY takze dla roli {inna} ({w2["plik"]})'
        if os.path.isfile(os.path.join(REPO, w2['plik'])) and sha256(w2['plik']) == s:
            return False, f'{uid} {rola}: plik ma sha256 rowny plikowi roli {inna} ({w2["plik"]})'
    return True, w


def blokady_karty(karta, prefiks):
    """{ID: 'karta w. N: tekst'} z punktow sekcji A0.2 karty zawierajacych „nie generować UJx-…”."""
    linie = _txt(karta).splitlines()
    out, w_a02 = {}, False
    for n, ln in enumerate(linie, 1):
        if ln.startswith('### A0.2'):
            w_a02 = True
            continue
        if w_a02 and ln.startswith('#'):
            break
        if not w_a02:
            continue
        for m in re.finditer(r'nie generować ((?:%s-\d+)(?:\s*…\s*\d+)?)' % re.escape(prefiks), ln, re.I):
            g = re.match(r'%s-(\d+)(?:\s*…\s*(\d+))?' % re.escape(prefiks), m.group(1))
            a = int(g.group(1)); b = int(g.group(2) or a)
            for i in range(a, b + 1):
                out[f'{prefiks}-{i:02d}'] = f'{karta} w. {n}: ' + ln.strip()[:160]
    return out


def bramka(clip, karta, prefiks):
    """Lista powodow odmowy dla klipu ze spec (pusta = przepuszcza). Liczona od nowa, nie z pola spec."""
    pow_ = []
    b = blokady_karty(karta, prefiks)
    for cz in clip['id'].split('/'):
        uid = cz if cz.startswith(prefiks) else f'{prefiks}-{cz}'
        if uid in b:
            pow_.append(f'{clip["id"]}: blokada karty ({b[uid]})')
    role = ['start'] + (['koniec'] if clip.get('tryb_klatek') == 'pierwsza + ostatnia' else [])
    for r in role:
        ok, w = odbior(clip['id'], r)
        if not ok:
            pow_.append(w)
    return pow_
