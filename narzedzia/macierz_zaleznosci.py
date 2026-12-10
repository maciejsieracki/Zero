"""Macierz zależności bloków briefu grafiki E01 sc. 7-8 (BG-05, ECHO-227; temat KARTY-sc8-D6B r2).

Uruchomienie (z katalogu głównego repo):
    python3 -I narzedzia/macierz_zaleznosci.py check   # porównanie, kod wyjścia 0 gdy DIFF = 0
    python3 -I narzedzia/macierz_zaleznosci.py gen     # wpisuje wygenerowaną macierz w 4 miejsca

Wymaga: Python 3 (tylko biblioteka standardowa); pliki w repo:
    docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md, docs/produkcja/wideo/KARTY_UJEC_scena6.md,
    media/grafika_brief/INSTRUKCJA_DLA_CZATU.md (znaczniki <!-- MACIERZ-GOTOWE --> i <!-- MACIERZ-WSTRZYMANE -->).

Co robi: z pól „Dołącz” każdego bloku briefu (nazwa pliku z „Plik wyniku” albo „wynik bloku N”) i z nagłówka
„Prompt — klatka końcowa (… oraz te same pliki)” buduje macierz: jeden wiersz na klatkę, kolumny Dołącza /
Dziedziczy (domknięcie) / Status. Status bierze z nagłówka bloku; etykietę „WSTRZYMANY — czeka na:” dostaje
tylko status, który jest wstrzymaniem (tekst w nagłówku zaczyna się od „czeka na”); inne statusy tabeli B
(ZASTĄPIONY, PRZYJĘTY — tylko eksport, W PACZCE POPRAWEK 01) idą bez tej etykiety [PORZADKI-sc7-sc8-01].
Nagłówek „start — …; koniec — …” jest dzielony na klatki. Blok załączający wynik bloku ze statusem z nagłówka
dostaje „WSTRZYMANY — dziedziczy z”.
Co porównuje (check): (1) tabela w briefie sek. 5.0, (2) tabela w karcie sc. 8 A0.5, (3) tabele „gotowe” +
„wstrzymane” w instrukcji dla czatu (i czy statusy są we właściwej tabeli), (4) status w nagłówkach bloków
i wiersze „Zależność” bloków 30-45. Wypisuje brakujące/nadmiarowe wiersze i DIFF RAZEM.
"""
import re, sys

BRIEF = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md'
KARTA = 'docs/produkcja/wideo/KARTY_UJEC_scena6.md'
INSTR = 'media/grafika_brief/INSTRUKCJA_DLA_CZATU.md'
HDR = '| Blok | Ujęcie | Dołącza wynik bloku | Dziedziczy decyzje z | Status |'
SEP = '|---|---|---|---|---|'
PNG = re.compile(r'E01_SC0\d_[A-Za-z0-9_-]+?\.png')


def read(p):
    return open(p, encoding='utf-8').read()


def key(f):
    b, _, fr = f.partition(' ')
    if b.startswith('B'):
        return (0, int(b[1:]), 0)
    return (1, int(b), {'': 0, 'start': 0, 'koniec': 1}[fr])


def parse_brief():
    s = read(BRIEF)
    heads = list(re.finditer(r'^#### (~~)?Blok (\S+?)(~~)? — (.*)$', s, re.M))
    blocks = {}
    for i, m in enumerate(heads):
        if m.group(1):
            continue  # skreślone B3/B4
        bid, head = m.group(2), m.group(4)
        end = len(s)
        nxt = re.compile(r'^#{2,4} ', re.M).search(s, m.end())
        if nxt:
            end = nxt.start()
        body = s[m.end():end]
        tryb = 'TRYB KLATEK' in head
        shot = re.search(r'UJ\d-\d+(?:/\d+)?', head)
        shot = shot.group(0) if shot else ('baza laboratorium (sc. 7)' if bid == 'B1' else 'baza kuchnia (sc. 7)')
        dol = re.search(r'^\| Dołącz[^|]*\|(.*)\|\s*$', body, re.M) or re.search(r'^- \*\*Dołącz:\*\*(.*)$', body, re.M)
        wyn = re.search(r'Plik wyniku[^\n]*', body)
        end_head = re.search(r'^Prompt — klatka końcowa \((.*)\):\s*$', body, re.M)
        held_all = held_end = None
        hm = re.search(r'klatka końcowa WSTRZYMANA \(([^)]*)\)', head)
        if hm:
            held_end = hm.group(1)
        else:
            hm = re.search(r'(?:WSTRZYMANE|ON HOLD)(?: \(([^)]*)\))?', head)
            if hm:
                held_all = hm.group(1) or 'patrz nagłówek bloku'
        blocks[bid] = dict(shot=shot, tryb=tryb, dol=dol.group(1) if dol else '', wyn=wyn.group(0) if wyn else '',
                           endh=end_head.group(1) if end_head else '', held_all=held_all, held_end=held_end, head=head)
    return blocks


def frames_of(bid, b):
    return [bid + ' start', bid + ' koniec'] if b['tryb'] else [bid]


def status_label(t):
    """„WSTRZYMANY — czeka na:” tylko dla wstrzymania; ZASTĄPIONY / PRZYJĘTY / W PACZCE POPRAWEK 01 bez etykiety."""
    m = re.match(r'^czeka na:?\s*', t)
    return ('WSTRZYMANY — czeka na: ' + t[m.end():]) if m else t


def build(blocks):
    file2frame, shot2block = {}, {}
    for bid, b in blocks.items():
        shot2block[b['shot']] = bid
        for f in PNG.findall(b['wyn']):
            if f.endswith('_koniec.png'):
                file2frame[f] = bid + ' koniec'
            elif b['tryb']:
                file2frame[f] = bid + ' start'
            else:
                file2frame[f] = bid

    def resolve(text, own):
        out = set()
        for clause in text.split(';'):
            fs = PNG.findall(clause)
            if fs:
                for f in fs:
                    assert f in file2frame, ('nieznany plik', f, own)
                    out.add(file2frame[f])
                continue
            m = re.search(r'wynik bloku (B\d+|UJ\d-\d+|\d+)', clause)
            if m:
                t = m.group(1)
                t = shot2block.get(t, t)
                assert t in blocks and not blocks[t]['tryb'], ('niejednoznaczny wynik bloku', t, own)
                out.add(t)
        return out

    deps, own_held = {}, {}
    for bid, b in blocks.items():
        base = resolve(b['dol'], bid)
        fr = frames_of(bid, b)
        deps[fr[0]] = set(base)
        if b['tryb']:
            assert b['endh'], ('brak nagłówka klatki końcowej', bid)
            e = resolve(b['endh'], bid)
            assert 'te same pliki' in b['endh'], bid
            deps[fr[1]] = set(base) | e
        for f in fr:
            own_held[f] = b['held_all']
        sm = b['tryb'] and b['held_all'] and re.match(r'^start — (.*?); koniec — (.*)$', b['held_all'])
        if sm:  # nagłówek z osobnym statusem klatki startowej i końcowej
            own_held[fr[0]], own_held[fr[1]] = sm.group(1), sm.group(2)
        if b['held_end']:
            own_held[fr[1]] = b['held_end']
    clo = {}

    def closure(f, seen=()):
        if f in clo:
            return clo[f]
        assert f not in seen, ('cykl', f)
        r = set()
        for d in deps[f]:
            r |= {d} | closure(d, seen + (f,))
        clo[f] = r
        return r
    rows = []
    for f in sorted(deps, key=key):
        c = closure(f)
        if own_held[f]:
            st = status_label(own_held[f])
        else:
            hp = sorted([d for d in c if own_held[d]], key=key)
            st = ('WSTRZYMANY — dziedziczy z: ' + ', '.join(hp)) if hp else 'gotowy'
        bid = f.split(' ')[0]
        rows.append((f, blocks[bid]['shot'], ', '.join(sorted(deps[f], key=key)) or '—',
                     ', '.join(sorted(c, key=key)) or '—', st))
    return rows


def table(rows):
    return '\n'.join([HDR, SEP] + ['| %s | %s | %s | %s | %s |' % r for r in rows])


def tables_in(s):
    out = []
    for m in re.finditer(re.escape(HDR) + r'\n' + re.escape(SEP) + r'\n((?:\|.*\n?)*)', s):
        out.append([tuple(c.strip() for c in l.strip().strip('|').split('|')) for l in m.group(1).strip().split('\n')])
    return out


def zal_text(rows_by, bid, b):
    parts = []
    for f in frames_of(bid, b):
        r = rows_by[f]
        p = 'dołącza: %s; dziedziczy: %s; status: %s' % (r[2], r[3], r[4])
        parts.append((f.split(' ')[1] + ' — ' + p) if b['tryb'] else p)
    return ' / '.join(parts)


def gen():
    blocks = parse_brief()
    rows = build(blocks)
    rows_by = {r[0]: r for r in rows}
    T = table(rows)
    old = re.compile(r'\| Blok \| Ujęcie \| Dołącza wynik bloku \| Dziedziczy decyzje z \|[^\n]*\n\|[-|]+\|\n(?:\|.*\n)*')
    # brief 5.0 + Zależność rows
    s = read(BRIEF)
    i0 = s.index('### 5.0 Macierz'); i1 = s.index('### Krok 0')
    sec = s[i0:i1]
    assert len(old.findall(sec)) == 1
    sec = old.sub(lambda m: T + '\n', sec)
    s = s[:i0] + sec + s[i1:]
    for bid, b in blocks.items():
        if bid.isdigit() and 30 <= int(bid) <= 45:
            pat = re.compile(r'(#### Blok ' + bid + r' — .*?\n\| Zależność \(macierz sek\. 5\.0\) \| )([^\n]*)( \|\n)', re.S)
            m = pat.search(s); assert m, bid
            s = s[:m.start(2)] + zal_text(rows_by, bid, b) + s[m.end(2):]
    open(BRIEF, 'w', encoding='utf-8').write(s)
    # karta A0.5
    s = read(KARTA)
    i0 = s.index('### A0.5'); i1 = s.index('## 0. Co zmieniam')
    sec = s[i0:i1]
    assert len(old.findall(sec)) == 1
    sec = old.sub(lambda m: T + '\n', sec)
    open(KARTA, 'w', encoding='utf-8').write(s[:i0] + sec + s[i1:])
    # instrukcja: gotowe + wstrzymane
    ready = [r for r in rows if r[4] == 'gotowy']
    held = [r for r in rows if r[4] != 'gotowy']
    s = read(INSTR)
    marker_a = '<!-- MACIERZ-GOTOWE -->'; marker_b = '<!-- MACIERZ-WSTRZYMANE -->'
    s = re.sub(re.escape(marker_a) + r'\n(?:\|.*\n)*', marker_a + '\n' + table(ready) + '\n', s)
    s = re.sub(re.escape(marker_b) + r'\n(?:\|.*\n)*', marker_b + '\n' + table(held) + '\n', s)
    open(INSTR, 'w', encoding='utf-8').write(s)
    print('gen: %d wierszy (%d tabela A „gotowe”, %d tabela B)' % (len(rows), len(ready), len(held)))


def check():
    blocks = parse_brief()
    rows = build(blocks)
    ref = set(rows)
    total = 0

    def cmp(name, got):
        nonlocal total
        got = set(got)
        miss, extra = ref - got, got - ref
        n = len(miss) + len(extra)
        total += n
        print('%-44s wierszy %3d  brak %d  nadmiar %d' % (name, len(got), len(miss), len(extra)))
        for r in sorted(miss, key=lambda r: key(r[0]))[:5]:
            print('   - brak   ', r)
        for r in sorted(extra, key=lambda r: key(r[0]))[:5]:
            print('   - nadmiar', r)
    s = read(BRIEF)
    sec = s[s.index('### 5.0 Macierz'):s.index('### Krok 0')]
    t = tables_in(sec); assert len(t) == 1
    cmp('1. brief sek. 5.0', t[0])
    s = read(KARTA)
    sec = s[s.index('### A0.5'):s.index('## 0. Co zmieniam')]
    t = tables_in(sec); assert len(t) == 1
    cmp('2. karta A0.5', t[0])
    s = read(INSTR)
    t = tables_in(s); assert len(t) == 2, len(t)
    cmp('3. instrukcja (gotowe + wstrzymane)', t[0] + t[1])
    bad = [r for r in t[0] if r[4] != 'gotowy'] + [r for r in t[1] if r[4] == 'gotowy']
    print('   instrukcja: wstrzymane w tabeli „gotowe” albo odwrotnie:', len(bad)); total += len(bad)
    # 4. nagłówki bloków: status w nagłówku + wiersz Zależność (sc8)
    rows_by = {r[0]: r for r in rows}
    s = read(BRIEF)
    hd = 0
    for bid, b in blocks.items():
        for f in frames_of(bid, b):
            head_held = bool(b['held_all']) or (f.endswith('koniec') and bool(b['held_end']))
            if head_held != (rows_by[f][4] != 'gotowy'):
                hd += 1; print('   - nagłówek bloku %s: status w nagłówku %s, macierz %s' % (f, head_held, rows_by[f][4]))
        if bid.isdigit() and 30 <= int(bid) <= 45:
            m = re.search(r'#### Blok ' + bid + r' — .*?\n\| Zależność \(macierz sek\. 5\.0\) \| ([^\n]*) \|\n', s, re.S)
            if m.group(1) != zal_text(rows_by, bid, b):
                hd += 1; print('   - wiersz Zależność bloku', bid, 'niezgodny')
    print('%-44s bloków %3d  rozbieżności %d' % ('4. nagłówki bloków (status + Zależność)', len(blocks), hd))
    total += hd
    print('DIFF RAZEM =', total)
    print('statusy: gotowy %d, tabela B %d (w tym WSTRZYMANY %d, dziedziczony %d)' % (
        sum(r[4] == 'gotowy' for r in rows), sum(r[4] != 'gotowy' for r in rows),
        sum(r[4].startswith('WSTRZYMANY') for r in rows), sum('dziedziczy z' in r[4] for r in rows)))
    for r in rows:
        if r[0] in ('1', '18', '37 start', '37 koniec', '42 start', '42 koniec') or r[4] != 'gotowy':
            print('  ', ' | '.join(r))
    return total


if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        gen()
    else:
        sys.exit(1 if check() else 0)
