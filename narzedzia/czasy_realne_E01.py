#!/usr/bin/env python3
"""ECHO-104: realne czasy mowy wszystkich kwestii E01 (pomiar ffmpeg silencedetect, -40 dB, 0,15 s).
Dla kazdej kwestii: plik nagrania, dlugosc pliku, poczatek i koniec mowy w pliku (okno ust), mowa netto,
cel ze scenariusza i roznica. Wynik: docs/produkcja/audio/E01_czasy_realne.md i .json.
Uzycie: python3 narzedzia/czasy_realne_E01.py"""
import json, os, re, subprocess, collections
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INV = json.load(open(os.path.join(R, 'docs/produkcja/audio/E01_inwentarz_audio.json')))


def measure(path):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'silencedetect=noise=-40dB:d=0.15', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]))
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    a = ends[0] if starts and starts[0] < 0.05 and ends else 0.0
    b = starts[-1] if starts and (len(ends) < len(starts) or ends[-1] >= dur - 0.05) else dur
    if b <= a:
        b = dur
    return dur, a, b


rows = []
for L in INV:
    p = None
    nowy = os.path.join(R, 'media/elevenlabs_nowe/E01', L['id'] + '.mp3')
    if os.path.exists(nowy):
        p, zr = nowy, 'nowe (ECHO-104)'
    elif L['plik']:
        p, zr = os.path.join(R, 'media/elevenlabs_historia', L['plik']), 'historia wlasciciela'
    r = dict(id=L['id'], scena=L['scena'], postac=L['postac'], tekst=L['tekst'], cel_ms=L['cel_ms'], zrodlo=None,
             plik=None, plik_s=None, mowa_od_s=None, mowa_do_s=None, mowa_netto_s=None, roznica_s=None,
             wiele_kwestii=L.get('plik_wiele_kwestii'))
    if p:
        d, a, b = measure(p)
        r.update(zrodlo=zr, plik=os.path.relpath(p, R), plik_s=round(d, 2), mowa_od_s=round(a, 2), mowa_do_s=round(b, 2),
                 mowa_netto_s=round(b - a, 2), roznica_s=round(b - a - L['cel_ms'] / 1000, 2))
    rows.append(r)

json.dump(rows, open(os.path.join(R, 'docs/produkcja/audio/E01_czasy_realne.json'), 'w'), indent=1, ensure_ascii=False)
sc = collections.OrderedDict()
for r in rows:
    sc.setdefault(r['scena'], []).append(r)
o = ['# E01 — realne czasy mowy wszystkich kwestii (ECHO-104)', '',
     'Pomiar: `python3 narzedzia/czasy_realne_E01.py` (ffmpeg silencedetect -40 dB / 0,15 s). **Okno ust w pliku** = od-do '
     'mowy liczone od początku pliku MP3; przy układaniu ujęcia dodaj moment wejścia pliku na osi ujęcia (pre-roll 1 s, §12). '
     'Kwestie oznaczone „wiele” leżą w jednym pliku z innymi (nagranie dialogu) — okno dotyczy całego pliku.', '',
     '## Podsumowanie scen', '', '| Scena | Kwestie | Z nagraniem | Cel mowy (s) | Realna mowa netto (s) | Różnica (s) |', '|---|---|---|---|---|---|']
for s, rs in sc.items():
    c = sum(x['cel_ms'] for x in rs) / 1000
    m = [x for x in rs if x['mowa_netto_s'] is not None and not x['wiele_kwestii']]
    n = sum(x['mowa_netto_s'] for x in m)
    cm = sum(x['cel_ms'] for x in m) / 1000
    o.append(f"| {s} | {len(rs)} | {sum(1 for x in rs if x['plik'])} | {c:.1f} | {n:.1f} (z {len(m)} pojedynczych) | {n - cm:+.1f} |")
for s, rs in sc.items():
    o += ['', f'## {s}', '', '| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |',
          '|---|---|---|---|---|---|---|---|---|']
    for x in rs:
        t = x['tekst'][:60].replace('|', '/')
        if x['plik']:
            o.append(f"| {x['id']} | {x['postac']} | {t} | {x['cel_ms']/1000:.1f} | {x['plik_s']:.2f} | {x['mowa_od_s']:.2f}–{x['mowa_do_s']:.2f}"
                     f" | {x['mowa_netto_s']:.2f} | {x['roznica_s']:+.2f}{' (wiele)' if x['wiele_kwestii'] else ''} | {x['zrodlo']} |")
        else:
            o.append(f"| {x['id']} | {x['postac']} | {t} | {x['cel_ms']/1000:.1f} | BRAK | | | | |")
open(os.path.join(R, 'docs/produkcja/audio/E01_czasy_realne.md'), 'w').write('\n'.join(o) + '\n')
print('kwestii', len(rows), '| z plikiem', sum(1 for r in rows if r['plik']))
