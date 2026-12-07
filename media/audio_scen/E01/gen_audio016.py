#!/usr/bin/env python3
"""ZERO-E01-AUDIO-016 runda 1: platne generacje audio (ECHO-202/204/205) dla pelnego audio scen 7 i 8.
- tts: ponowne nagrania _v3 (uwagi oceny dograń: P2-012 "Wera", S06-001 "pilny", P2-008 bez chrypy) - glos, model i ustawienia
  jak seria ECHO-104 / dogrania runda 1 (eleven_v4, pl, stability 0.5, similarity 0.75, mp3_44100_128, bez previous/next).
- stt: kontrola tresci (scribe_v1).
- sfx: brakujace efekty (POST /v1/sound-generation) - do media/audio_scen/E01/sfx/ (biblioteka: tylko dodania).
Limit tematu: 1500 kredytow liczonych z LICZNIKA KONTA (character_count, start zapisany w logu). Klucz: naglowek xi-api-key
z wartoscia zastepcza - prawdziwy wstrzykuje proxy.
Uzycie (z katalogu repo):
  python3 -I media/audio_scen/E01/gen_audio016.py tts <ID> <nr_proby>
  python3 -I media/audio_scen/E01/gen_audio016.py stt <plik> <ID>
  python3 -I media/audio_scen/E01/gen_audio016.py sfx <nazwa> <sekundy> <prompt>
  python3 -I media/audio_scen/E01/gen_audio016.py licznik"""
import json, os, sys, time, uuid, urllib.request, urllib.error

B = 'https://api.elevenlabs.io'
KEY = 'proxy-injected'  # nie wpisywac prawdziwego klucza
D = 'media/audio_scen/E01/'
NAGR = D + 'nagrania/'
SFX = D + 'sfx/'
LOG = D + 'AUDIO016_koszt_log.json'
LIMIT = 1500
LICZNIK_START = 50391  # odczyt /v1/user/subscription przed pierwsza generacja tematu (2026-12-07)
V = {'VERA': 'C8ZVSJxcymeT86xT429O', 'DABROWSKI': 'jGk1sjruA9wQTyWDbhL9', 'DYZURNA': 'F4S1QHSHuBfGEaPzx8aN'}
# Tekst = pole TEKST DO WKLEJENIA (spec ECHO-104) ze zmianami wymowy wg uwag oceny dograń (OCENA_DOGRANIA_sc7_sc8_runda1.md):
TXT = {
    # "Vera" czytane "Wiera" -> zapis fonetyczny "Wera" (imie postaci; scenariusz "Vera")
    'E01-P2-012': ('DABROWSKI', '[absent-minded, domestic, casual] Wera -- gdzie jest wydruk z serii trzeciej?'),
    # "pilny/pilne" niejednoznaczne -> akcent na "pilny", osobna fraza
    'E01-S06-001': ('DYZURNA', '[raised voice across a large room, businesslike, urgent but not alarmed] Marta -- masz pilny, na wewnętrznym. Numer trzy.'),
    # chrypa (F0 ok. 100 Hz w _v2) -> ten sam tekst, nowa proba
    'E01-P2-008': ('VERA', '[quiet, tired pride, understated] Pracowałam nad tym od wielu lat.'),
    # proby 5-6: znacznik bez "tired" (proby 1-4 z "tired": F0 ok. 100 Hz = chrypa jak _v2)
    'E01-P2-008b': ('VERA', '[quiet, warm, understated pride] Pracowałam nad tym od wielu lat.'),
    # proby 7-8: bez "quiet" (proby 5-6 nadal F0 ok. 100 Hz)
    'E01-P2-008bb': ('VERA', '[calm, sincere, soft-spoken] Pracowałam nad tym od wielu lat.'),
    # proba 3: wielokropek na poczatku - zapas ciszy przed "Wera" (proby 1-2: mowa od 0,04 s)
    'E01-P2-012b': ('DABROWSKI', '[absent-minded, domestic, casual] ... Wera -- gdzie jest wydruk z serii trzeciej?'),
}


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
        try:
            return json.loads(req('/v1/user/subscription'))['character_count']
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(5 * (k + 1))
    return None


def load_log():
    if os.path.exists(LOG): return json.load(open(LOG))
    return {'temat': 'ZERO-E01-AUDIO-016 runda 1', 'limit_kredytow': LIMIT, 'licznik_konta_start': LICZNIK_START, 'wywolania': []}


def save_log(log, u=None):
    log['razem_naglowki'] = sum((w.get('koszt_naglowek') or 0) for w in log['wywolania'])
    if u is not None:
        log['licznik_konta_ostatni'] = u; log['razem_z_licznika'] = u - LICZNIK_START
    json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1)


def guard(need):
    u = licznik()
    if u is None or u - LICZNIK_START + need > LIMIT:
        print('STOP: limit kredytow tematu', u, LICZNIK_START); sys.exit(3)
    return u


def cost_hdr(hd):
    for k in ('character-cost', 'x-character-count', 'x-character-cost'):
        if k in hd:
            try: return int(float(hd[k]))
            except ValueError: pass
    return None


def tts(lid, n):
    who, text = TXT[lid]; os.makedirs(NAGR, exist_ok=True)
    lid0 = lid.rstrip('b'); out = NAGR + f'{lid0}_v3_proba{n}.mp3'
    if os.path.exists(out): print('STOP: plik istnieje', out); sys.exit(4)
    u0 = guard(len(text))
    body = {'text': text, 'model_id': 'eleven_v4', 'language_code': 'pl', 'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75}}
    audio, hd = req(f"/v1/text-to-speech/{V[who]}?output_format=mp3_44100_128", body, raw=True)
    open(out, 'wb').write(audio); time.sleep(3); u1 = licznik()
    log = load_log()
    log['wywolania'].append(dict(typ='tts', id=lid, proba=int(n), plik=out, tekst=text, voice_id=V[who], model='eleven_v4',
                                 licznik_przed=u0, licznik_po=u1, koszt_naglowek=cost_hdr(hd), request_id=hd.get('request-id')))
    save_log(log, u1); print(out, 'naglowek', cost_hdr(hd), 'licznik', u1, 'temat razem', u1 - LICZNIK_START)


def stt(path, lid):
    u0 = guard(30)
    bnd = uuid.uuid4().hex; parts = []
    for k, v in (('model_id', 'scribe_v1'), ('language_code', 'pol'), ('tag_audio_events', 'false')):
        parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()
                 + open(path, 'rb').read() + b'\r\n')
    parts.append(f'--{bnd}--\r\n'.encode())
    data, hd = req('/v1/speech-to-text', b''.join(parts), ctype=f'multipart/form-data; boundary={bnd}', raw=True)
    r = json.loads(data); time.sleep(2); u1 = licznik()
    words = [(w['text'], round(w['start'], 2), round(w['end'], 2)) for w in r.get('words', []) if w.get('type') == 'word']
    log = load_log()
    log['wywolania'].append(dict(typ='stt', id=lid, plik=path, model='scribe_v1', tekst_stt=r.get('text'), slowa=words,
                                 licznik_przed=u0, licznik_po=u1, koszt_naglowek=cost_hdr(hd)))
    save_log(log, u1); print(path, '| STT:', r.get('text'), '| temat razem', u1 - LICZNIK_START)


def sfx(name, sec, prompt):
    os.makedirs(SFX, exist_ok=True); out = SFX + name + '.mp3'
    if os.path.exists(out): print('STOP: plik istnieje', out); sys.exit(4)
    u0 = guard(int(float(sec) * 40) + 20)
    body = {'text': prompt, 'duration_seconds': float(sec), 'prompt_influence': 0.5}
    audio, hd = req('/v1/sound-generation?output_format=mp3_44100_192', body, raw=True)
    open(out, 'wb').write(audio); time.sleep(3); u1 = licznik()
    meta = dict(plik=os.path.basename(out), prompt=prompt, endpoint='sound-generation', duration_seconds=float(sec),
                prompt_influence=0.5, temat='ZERO-E01-AUDIO-016', decyzja='ECHO-204/205 (brakujace efekty)',
                licznik_przed=u0, licznik_po=u1, koszt_naglowek=cost_hdr(hd))
    json.dump(meta, open(out[:-4] + '.json', 'w'), ensure_ascii=False, indent=1)
    log = load_log(); log['wywolania'].append(dict(typ='sfx', **meta)); save_log(log, u1)
    print(out, 'naglowek', cost_hdr(hd), 'temat razem', u1 - LICZNIK_START)


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'tts': tts(sys.argv[2], sys.argv[3])
    elif c == 'stt': stt(sys.argv[2], sys.argv[3])
    elif c == 'sfx': sfx(sys.argv[2], sys.argv[3], sys.argv[4])
    elif c == 'licznik':
        u = licznik(); print(u, 'temat razem', u - LICZNIK_START)
