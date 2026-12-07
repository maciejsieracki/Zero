#!/usr/bin/env python3
"""Referencje sali PSE - pelna obsada (ECHO-167, temat ZERO-E01-REF-001-sala-pse-pelna).
Seedream 5.5 w trybie edycji: wejscie = oryginal M02_PSE_SALA_*.jpg, wyjscie = <nazwa>_v2.jpg (+ .meta.json), 2560x1440.
Na kazdym krzesle przy biurku siedzi pracujacy operator; wolne jest TYLKO jedno krzeslo (miejsce Marty).
Uzycie (z katalogu media/referencje/miejsca):
    ARK_API_KEY=proxy-injected python3 -I gen_sala_pelna_v2.py NAZWA [NAZWA...]      (NAZWA bez .jpg, np. M02_PSE_SALA_PL_glowny)
Kazde wywolanie dopisywane do REF_sala_pelna_koszt_log.json. Koszt liczony szacunkiem gornym 0,043 USD/obraz
(meta oryginalow 2560x1440: 0,028-0,043). TWARDY LIMIT 1,20 USD lacznie - skrypt odmawia przed przekroczeniem.
Maks. 2 proby na obraz (proba 2 zapisuje ten sam plik _v2; proba 1 zostaje jako _v2_proba1.jpg w scratchpadzie - nie w repo)."""
import base64, hashlib, json, os, sys, time, urllib.request, urllib.error
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
USD_ZA_OBRAZ, LIMIT_USD, MAKS_PROB = 0.043, 1.20, 2
LOG = 'REF_sala_pelna_koszt_log.json'
SIZE = '2560x1440'

KEEP = ('Edit the input image ONLY by adding seated people. Keep EXACTLY the same as in the input image: the camera position, '
        'lens, framing and perspective, the lighting and colours, the architecture (walls, ceiling, cable trays, windows, glass '
        'walls and the glass door), every desk, monitor, keyboard, desk telephone and chair in the same place, the cabinet and the '
        'plants, and the big wall screen with EXACTLY the same picture on it as in the input image (same map, same colours, '
        'unchanged). ')
FULL = ('Make the control room FULLY STAFFED: on EVERY chair at EVERY desk and workstation - in the foreground, in the middle '
        'and in every row in the depth - sits a different control-room operator, seated on the chair, facing their own monitors '
        'and calmly working (hands on the keyboard or mouse; some wear a headset, some hold a desk phone receiver). Every '
        'workstation with monitors has exactly one seated person, including the desks at the left and right edges of the frame '
        'and the desks partly cut off by the frame. Varied men and women of different ages: short hair, grey hair, light blond '
        'or reddish hair, some bald; muted office clothes: white or pale shirts, pale blouses, grey, beige or green sweaters, '
        'cardigans. People further away are smaller and softer. ')
RULES = ('Nobody standing, nobody walking, nobody in the aisles, nobody in a doorway; every glass door stays CLOSED. Hair and '
         'clothes of the operators: every woman has short hair or loose light-coloured hair (blond, grey, red, light brown) '
         'falling freely; every man has short neat hair; everyone wears light or mid-tone clothes (white, cream, beige, light '
         'grey, sage green); nobody wears a dark jacket. Exactly ONE big wall screen (do not add any screen). No readable text, '
         'letters or numbers anywhere. Same modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted '
         'background, exactly like the input image.')

def free(where):
    return ('EXACTLY ONE chair stays EMPTY - this is the reserved seat: ' + where + ' That chair is empty and clean: no jacket, '
            'no coat, no bag, no backpack, no object on it or hanging on it. Apart from this ONE chair there is NO other empty '
            'chair at any desk in the whole image. ')

# Wolne miejsce Marty: kadry z widoku "glowny" (od szklanych drzwi) = to samo biurko co w S2-L (Marta siada):
# pierwsze biurko na srodku, PRAWE stanowisko (dwa monitory na prawo od srodka kadru).
F_GLOWNY = ('the chair at the RIGHT workstation of the large desk in the centre of the frame (the chair in front of the two '
            'monitors just to the right of the frame centre, in the middle distance; NOT the big foreground chair at the '
            'right). ')
F_N = ('the chair on the RIGHT in the front row nearest to the camera (the right one of the three big chairs at the front '
       'desk, in the right third of the frame). ')
F_E = ('the chair nearest to the camera in the LEFT row of desks (the big chair in the left-centre foreground, in front of '
       'the long front desk with the desk telephone). ')
F_S = ('the chair at the desk on the RIGHT of the frame centre, next to the glass door (the black swivel chair turned towards '
       'the camera in front of the two monitors near the door). ')
F_W = ('the chair at the front desk in the RIGHT half of the frame (the black swivel chair in front of the two blue monitors, '
       'right of the centre, below the big wall screen). ')

EXTRA_ZD = ('Keep the dark emergency mood and the red light exactly; the operators are tense but seated and working, faces lit '
            'by their monitors. Remove the knocked-over chair lying on the floor in the aisle: the floor there is empty. ')

def occ(lst):
    return ('Chairs that MUST each have a seated operator on them (check every one): ' + '; '.join(lst) + '; and EVERY chair '
            'in the back rows: above every chair back in the depth there is the head and shoulders of a seated person. ')

O_GLOWNY = occ([
 'the big chair in the bottom-LEFT corner at the desk with the coffee mug and papers: a grey-haired man in a beige sweater '
 'sits there reading the papers (do not add monitors to that desk)',
 'the chairs at the desks along the LEFT edge of the frame',
 'the LEFT chair at the big desk in the centre (in front of the two monitors left of the frame centre)',
 'the chair at the desk on the right, in front of the single monitor near the windows',
 'IMPORTANT: the large black office chair in the bottom-RIGHT corner, closest to the camera, left of the glass door frame, in '
 'front of the desk with papers: a man with short grey hair in a white shirt SITS IN this chair with his back to the camera, '
 'his head and shoulders rise above the backrest and cover its top edge, his hands on the papers on that desk',
 'the chair behind the glass door on the far right'])
O_N = occ(['the LEFT and the MIDDLE big chairs at the front desk nearest to the camera (operators seen from behind, heads and '
           'shoulders above the chair backs)', 'every chair at the desks on the left side and on the right side of the frame',
           'every chair in the second and third rows'])
O_E = occ(['every chair along the LEFT row of desks except the reserved one', 'the chair at the far left edge of the frame',
           'every chair along the RIGHT row of desks, including the big chair nearest to the camera on the right',
           'the chairs at the far end of both rows near the windows'])
O_S = occ(['behind the foreground desk with the monitor backs facing the camera: one operator per monitor pair, sitting on the '
           'far side facing the camera, head and shoulders visible above and between the monitors',
           'the chair at the far left edge of the frame', 'every chair in the rows behind, under the big wall screen',
           'the chair seen through the glass door on the right'])
O_W = occ(['the chair at the desk with the coffee mug and papers in the left foreground (do not add monitors)',
           'the chairs at the desks in the left half of the frame (near the windows)',
           'the big chair cut off in the bottom-RIGHT corner (operator seen from behind)',
           'every chair in the rows under the big wall screen on the right', 'the chair at the far left behind the glass'])

OCC = {'glowny': O_GLOWNY, 'N': O_N, 'E': O_E, 'S': O_S, 'W': O_W}

def P(where, extra=''):
    v = {F_GLOWNY: 'glowny', F_N: 'N', F_E: 'E', F_S: 'S', F_W: 'W'}[where]
    return ('MOST IMPORTANT RULE: ' + free(where) + 'Nobody sits on the reserved chair, nobody leans on it, nobody stands near '
            'it; its monitors simply glow with nobody in front of them. ' + KEEP + 'Do NOT add, extend, enlarge or move any desk; '
            'people only sit on the chairs that already exist. ' + FULL + OCC[v] + extra + 'Again: exactly ONE empty chair - the '
            'reserved one described above. ' + RULES)

J = {
 'M02_PSE_SALA_glowny': P(F_GLOWNY),
 'M02_PSE_SALA_wariant_swiatla': P(F_GLOWNY),
 'M02_PSE_SALA_widok_E': P(F_E, 'The greenish glass wall on the right is a glass partition, keep it as it is. '),
 'M02_PSE_SALA_widok_N': P(F_N),
 'M02_PSE_SALA_widok_S': P(F_S, 'At the foreground desk seen from behind (monitor backs facing the camera) the operators sit on '
                               'the far side facing the camera, their heads and shoulders visible between and above the '
                               'monitors. '),
 'M02_PSE_SALA_widok_W': P(F_W),
 'M02_PSE_SALA_PL_glowny': P(F_GLOWNY),
 'M02_PSE_SALA_PL_popoludnie': P(F_GLOWNY),
 'M02_PSE_SALA_PL_mapa_czerwona': P(F_GLOWNY),
 'M02_PSE_SALA_PL_mapa_czerwona_v1_mapa_pomaranczowa': P(F_GLOWNY),
 'M02_PSE_SALA_PL_mapa_pomaranczowa': P(F_GLOWNY),
 'M02_PSE_SALA_PL_zero_day': P(F_GLOWNY, EXTRA_ZD),
 'M02_PSE_SALA_PL_zero_day_v1_mapa_pomaranczowa': P(F_GLOWNY, 'Remove the knocked-over chair lying on the floor in front of the '
                                                    'centre desk: the floor there is empty. '),
 'M02_PSE_SALA_PL_widok_E': P(F_E, 'The greenish glass wall on the right is a glass partition, keep it as it is. '),
 'M02_PSE_SALA_PL_widok_N': P(F_N),
 'M02_PSE_SALA_PL_widok_S': P(F_S, 'At the foreground desk seen from behind (monitor backs facing the camera) the operators sit '
                                  'on the far side facing the camera, their heads and shoulders visible between and above the '
                                  'monitors. '),
 'M02_PSE_SALA_PL_widok_W': P(F_W),
}

def wydane():
    try: return json.load(open(LOG))
    except Exception: return []

def sha(b): return hashlib.sha256(b).hexdigest()

def gen(n, popr=''):
    log = wydane()
    suma = round(len(log) * USD_ZA_OBRAZ, 3)
    if suma + USD_ZA_OBRAZ > LIMIT_USD + 1e-9:
        print(n, 'ODMOWA: przekroczylbym limit', LIMIT_USD, 'USD (wydano', suma, ')'); return
    proby = sum(1 for e in log if e['id'] == n)
    if proby >= MAKS_PROB:
        print(n, 'ODMOWA: wykorzystano', MAKS_PROB, 'proby'); return
    src = open(n + '.jpg', 'rb').read()
    prompt = J[n] + (' ' + popr if popr else '')
    body = {'model': MODEL, 'prompt': prompt, 'size': SIZE, 'response_format': 'b64_json', 'watermark': False,
            'image': 'data:image/jpeg;base64,' + base64.b64encode(src).decode()}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    t0 = time.time()
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        print(n, 'HTTP', e.code, e.read().decode()[:400]); return
    out = n + '_v2'
    img = base64.b64decode(r['data'][0]['b64_json'])
    if os.path.exists(out + '.jpg') and os.environ.get('PROBA1_DIR'):
        os.replace(out + '.jpg', os.path.join(os.environ['PROBA1_DIR'], out + '_proba1.jpg'))
    open(out + '.jpg', 'wb').write(img)
    k = (r.get('usage') or {}).get('generated_images', 1)
    for _ in range(k):
        log.append({'id': n, 'proba': proby + 1, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': USD_ZA_OBRAZ})
    json.dump(log, open(LOG, 'w'), indent=1)
    json.dump({'id': out, 'kind': 'obraz', 'temat': 'ZERO-E01-REF-001-sala-pse-pelna', 'decyzja': 'ECHO-167',
               'model': MODEL, 'size': SIZE, 'tryb': 'edycja', 'response_format': 'b64_json', 'watermark': False,
               'prompt': prompt, 'reference_ids': [n], 'references': [{'id': n, 'sha256': sha(src)}],
               'proba': proby + 1, 'usage': r.get('usage'), 'file': out + '.jpg', 'bytes': len(img), 'sha256': sha(img),
               'estimated_usd_max': USD_ZA_OBRAZ, 'elapsed_s': round(time.time() - t0, 1),
               'created_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())},
              open(out + '.meta.json', 'w'), indent=1, ensure_ascii=False)
    print(n, 'OK proba', proby + 1, r.get('usage'), 'lacznie USD', round(len(log) * USD_ZA_OBRAZ, 3))

if __name__ == '__main__':
    a = sys.argv[1:]
    popr = ''
    if '--popr' in a:
        i = a.index('--popr'); popr = a[i + 1]; a = a[:i] + a[i + 2:]
    for n in a: gen(n, popr)
