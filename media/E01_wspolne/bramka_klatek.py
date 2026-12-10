"""Bramka platnej generacji wideo sc. 7-8 (temat WIDEO-SHA-KLATEK; warunek FC d044ab4, ECHO-245).

Klip przechodzi do zadania platnego tylko, gdy:
  (1) kazda klatka wejsciowa (START, a w trybie klatek tez KONIEC) ma odbior sesji weryfikacyjnej: wpis w ODBIORY
      ponizej, a w chwili uruchomienia (a) STATUS sek. A ma wiersz, ktorego PIERWSZA komorka zawiera ID ujecia,
      (b) plik zrodla odbioru (EVAL/FC sesji weryfikacyjnej) zawiera zapisany tam SHA-256 (fragment, dokladnie jak
      w zrodle) - MANIFEST dostawcy NIE jest zrodlem (lekcja GRAF-API-014);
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
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_d.md',
                          opis='STATUS sek. A (eksporty HD ab355d7); FC zalegle_1434: CLEAR; SHA w EVAL_d w. 16'),
 ('UJ8-25', 'start'): dict(plik=W + 'poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png', sha='18ef01cd…',
                          zrodlo=A + '2026-12-10_weryfikacja_D2_eksporty/EVAL_a.md',
                          opis='STATUS sek. A (UJ8-25 START v2); FC D2_eksporty: CLEAR; SHA w EVAL_a w. 9 (tylko poczatek)'),
 ('UJ8-26', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png', sha='a4c39a0c…630b',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_d.md',
                          opis='STATUS sek. A (eksporty HD ab355d7); FC zalegle_1434: CLEAR; SHA w EVAL_d w. 16'),
 ('UJ8-30', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png', sha='4e9895fa…f920',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_d.md',
                          opis='STATUS sek. A (eksporty HD ab355d7); FC zalegle_1434: CLEAR; SHA w EVAL_d w. 16'),
 ('UJ9-15', 'start'): dict(plik=W + 'poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png', sha='67fca974…87486e',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_c.md',
                          opis='STATUS sek. A (UJ9-15 START v2); FC GRAF-API-012: CLEAR; SHA w EVAL_c w. 11'),
}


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


def status_sek_a():
    """Pierwsze komorki wierszy sekcji A STATUS (czytane przy kazdym uruchomieniu)."""
    t = _txt(STATUS)
    sek = t.split('## A.', 1)[1].split('\n## ', 1)[0] if '## A.' in t else ''
    return [ln.strip().strip('|').split('|')[0] for ln in sek.splitlines()
            if ln.startswith('|') and not ln.startswith('|---') and not ln.startswith('| Klatka')]


def odbior(uid, rola):
    """(True, wpis) albo (False, powod)."""
    w = ODBIORY.get((uid, rola))
    if not w:
        return False, f'{uid} {rola}: klatka bez odbioru w STATUS/FC'
    if not any(re.search(re.escape(uid) + r'(?![0-9])', k) for k in status_sek_a()):
        return False, f'{uid} {rola}: brak wiersza odbioru w {STATUS} sek. A'
    if w['sha'] not in _txt(w['zrodlo']):
        return False, f'{uid} {rola}: SHA {w["sha"]} nie wystepuje w zrodle odbioru {w["zrodlo"]}'
    if not os.path.isfile(os.path.join(REPO, w['plik'])):
        return False, f'{uid} {rola}: brak pliku {w["plik"]}'
    s = sha256(w['plik'])
    if not sha_zgodny(s, w['sha']):
        return False, f'{uid} {rola}: SHA pliku {s} != SHA w odbiorze {w["sha"]} ({w["zrodlo"]})'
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
