#!/usr/bin/env python3
"""Scena 6, runda 6b (ten sam temat, decyzja orkiestratora): edycja WYCINKA tla (Seedream) + wklejenie z miekka maska.
Pierwszy plan poza maska bitowo identyczny z baza. Klatki: S6-stanowisko_ref (baza v2) i UJ7-02 (baza v3).
Uzycie (z media/scena5): ARK_API_KEY=proxy-injected python3 -I klatki/gen_obrazy_S6_r6b.py gen  ID   (platne, 1 wywolanie)
                         python3 -I klatki/gen_obrazy_S6_r6b.py sklej ID WYJSCIE                     (lokalnie, bez kosztu)
Wspolny log rundy 6: klatki/S6_koszt_log_r6.json, limit tematu 1,00 USD, bez limitu prob (decyzja wlasciciela), tylko limit kosztu."""
import base64, io, json, os, sys, time, urllib.request, urllib.error
import numpy as np
from PIL import Image, ImageFilter
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
USD_ZA_OBRAZ, LIMIT_USD, MAKS = 0.04, 1.00, 99   # limit prob zdjety przez wlasciciela; limit kosztu tematu twardy
K, LOG = 'klatki/', 'klatki/S6_koszt_log_r6.json'
TMP = os.environ.get('S6_TMP', K)            # surowe wyniki wycinkow (scratchpad)
STYL = (' Keep everything else in the image exactly the same: the same soft out-of-focus blur, colours, warm light, '
        'composition and anime style. Nobody standing. No readable text.')
J = {  # klatka: (baza, wycinek x0,y0,x1,y1, maska x0,y0,x1,y1, prompt)
 'S6-ref': ('S6-stanowisko_ref_v2.jpg', (1100, 250, 1500, 560), (1250, 285, 1440, 452),
   'Behind the two dark computer monitors in the centre of this image an office worker now sits at that desk, facing the '
   'monitors, working: a man with short grey hair and a light shirt, wearing a headset, his head and shoulders clearly '
   'visible above and between the two monitors, softly out of focus like the other people in the background.' + STYL),
 'UJ7-02': ('UJ7-02_start_v3.jpg', (780, 300, 1100, 620), [(932, 355), (990, 355), (990, 430), (938, 560), (932, 560)],   # wielokat na lewo od kurtki Marty i na prawo od ostrego krzesla
   'The dark office chair right of the centre of this image (in the blurred background, behind the man in the light-blue '
   'shirt) is now occupied: a woman with short light-brown hair in a beige sweater sits on it, facing left towards the '
   'monitors, working at the keyboard, softly out of focus like the rest of the background.' + STYL),
}

def _P(p):   # bazy przeniesione po ocenie r7 do odrzucone/
    return p if os.path.exists(p) else os.path.join(os.path.dirname(p), 'odrzucone', os.path.basename(p))

def wydane():
    try: return json.load(open(LOG))
    except Exception: return []

def gen(i):
    log = wydane()
    if (len(log) + 1) * USD_ZA_OBRAZ > LIMIT_USD + 1e-9: print('ODMOWA: limit'); return
    if sum(1 for e in log if e.get('klatka') == i + '-wycinek') >= MAKS: print('ODMOWA: wyczerpane proby'); return
    baza, wc, _, prompt = J[i]
    c = Image.open(_P(K + baza)).convert('RGB').crop(wc)
    s = 1280 / max(c.size); c = c.resize((round(c.size[0] * s), round(c.size[1] * s)), Image.LANCZOS)
    buf = io.BytesIO(); c.save(buf, 'JPEG', quality=95)
    body = {'model': MODEL, 'prompt': prompt, 'size': f'{c.size[0]}x{c.size[1]}', 'response_format': 'b64_json',
            'watermark': False, 'image': 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try: r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e: print('HTTP', e.code, e.read().decode()[:400]); return
    n = len([e for e in log if e.get('klatka') == i + '-wycinek']) + 1
    out = f'{TMP}{i}_wycinek_p{n}.png'
    Image.open(io.BytesIO(base64.b64decode(r['data'][0]['b64_json']))).save(out)
    for _ in range((r.get('usage') or {}).get('generated_images', 1)):
        log.append({'id': f'{i}_wycinek_p{n}', 'klatka': i + '-wycinek', 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': USD_ZA_OBRAZ})
    json.dump(log, open(LOG, 'w'), indent=1)
    print(out, r.get('usage'), 'runda 6 lacznie USD', round(len(log) * USD_ZA_OBRAZ, 2))

def maska(size, box, feather):
    from PIL import ImageDraw
    m = Image.new('L', size, 0)
    if isinstance(box, list): ImageDraw.Draw(m).polygon(box, fill=255)
    else: m.paste(255, box)
    return m.filter(ImageFilter.GaussianBlur(feather))

def sklej(i, wynik, wyj, latki=(), rozmycie=1.2, feather=6):
    baza, wc, mb, prompt = J[i]
    B = Image.open(_P(K + baza)).convert('RGB')
    E = Image.open(wynik).convert('RGB').resize((wc[2] - wc[0], wc[3] - wc[1]), Image.LANCZOS)
    o = np.asarray(B.crop(wc), float); e = np.asarray(E, float)
    # dopasowanie koloru: srednia i odchylenie kanalow w pasie wokol maski (tlo niezmienione)
    bb = mb if not isinstance(mb, list) else (min(p[0] for p in mb), min(p[1] for p in mb), max(p[0] for p in mb), max(p[1] for p in mb))
    lb = (bb[0] - wc[0], bb[1] - wc[1], bb[2] - wc[0], bb[3] - wc[1])
    ring = np.ones(o.shape[:2], bool); ring[lb[1]:lb[3], lb[0]:lb[2]] = False
    for ch in range(3):
        e[..., ch] = (e[..., ch] - e[..., ch][ring].mean()) / (e[..., ch][ring].std() + 1e-6) * o[..., ch][ring].std() + o[..., ch][ring].mean()
    E = Image.fromarray(np.clip(e, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(rozmycie))
    full = B.copy(); full.paste(E, wc[:2])
    M = maska(B.size, mb, feather)
    R = Image.composite(full, B, M)
    for (src, box, f) in latki:     # dodatkowe latki tla z innego pliku (np. rudowlosa z v4)
        R = Image.composite(Image.open(_P(K + src)).convert('RGB'), R, maska(B.size, box, f))
    R.save(K + wyj + '.jpg', quality=100, subsampling=0)
    json.dump({'technika': 'edycja wycinka tla + wklejenie z miekka maska i dopasowaniem koloru', 'baza': baza,
               'wycinek': wc, 'maska': mb, 'latki': latki, 'prompt': prompt, 'wynik_wycinka': os.path.basename(wynik)},
              open(K + wyj + '.meta.json', 'w'), indent=1)
    print('zapisano', wyj)

if __name__ == '__main__':
    if sys.argv[1] == 'gen': gen(sys.argv[2])
    if sys.argv[1] == 'sklej':   # sklej ID WYNIK WYJSCIE
        sklej(sys.argv[2], sys.argv[3], sys.argv[4],
              latki=[('S6-stanowisko_ref_v4.jpg', (1545, 330, 1708, 690), 8)] if sys.argv[2] == 'S6-ref' else ())
