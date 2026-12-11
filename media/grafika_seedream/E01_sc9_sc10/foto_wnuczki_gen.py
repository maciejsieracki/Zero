#!/usr/bin/env python3
"""Sc. 9, zdjecie w telefonie (ECHO-337/354, sciezka A): Aga z dwiema malymi wnuczkami, 1:1, Seedream 5.0 Flash wg receptury
FOTO_Aga_z_dziewczynkami_flash_v1 (referencje: Aga + 5 klatek stylu), jedno wywolanie na probe, max 3 proby, limit 0,06 USD lacznie.
Uzycie: python3 -I foto_wnuczki_gen.py --runda 1|2|3 [--prompt] [--generuj]   (bez --generuj dry-run, 0 USD)
Autoryzacja: stala `Bearer proxy-injected`. Tekst w obrazie: zakaz. Wiek dzieci liczba: zakaz (ECHO-223)."""
import base64, hashlib, json, os, sys, time
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2048x2048'
LIMIT_SLOW, LIMIT_ZLECENIA, MAX_PROB, KOSZT = 650, 0.06, 3, 0.018
TEMAT = 'SEEDREAM-sc9-FOTO-WNUCZKI'
MODEL = 'dola-seedream-5-0-flash-260915'
REFS = ['media/referencje/postacie/AGA_dzis34_glowny.jpg'] + ['media/grafika_brief/STYL/' + x for x in
        ('STYL_sc05_t010.5s.png', 'STYL_sc05_t076.0s.png', 'STYL_sc06_t001.5s.png', 'STYL_sc06_t040.0s.png', 'STYL_sc06_t069.0s.png')]
PROMPT = ("IMAGES: 1 = Aga reference (take ONLY her face and hair; the image wins over the text); 2-6 = style frames (take ONLY line art and shading, no people, no places from them). "
 "STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours; the same drawing style as the attached style images (images 2 to 6). "
 "FORMAT: one single still image, square 1:1 (target 1024x1024), full frame; the three figures sit inside the central circle of the square, with calm park background in the corners, so the picture can be cropped to a round profile photo. "
 "SUBJECT: a warm family snapshot used as a phone contact photo. Aga, an adult woman, the same woman as in image 1, same face: soft jaw, large dark-brown eyes under straight dark eyebrows, fair skin; dark-brown straight hair cut in a bob between chin and shoulders, a soft side-swept fringe, exactly as in image 1; a plain soft-colour casual top. "
 "She is crouching low on the grass with her knees bent and her hips close to the ground, so her head is only a little higher than the girls' heads, and she holds two very small girls close, one on each side, her arms around their shoulders. "
 "The two girls are her little daughters, tiny preschool children of a new generation: each girl's head is clearly much smaller than Aga's head, round soft cheeks, small hands, short little bodies, toddler-like proportions, plainly much younger than school children. "
 "They look clearly different from each other and nothing like straight-fringe long-haired schoolgirls: the girl on the left has her light brown hair in two short high pigtails tied with plain elastics and wears a white-and-navy striped long-sleeve shirt with red dungaree shorts; "
 "the girl on the right has short wavy chestnut hair in a small bob held by one plain hairclip and wears a mustard-yellow hooded sweatshirt and a small denim skirt with tights. "
 "All three look at the camera and smile gently with closed lips. "
 "PLACE AND LIGHT: a sunny city park on a summer afternoon: green grass, leafy trees, warm golden daylight, soft blue sky, a gentle blur in the background. "
 "COMPOSITION: medium shot of the three figures from the knees up, centred, faces in the upper middle of the square, eye-level camera with the girls' faces slightly lower than Aga's. Exactly three people in the picture: Aga and the two small girls; open grass and trees around them. "
 "AVOID (must not appear): text, letters, numbers, logo, watermark, caption, frame border, round mask drawn on the image, black bars, photorealistic, 3D render, white doctor's coat, stethoscope, ID badge, lanyard, extra person, fourth person, people in the background, duplicated person, extra fingers, extra hands, extra limbs, teenager, adult-looking girls, school-age girls, twins, identical girls, long straight hair with straight fringe, open mouth, bowing, night, winter, snow, rain, phone frame, phone interface, icons.")
def sha(p): return hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
def main(a):
    r = int(a[a.index('--runda') + 1])
    wid = f'FOTO_Aga_z_wnuczkami_flash_r{r}'; plik = f'{TU}E01_SC09_FOTO_Aga_z_wnuczkami_flash_r{r}.png'
    rjp = os.path.join(REPO, REJESTR); rj = json.load(open(rjp, encoding='utf-8'))
    wyd = sum(w.get('usd', 0) for w in rj['wpisy'] if w.get('temat') == TEMAT)
    prob = [w for w in rj['wpisy'] if w.get('temat') == TEMAT]
    print(f'== {wid} {len(PROMPT.split())} slow, koszt {KOSZT} USD, wydane {wyd:.3f}, proby {len(prob)}/{MAX_PROB}')
    if '--prompt' in a: print(PROMPT)
    if len(PROMPT.split()) > LIMIT_SLOW: print('ODMOWA slowa'); return 2
    if len(prob) >= MAX_PROB or r != len(prob) + 1: print('ODMOWA: licznik prob/runda'); return 2
    if wyd + KOSZT > LIMIT_ZLECENIA + 1e-9: print('ODMOWA: limit zlecenia'); return 3
    if '--generuj' not in a: return 0
    out = os.path.join(REPO, plik)
    if os.path.exists(out): print('ODMOWA: plik istnieje'); return 2
    img = ['data:image/' + ('jpeg' if x.endswith('.jpg') else 'png') + ';base64,' + base64.b64encode(open(os.path.join(REPO, x), 'rb').read()).decode() for x in REFS]
    import urllib.request
    body = {'model': MODEL, 'prompt': PROMPT, 'size': SIZE, 'response_format': 'b64_json', 'watermark': False, 'output_format': 'png', 'image': img}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'Authorization': AUTH})
    t0 = time.time()
    try:
        resp = json.loads(urllib.request.urlopen(req, timeout=300).read())
        dane = base64.b64decode(resp['data'][0]['b64_json'])
        if dane[:4] != b'\x89PNG': raise ValueError('nie PNG')
    except Exception as e:
        info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
        print(f'PRZERWANO {wid}: {type(e).__name__} {info}')
        rj['wpisy'].append({'id': wid, 'model': MODEL, 'temat': TEMAT, 'runda': r, 'status': 'blad', 'blad': type(e).__name__, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None, 'uwaga': 'koszt nieznany; 0 USD w sumie rejestru'})
        with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        return 5
    with open(out, 'xb') as f: f.write(dane)
    w = {'id': wid, 'model': MODEL, 'temat': TEMAT, 'tryb': 'nowa_klatka_flash_z_referencjami', 'status': 'ok', 'runda': r, 'sha256': sha(plik), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': KOSZT, 'plik': plik, 'wejscia': len(REFS), 'uwaga': 'ECHO-354 pkt 3; kwota wg cennika'}
    rj['wpisy'].append(w)
    with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
    with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'czas': w['czas'], 'id': wid, 'runda': 'FOTO-WNUCZKI', 'model': MODEL, 'size': SIZE, 'refs': [{'plik': x, 'sha256': sha(x)} for x in REFS], 'slowa': len(PROMPT.split()), 'prompt_sha256': hashlib.sha256(PROMPT.encode()).hexdigest(), 'usd': KOSZT, 'usage': resp.get('usage'), 'sek': round(time.time() - t0, 1), 'plik': plik, 'sha256': w['sha256']}, ensure_ascii=False) + '\n')
    print(plik, w['sha256'][:16], f'{KOSZT:.3f} USD'); return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
