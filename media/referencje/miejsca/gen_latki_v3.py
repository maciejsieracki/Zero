#!/usr/bin/env python3
"""Runda 2 (ECHO-175/177): widoki N/E/S/W - zero wolnych krzesel (miejsce Marty nie jest z nich rozpoznawalne).
Lataka lokalna: wycinek 1280x960 z <nazwa>_v2.jpg -> edycja Seedream 5.5 (tylko posadzenie osoby na pustym krzesle)
-> wklejenie z miekka maska (roznica edycja-wycinek, tylko w ROI wokol krzesla), dopasowanie koloru do wycinka.
Poza ROI kazdy piksel = _v2 (geometria i kadr bez zmian). Wynik: <nazwa>_v3.jpg + .meta.json (+ wycinek edycji w scratchpad).
Uzycie (z katalogu media/referencje/miejsca): ARK_API_KEY=proxy-injected python3 -I gen_latki_v3.py NAZWA [NAZWA...]
Osobny licznik rundy 2: REF_sala_pelna_koszt_log_r2.json, 0,043 USD/obraz, TWARDY LIMIT 1,00 USD, maks. 2 proby/obraz."""
import base64, hashlib, io, json, os, sys, time, urllib.request, urllib.error
import numpy as np
from PIL import Image, ImageFilter
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
USD, LIMIT, MAKS = 0.043, 1.00, 2
LOG = 'REF_sala_pelna_koszt_log_r2.json'
CW, CH = 1280, 960

KEEP = ('Edit this image minimally. Keep EVERYTHING else exactly the same: framing, perspective, light, colours, desks, '
        'monitors, chairs, floor, walls, windows and all the other people. ')
END = ('The person sits on the chair, facing the monitors, calmly working with hands on the keyboard or mouse. Nobody '
       'standing, no new objects, no bag or jacket, no text or letters. Same anime style, clean line art, soft cel shading.')

def P(what): return KEEP + what + ' ' + END

# nazwa: (x0, y0 wycinka w kadrze 2560x1440, ROI w ukladzie wycinka (x1, y1, x2, y2), prompt)
J = {
 'M02_PSE_SALA_PL_widok_N': (1280, 480, (360, 380, 980, 960), P(
   'The large empty black office chair at the bottom centre of the image, in front of the front desk with the single '
   'monitor: seat a woman with short silver-grey hair in a light beige cardigan on it, seen from behind, her head and '
   'shoulders above the backrest.')),
 'M02_PSE_SALA_widok_N': (1280, 480, (360, 380, 980, 960), P(
   'The large empty black office chair at the bottom centre of the image, in front of the front desk with the dark '
   'monitor: seat a bald man in a sage-green sweater on it, seen from behind, his head and shoulders above the backrest.')),
 'M02_PSE_SALA_PL_widok_E': (420, 480, (330, 240, 900, 900), P(
   'The empty black office chair in the lower left-centre of the image, next to the front desk with three monitors: seat '
   'a man with short grey hair in a white shirt wearing a headset on it, facing the monitors (to the right).')),
 'M02_PSE_SALA_widok_E': (420, 480, (330, 240, 900, 900), P(
   'The empty black office chair in the lower left-centre of the image, next to the front desk with three monitors: seat '
   'a woman with a short blond bob in a cream blouse on it, facing the monitors (to the right).')),
 'M02_PSE_SALA_PL_widok_S': (1000, 480, (320, 170, 900, 760), P(
   'Two changes: 1) the empty black office chair at the desk with two monitors in the centre-right of the image: seat a '
   'man with short grey hair in a light grey sweater on it, facing the monitors. 2) In the row behind, between the blonde '
   'woman on the phone and the man with the headset, the empty chair there gets a seated woman with short red hair.')),
 'M02_PSE_SALA_widok_S': (1000, 480, (500, 240, 900, 760), P(
   'The empty black office chair at the desk with two monitors in the centre-right of the image, next to the glass '
   'door: seat a bald man in a white shirt on it, facing the monitors.')),
 'M02_PSE_SALA_PL_widok_W': (1180, 480, (160, 260, 760, 960), P(
   'The empty black office chair at the bottom centre-left of the image, in front of the desk with two monitors: seat a '
   'woman with short light-blond hair in a beige sweater on it, seen from behind, facing the monitors.')),
 'M02_PSE_SALA_widok_W': (1180, 480, (160, 260, 760, 960), P(
   'The empty black office chair at the bottom centre-left of the image, in front of the desk with two monitors: seat a '
   'man with short grey hair in a sage-green shirt on it, seen from behind, facing the monitors.')),
}
SCR = os.environ.get('LATKI_DIR', '.')
PELNA = True   # cale ROI (miekka krawedz) - maska z roznicy zostawiala slady starego krzesla

def f32(im): return np.asarray(im, dtype=np.float32)

def wklej(crop, ed, roi):
    a, b = f32(crop), f32(ed)
    x1, y1, x2, y2 = roi
    poza = np.ones(a.shape[:2], bool); poza[y1:y2, x1:x2] = False
    for k in range(3):                                   # dopasowanie koloru edycji do wycinka (poza ROI)
        ma, sa, mb, sb = a[..., k][poza].mean(), a[..., k][poza].std(), b[..., k][poza].mean(), b[..., k][poza].std()
        b[..., k] = (b[..., k] - mb) * (sa / max(sb, 1e-3)) + ma
    d = np.abs(f32(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))) -
               f32(Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)))).max(axis=2)
    m = np.zeros_like(d); m[y1:y2, x1:x2] = (d[y1:y2, x1:x2] > 24) * 255.0
    im = Image.fromarray(m.astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(25))
    r = np.zeros_like(d); r[y1:y2, x1:x2] = 1                                   # nic poza ROI
    r = f32(Image.fromarray((r * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(41)).filter(ImageFilter.GaussianBlur(14))) / 255
    mm = r if PELNA else f32(im.filter(ImageFilter.GaussianBlur(7))) / 255 * r   # PELNA: cale ROI z edycji
    out = a * (1 - mm[..., None]) + np.clip(b, 0, 255) * mm[..., None]
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)), float(mm.mean())

def zlacz(n, x0, y0, roi, ed, proba, prompt, usage):
    full = Image.open(n + '_v2.jpg').convert('RGB')
    crop = full.crop((x0, y0, x0 + CW, y0 + CH))
    lat, frac = wklej(crop, ed, roi)
    full.paste(lat, (x0, y0)); full.save(n + '_v3.jpg', quality=93)
    b = open(n + '_v3.jpg', 'rb').read()
    json.dump({'id': n + '_v3', 'kind': 'obraz', 'temat': 'ZERO-E01-REF-001-sala-pse-pelna', 'runda': 2,
               'decyzja': ['ECHO-175', 'ECHO-177'], 'metoda': 'latka lokalna: wycinek -> edycja Seedream -> wklejenie '
               '(cale ROI, miekka krawedz 14 px), dopasowanie koloru; poza ROI piksele _v2', 'baza': n + '_v2.jpg',
               'wycinek_xywh': [x0, y0, CW, CH], 'roi_w_wycinku': list(roi), 'udzial_maski_w_wycinku': round(frac, 4),
               'model': MODEL, 'prompt': prompt, 'proba': proba, 'usage': usage, 'size': '%dx%d' % full.size,
               'file': n + '_v3.jpg', 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest(), 'estimated_usd_max': USD,
               'created_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())},
              open(n + '_v3.meta.json', 'w'), indent=1, ensure_ascii=False)
    return frac

def ponow(n, proba):   # ponowne wklejenie zapisanej edycji (np. po korekcie ROI) - bez wywolania API
    x0, y0, roi, prompt = J[n]
    ed = Image.open(os.path.join(SCR, n + '_latka_p%d.jpg' % proba)).convert('RGB')
    log = json.load(open(LOG)); u = [e.get('usage') for e in log if e['id'] == n and e['proba'] == proba]
    print(n, 'ponowne wklejenie proby', proba, 'maska %.1f%%' % (100 * zlacz(n, x0, y0, roi, ed, proba, prompt, u[0] if u else None)))

def gen(n):
    log = json.load(open(LOG)) if os.path.exists(LOG) else []
    if (len(log) + 1) * USD > LIMIT + 1e-9:
        print(n, 'ODMOWA: limit', LIMIT, 'USD (wydano', round(len(log) * USD, 3), ')'); return
    if sum(e['id'] == n for e in log) >= MAKS:
        print(n, 'ODMOWA: wykorzystano', MAKS, 'proby'); return
    x0, y0, roi, prompt = J[n]
    crop = Image.open(n + '_v2.jpg').convert('RGB').crop((x0, y0, x0 + CW, y0 + CH))
    buf = io.BytesIO(); crop.save(buf, 'JPEG', quality=95)
    body = {'model': MODEL, 'prompt': prompt, 'size': '%dx%d' % (CW, CH), 'response_format': 'b64_json',
            'watermark': False, 'image': 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        print(n, 'HTTP', e.code, e.read().decode()[:300]); return
    proba = sum(e['id'] == n for e in log) + 1
    log.append({'id': n, 'proba': proba, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': USD, 'usage': r.get('usage')})
    json.dump(log, open(LOG, 'w'), indent=1)
    ed = Image.open(io.BytesIO(base64.b64decode(r['data'][0]['b64_json']))).convert('RGB')
    if ed.size != crop.size: ed = ed.resize(crop.size, Image.LANCZOS)
    ed.save(os.path.join(SCR, n + '_latka_p%d.jpg' % proba), quality=92)
    frac = zlacz(n, x0, y0, roi, ed, proba, prompt, r.get('usage'))
    print(n, 'OK proba', proba, 'maska %.1f%% wycinka' % (100 * frac), 'runda2 USD', round(len(log) * USD, 3))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--ponow':
        ponow(a[1], int(a[2]))
    else:
        for n in a: gen(n)
