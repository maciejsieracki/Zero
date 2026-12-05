#!/usr/bin/env python3
"""Inwentarz audio E01 (ECHO-104): dopasowuje 150 kwestii z docs/produkcja/audio/E01_elevenlabs_kwestie.txt do nagran
z media/elevenlabs_historia (indeks.json) po tekscie; mierzy dlugosc mowy (ffprobe) i zapisuje
docs/produkcja/audio/E01_inwentarz_audio.md + .json."""
import json, re, subprocess, difflib, os, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = open(os.path.join(R, 'docs/produkcja/audio/E01_elevenlabs_kwestie.txt'), encoding='utf-8').read()
def norm(s):
    s = re.sub(r'\[[^\]]*\]', ' ', s or '')
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()
lines = []
for b in re.split(r'\n(?=ID: E01-)', T):
    m = re.match(r'ID: (E01-\S+)', b)
    if not m: continue
    txt = re.search(r'TEKST DOSŁOWNY PL[^\n]*\n(.*?)\n(?:TEKST DO WKLEJENIA|DYDASKALIA)', b, re.S)
    pos = re.search(r'POSTAĆ: (.*)', b)
    sc = re.search(r'SCENA: (.*)', b)
    cz = re.search(r'^CZAS DOCELOWY \(ms\): (\d+)', b, re.M)
    ok = re.search(r'okno w sekwencji \(ms\): (\d+)-(\d+)', b)
    lines.append({'id': m.group(1), 'scena': sc.group(1).split(' (')[0] if sc else '', 'postac': pos.group(1).strip() if pos else '',
                  'tekst': txt.group(1).strip() if txt else '', 'cel_ms': int(cz.group(1)) if cz else None,
                  'okno_ms': [int(ok.group(1)), int(ok.group(2))] if ok else None})
H = json.load(open(os.path.join(R, 'media/elevenlabs_historia/indeks.json')))
hist = []
for h in H:
    t = ' '.join(d.get('text', '') for d in (h.get('dialogue') or [])) or (h.get('text') or '')
    f = os.path.join(R, 'media/elevenlabs_historia', h['plik'])
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                               capture_output=True, text=True).stdout or 0)
    hist.append({'plik': h['plik'], 'n': norm(t), 'tekst': t, 'ms': round(dur * 1000)})
for L in lines:
    n = norm(L['tekst']); best = None
    for h in hist:
        r = difflib.SequenceMatcher(None, n, h['n']).ratio()
        if n and n in h['n']: r = max(r, 0.95 if len(n) > 8 else r)
        if not best or r > best[0]: best = (r, h)
    L['dopasowanie'] = round(best[0], 2)
    L['plik'] = best[1]['plik'] if best[0] >= 0.8 else None
    L['plik_ms'] = best[1]['ms'] if L['plik'] else None
    L['plik_wiele_kwestii'] = bool(L['plik'] and len(best[1]['n']) > len(n) * 1.6)
json.dump(lines, open(os.path.join(R, 'docs/produkcja/audio/E01_inwentarz_audio.json'), 'w'), indent=1, ensure_ascii=False)
from collections import OrderedDict
g = OrderedDict()
for L in lines: g.setdefault(L['scena'], []).append(L)
out = ['# E01 — inwentarz audio (kwestie vs nagrania ElevenLabs)', '',
       'Źródło kwestii: `docs/produkcja/audio/E01_elevenlabs_kwestie.txt` (150). Nagrania: `media/elevenlabs_historia/` (104). '
       'Dopasowanie po tekście (≥0,80). „Wiele” = plik zawiera więcej niż tę jedną kwestię (dialog w jednym pliku — trzeba pociąć). '
       'Wygenerowano skryptem `narzedzia/inwentarz_audio_E01.py`.', '',
       '| Sekwencja | Kwestii | Z nagraniem | Brak | Suma celu (s) | Suma nagrań (s) |', '|---|---|---|---|---|---|']
for s, ls in g.items():
    have = [l for l in ls if l['plik']]
    out.append(f"| {s} | {len(ls)} | {len(have)} | {len(ls)-len(have)} | {sum(l['cel_ms'] or 0 for l in ls)/1000:.1f} | "
               f"{sum(l['plik_ms'] or 0 for l in have if not l['plik_wiele_kwestii'])/1000:.1f} |")
tot = sum(1 for l in lines if l['plik'])
out += ['', f'**Razem: {len(lines)} kwestii, z nagraniem {tot}, brak {len(lines)-tot}.**', '', '## Szczegóły', '',
        '| ID | Postać | Tekst | Cel ms | Plik | Plik ms | Uwagi |', '|---|---|---|---|---|---|---|']
for L in lines:
    out.append(f"| {L['id']} | {L['postac']} | {L['tekst'][:70].replace('|','/')} | {L['cel_ms'] or ''} | {L['plik'] or '**BRAK**'} | "
               f"{L['plik_ms'] or ''} | {'wiele kwestii w pliku' if L['plik_wiele_kwestii'] else ''} |")
open(os.path.join(R, 'docs/produkcja/audio/E01_inwentarz_audio.md'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out[:30]))
