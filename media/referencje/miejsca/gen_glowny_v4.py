#!/usr/bin/env python3
"""Runda 3 (ocena r2) - kamera glowny: krzeslo Marty wyraznie puste i widoczne, siwy mezczyzna na swoim oryginalnym
krzesle z prawej, bez rozowego refleksu z wariantu czerwonego. Wersje _v4.
Kroki:
 1) baza0 = PL_mapa_czerwona_v2 z prostokatem x 1560-2240, y 880-1440 z oryginalu PL_mapa_czerwona (oba krzesla puste,
    pelne krycie, miekka krawedz 10 px).
 2) jedna edycja Seedream wycinka baza0 (x 1200-2480, y 480-1440): siwy mezczyzna na duzym przednim krzesle, kobieta
    w sluchawkach dokonczona na swoim krzesle, krzeslo Marty puste.  (koszt 0,043 USD; licznik REF_sala_pelna_koszt_log_r2.json)
 3) wzor_v4 = baza0 + ROI z edycji; krzeslo Marty (wielokat) zawsze z oryginalu, pelne krycie.
 4) przeniesienie na rodzine: cel_v4 = oryginal_celu + maska * (wzor_v4 - oryginal_wzoru)
    (dodawana jest tylko roznica = ludzie; tam gdzie wzor = oryginal wzoru zostaje oryginal celu, wiec swiatlo i refleksy
    celu sa jego wlasne - brak rozowego refleksu z wariantu czerwonego). Krzeslo Marty: oryginal celu, maska = 0.
Uzycie (z media/referencje/miejsca): ARK_API_KEY=proxy-injected LATKI_DIR=<scratchpad> python3 -I gen_glowny_v4.py edycja
                                    LATKI_DIR=<scratchpad> python3 -I gen_glowny_v4.py sklej PLIK_EDYCJI"""
import base64, hashlib, io, json, os, sys, time, urllib.request, urllib.error
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
USD, LIMIT = 0.043, 1.00
LOG = 'REF_sala_pelna_koszt_log_r2.json'
SCR = os.environ.get('LATKI_DIR', '.')
WZ_OR, WZ_V2 = 'M02_PSE_SALA_PL_mapa_czerwona.jpg', 'M02_PSE_SALA_PL_mapa_czerwona_v2.jpg'
Q = (1560, 880, 2240, 1440)
X0, Y0, CW, CH = 1200, 480, 1280, 960
ROI = (1560, 820, 2260, 1440)               # obwiednia obszaru z edycji (uklad kadru)
ROI_PROST = [(1950, 820, 2260, 1030), (1835, 1030, 2260, 1440), (1560, 1240, 1900, 1440)]  # suma prostokatow z edycji
# krzeslo Marty w kadrze 2560x1440 (oparcie, siedzisko, podstawa) - zawsze z oryginalu danego wariantu
KRZESLO = [(1615, 1040), (1710, 1020), (1715, 935), (1855, 925), (1862, 965), (1845, 1060), (1828, 1180),
           (1822, 1250), (1800, 1268), (1625, 1272), (1612, 1200), (1610, 1100)]
CELE = ['M02_PSE_SALA_PL_mapa_czerwona', 'M02_PSE_SALA_PL_glowny', 'M02_PSE_SALA_PL_popoludnie',
        'M02_PSE_SALA_PL_mapa_pomaranczowa', 'M02_PSE_SALA_PL_mapa_czerwona_v1_mapa_pomaranczowa', 'M02_PSE_SALA_glowny',
        'M02_PSE_SALA_wariant_swiatla']
PRZES = {'M02_PSE_SALA_glowny': 1}
PROMPT = ('Edit this image minimally, keep everything else exactly the same (framing, light, desks, monitors, the glass door, '
          'all people). 1) On the LARGE black office chair in the bottom-right foreground, closest to the camera, in front of '
          'the desk with papers: a man with short grey hair in a white shirt SITS in this chair, seen from behind, his head and '
          'shoulders above its backrest, his hands on the papers on that desk. He stays on that chair, to the right of the '
          'empty chair in the middle. 2) The woman with the headset at the desk on the right: she sits on her own chair, her '
          'back, hips and legs are complete. 3) The black office chair in the middle of the image (in front of the two monitors '
          'of the central desk) stays COMPLETELY EMPTY and fully visible, nobody near it. Nobody standing, no new objects, no '
          'text. Same anime style.')

def f32(im): return np.asarray(im, dtype=np.float32)
def blur(a, r): return f32(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)))

def maska_prost(box, shape, bl):
    m = np.zeros(shape, np.uint8); x1, y1, x2, y2 = box; m[y1:y2, x1:x2] = 255
    return f32(Image.fromarray(m).filter(ImageFilter.GaussianBlur(bl))) / 255

def maska_krzesla(shape):
    im = Image.new('L', (shape[1], shape[0]), 0); ImageDraw.Draw(im).polygon(KRZESLO, fill=255)
    return f32(im.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3))) / 255

def baza0():
    o, v = f32(Image.open(WZ_OR).convert('RGB')), f32(Image.open(WZ_V2).convert('RGB'))
    m = maska_prost(Q, o.shape[:2], 10)[..., None]
    return v * (1 - m) + o * m, o, v

def edycja():
    log = json.load(open(LOG))
    if (len(log) + 1) * USD > LIMIT + 1e-9:
        print('ODMOWA: limit', LIMIT); return
    b, _, _ = baza0()
    crop = Image.fromarray(np.clip(b + .5, 0, 255).astype(np.uint8)).crop((X0, Y0, X0 + CW, Y0 + CH))
    buf = io.BytesIO(); crop.save(buf, 'JPEG', quality=95)
    body = {'model': MODEL, 'prompt': PROMPT, 'size': '%dx%d' % (CW, CH), 'response_format': 'b64_json', 'watermark': False,
            'image': 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, e.read().decode()[:300]); return
    p = sum(e['id'] == 'glowny_wzor_r3' for e in log) + 1
    log.append({'id': 'glowny_wzor_r3', 'proba': p, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': USD, 'usage': r.get('usage')})
    json.dump(log, open(LOG, 'w'), indent=1)
    plik = os.path.join(SCR, 'glowny_wzor_r3_p%d.jpg' % p)
    Image.open(io.BytesIO(base64.b64decode(r['data'][0]['b64_json']))).convert('RGB').save(plik, quality=93)
    print('edycja', plik, 'runda2+3 USD', round(len(log) * USD, 3))

def sklej(plik):
    b, o, v = baza0()
    ed = f32(Image.open(plik).convert('RGB').resize((CW, CH), Image.LANCZOS))
    crop = b[Y0:Y0 + CH, X0:X0 + CW]
    roi = maska_prost((ROI[0] - X0, ROI[1] - Y0, ROI[2] - X0, CH + 60), (CH, CW), 1)
    poza = roi < 0.01
    for k in range(3):
        ma, sa, mb, sb = crop[..., k][poza].mean(), crop[..., k][poza].std(), ed[..., k][poza].mean(), ed[..., k][poza].std()
        ed[..., k] = (ed[..., k] - mb) * (sa / max(sb, 1e-3)) + ma
    full = np.zeros(o.shape[:2], np.float32); full[Y0:Y0 + CH, X0:X0 + CW] = 1
    m = sum(maska_prost(r, o.shape[:2], 1) for r in ROI_PROST).clip(0, 1)
    m = f32(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(31)).filter(ImageFilter.GaussianBlur(12))) / 255
    m[ROI[3] - 40:, ROI[0] + 20:ROI[2] - 20] = 1                     # dolna krawedz kadru: bez erozji
    m = f32(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))) / 255
    m *= (1 - maska_krzesla(o.shape[:2]))                             # krzeslo Marty z oryginalu
    edf = b.copy(); edf[Y0:Y0 + CH, X0:X0 + CW] = ed
    wzor = b * (1 - m[..., None]) + edf * m[..., None]
    kr = maska_krzesla(o.shape[:2])[..., None]
    wzor = wzor * (1 - kr) + o * kr
    # maska ludzi wzoru (roznica wzor_v4 - oryginal wzoru), bez krzesla Marty
    d = np.abs(blur(wzor, 2) - blur(o, 2)).max(axis=2)
    ml = (d > 20).astype(np.uint8) * 255; ml[:740] = 0
    ml = Image.fromarray(ml).filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(5))
    ml = f32(ml) / 255 * (1 - maska_krzesla(o.shape[:2]))
    delta = wzor - o
    mroi = m.copy()
    for c in CELE:
        t = f32(Image.open(c + '.jpg').convert('RGB'))
        k = PRZES.get(c, 0)
        dk, mk = np.roll(delta, -k, axis=1), np.roll(ml, -k, axis=1)
        # w ROI (nowe postacie): piksele wzoru x niskoczestotliwosciowy stosunek swiatla celu do oryginalu wzoru
        # (bez polprzezroczystosci); poza ROI: dodawana roznica (ludzie z rundy 2)
        ok = np.roll(o, -k, axis=1); wk = np.roll(wzor, -k, axis=1)
        ratio = np.clip(blur(t, 25) / np.maximum(blur(ok, 25), 8), 0.3, 3.0)
        mr = np.roll(mroi, -k, axis=1)[..., None]
        out = (1 - mr) * (t + mk[..., None] * dk) + mr * (wk * ratio)
        Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(c + '_v4.jpg', quality=93)
        bb = open(c + '_v4.jpg', 'rb').read()
        json.dump({'id': c + '_v4', 'kind': 'obraz', 'temat': 'ZERO-E01-REF-001-sala-pse-pelna', 'runda': 3,
                   'metoda': 'oryginal celu + maska_ludzi * (wzor_v4 - oryginal wzoru); krzeslo Marty z oryginalu celu '
                   '(pelne krycie); w ROI (suma prostokatow ROI_PROST) piksele wzoru x stosunek swiatla celu (blur 25) do oryginalu wzoru; wzor_v4 = PL_mapa_czerwona_v2 z krzeslami z oryginalu + jedna latka Seedream '
                   '(siwy mezczyzna na oryginalnym przednim krzesle)', 'baza': c + '.jpg', 'wzor': [WZ_OR, WZ_V2],
                   'edycja': os.path.basename(plik), 'prompt_edycji': PROMPT, 'przesuniecie_px': k,
                   'size': '%dx%d' % (t.shape[1], t.shape[0]), 'file': c + '_v4.jpg', 'bytes': len(bb),
                   'sha256': hashlib.sha256(bb).hexdigest(), 'created_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())},
                  open(c + '_v4.meta.json', 'w'), indent=1, ensure_ascii=False)
        print(c + '_v4.jpg')

if __name__ == '__main__':
    if sys.argv[1] == 'edycja': edycja()
    else: sklej(sys.argv[2])
