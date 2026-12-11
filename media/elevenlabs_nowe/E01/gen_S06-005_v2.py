#!/usr/bin/env python3
"""ECHO-322 krok 1: nowe nagranie 'Co?' Tomka (E01-S06-005_v2). Ten sam glos, model i ustawienia co 'Co?' w scenie 3
(E01-S02-007: eleven_v4, stability 0.5, tekst z tagiem emocji). Klucz wstrzykuje proxy."""
import json, os, sys, time, urllib.request
B = 'https://api.elevenlabs.io'
VOICE = 'Felxk19qinu917ocW9Ma'
OUT = 'media/elevenlabs_nowe/E01/E01-S06-005_v2.mp3'
LOG = 'media/elevenlabs_nowe/E01/E01-S06-005_v2_koszt_log.json'
body = {'text': '[puzzled, genuinely confused] Co?', 'model_id': 'eleven_v4', 'language_code': 'pl',
        'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75},
        'previous_text': 'Rozumiem. Przekażę dalej.', 'next_text': 'Ares IV milczy od czterdziestu ośmiu godzin.'}
if os.path.exists(OUT): sys.exit('STOP: plik istnieje')
if '--generuj' not in sys.argv:
    print('dry-run', json.dumps(body, ensure_ascii=False)); sys.exit(0)
r = urllib.request.Request(f'{B}/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128', data=json.dumps(body).encode(),
                           headers={'xi-api-key': 'proxy-injected', 'Content-Type': 'application/json'}, method='POST')
with urllib.request.urlopen(r, timeout=180) as f:
    audio = f.read(); hd = {k.lower(): v for k, v in f.headers.items()}
open(OUT, 'wb').write(audio)
json.dump({'plik': os.path.basename(OUT), 'voice_id': VOICE, 'tekst': body['text'], 'znaki': len(body['text']),
           'koszt_naglowek': hd.get('character-cost'), 'request_id': hd.get('request-id')}, open(LOG, 'w'), indent=1, ensure_ascii=False)
print(len(audio), hd.get('character-cost'))
