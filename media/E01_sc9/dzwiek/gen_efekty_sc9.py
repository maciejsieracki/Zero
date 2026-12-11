#!/usr/bin/env python3
"""Sc. 9: 4 efekty ElevenLabs sound-generation (po jednym wywolaniu, bez wariantow). Limit twardy 80 kredytow.
Klucz: naglowek xi-api-key z wartoscia zastepcza (prawdziwy wstrzykuje proxy). Istniejacy plik = odmowa.
Uzycie (z korzenia): python3 -I media/E01_sc9/dzwiek/gen_efekty_sc9.py"""
import json, os, sys, time, urllib.request
B = 'https://api.elevenlabs.io'; HD = {'xi-api-key': 'proxy-injected'}
D = 'media/E01_sc9/dzwiek/'; LOG = D + 'efekty_sc9_koszt_log.json'; LIMIT = 80
EF = [('S9_klik_touchpada_v1', 1.0, 'One single very quiet click of a laptop touchpad in a quiet room. No voices, no music.'),
      ('S9_oddech_cichy_v1', 2.0, 'Very quiet slow breath of an adult woman, through the nose, close, subtle. No voices, no music.'),
      ('S9_telefon_z_blatu_v1', 1.5, 'A smartphone lifted off a wooden desk, soft small scrape. No voices, no music.'),
      ('S9_wdech_ledwo_v1', 1.0, 'One faint inhale of an adult woman, barely audible. No voices, no music.')]
def req(path, body=None):
    r = urllib.request.Request(B + path, data=None if body is None else json.dumps(body).encode(),
                               headers={**HD, **({'Content-Type': 'application/json'} if body else {})})
    with urllib.request.urlopen(r, timeout=180) as f: return f.read(), dict(f.headers)
def used(): return json.loads(req('/v1/user/subscription')[0])['character_count']
if any(os.path.exists(D + n + '.mp3') for n, _, _ in EF): sys.exit('plik istnieje - odmowa (bez nadpisywania)')
if sum(int(s * 11) for _, s, _ in EF) > LIMIT: sys.exit('szacunek > limit')
log = {'limit_kredytow': LIMIT, 'stawka_szacunek_kr_s': 11, 'pozycje': []}; u_start = used(); u0 = u_start
for n, s, p in EF:
    a, h = req('/v1/sound-generation?output_format=mp3_44100_192', {'text': p, 'duration_seconds': s, 'prompt_influence': 0.5})
    open(D + n + '.mp3', 'wb').write(a); time.sleep(3); u1 = used()
    log['pozycje'].append({'plik': n + '.mp3', 'prompt': p, 'duration_seconds': s, 'prompt_influence': 0.5,
                           'endpoint': 'sound-generation', 'licznik_przed': u0, 'licznik_po': u1, 'kredyty_licznik': u1 - u0,
                           'naglowek_koszt': h.get('character-cost') or h.get('Character-Cost')})
    print(n, u1 - u0, flush=True); u0 = u1
    if u0 - u_start > LIMIT: print('STOP: limit'); break
log['kredyty_razem'] = u0 - u_start
json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1); print('razem', u0 - u_start)
