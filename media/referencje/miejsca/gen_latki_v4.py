#!/usr/bin/env python3
"""Runda 3 (ocena r2): latki lokalne _v4 dla widokow W i S.
- W (PL_widok_W, widok_W): ponowne wklejenie ZAPISANEJ edycji z rundy 2 (bez API) z ROI poszerzonym w prawo
  i bez erozji maski na krawedzi kadru - usuwa ducha starego krzesla (ok. x 1885-1980, y 975-1440). Baza: _v2.
- S (PL_widok_S, widok_S): nowa edycja Seedream wycinka _v3 - kazde oparcie w srodkowym rzedzie wyraznie zajete.
Wklejenie: cale ROI z edycji, miekka krawedz, dopasowanie koloru (poza ROI); poza ROI piksele bazy bez zmian.
Uzycie (z media/referencje/miejsca):
  LATKI_DIR=<scratchpad> python3 -I gen_latki_v4.py --ponow NAZWA PLIK_EDYCJI
  ARK_API_KEY=proxy-injected LATKI_DIR=<scratchpad> python3 -I gen_latki_v4.py NAZWA
Licznik: REF_sala_pelna_koszt_log_r2.json (limit ECHO-177: 1,00 USD lacznie dla rund 2-3), 0,043 USD/wywolanie."""
import base64, hashlib, io, json, os, sys, time, urllib.request, urllib.error
import numpy as np
from PIL import Image, ImageFilter
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
USD, LIMIT, MAKS = 0.043, 1.00, 2
LOG = 'REF_sala_pelna_koszt_log_r2.json'
CW, CH = 1280, 960
SCR = os.environ.get('LATKI_DIR', '.')
KEEP = ('Edit this image minimally. Keep EVERYTHING else exactly the same: framing, perspective, light, colours, desks, '
        'monitors, chairs, floor, walls, windows, the glass door and all the people. ')
END = (' Nobody standing, no new objects, no bag or jacket, no text or letters. Same anime style, clean line art, soft cel '
       'shading.')
S_PROMPT = ('In the middle row of desks (behind the row of black monitor backs in the foreground): every office chair there '
            'has a person clearly SITTING in it - each operator sits right on their own chair, back against the backrest, '
            'facing their monitor; no empty chair back is visible anywhere in that row; where a chair back stands alone '
            'next to a person, that person now sits in it.')
# nazwa: (baza, x0, y0, ROI w wycinku, prompt albo None)
J = {
 'M02_PSE_SALA_PL_widok_W': ('_v2', 1180, 480, (160, 260, 1000, 960), None),
 'M02_PSE_SALA_widok_W': ('_v2', 1180, 480, (160, 260, 1000, 960), None),
 'M02_PSE_SALA_PL_widok_S': ('_v3', 700, 400, (200, 120, 1040, 540), KEEP + S_PROMPT + END),
 'M02_PSE_SALA_widok_S': ('_v3', 700, 400, (200, 120, 1040, 540), KEEP + S_PROMPT + END),
}

def f32(im): return np.asarray(im, dtype=np.float32)

def maska_roi(roi, pad=80, mn=41, bl=14):
    x1, y1, x2, y2 = roi
    c = np.zeros((CH + 2 * pad, CW + 2 * pad), np.uint8)
    X1 = 0 if x1 <= 0 else x1 + pad; Y1 = 0 if y1 <= 0 else y1 + pad          # ROI na krawedzi wycinka siega poza
    X2 = CW + 2 * pad if x2 >= CW else x2 + pad; Y2 = CH + 2 * pad if y2 >= CH else y2 + pad
    c[Y1:Y2, X1:X2] = 255
    m = f32(Image.fromarray(c).filter(ImageFilter.MinFilter(mn)).filter(ImageFilter.GaussianBlur(bl))) / 255
    return m[pad:pad + CH, pad:pad + CW]

def wklej(crop, ed, roi):
    a, b = f32(crop), f32(ed)
    x1, y1, x2, y2 = roi
    poza = np.ones(a.shape[:2], bool); poza[y1:y2, x1:x2] = False
    for k in range(3):
        ma, sa, mb, sb = a[..., k][poza].mean(), a[..., k][poza].std(), b[..., k][poza].mean(), b[..., k][poza].std()
        b[..., k] = (b[..., k] - mb) * (sa / max(sb, 1e-3)) + ma
    mm = maska_roi(roi)
    out = a * (1 - mm[..., None]) + np.clip(b, 0, 255) * mm[..., None]
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)), float(mm.mean())

def zlacz(n, ed, zrodlo, prompt, usage):
    baza, x0, y0, roi, _ = J[n]
    full = Image.open(n + baza + '.jpg').convert('RGB')
    crop = full.crop((x0, y0, x0 + CW, y0 + CH))
    if ed.size != crop.size: ed = ed.resize(crop.size, Image.LANCZOS)
    lat, frac = wklej(crop, ed, roi)
    full.paste(lat, (x0, y0)); full.save(n + '_v4.jpg', quality=93)
    b = open(n + '_v4.jpg', 'rb').read()
    json.dump({'id': n + '_v4', 'kind': 'obraz', 'temat': 'ZERO-E01-REF-001-sala-pse-pelna', 'runda': 3,
               'metoda': 'latka lokalna: cale ROI z edycji (miekka krawedz, bez erozji na krawedzi kadru), dopasowanie '
               'koloru; poza ROI piksele bazy', 'baza': n + baza + '.jpg', 'edycja': zrodlo,
               'wycinek_xywh': [x0, y0, CW, CH], 'roi_w_wycinku': list(roi), 'udzial_maski_w_wycinku': round(frac, 4),
               'model': MODEL, 'prompt': prompt, 'usage': usage, 'size': '%dx%d' % full.size, 'file': n + '_v4.jpg',
               'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest(),
               'created_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())},
              open(n + '_v4.meta.json', 'w'), indent=1, ensure_ascii=False)
    print(n + '_v4.jpg', 'maska %.1f%% wycinka' % (100 * frac))

def gen(n):
    log = json.load(open(LOG)) if os.path.exists(LOG) else []
    if (len(log) + 1) * USD > LIMIT + 1e-9:
        print(n, 'ODMOWA: limit', LIMIT, 'USD (wydano', round(len(log) * USD, 3), ')'); return
    if sum(e['id'] == n + '_r3' for e in log) >= MAKS:
        print(n, 'ODMOWA: wykorzystano', MAKS, 'proby w rundzie 3'); return
    baza, x0, y0, roi, prompt = J[n]
    crop = Image.open(n + baza + '.jpg').convert('RGB').crop((x0, y0, x0 + CW, y0 + CH))
    buf = io.BytesIO(); crop.save(buf, 'JPEG', quality=95)
    body = {'model': MODEL, 'prompt': prompt, 'size': '%dx%d' % (CW, CH), 'response_format': 'b64_json',
            'watermark': False, 'image': 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        print(n, 'HTTP', e.code, e.read().decode()[:300]); return
    proba = sum(e['id'] == n + '_r3' for e in log) + 1
    log.append({'id': n + '_r3', 'proba': proba, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': USD, 'usage': r.get('usage')})
    json.dump(log, open(LOG, 'w'), indent=1)
    ed = Image.open(io.BytesIO(base64.b64decode(r['data'][0]['b64_json']))).convert('RGB')
    plik = os.path.join(SCR, n + '_latka_r3_p%d.jpg' % proba); ed.save(plik, quality=92)
    zlacz(n, ed, os.path.basename(plik), prompt, r.get('usage'))
    print('runda2+3 USD', round(len(log) * USD, 3))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--ponow':
        zlacz(a[1], Image.open(a[2]).convert('RGB'), os.path.basename(a[2]), None, None)
    else:
        for n in a: gen(n)
