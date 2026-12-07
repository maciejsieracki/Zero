#!/usr/bin/env python3
"""ZERO-E01-AUDIO-015 runda 1 (ECHO-202, ECHO-203, ECHO-204): dogrania kwestii E01.
Glos, model i ustawienia = te same co dotychczasowe nagrania tych kwestii/postaci w tej scenie
(media/elevenlabs_nowe/spec_tts_E01_brakujace.json, seria ECHO-104: POST /v1/text-to-speech/{voice},
eleven_v4, language_code pl, voice_settings stability 0.5 / similarity_boost 0.75, previous_text/next_text,
mp3_44100_128). Tekst wg scenariusza; skroty fonetycznie wg WY-01/WY-02.
Limit sesji: 3000 kredytow (ECHO-204; zakres pierwotny <= 600, ECHO-203) liczonych z licznika konta
(character_count z /v1/user/subscription przed/po) i naglowka kosztu odpowiedzi. Klucz: naglowek xi-api-key
(proxy podmienia; w kodzie tylko wartosc zastepcza).
Uzycie (z katalogu repo):
  python3 -I media/elevenlabs_nowe/E01/gen_dogrania_sc7_sc8_r1.py tts <ID> <nr_proby> [--bez-kontekstu]
  (--bez-kontekstu: bez previous_text/next_text; glos, model i ustawienia bez zmian)
  python3 -I media/elevenlabs_nowe/E01/gen_dogrania_sc7_sc8_r1.py stt <plik.mp3> <ID>
  python3 -I media/elevenlabs_nowe/E01/gen_dogrania_sc7_sc8_r1.py pomiar <plik.mp3>
"""
import json, os, sys, time, subprocess, uuid, urllib.request, urllib.error, array, math

B = 'https://api.elevenlabs.io'
KEY = 'proxy-injected'  # prawdziwy klucz wstrzykuje proxy; nie wpisywac
D = 'media/elevenlabs_nowe/E01/'
LOG = D + 'DOGRANIA_sc7_sc8_r1_koszt_log.json'
SPEC = 'media/elevenlabs_nowe/spec_tts_E01_brakujace.json'
LIMIT = 3000
MARGIN = 100
V = {'VERA': 'C8ZVSJxcymeT86xT429O', 'DABROWSKI': 'jGk1sjruA9wQTyWDbhL9', 'MARTA': 'ldzFbnOs5w23MLcNBXQx',
     'DYZURNA': 'F4S1QHSHuBfGEaPzx8aN', 'AGA': 'hq1SDzCP9HutY7Ea9PAW', 'KAROLINA': 'AwWFxYalAvioLDuxV9WV',
     'PAWEL': 'ihTsqWCgsTDbANOCuZD2', 'LEKARZ': '4uhvFPkbY1bS6SM5NREF'}
# Kwestie spoza spec (Q25 - wczesniej przypisany plik z cudzym glosem): tekst z pola TEKST DO WKLEJENIA
# (E01_elevenlabs_kwestie.txt), kontekst previous/next z E01_inwentarz_audio.json (jak w spec ECHO-104).
EXTRA = {
    'E01-P2-006': ('VERA', '[curious, short] Co?', 'Wiesz, co jest w tym niezwykłe?',
                   'Że zaczęłaś ten projekt jako doktorantka i teraz ty wyjaśniasz mi rzeczy, których ja nie widziałem.'),
    'E01-P3-003': ('AGA', '[gentle, perceptive, concerned] Wszystko dobrze?', 'Zupa w garnku. Podgrzej.', 'Tak.'),
    'E01-P3-004': ('VERA', '[flat, guarded, brief] Tak.', 'Wszystko dobrze?',
                   'Tata dzwonił. Pyta, czy przyjdę w sobotę na obiad.'),
    'E01-S07-002': ('AGA', '[tense, focused, quiet] Mechanizm?',
                    'Śmiertelność wynosi już kilkadziesiąt procent wśród hospitalizowanych. Samo leczenie objawowe nie daje efektów.',
                    'Chromosom Y. Wirus rozpoznaje specyficzną sekwencję na ramieniu krótkim i uruchamia kaskadę w komórkach odpornościowych. To nie jest mutacja naturalna. Nikt nie ewoluuje z taką precyzją.'),
    'E01-S09-005': ('MARTA', '[low, honest, steady, no comfort] Nie wiem jeszcze.', 'Czy to jest...',
                    'On jest zdrowy. Ma gorączkę, ale powiedzieli, że to nie...'),
    'E01-S09-008': ('KAROLINA', '[small, startled, short] Co?', 'Karolina.', 'Jedz.'),
    'E01-S12-005': ('PAWEL', '[hoarse, weak, short] Co?', 'Paweł.', 'Nie rób podsumowania.'),
}
# Zmiany tekstu wzgledem spec: S06-006 pelna kwestia (ECHO-111 8A) + wymowa WY-02; S07-005 WHO = wu-ha-o (WY-01).
TEXT_OVERRIDE = {
    'E01-S06-006': '[quiet, controlled, factual] Ares cztery milczy od czterdziestu ośmiu godzin. Esa nie ma kontaktu. Z Piotrem też.',
    'E01-S07-005': '[official, measured, conclusive, over a video link] Mechanizm wyklucza ewolucję naturalną. wu-ha-o i Interpol prowadzą śledztwo.',
}


def req(path, body=None, ctype=None, raw=False):
    h = {'xi-api-key': KEY}
    if body is not None and ctype is None:
        body = json.dumps(body).encode(); ctype = 'application/json'
    if ctype: h['Content-Type'] = ctype
    r = urllib.request.Request(B + path, data=body, headers=h, method='POST' if body is not None else 'GET')
    with urllib.request.urlopen(r, timeout=180) as f:
        data = f.read(); hd = {k.lower(): v for k, v in f.headers.items()}
    return (data, hd) if raw else data


def used():
    for k in range(5):
        try:
            return json.loads(req('/v1/user/subscription'))['character_count']
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(5 * (k + 1))
    return None


def settle(u0, wait=4):
    """Licznik konta aktualizuje sie z opoznieniem (minuty); jeden odczyt po wywolaniu. Koszt = naglowek
    character-cost odpowiedzi; licznik sluzy do uzgodnienia sumy na koniec sesji."""
    time.sleep(wait)
    return used()


def load_log():
    if os.path.exists(LOG):
        return json.load(open(LOG))
    return {'temat': 'ZERO-E01-AUDIO-015 runda 1', 'limit_kredytow_sesji': LIMIT, 'limit_zakresu_pierwotnego': 600,
            'endpoint': 'POST /v1/text-to-speech/{voice_id}?output_format=mp3_44100_128', 'model': 'eleven_v4',
            'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75}, 'language_code': 'pl', 'wywolania': []}


def save_log(log):
    log['razem_kredytow'] = sum(w['kredyty'] for w in log['wywolania'])
    json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1)


def line_params(lid):
    if lid in EXTRA:
        who, text, prev, nxt = EXTRA[lid]
        p = {'voice_id': V[who], 'text': text, 'previous_text': prev, 'next_text': nxt}
    else:
        s = {l['id']: l for l in json.load(open(SPEC))['lines']}[lid]
        p = {'voice_id': s['voice_id'], 'text': s['text'], 'previous_text': s.get('previous_text'),
             'next_text': s.get('next_text')}
    if lid in TEXT_OVERRIDE:
        p['text'] = TEXT_OVERRIDE[lid]
    return p


def cost_hdr(hd):
    for k in ('character-cost', 'x-character-count', 'x-character-cost'):
        if k in hd:
            try: return int(float(hd[k]))
            except ValueError: pass
    return None


def tts(lid, n, ctx=True):
    log = load_log(); spent = sum(w['kredyty'] for w in log['wywolania'])
    p = line_params(lid)
    if spent + len(p['text']) > LIMIT - MARGIN:
        print('STOP: limit kredytow', spent); sys.exit(3)
    out = D + f'{lid}_v2_proba{n}.mp3'
    if os.path.exists(out):
        print('STOP: plik istnieje', out); sys.exit(4)
    body = {'text': p['text'], 'model_id': 'eleven_v4', 'language_code': 'pl',
            'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75}}
    for k in ('previous_text', 'next_text'):
        if ctx and p.get(k): body[k] = p[k][:300]
    u0 = used()
    audio, hd = req(f"/v1/text-to-speech/{p['voice_id']}?output_format=mp3_44100_128", body, raw=True)
    open(out, 'wb').write(audio)
    u1 = settle(u0)
    ch = cost_hdr(hd)
    kred = ch if ch is not None else ((u1 - u0) if (u0 is not None and u1 is not None) else len(p['text']))
    log['wywolania'].append(dict(typ='tts', id=lid, proba=int(n), plik=os.path.basename(out), tekst=p['text'],
                                 znaki=len(p['text']), voice_id=p['voice_id'], previous_text=body.get('previous_text'),
                                 next_text=body.get('next_text'), licznik_przed=u0, licznik_po=u1,
                                 koszt_naglowek=ch, kredyty=kred, request_id=hd.get('request-id'), kontekst_prev_next=ctx))
    save_log(log)
    print(out, 'kredyty', kred, '(licznik', u1 - u0, 'naglowek', ch, ') razem', log['razem_kredytow'])


def stt(path, lid):
    log = load_log(); spent = sum(w['kredyty'] for w in log['wywolania'])
    if spent + 50 > LIMIT - MARGIN:
        print('STOP: limit kredytow', spent); sys.exit(3)
    bnd = uuid.uuid4().hex
    parts = []
    for k, v in (('model_id', 'scribe_v1'), ('language_code', 'pol'), ('tag_audio_events', 'false')):
        parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\n'
                 f'Content-Type: audio/mpeg\r\n\r\n'.encode() + open(path, 'rb').read() + b'\r\n')
    parts.append(f'--{bnd}--\r\n'.encode())
    u0 = used()
    data, hd = req('/v1/speech-to-text', b''.join(parts), ctype=f'multipart/form-data; boundary={bnd}', raw=True)
    u1 = settle(u0, wait=4)
    r = json.loads(data)
    ch = cost_hdr(hd)
    kred = ch if ch is not None else ((u1 - u0) if (u0 is not None and u1 is not None) else 5)
    words = [w for w in r.get('words', []) if w.get('type') == 'word']
    log['wywolania'].append(dict(typ='stt', id=lid, plik=os.path.basename(path), model='scribe_v1', tekst_stt=r.get('text'),
                                 slowa=[(w['text'], round(w['start'], 2), round(w['end'], 2)) for w in words],
                                 licznik_przed=u0, licznik_po=u1, koszt_naglowek=ch, kredyty=kred))
    save_log(log)
    print(path, '| STT:', r.get('text'), '| kredyty', kred, 'razem', log['razem_kredytow'])


def pomiar(path):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    a = array.array('f'); a.frombytes(pcm)
    N = 480; fr = []
    for i in range(0, len(a) - N + 1, N):
        m = max(abs(x) for x in a[i:i + N]); fr.append(20 * math.log10(m) if m > 0 else -120.0)
    dur = len(a) / 48000
    sp = [i for i in range(len(fr) - 2) if all(f > -35 for f in fr[i:i + 3])]
    start = sp[0] * 0.01 if sp else None
    endi = max(i for i, f in enumerate(fr) if f > -35) if sp else None
    end = (endi + 1) * 0.01 if sp else None
    last = fr[-1]
    # cisza koncowa (< -50 dBFS) i zanik: ramki miedzy koncem mowy a pierwsza ramka < -50
    tail = 0
    for f in reversed(fr):
        if f < -50: tail += 1
        else: break
    i50 = len(fr) - tail
    fade = fr[endi + 1:i50] if sp else []
    maxdrop = max((fr[i] - fr[i + 1] for i in range(max(0, endi - 5), min(len(fr) - 1, i50 + 1))), default=0) if sp else 0
    res = dict(plik=os.path.basename(path), dlugosc_s=round(dur, 3), mowa_od_s=start, mowa_do_s=end,
               mowa_s=round(end - start, 2) if sp else None, ost_10ms_dBFS=round(last, 1),
               cisza_konc_s=round(tail * 0.01, 2), ramki_zaniku_35_50=len(fade), max_spadek_ramka_dB=round(maxdrop, 1),
               naturalne_wybrzmienie=bool(sp) and last < -50 and tail >= 1 and maxdrop < 30)
    print(json.dumps(res, ensure_ascii=False))
    return res


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'tts': tts(sys.argv[2], sys.argv[3], ctx='--bez-kontekstu' not in sys.argv)
    elif c == 'stt': stt(sys.argv[2], sys.argv[3])
    elif c == 'pomiar':
        for f in sys.argv[2:]: pomiar(f)
