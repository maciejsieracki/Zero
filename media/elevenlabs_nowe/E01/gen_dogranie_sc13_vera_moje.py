#!/usr/bin/env python3
"""Scena 13 (UJ15-12), E01-P4-001 VERA „To bylo moje.” (ECHO-359). Glos, model, ustawienia i kontekst
jak w media/elevenlabs_nowe/spec_tts_E01_brakujace.json (POST /v1/text-to-speech/{voice}, eleven_v4, pl,
stability 0.5 / similarity 0.75, mp3_44100_128). Klucz wstrzykuje proxy (tu tylko wartosc zastepcza).
Uzycie: python3 -I media/elevenlabs_nowe/E01/gen_dogranie_sc13_vera_moje.py tts <nr_proby> [znacznik]
Limit: 3 proby, ok. 60 kredytow na probe.
"""
import json, sys, time, os, urllib.request
B = 'https://api.elevenlabs.io'; KEY = 'proxy-injected'
D = 'media/elevenlabs_nowe/E01/'
SPEC = 'media/elevenlabs_nowe/spec_tts_E01_brakujace.json'
LOG = D + 'E01-P4-001_v2_koszt_log.json'

def req(path, body=None):
    h = {'xi-api-key': KEY}
    if body is not None:
        body = json.dumps(body).encode(); h['Content-Type'] = 'application/json'
    r = urllib.request.Request(B + path, data=body, headers=h, method='POST' if body else 'GET')
    with urllib.request.urlopen(r, timeout=180) as f:
        return f.read(), {k.lower(): v for k, v in f.headers.items()}

def used():
    try: return json.loads(req('/v1/user/subscription')[0])['character_count']
    except Exception: return None

n = int(sys.argv[2]); marker = sys.argv[3] if len(sys.argv) > 3 else None
s = {l['id']: l for l in json.load(open(SPEC))['lines']}['E01-P4-001']
text = s['text'] if marker is None else f'[{marker}] To było moje.'
out = D + f'E01-P4-001_v2_proba{n}.mp3'
assert not os.path.exists(out), out
body = {'text': text, 'model_id': 'eleven_v4', 'language_code': 'pl',
        'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75},
        'previous_text': s['previous_text'][:300], 'next_text': s['next_text'][:300]}
u0 = used()
audio, hd = req(f"/v1/text-to-speech/{s['voice_id']}?output_format=mp3_44100_128", body)
open(out, 'wb').write(audio); time.sleep(4); u1 = used()
log = json.load(open(LOG)) if os.path.exists(LOG) else []
log.append(dict(proba=n, plik=os.path.basename(out), tekst=text, znaki=len(text), voice_id=s['voice_id'],
                licznik_przed=u0, licznik_po=u1, koszt_naglowek=hd.get('character-cost'), request_id=hd.get('request-id')))
json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1)
print(out, 'naglowek', hd.get('character-cost'), 'licznik', u0, u1)
