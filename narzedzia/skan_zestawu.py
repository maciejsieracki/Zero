"""Skan całego zestawu agenta graficznego E01 sc. 7-8 pod kątem bazy kuchni (temat INSTRUKCJA-sc8-SPOJNOSC r7, ECHO-240).

Uruchomienie (z katalogu głównego repo):
    python3 -I narzedzia/skan_zestawu.py [--lista] [--zip KATALOG_ROZPAKOWANIA] [--szczegoly]
    kod wyjścia 0, gdy liczba trafień klasy „polecenie (błąd)” = 0.

Zestaw: INSTRUKCJA_DLA_CZATU.md, brief sc7-8, INDEKS.txt, zbuduj_paczke.py (OPIS i teksty INDEKS) oraz
każdy plik tekstowy, do którego odsyłają: z plików startowych każda ścieżka repo (reguła prefiksu raw),
z dalszych plików linki raw/blob GitHuba (rekurencyjnie). ZIP `media/grafika_brief/E01_sc7_sc8_referencje.zip`
jest rozpakowywany do katalogu tymczasowego (albo do --zip) i skanowane są jego pliki tekstowe.

Wzorce: B2 (jako słowo), BAZA_kuchnia, M10_KUCHNIA_VERA_MAREK_glowny (nazwa i URL), „base image”, „kitchen base”.
Klasy trafienia (wiersz po wycięciu śladów historii):
    ślad            — trafienie tylko w śladzie „było → jest” / „earlier text” / [ECHO-…: było …];
    ZASTĄPIONY      — wiersz mówi, że B2 / BAZA_kuchnia jest zastąpiony / nie powstaje / nie jest używany;
    źródło §0.6     — oryginał M10 jako źródło do jednego odbicia w M10_mirrored.png (paczka 01 §0.6);
    inne            — wzorzec w innym znaczeniu (np. „base image” bazy laboratorium B1);
    polecenie (błąd)— reszta: polecenie dołączenia oryginału M10 albo zrobienia/dołączenia B2 lub BAZA_kuchnia.
Pliki tylko do odczytu w tym temacie (paczka poprawek 01) są skanowane, ale oznaczone [RO].
"""
import os, re, sys, tempfile, zipfile

RAW = 'https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/'
BLOB = 'https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/'
START = ['media/grafika_brief/INSTRUKCJA_DLA_CZATU.md', 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md',
         'media/grafika_brief/INDEKS.txt', 'media/grafika_brief/zbuduj_paczke.py']
ZIP = 'media/grafika_brief/E01_sc7_sc8_referencje.zip'
RO = {'media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md'}
P = r'((?:docs|media|narzedzia|autobot)/[A-Za-z0-9_./\-]+\.(?:md|txt|py|json))'
ANY = re.compile(r'(?:%s|%s)?' % (re.escape(RAW), re.escape(BLOB)) + P)
URL = re.compile(r'(?:%s|%s)' % (re.escape(RAW), re.escape(BLOB)) + P)
HIT = re.compile(r'\bB2\b|BAZA_kuchnia|M10_KUCHNIA_VERA_MAREK_glowny|base image|kitchen base', re.I)
# ślady historii: [...było...], „było …” do końca cytatu, „earlier text …”
TRACE = [re.compile(r'\[[^\[\]]*(?:było|Było|earlier text|r\d+:)[^\[\]]*\]'),
         re.compile(r'(?:było|Było|earlier text said|Earlier text)[^„”]{0,40}„[^”]*”'),
         re.compile(r'było[:,]? [^;\]|]*?(?:→|->)')]
ZAST = re.compile(r'ZASTĄPION|REPLACED|replaces (?:the brief.s |block )?B2|is not used|nie powstaje|is not made|not made|'
                  r'never generate|nie generować|B2 zastąpiony|zastąpiony przez', re.I)
SRC = re.compile(r'M10_mirrored|flip|odbi|mirror|source|źródło', re.I)
KUCHNIA = re.compile(r'\bB2\b|kuchni|kitchen|M10', re.I)
# rejestry, oceny i dziennik decyzji: zapis historii procesu, nie polecenie dla czatu
REJESTR = re.compile(r'(?:^|/)(?:OCENA_|FC_|REJESTR_|DECYZJE\.md|E01_rejestr_decyzji)')
# specyfikacja wygenerowania samych referencji miejsc (widoki M10 z oryginału) — opis, nie polecenie dla czatu
SPEC_REF = {'docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md'}


def zestaw():
    seen, q = {}, [(s, 0, 'start') for s in START]
    while q:
        f, d, src = q.pop(0)
        if f in seen or not os.path.isfile(f):
            continue
        seen[f] = (d, src)
        t = open(f, encoding='utf-8', errors='replace').read()
        for m in (ANY if d == 0 else URL).finditer(t):
            q.append((m.group(1), d + 1, f))
    return seen


def strip_trace(line):
    for _ in range(3):
        for t in TRACE:
            line = t.sub(' ', line)
    return line


def klasa(line, ctx='', f=''):
    core = strip_trace(line)
    if not HIT.search(core):
        return 'ślad'
    if REJESTR.search(f) or re.match(r'\|\s*L\d+\s*\|', core.strip()):
        return 'ślad'            # rejestr / ocena / decyzja / tabela lekcji
    if ZAST.search(core):
        return 'ZASTĄPIONY'
    hits = {h.group(0).lower() for h in HIT.finditer(core)}
    if hits <= {'m10_kuchnia_vera_marek_glowny'} and (SRC.search(core) or 'M10_mirrored' in ctx):
        return 'źródło §0.6'
    if hits <= {'m10_kuchnia_vera_marek_glowny'} and f in SPEC_REF:
        return 'inne'            # specyfikacja generowania referencji M10, nie polecenie dla czatu
    if hits <= {'base image', 'kitchen base'}:
        okna = [core[max(0, h.start() - 80):h.end() + 80] for h in HIT.finditer(core)]
        if all('M10_mirrored' in w for w in okna):
            return 'źródło §0.6'     # baza kuchni = M10_mirrored.png (§0.6)
        if all(not KUCHNIA.search(w) for w in okna):
            return 'inne'            # baza edycji lokalnej / B1 / B3-B4, nie kuchnia
    if re.search(r'UKS B\d', core):
        return 'inne'            # kod konsultacji UKS, nie blok B2
    return 'polecenie (błąd)'


def skan(pliki, etykieta=lambda f: f):
    wynik = []
    for f in pliki:
        try:
            lines = open(f, encoding='utf-8', errors='replace').read().split('\n')
        except (IsADirectoryError, FileNotFoundError):
            continue
        for i, l in enumerate(lines, 1):
            if HIT.search(l):
                ctx = '\n'.join(lines[max(0, i - 5):i + 3])
                wynik.append((etykieta(f), i, klasa(l, ctx, f), l.strip()))
    return wynik


def main():
    args = sys.argv[1:]
    z = zestaw()
    if '--lista' in args:
        for f, (d, src) in sorted(z.items(), key=lambda x: (x[1][0], x[0])):
            print('  [%d] %s%s  <- %s' % (d, f, ' [RO]' if f in RO else '', src))
    wyn = skan(sorted(z), lambda f: f + (' [RO]' if f in RO else ''))
    zdir = args[args.index('--zip') + 1] if '--zip' in args else tempfile.mkdtemp()
    with zipfile.ZipFile(ZIP) as zf:
        names = zf.namelist()
        tekst = [n for n in names if n.endswith(('.txt', '.md', '.json'))]
        for n in tekst:
            zf.extract(n, zdir)
    wyn += skan([os.path.join(zdir, n) for n in tekst], lambda f: 'ZIP:' + os.path.relpath(f, zdir))
    if '--lista' in args:
        print('  [zip] %s: %d plików, tekstowe: %s' % (ZIP, len(names), ', '.join(tekst)))
    licz = {}
    for f, i, k, l in wyn:
        licz[k] = licz.get(k, 0) + 1
    print('zestaw: %d plików tekstowych + ZIP (%s); trafień: %d' % (len(z), ', '.join(tekst), len(wyn)))
    for k in ('polecenie (błąd)', 'ZASTĄPIONY', 'źródło §0.6', 'ślad', 'inne'):
        print('  %-17s %d' % (k, licz.get(k, 0)))
    for f, i, k, l in wyn:
        if k == 'polecenie (błąd)' or '--szczegoly' in args:
            print('   %s | %s:%d | %s' % (k, f, i, l[:170]))
    return licz.get('polecenie (błąd)', 0)


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
