#!/usr/bin/env python3
"""Spec TTS dla brakujacych kwestii E01 (ECHO-104): glosy jak w nagraniach wlasciciela (dominujacy glos postaci
w media/elevenlabs_historia/indeks.json); tekst z pola TEKST DO WKLEJENIA (pierwszy wariant, PL);
kontekst previous/next. Postacie bez glosu (role epizodyczne) pomijane - wybor glosu nalezy do wlasciciela."""
import json, re, os, collections
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = open(os.path.join(R, 'docs/produkcja/audio/E01_elevenlabs_kwestie.txt'), encoding='utf-8').read()
INV = {l['id']: l for l in json.load(open(os.path.join(R, 'docs/produkcja/audio/E01_inwentarz_audio.json')))}
H = json.load(open(os.path.join(R, 'media/elevenlabs_historia/indeks.json')))
byfile = {h['plik']: h for h in H}
vc = collections.defaultdict(collections.Counter)
for l in INV.values():
    if l['plik']:
        for d in byfile[l['plik']].get('dialogue') or []:
            vc[l['postac']][(d['voice_id'], d['voice_name'])] += 1
VOICE = {k: v.most_common(1)[0][0] for k, v in vc.items()}
VN = {v['name']: v['voice_id'] for v in json.load(open('/tmp/claude-0/voices.json'))['voices']}
# Role epizodyczne: glosy z konta wlasciciela, przypisanie ECHO-104 (polecenie: "zlec konkretnie, ktora ma wybrac")
for postac, nazwa in {'DYŻURNA': 'Ania', 'LEKARZ Z BERLINA': 'Liam - Warm & Articulate',
                      'EPIDEMIOLOG': 'Aleksandra AGK - Calm & Warm', 'AUTOMAT': 'Melania PL - Warm, clear & professional',
                      'BEATA': 'Melania PL - Warm, clear & professional', 'PREMIER': 'Warsaw Raw - Polish Narrator',
                      'RZECZNIK WHO': 'Aleksandra AGK - Calm & Warm'}.items():
    VOICE.setdefault(postac, (VN[nazwa], nazwa))
blocks = {}
for b in re.split(r'\n(?=ID: E01-)', T):
    m = re.match(r'ID: (E01-\S+)', b)
    if m:
        t = re.search(r'TEKST DO WKLEJENIA[^\n]*\n(.*?)\n(?:USTAWIENIA|  -|WARIANT)', b, re.S)
        blocks[m.group(1)] = t.group(1).strip().split('\n')[0] if t else None
ids = list(INV)
lines, skipped = [], collections.Counter()
for i, lid in enumerate(ids):
    L = INV[lid]
    if L['plik']:
        continue
    v = VOICE.get(L['postac'])
    if not v or not blocks.get(lid):
        skipped[L['postac']] += 1
        continue
    mj = re.match(r'^(PL|NO|EN)[^:]{0,20}:\s*', blocks[lid])
    lang = {'PL': 'pl', 'NO': 'no', 'EN': 'en'}[mj.group(1)] if mj else 'pl'
    txt = blocks[lid][mj.end():] if mj else blocks[lid]
    e = {'id': lid, 'voice_id': v[0], 'text': txt, 'model': 'eleven_v4', 'settings': {'stability': 0.5, 'similarity_boost': 0.75},
         'language_code': lang, 'scene': L['scena'], 'comment': f"{L['postac']} / {v[1]} / cel {L['cel_ms']} ms"}
    if i > 0: e['previous_text'] = INV[ids[i-1]]['tekst'][:300]
    if i + 1 < len(ids): e['next_text'] = INV[ids[i+1]]['tekst'][:300]
    lines.append(e)
json.dump({'version': 1, 'project': 'ZERO', 'comment': 'E01 brakujace kwestie (ECHO-104)', 'lines': lines},
          open(os.path.join(R, 'media/elevenlabs_nowe/spec_tts_E01_brakujace.json'), 'w'), indent=1, ensure_ascii=False)
print('kwestii:', len(lines), '| pominiete (brak glosu):', dict(skipped))
print({k: v[1] for k, v in VOICE.items()})
