#!/usr/bin/env python3
"""Scena 6, runda 6 (ECHO-167/ECHO-170): PELNA OBSADA - kazde widoczne krzeslo przy biurku zajete przez pracujacego
operatora, poza jednym ustalonym wolnym miejscem (biurko obok Marty, ECHO-160). Edycja WYLACZNIE tla w Seedream.
Uzycie (z katalogu media/scena5): ARK_API_KEY=proxy-injected python3 -I klatki/gen_obrazy_S6_r6.py ID [ID...]
Osobny log kosztow tej rundy: klatki/S6_koszt_log_r6.json. Twardy limit rundy 1,00 USD (0,04 USD/obraz -> maks. 25),
maks. 2 proby na klatke (skrypt odmawia trzeciej)."""
import base64, json, os, sys, time, urllib.request, urllib.error
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
USD_ZA_OBRAZ, LIMIT_USD, MAKS_PROB = 0.04, 1.00, 2
LOG = 'klatki/S6_koszt_log_r6.json'
K = 'klatki/'
SALA = '../referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v2.jpg'   # wzor pelnej obsady (tylko gestosc ludzi)

ANIME = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background, warm '
         'late-afternoon light, the same style and colours as the FIRST image.')
OPER = ('a different seated control-room operator working at the monitors (headset or desk phone receiver; varied men and '
        'women of different ages, short or light-coloured or grey hair, light shirts, pale blouses, grey or beige sweaters; '
        'NOT a dark graphite zip-up jacket, NOT a dark low bun)')
ZOST = ('Keep EXACTLY the same as in the FIRST image: the woman in the foreground (Marta) - her face, expression, hair, '
        'clothes, pose, hands and everything she holds; her desk and every prop on it; the camera angle, framing, lens, '
        'depth of field and light. Areas that are out of focus stay equally out of focus. ')
ZAK = ('Nobody standing or walking, nobody in front of Marta or overlapping her; no one else resembles Marta. Exactly ONE big '
       'wall screen with the green map of Poland, only at the far LEFT of the frame (if visible); any glass door stays CLOSED; '
       'exactly ONE desk landline telephone on her desk next to the right monitor (if her desk is visible). No readable '
       'text, letters or numbers anywhere. ')
GEST = 'Use the SECOND input image only as a reference for how full the room is (every chair occupied), not for composition. '

def bg(base, gdzie):
    return [K + base, SALA], ('Edit ONLY the background people: ' + gdzie + ' Every other chair at a desk in the background '
            'is also occupied by ' + OPER + ', seated, calmly working. ' + GEST + ZOST + ZAK + ANIME)

J = {
 'S6-stanowisko_ref_v3': ([K + 'S6-stanowisko_ref_v2.jpg', SALA],
   'Edit ONLY the background people: at the unoccupied desk with two dark monitors and a desk telephone just behind the top '
   'of the empty black chair, right of the frame centre, seat ' + OPER + ', facing those monitors, softly out of focus, his '
   'or her head and shoulders visible above the chair back. Every other chair at a desk in the background is occupied, all '
   'seated. ' + GEST + 'Keep the foreground workstation EXACTLY the same: desk, both monitors, keyboard, mouse, both '
   'smartphones, the desk landline, and the black swivel chair in front of the desk stays EMPTY (nobody on it, nobody near '
   'it). Same camera angle, framing and light. ' + ZAK + ANIME),
 'UJ7-01_start_v3': ([K + 'UJ7-01_start_v2.jpg', SALA],
   'Edit ONLY the people. Seat ' + OPER + ' on the EMPTY chair in the LEFT foreground (the desk with the coffee mug and papers, '
   'bottom-left corner): seen from behind, reading papers, like the grey-haired man in the bottom-left of the SECOND image. '
   'Seat another, different operator on the EMPTY chair in the RIGHT foreground (bottom right, in front of the desk with '
   'papers, left of the glass door): seen from behind, reading a paper, like the man in the bottom-right of the SECOND image. '
   'Every chair at the desks in the depth of the room is occupied, seated people only. EXACTLY ONE chair stays EMPTY: the '
   'black chair directly LEFT of Marta, in front of the two monitors and the desk telephone at her console (the absent '
   'colleague) - keep it empty and unchanged. Keep EXACTLY the same: Marta (the woman with headset and dark low bun in the '
   'middle right), the grey-haired man right of her, the room, camera, framing, the big wall screen with the green map, the '
   'windows, every desk, the glass door CLOSED. Nobody standing or walking. No one resembles Marta. No readable text. ' + ANIME),
 'UJ7-02_start_v4': bg('UJ7-02_start_v3.jpg', 'on the EMPTY black office chair in the blurred background, just right of the '
   'man in the light-blue shirt talking on the headset (right of the frame centre, at the desk under the windows), seat ' + OPER +
   ', softly out of focus. The headset and its microphone boom on Marta stay exactly as they are.'),
 'UJ7-03_start_v4': bg('UJ7-03_start_v3.jpg', 'on the EMPTY black office chair at the RIGHT edge of the frame (in front of the '
   'grey-haired man with the headset, next to the desk telephone at the right edge), seat ' + OPER + ', seen from the back '
   'or side, softly out of focus. The grey-haired man stays. The headset and its microphone boom on Marta stay exactly as they are.'),
 'UJ7-08_start_v4': bg('UJ7-08_start_v3.jpg', 'on the EMPTY black office chair at the RIGHT edge of the frame (in front of the '
   'monitor at the right edge) seat ' + OPER + '; also on the empty chairs in the background right of Marta\'s chair (between '
   'the man on the phone and the woman with light hair) seat operators, softly out of focus. The phone at her ear and her hand '
   'stay exactly as they are.'),
 'UJ7-09-10_start_v5': bg('UJ7-09-10_start_v4.jpg', 'the dark EMPTY chair shape at the LEFT edge of the frame (blurred, bottom '
   'left) is occupied by a seated person, only a soft blurred silhouette; the background stays COMPLETELY OUT OF FOCUS with '
   'strong bokeh, no recognisable faces, NO map, NO wall screen. Her face, eyes, expression, fingers and the phone at her ear '
   'stay pixel-identical, same extreme close-up.'),
 'UJ7-11_start_v4': bg('UJ7-11_start_v3.jpg', 'on the EMPTY black office chair at the RIGHT edge of the frame (in front of the '
   'monitor at the right edge) seat ' + OPER + '; on the empty chair in the background between the man on the phone and the '
   'grey-haired woman (right of Marta\'s chair) seat another operator, softly out of focus. The phone at her ear and her hand '
   'stay exactly as they are.'),
}
# druga proba (inna nazwa wersji, ta sama baza i prompt)
DRUGA = {'S6-stanowisko_ref_v4': 'S6-stanowisko_ref_v3', 'UJ7-01_start_v4': 'UJ7-01_start_v3',
         'UJ7-02_start_v5': 'UJ7-02_start_v4', 'UJ7-03_start_v5': 'UJ7-03_start_v4', 'UJ7-08_start_v5': 'UJ7-08_start_v4',
         'UJ7-09-10_start_v6': 'UJ7-09-10_start_v5', 'UJ7-11_start_v5': 'UJ7-11_start_v4'}
for n, s in DRUGA.items(): J[n] = J[s]
KLATKA = {i: (DRUGA.get(i, i)) for i in J}

def _P(p):   # bazy przeniesione po ocenie r7 do odrzucone/
    return p if os.path.exists(p) else os.path.join(os.path.dirname(p), 'odrzucone', os.path.basename(p))

def wydane():
    try: return json.load(open(LOG))
    except Exception: return []

def gen(i, dopisek=''):
    log = wydane()
    if (len(log) + 1) * USD_ZA_OBRAZ > LIMIT_USD + 1e-9:
        print(i, 'ODMOWA: przekroczylbym limit', LIMIT_USD, 'USD'); return
    if sum(1 for e in log if e.get('klatka') == KLATKA[i]) >= MAKS_PROB:
        print(i, 'ODMOWA: wyczerpane', MAKS_PROB, 'proby'); return
    if os.path.exists(K + i + '.jpg'): print(i, 'ODMOWA: plik istnieje'); return
    ins, prompt = J[i]
    prompt = prompt + dopisek
    imgs = ['data:image/jpeg;base64,' + base64.b64encode(open(_P(p), 'rb').read()).decode() for p in ins]
    body = {'model': MODEL, 'prompt': prompt, 'size': '1708x960', 'response_format': 'b64_json', 'watermark': False,
            'image': imgs}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        print(i, 'HTTP', e.code, e.read().decode()[:400]); return
    out = K + i
    open(out + '.jpg', 'wb').write(base64.b64decode(r['data'][0]['b64_json']))
    json.dump({'prompt': prompt, 'size': '1708x960', 'inputs': ins, 'usage': r.get('usage')}, open(out + '.meta.json', 'w'), indent=1)
    n = (r.get('usage') or {}).get('generated_images', 1)
    for _ in range(n):
        log.append({'id': i, 'klatka': KLATKA[i], 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': USD_ZA_OBRAZ})
    json.dump(log, open(LOG, 'w'), indent=1)
    print(i, 'OK', r.get('usage'), 'runda 6 lacznie USD', round(len(log) * USD_ZA_OBRAZ, 2))

if __name__ == '__main__':
    args = sys.argv[1:]
    dop = ''
    if '--dopisek' in args:
        k = args.index('--dopisek'); dop = ' ' + args[k + 1]; args = args[:k] + args[k + 2:]
    for i in args: gen(i, dop)
