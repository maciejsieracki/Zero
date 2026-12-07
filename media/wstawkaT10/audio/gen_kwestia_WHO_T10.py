#!/usr/bin/env python3
"""ECHO-189 (ZERO-E01-T10-WIDEO-010 runda 3): ponowne nagranie kwestii prezenterki z "WHO" (F5 "Rzecznik WHO zapewnil...")
tym samym glosem, modelem i ustawieniami co take 104 (indeks historii: Flows, text-to-dialogue, model eleven_v4,
glos ITNQJp1lNjWbRXyrydj4 "Melania PL", stability 0.5, ten sam tag tonu), z zapisem fonetycznym WHO.
Twardy limit 1500 kredytow LACZNIE (licznik konta character_count przed/po). Klucz: naglowek xi-api-key (proxy podmienia).
Uzycie: python3 -I media/wstawkaT10/audio/gen_kwestia_WHO_T10.py <nr_proby> "<zapis WHO>"  -> WHO_T10_probaN.mp3 + log"""
import json, os, sys, time, urllib.request
B = 'https://api.elevenlabs.io'; H = {'xi-api-key': os.environ.get('ELEVENLABS_API_KEY', 'proxy-injected')}
D = 'media/wstawkaT10/audio/'; LOG = D + 'WHO_T10_koszt_log.json'; LIMIT = 1500
TAG = '[professional, steady, composed news anchor tone, concern held under control] '
def req(path, body=None):
    r = urllib.request.Request(B + path, data=None if body is None else json.dumps(body).encode(),
                               headers={**H, **({'Content-Type': 'application/json'} if body else {})})
    with urllib.request.urlopen(r, timeout=180) as f: return f.read()
def used(): return json.loads(req('/v1/user/subscription'))['character_count']
n, who = sys.argv[1], sys.argv[2]
text = TAG + f'Rzecznik {who} zapewnił, że sytuacja jest monitorowana i nie ma podstaw do niepokoju.'
log = json.load(open(LOG)) if os.path.exists(LOG) else {'limit_kredytow': LIMIT, 'proby': []}
spent = sum(p['kredyty'] for p in log['proby'])
if spent + len(text) > LIMIT: print('STOP: limit kredytow'); sys.exit(3)
u0 = used()
audio = req('/v1/text-to-dialogue?output_format=mp3_44100_128', {'inputs': [{'text': text, 'voice_id': 'ITNQJp1lNjWbRXyrydj4'}],
            'model_id': 'eleven_v4', 'settings': {'stability': 0.5}})
out = D + f'WHO_T10_proba{n}.mp3'; open(out, 'wb').write(audio)
time.sleep(2); u1 = used()
log['proby'].append(dict(proba=int(n), plik=os.path.basename(out), tekst=text, zapis_WHO=who, kredyty=u1 - u0, znaki=len(text),
                         licznik_przed=u0, licznik_po=u1, glos='ITNQJp1lNjWbRXyrydj4', model='eleven_v4', stability=0.5, endpoint='text-to-dialogue'))
log['razem_kredytow'] = sum(p['kredyty'] for p in log['proby'])
json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1)
print(out, 'kredyty', u1 - u0, 'razem', log['razem_kredytow'])
