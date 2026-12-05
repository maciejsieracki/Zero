#!/usr/bin/env python3
"""ECHO-104: dopasowanie dlugosci ujec i okien ust do REALNEGO audio (E01, sekwencje od P1 do S14).
Zrodla: plan ujec docs/produkcja/ujecia/UJnn_*.md (tabela 3A: id, czas od-do, dl.; tabela czasow kwestii: ujecie,
start mowy), przypisanie kwestia -> wiersz UJ z docs/produkcja/audio/E01_elevenlabs_instrukcja.md (kolumna "Zrodlo ms",
"UJnn w.N" = numer linii pliku UJ), realne czasy z docs/produkcja/audio/E01_czasy_realne.json.
Regula (INSTRUKCJA_unikanie_bledow §12): ujecie z mowa ma pre-roll 1 s przed pierwsza kwestia (ciety w montazu)
i min. 0,5 s ogona po ostatniej. Roznica (mowa realna - plan) przesuwa kolejne kwestie w tym samym ujeciu i wydluza
ujecie; ujecia bez mowy bez zmian. Dlugosc do generowania = ceil(pre-roll + dlugosc), min 4 s (Seedance).
Scena 1 i Scena 2 sa juz dopasowane osobno (v17 i KARTY_UJEC_sceny_2.md) - pominiete.
Wynik: docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md i .json."""
import json, os, re, math, collections
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UJD = os.path.join(R, 'docs/produkcja/ujecia')
REAL = {r['id']: r for r in json.load(open(os.path.join(R, 'docs/produkcja/audio/E01_czasy_realne.json')))}
INS = open(os.path.join(R, 'docs/produkcja/audio/E01_elevenlabs_instrukcja.md'), encoding='utf-8').read().split('\n')
files = {re.match(r'UJ(\d+)', f).group(1): os.path.join(UJD, f) for f in os.listdir(UJD) if f.startswith('UJ')}
cache = {}


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def num(s):
    m = re.search(r'-?\d+(?:[.,]\d+)?', s or '')
    return float(m.group(0).replace(',', '.')) if m else None


def uj(nn):
    if nn not in cache:
        L = open(files[nn], encoding='utf-8').read().split('\n')
        shots = collections.OrderedDict()
        hdr = None
        for ln in L:
            if ln.startswith('| id ') and 'od-do' in ln and any(x.startswith('dl') for x in cells(ln)):
                hdr = cells(ln); continue
            if hdr and re.match(r'\| UJ\d+-\d+\w* \|', ln):
                c = cells(ln)
                od = c[hdr.index(next(h for h in hdr if 'od-do' in h))]
                m = re.match(r'\s*([\d.,]+)\s*[-–]\s*([\d.,]+)', od)
                dl = num(c[hdr.index(next(h for h in hdr if h.startswith('dl')))])
                if m and c[0] not in shots:
                    shots[c[0]] = dict(id=c[0], od=num(m.group(1)), do=num(m.group(2)), dl=dl)
            elif hdr and not ln.startswith('|'):
                if shots:
                    hdr = None
        cache[nn] = (L, shots)
    return cache[nn]


def row(nn, w):
    L, _ = uj(nn)
    i = w - 1
    h = i
    while h > 0 and not (L[h].startswith('|') and not L[h - 1].startswith('|')):
        h -= 1
    H, C = cells(L[h]), cells(L[i])
    def g(*keys):
        for k in keys:
            for j, x in enumerate(H):
                if x.lower().startswith(k) and j < len(C):
                    return C[j]
        return None
    sh = re.findall(r'UJ\d+-\d+\w*', g('ujecie') or '')
    st = g('start', 'wejscie', 'poczatek okna', 'okno')
    return sh, num(st), None


plan = []
for ln in INS:
    m = re.match(r'\| (E01-\S+) \| ([^|]+) \|[^|]*\|[^|]*\| (\d+) \| UJ(\d+) w\.(\d+)(?:-(\d+))? \|', ln)
    if not m:
        continue
    lid, post, ms, nn, w1, w2 = m.groups()
    if lid.startswith(('E01-S01', 'E01-S02')):
        continue
    sh1, st, _ = row(nn, int(w1))
    sh2, _, _ = row(nn, int(w2 or w1))
    plan.append(dict(id=lid, postac=post.strip(), uj=nn, ujecie=(sh2 or sh1)[-1] if (sh2 or sh1) else None,
                     ujecia=sorted(set(sh1 + sh2)), start=st, cel=int(ms) / 1000, real=REAL[lid]['mowa_netto_s'],
                     okno_pliku=(REAL[lid]['mowa_od_s'], REAL[lid]['mowa_do_s']), plik=REAL[lid]['plik']))

out, md = [], ['# E01 — długości ujęć i okna ust dopasowane do realnego audio (ECHO-104)', '',
               'Generuje `python3 narzedzia/dopasuj_ujecia_do_audio_E01.py`. Plan: `docs/produkcja/ujecia/UJnn`; audio: '
               '`docs/produkcja/audio/E01_czasy_realne.md`. **Okno ust** liczone od początku klipu DO GENEROWANIA '
               '(z pre-rollem 1 s, §12) — to wartości do wpisania w prompt („mouth moves only between X and Y s”). '
               'Wejście pliku MP3 na oś klipu = początek okna ust minus „mowa od” z pliku (E01_czasy_realne.md). Ujęć nie skracam, gdy '
               'kwestia jest krótsza od planu (zostaje cisza z zamkniętymi ustami). Kwestia „ciąg dalej” kończy się w następnym ujęciu. Sceny 1 i 2: już dopasowane '
               '(SCENA1 v17, KARTY_UJEC_sceny_2.md).', '']
summary = []
for nn in sorted({p['uj'] for p in plan}):
    L, shots = uj(nn)
    lines = [p for p in plan if p['uj'] == nn]
    name = os.path.basename(files[nn])[:-3]
    rows_md, total_old, total_new = [], 0, 0
    seg = collections.defaultdict(list)  # ujecie -> [(p, a_plan, dl_plan_seg, dl_real_seg, koniec_kwestii)]
    order = list(shots)
    for p in lines:
        real = p['cel'] if REAL[p['id']]['wiele_kwestii'] else p['real']
        p['wspolny'] = bool(REAL[p['id']]['wiele_kwestii'])
        st = p['start']
        span = [k for k in order if st is not None and shots[k]['od'] < st + p['cel'] and shots[k]['do'] > st] if st is not None else []
        if not span or (p['ujecie'] in shots and p['ujecie'] not in span and len(span) == 1):
            span = [k for k in p['ujecia'] if k in shots] or [p['ujecie']]
            st = shots[span[0]]['od'] if st is None or not (shots[span[0]]['od'] <= st <= shots[span[0]]['do']) else st
        used = 0.0
        for i, k in enumerate(span):
            S = shots[k]
            a0 = max(st - S['od'], 0.0)
            plan_len = min(st + p['cel'], S['do']) - max(st, S['od'])
            last = i == len(span) - 1
            real_len = (real - used) if last else plan_len
            used += real_len
            seg[k].append((p, a0, max(plan_len, 0.0), max(real_len, 0.0), last))
    for s in shots.values():
        dl = s['dl'] if s['dl'] is not None else (s['do'] - s['od'])
        total_old += dl
        shift, okna = 0.0, []
        for p, a0, pl, rl, last in sorted(seg.get(s['id'], []), key=lambda x: x[1]):
            a = a0 + shift
            okna.append((p, a, a + rl, last))
            shift += rl - pl
        pre = 1.0 if okna else 0.0
        new = dl
        if okna:
            new = max(dl + max(shift, 0.0), okna[-1][2] + (0.5 if okna[-1][3] else 0.0))
        gen = max(4, math.ceil(pre + new - 1e-6))
        total_new += new
        o = dict(sekwencja=name, ujecie=s['id'], dl_plan=dl, dl_nowa=round(new, 2), pre_roll=pre, dl_generowania=gen,
                 okna=[dict(kwestia=p['id'], postac=p['postac'], od=round(pre + a, 2), do=round(pre + b, 2),
                            plik_wspolny=p['wspolny'], kwestia_trwa_dalej=not last, plik=p['plik']) for p, a, b, last in okna])
        out.append(o)
        ok = '; '.join(f"{w['postac']} {w['kwestia'][4:]} {w['od']:.2f}–{w['do']:.2f}" + (' (ciąg dalej)' if w['kwestia_trwa_dalej'] else '')
                       + (' (plik wspólny: okno z planu)' if w['plik_wspolny'] else '') for w in o['okna']) or '—'
        rows_md.append(f"| {s['id']} | {dl:g} | {new:.1f} | {new - dl:+.1f} | {gen} | {ok} |")
    summary.append((name, total_old, total_new, len(lines)))
    md += [f'## {name}', '', f'Suma ujęć: plan {total_old:.0f} s → po audio {total_new:.1f} s ({total_new - total_old:+.1f} s).', '',
           '| Ujęcie | Plan (s) | Po audio (s) | Zmiana | Generować (s, z pre-rollem) | Okna ust w klipie (s) |',
           '|---|---|---|---|---|---|'] + rows_md + ['']
miss = [p['id'] for p in plan if not any(p['ujecie'] == o['ujecie'] for o in out)]
md[7:7] = ['## Podsumowanie', '', '| Sekwencja | Kwestie | Plan (s) | Po audio (s) | Zmiana |', '|---|---|---|---|---|'] + \
          [f'| {n} | {k} | {a:.0f} | {b:.1f} | {b - a:+.1f} |' for n, a, b, k in summary] + \
          ['', f'Kwestie bez ujęcia w tabeli 3A (do ręcznego przypisania): {", ".join(miss) or "brak"}.', '']
json.dump(out, open(os.path.join(R, 'docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.json'), 'w'), indent=1, ensure_ascii=False)
open(os.path.join(R, 'docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md'), 'w').write('\n'.join(md) + '\n')
print('kwestii', len(plan), '| ujec', len(out), '| bez ujecia', miss)
for n, a, b, k in summary:
    print(f'{n:28s} {k:3d} kw  {a:5.0f} -> {b:6.1f}')
