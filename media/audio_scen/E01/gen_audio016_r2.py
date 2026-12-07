#!/usr/bin/env python3
"""ZERO-E01-AUDIO-016 runda 2: platne generacje audio (ECHO-202/204/205) dla pelnego audio scen 7 i 8.
- tts: ponowne nagrania (audyt P10: P2-001, S06-006 fonetycznie wg WY-02; P11: P2-008 bez chrypy) - glos, model i ustawienia
  jak seria ECHO-104 / dogrania runda 1 (eleven_v4, pl, stability 0.5, similarity 0.75, mp3_44100_128, bez previous/next).
- stt: kontrola tresci (scribe_v1).
- music: muzyka kuchni sc. 7 (audyt P6, decyzja 9); sfx: brakujace efekty (POST /v1/sound-generation) - do media/audio_scen/E01/sfx/ (biblioteka: tylko dodania).
Limit tematu: 1500 kredytow liczonych z LICZNIKA KONTA (character_count, start zapisany w logu). Klucz: naglowek xi-api-key
z wartoscia zastepcza - prawdziwy wstrzykuje proxy.
Uzycie (z katalogu repo; dodatkowo: music <nazwa> <sekundy> <prompt>):
  python3 -I media/audio_scen/E01/gen_audio016_r2.py tts <ID> <nr_proby>
  python3 -I media/audio_scen/E01/gen_audio016_r2.py stt <plik> <ID>
  python3 -I media/audio_scen/E01/gen_audio016_r2.py sfx <nazwa> <sekundy> <prompt>
  python3 -I media/audio_scen/E01/gen_audio016_r2.py licznik"""
import json, os, sys, time, uuid, urllib.request, urllib.error

B = 'https://api.elevenlabs.io'
KEY = 'proxy-injected'  # nie wpisywac prawdziwego klucza
D = 'media/audio_scen/E01/'
NAGR = D + 'nagrania/'
SFX = D + 'sfx/'
LOG = D + 'AUDIO016_r2_koszt_log.json'
MUZ = 'media/muzyka/E01/'
LIMIT = 1500
LICZNIK_START = 51452  # odczyt /v1/user/subscription przed pierwsza generacja rundy 2 (= koniec rundy 1, 2026-12-07)
V = {'VERA': 'C8ZVSJxcymeT86xT429O', 'DABROWSKI': 'jGk1sjruA9wQTyWDbhL9', 'DYZURNA': 'F4S1QHSHuBfGEaPzx8aN',
     'MARTA': 'ldzFbnOs5w23MLcNBXQx'}
# Runda 2 (audyt P10/P11). Tekst = pole TEKST DO WKLEJENIA z zapisem fonetycznym skrotow wg WY-02 (lista E01):
# klucz -> (postac, wersja pliku, tekst)
TXT = {
    # P10: XY / XX fonetycznie "iks igrek", "iks iks" (WY-02); znacznik jak pole TEKST DO WKLEJENIA
    'E01-P2-001': ('VERA', 'v3', '[focused, confident, thinking aloud] Tu jest problem. Wektor przy tej sekwencji nie jest wystarczająco '
                   'selektywny -- zadziała na iks igrek, ale też na część iks iks z anomalią chromosomową.'),
    # P10: ESA fonetycznie "Esa" (pole Wymowa karty sc. 8, WY-02), Ares IV -> "Ares cztery"; tekst z ECHO-111 ("Z Piotrem też.")
    'E01-S06-006': ('MARTA', 'v3', '[quiet, controlled, factual] Ares cztery milczy od czterdziestu ośmiu godzin. Esa nie ma kontaktu. Z Piotrem też.'),
    # P10 wariant do decyzji WY-02 ("Esa" albo "E-S-A"): literowanie fonetyczne
    'E01-S06-006x': ('MARTA', 'v3lit', '[quiet, controlled, factual] Ares cztery milczy od czterdziestu ośmiu godzin. E-es-a nie ma kontaktu. Z Piotrem też.'),
    # P11: chrypa _v3 (19 % ramek < 130 Hz) -> kolejne proby (max 3), znacznik jak proba 7 rundy 1 (F0 193 Hz)
    'E01-P2-008': ('VERA', 'v4', '[calm, sincere, soft-spoken] Pracowałam nad tym od wielu lat.'),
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
    return {'temat': 'ZERO-E01-AUDIO-016 runda 2 (poprawki po audycie FAIL)', 'limit_kredytow': LIMIT, 'licznik_konta_start': LICZNIK_START, 'wywolania': []}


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
    who, ver, text = TXT[lid]; os.makedirs(NAGR, exist_ok=True)
    lid0 = lid.rstrip('x'); out = NAGR + f'{lid0}_{ver}_proba{n}.mp3'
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


def music(name, sec, prompt):
    """ElevenLabs Music: POST /v1/music (prompt, music_length_ms, force_instrumental) -> media/muzyka/E01/<name>.mp3 (+ .json)."""
    out = MUZ + name + '.mp3'
    if os.path.exists(out): print('STOP: plik istnieje', out); sys.exit(4)
    u0 = guard(int(float(sec) * 14) + 20)
    body = {'prompt': prompt, 'music_length_ms': int(float(sec) * 1000), 'force_instrumental': True}
    for k in range(4):
        try:
            audio, hd = req('/v1/music?output_format=mp3_44100_192', body, raw=True); break
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 3: raise
            time.sleep(20 * (k + 1))
    open(out, 'wb').write(audio); time.sleep(5); u1 = licznik()
    meta = dict(plik=os.path.basename(out), prompt=prompt, endpoint='POST /v1/music', zadana_dlugosc_ms=int(float(sec) * 1000),
                parametry=dict(force_instrumental=True, output_format='mp3_44100_192', model='domyslny API (bez parametru)'),
                temat='ZERO-E01-AUDIO-016 runda 2', decyzja='ECHO-202/205 + audyt P6 (decyzja 9 analizy sc. 7: kuchnia)',
                licznik_przed=u0, licznik_po=u1, koszt_naglowek=cost_hdr(hd), status='TYMCZASOWA (do decyzji 9)')
    json.dump(meta, open(out[:-4] + '.json', 'w'), ensure_ascii=False, indent=1)
    log = load_log(); log['wywolania'].append(dict(typ='music', **meta)); save_log(log, u1)
    print(out, 'naglowek', cost_hdr(hd), 'temat razem', u1 - LICZNIK_START)


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'tts': tts(sys.argv[2], sys.argv[3])
    elif c == 'stt': stt(sys.argv[2], sys.argv[3])
    elif c == 'sfx': sfx(sys.argv[2], sys.argv[3], sys.argv[4])
    elif c == 'music': music(sys.argv[2], sys.argv[3], sys.argv[4])
    elif c == 'licznik':
        u = licznik(); print(u, 'temat razem', u - LICZNIK_START)
