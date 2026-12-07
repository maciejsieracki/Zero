#!/usr/bin/env python3
"""ECHO-190/191 (Q32 A): do 3 propozycji dzingla serwisu informacyjnego T-10 ("typowo telewizyjny, pppp pppp") - ElevenLabs
Sound Effects (POST /v1/sound-generation, 4 s). Przeglad biblioteki (ECHO-179) nic rytmicznego nie dal (dzingle T-10 v1 i T-7 v1:
miekkie akordy/pluck, S6_jingle_newsowy: brak wyraznych uderzen). Limit twardy 500 kredytow lacznie: przed kazdym wywolaniem
suma zapisana + szacunek 100 kr. musi byc <= 500. Klucz xi-api-key (proxy podmienia).
Uzycie: python3 -I media/wstawkaT10/audio/gen_dzingiel_T10_v2.py a|b|c"""
import json, os, sys, time, urllib.request
B = 'https://api.elevenlabs.io'; H = {'xi-api-key': os.environ.get('ELEVENLABS_API_KEY', 'proxy-injected')}
D = 'media/muzyka/E01/'; LOG = 'media/wstawkaT10/audio/dzingiel_T10_v2_koszt_log.json'; LIMIT = 500; EST = 100
P = {'a': 'Short TV news intro jingle, 4 seconds: a crisp rhythmic pattern of bright electronic synth beeps, pip-pip-pip-pip '
          'then pip-pip-pip-pip, ending on a bright brass stab chord with a short clean decay. Broadcast evening news ident, '
          'confident and urgent but not alarming. Original, generic, not resembling any real TV station theme. No voice, no vocals.',
     'b': 'Broadcast news ident, 4 seconds: fast staccato synth pulses like a ticking newsroom clock, four quick high beeps '
          'repeated twice, under them a rising orchestral brass fanfare that lands on one bold final chord, short natural decay. '
          'Generic original television news sting, not copying any real channel. No voice, no speech.',
     'c': 'Classic television news headline sting, 4 seconds: punchy short digital beeps in a steady rhythm (beep beep beep beep, '
          'beep beep beep beep), a timpani hit and a bright brass and synth chord on the last beat, then a short reverb tail. '
          'Original generic news jingle, not any real station. No voice, no vocals, no spoken words.'}
def req(path, body=None):
    r = urllib.request.Request(B + path, data=None if body is None else json.dumps(body).encode(),
                               headers={**H, **({'Content-Type': 'application/json'} if body else {})})
    with urllib.request.urlopen(r, timeout=180) as f: return f.read()
def used(): return json.loads(req('/v1/user/subscription'))['character_count']
k = sys.argv[1]
log = json.load(open(LOG)) if os.path.exists(LOG) else {'limit_kredytow': LIMIT, 'pozycje': []}
spent = sum(max(p['kredyty_licznik'], p['kredyty_szacunek']) for p in log['pozycje'])
if spent + EST > LIMIT: print('STOP: limit 500 kredytow'); sys.exit(3)
u0 = used()
a = req('/v1/sound-generation?output_format=mp3_44100_192', {'text': P[k], 'duration_seconds': 4.0, 'prompt_influence': 0.5})
name = f'E01_M_wstawkaT10_dzingiel_TV_v2{k}'; open(D + name + '.mp3', 'wb').write(a)
time.sleep(3); u1 = used()
meta = {'plik': name + '.mp3', 'motyw': 'dzingiel diegetyczny TV - serwis informacyjny T-10, propozycja ' + k, 'decyzja': 'ECHO-190, ECHO-191 (Q32 A)',
        'prompt': P[k], 'endpoint': 'sound-generation', 'duration_seconds': 4.0, 'prompt_influence': 0.5,
        'data': time.strftime('%Y-%m-%d %H:%M:%S'), 'kredyty_licznik': u1 - u0, 'kredyty_szacunek': EST,
        'licencja': 'plan Creator - ryzyko licencji jak v1 (ECHO-166 Q12)'}
json.dump(meta, open(D + name + '.json', 'w'), ensure_ascii=False, indent=1)
log['pozycje'] = [p for p in log['pozycje'] if p['plik'] != meta['plik']] + [{k2: meta[k2] for k2 in ('plik', 'kredyty_licznik', 'kredyty_szacunek', 'data')}]
json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1)
print(name, 'licznik', u0, '->', u1)
