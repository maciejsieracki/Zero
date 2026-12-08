#!/usr/bin/env python3
"""AUDIO sc. 7-8 runda 5 (ECHO-211, potem ECHO-212): P2-017 glosem Agi - najpierw wariant C (Piku, v5/v6, nieuzyte),
po ECHO-212 wariant A (Mithi, MIl0Flub6Sc9KSkX2A42, v7/v8) + STT + licznik.
--- opis z rundy 4: ---
AUDIO sc. 7-8 runda 4 (ECHO-209): nowe nagranie P2-011 glosem Very (voice_id jak P2-008) + STT + licznik.
Narzedzia jak gen_glos_agi_v3.py (runda 3, opis ponizej).
--- opis z rundy 3: ---
AUDIO sc. 7-8 runda 3 (ECHO-207/208): glos malej Agi (dziecko 5-7 lat) + licznik kredytow.
- design: projekt glosu (POST /v1/text-to-voice/design) na tekscie kwestii -> 3 podglady (kandydaci) w scratch, zapis id.
  WYNIK 2026-12-08: odmowa dostawcy (403 blocked_generation, zasady bezpieczenstwa) - nie obchodzono; uzyto biblioteki.
- utworz: zapis wybranego podgladu jako glosu konta (POST /v1/text-to-voice) - nieuzyte.
- dodaj: dodanie glosu z biblioteki wspolnej do konta (POST /v1/voices/add/<wlasciciel>/<voice_id>).
- tts: nagranie kwestii (eleven_v4, pl, stability 0.5, similarity 0.75, bez previous/next) -> media/elevenlabs_nowe/E01/<ID>_v<N>.mp3
- stt: kontrola tresci.
Limit tematu 3000 kredytow z LICZNIKA KONTA (start zapisany). Klucz: naglowek z wartoscia zastepcza - prawdziwy wstrzykuje proxy.
Uruchamiac z katalogu repozytorium."""
import base64, json, os, sys, time, uuid, urllib.request, urllib.error

B = 'https://api.elevenlabs.io'
KEY = 'proxy-injected'  # nie wpisywac prawdziwego klucza
E = 'media/elevenlabs_nowe/E01/'
LOG = 'media/audio_scen/E01/koszt_log_v5.json'
LIMIT = 3000
LICZNIK_START = 52935  # odczyt /v1/user/subscription przed pierwsza generacja rundy 5 (2026-12-08)
OPIS = ('A little girl, about 6 years old, Polish. High-pitched, bright, genuinely childlike voice of a small kid, '
        'excited and breathless, slight lisp, short breaths. Not an adult imitating a child.')
TXT = {'E01-P2-015': '[excited, breathless] Mamma! Pappa powiedział, że możemy jutro do parku!',
       'E01-P2-017': '[excited, drawn-out] Pappaaaaa. Jutro park?',
       # ECHO-209: "Wiem. Ide." -> konkretna odpowiedz; Vera zmeczona, ciepla, zbiera kartki
       'E01-P2-011': '[tired, warm, matter-of-fact] Będę na ósmą. Dobranoc.'}


def req(path, body=None, ctype=None, raw=False):
    h = {'xi-api-key': KEY}
    if body is not None and ctype is None:
        body = json.dumps(body).encode(); ctype = 'application/json'
    if ctype: h['Content-Type'] = ctype
    r = urllib.request.Request(B + path, data=body, headers=h, method='POST' if body is not None else 'GET')
    with urllib.request.urlopen(r, timeout=300) as f:
        data = f.read(); hd = {k.lower(): v for k, v in f.headers.items()}
    return (data, hd) if raw else data


def licznik():
    for k in range(5):
        try: return json.loads(req('/v1/user/subscription'))['character_count']
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(5 * (k + 1))


def load_log():
    if os.path.exists(LOG): return json.load(open(LOG))
    return {'temat': 'AUDIO sc. 7-8 runda 5 (ECHO-211/212)', 'limit_kredytow': LIMIT, 'licznik_konta_start': LICZNIK_START, 'wywolania': []}


def save_log(log, u):
    log['licznik_konta_ostatni'] = u; log['razem_z_licznika'] = u - LICZNIK_START
    json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1)


def guard(need):
    u = licznik()
    if u is None or u - LICZNIK_START + need > LIMIT: print('STOP: limit', u); sys.exit(3)
    return u


def design(outdir, lid='E01-P2-015'):
    u0 = guard(300)
    body = {'voice_description': OPIS, 'text': TXT[lid].split('] ', 1)[1] + ' Mamusiu, a pójdziemy na huśtawki? Proszę, proszę!',
            'auto_generate_text': False}
    data, hd = req('/v1/text-to-voice/design?output_format=mp3_44100_128', body, raw=True); r = json.loads(data)
    os.makedirs(outdir, exist_ok=True); ids = []
    for i, p in enumerate(r['previews'], 1):
        fn = os.path.join(outdir, f'projekt_{i}.mp3'); open(fn, 'wb').write(base64.b64decode(p['audio_base_64']))
        ids.append(dict(nr=i, generated_voice_id=p['generated_voice_id'], plik_scratch=fn))
    time.sleep(3); u1 = licznik(); log = load_log()
    log['wywolania'].append(dict(typ='projekt_glosu', opis=OPIS, tekst=body['text'], podglady=ids, licznik_przed=u0, licznik_po=u1))
    save_log(log, u1); print(json.dumps(ids, indent=1), 'temat razem', u1 - LICZNIK_START)


def utworz(gid, nazwa):
    u0 = guard(0)
    r = json.loads(req('/v1/text-to-voice', {'voice_name': nazwa, 'voice_description': OPIS, 'generated_voice_id': gid}))
    u1 = licznik(); log = load_log()
    log['wywolania'].append(dict(typ='zapis_glosu', generated_voice_id=gid, nazwa=nazwa, voice_id=r['voice_id'], licznik_przed=u0, licznik_po=u1))
    save_log(log, u1); print('voice_id', r['voice_id'])


def dodaj(owner, vid, nazwa):
    u0 = guard(0)
    r = json.loads(req(f'/v1/voices/add/{owner}/{vid}', {'new_name': nazwa}))
    u1 = licznik(); log = load_log()
    log['wywolania'].append(dict(typ='dodanie_glosu_z_biblioteki', voice_id_biblioteki=vid, nazwa=nazwa, voice_id=r.get('voice_id'),
                                 licznik_przed=u0, licznik_po=u1))
    save_log(log, u1); print('voice_id', r.get('voice_id'))


def tts(lid, ver, vid):
    out = E + f'{lid}_{ver}.mp3'
    if os.path.exists(out): print('STOP: plik istnieje', out); sys.exit(4)
    text = TXT[lid]; u0 = guard(len(text))
    body = {'text': text, 'model_id': 'eleven_v4', 'language_code': 'pl', 'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75}}
    audio, hd = req(f'/v1/text-to-speech/{vid}?output_format=mp3_44100_128', body, raw=True)
    open(out, 'wb').write(audio); time.sleep(3); u1 = licznik(); log = load_log()
    log['wywolania'].append(dict(typ='tts', id=lid, plik=out, tekst=text, voice_id=vid, licznik_przed=u0, licznik_po=u1))
    save_log(log, u1); print(out, 'temat razem', u1 - LICZNIK_START)


def stt(path, lid):
    u0 = guard(30); bnd = uuid.uuid4().hex; parts = []
    for k, v in (('model_id', 'scribe_v1'), ('language_code', 'pol'), ('tag_audio_events', 'false')):
        parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()
                 + open(path, 'rb').read() + b'\r\n')
    parts.append(f'--{bnd}--\r\n'.encode())
    data, hd = req('/v1/speech-to-text', b''.join(parts), ctype=f'multipart/form-data; boundary={bnd}', raw=True)
    r = json.loads(data); time.sleep(2); u1 = licznik(); log = load_log()
    log['wywolania'].append(dict(typ='stt', id=lid, plik=path, tekst_stt=r.get('text'), licznik_przed=u0, licznik_po=u1))
    save_log(log, u1); print(path, '| STT:', r.get('text'), '| temat razem', u1 - LICZNIK_START)


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'design': design(sys.argv[2])
    elif c == 'utworz': utworz(sys.argv[2], sys.argv[3])
    elif c == 'dodaj': dodaj(sys.argv[2], sys.argv[3], sys.argv[4])
    elif c == 'tts': tts(sys.argv[2], sys.argv[3], sys.argv[4])
    elif c == 'stt': stt(sys.argv[2], sys.argv[3])
    elif c == 'licznik': u = licznik(); print(u, 'temat razem', u - LICZNIK_START)
