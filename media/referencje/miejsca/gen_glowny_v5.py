#!/usr/bin/env python3
"""Runda 4 (ocena r3) - kamera glowny, wersje _v5.
 deska  : jedna edycja Seedream wycinka PL_mapa_czerwona_v4 (x 1200-2480, y 480-1440): przednie prawe biurko skrocone do
          zasiegu z oryginalu (lewy koniec ok. x 2040), na lewo od niego podloga; czyste ramie blondynki.  0,043 USD.
 wzor P : PL_mapa_czerwona_v5 = v4 + obszar biurka/blondynki z edycji P (twarda maska, wyrownanie koloru poza obszarem);
          krzeslo Marty zawsze z oryginalu.
 rodzina: 6 wariantow glowny _v5 (zastepuja _v4): warstwa ludzi ze wzoru _v5 z PELNYM kryciem i twarda maska
          (roznica wzor_v5 - oryginal wzoru; wypelnione dziury, piorko 1,5 px), korekta swiatla = stosunek
          rozmytego (r 25) oryginalu wariantu do oryginalu wzoru; bez mieszania z tlem wariantu (brak przenikania).
          Krzeslo Marty i narozni blatu (x 785-860, y 995-1035) z bazy _v4 bez zmian.
Uzycie (z media/referencje/miejsca): ARK_API_KEY=proxy-injected LATKI_DIR=<scr> python3 -I gen_glowny_v5.py deska
   LATKI_DIR=<scr> python3 -I gen_glowny_v5.py wzor PLIK ; python3 -I gen_glowny_v5.py rodzina"""
import base64, hashlib, io, json, os, sys, time, urllib.request, urllib.error
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
USD, LIMIT = 0.043, 1.00
LOG = 'REF_sala_pelna_koszt_log_r2.json'
SCR = os.environ.get('LATKI_DIR', '.')
WZ_OR, WZ_V4, WZ_V5 = ('M02_PSE_SALA_PL_mapa_czerwona.jpg', 'M02_PSE_SALA_PL_mapa_czerwona_v4.jpg',
                       'M02_PSE_SALA_PL_mapa_czerwona_v5.jpg')
X0, Y0, CW, CH = 1200, 480, 1280, 960
# obszar przyjmowany z edycji biurka (poligon, uklad kadru): przedluzenie biurka + ramie blondynki
OBSZAR = [(1795, 825), (2015, 825), (2050, 1080), (2060, 1440), (1700, 1440), (1700, 1300), (1820, 1285), (1828, 1060)]
KRZESLO = [(1615, 1040), (1710, 1020), (1715, 935), (1855, 925), (1862, 965), (1845, 1060), (1828, 1180),
           (1822, 1250), (1800, 1268), (1625, 1272), (1612, 1200), (1610, 1100)]
NAROZNIK = (770, 985, 875, 1045)
CELE = ['M02_PSE_SALA_PL_glowny', 'M02_PSE_SALA_PL_popoludnie', 'M02_PSE_SALA_PL_mapa_pomaranczowa',
        'M02_PSE_SALA_PL_mapa_czerwona_v1_mapa_pomaranczowa', 'M02_PSE_SALA_glowny', 'M02_PSE_SALA_wariant_swiatla']
PRZES = {'M02_PSE_SALA_glowny': 1}
PROMPT = ('Edit this image minimally, keep everything else exactly the same (framing, light, people, chairs, monitors, the '
          'glass door). Only change: the grey desk with papers in the bottom-right foreground, in front of the grey-haired '
          'man in the white shirt, is much NARROWER - it is a small desk only as wide as the man himself; its left edge is '
          'directly below his hands, nothing of the desk is left of his hands. In the freed space on the left you see the '
          'light floor tiles, the legs and the chair base of the blonde woman with the headset, and the empty black office '
          'chair in the middle. The blonde woman: her left arm and sleeve have a clean sharp outline. Same anime style.')

def sciezka(f): return f if os.path.exists(f) else os.path.join('odrzucone', f)   # _v4 po rundzie 4 w odrzucone/
def f32(im): return np.asarray(im, dtype=np.float32)
def u8(a): return Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8))
def blur(a, r): return f32(u8(a).filter(ImageFilter.GaussianBlur(r)))

def poligon(p, shape, dil=0, bl=0):
    im = Image.new('L', (shape[1], shape[0]), 0); ImageDraw.Draw(im).polygon(p, fill=255)
    if dil: im = im.filter(ImageFilter.MaxFilter(dil))
    if bl: im = im.filter(ImageFilter.GaussianBlur(bl))
    return f32(im) / 255

def meta(plik, d):
    b = open(plik, 'rb').read()
    d.update({'kind': 'obraz', 'temat': 'ZERO-E01-REF-001-sala-pse-pelna', 'runda': 4, 'file': plik, 'bytes': len(b),
              'sha256': hashlib.sha256(b).hexdigest(), 'created_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())})
    json.dump(d, open(plik[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False)

def deska():
    log = json.load(open(LOG))
    if (len(log) + 1) * USD > LIMIT + 1e-9: print('ODMOWA: limit'); return
    crop = Image.open(sciezka(WZ_V4)).convert('RGB').crop((X0, Y0, X0 + CW, Y0 + CH))
    buf = io.BytesIO(); crop.save(buf, 'JPEG', quality=95)
    body = {'model': MODEL, 'prompt': PROMPT, 'size': '%dx%d' % (CW, CH), 'response_format': 'b64_json', 'watermark': False,
            'image': 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try: r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e: print('HTTP', e.code, e.read().decode()[:300]); return
    p = sum(e['id'] == 'glowny_deska_r4' for e in log) + 1
    log.append({'id': 'glowny_deska_r4', 'proba': p, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': USD, 'usage': r.get('usage')})
    json.dump(log, open(LOG, 'w'), indent=1)
    plik = os.path.join(SCR, 'glowny_deska_r4_p%d.jpg' % p)
    Image.open(io.BytesIO(base64.b64decode(r['data'][0]['b64_json']))).convert('RGB').save(plik, quality=93)
    print('edycja', plik, 'runda2-4 USD', round(len(log) * USD, 3))

def wzor(plik):
    v, o = f32(Image.open(sciezka(WZ_V4)).convert('RGB')), f32(Image.open(WZ_OR).convert('RGB'))
    ed = f32(Image.open(plik).convert('RGB').resize((CW, CH), Image.LANCZOS))
    crop = v[Y0:Y0 + CH, X0:X0 + CW]
    m = poligon(OBSZAR, v.shape[:2], bl=2)
    mc = m[Y0:Y0 + CH, X0:X0 + CW]; poza = mc < 0.01
    for k in range(3):
        ma, sa, mb, sb = crop[..., k][poza].mean(), crop[..., k][poza].std(), ed[..., k][poza].mean(), ed[..., k][poza].std()
        ed[..., k] = (ed[..., k] - mb) * (sa / max(sb, 1e-3)) + ma
    edf = v.copy(); edf[Y0:Y0 + CH, X0:X0 + CW] = ed
    m = m * (1 - poligon(KRZESLO, v.shape[:2], dil=9, bl=3))
    out = v * (1 - m[..., None]) + edf * m[..., None]
    u8(out).save(WZ_V5, quality=93)
    meta(WZ_V5, {'id': 'M02_PSE_SALA_PL_mapa_czerwona_v5', 'baza': WZ_V4, 'edycja': os.path.basename(plik), 'model': MODEL,
                 'prompt': PROMPT, 'metoda': 'v4 + poligon OBSZAR z edycji (twarda maska, piorko 2 px); krzeslo Marty z v4'})
    print(WZ_V5)

def maska_ludzi(w, o):
    d = np.abs(blur(w, 1.5) - blur(o, 1.5)).max(axis=2)
    m = (d > 22).astype(np.uint8) * 255; m[:740] = 0
    im = Image.fromarray(m).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    # wypelnienie dziur: zalanie tla od krawedzi, wszystko niezalane = wnetrze postaci
    a = np.asarray(im).copy(); a[:740] = 0
    inv = Image.fromarray(np.where(a > 0, 0, 255).astype(np.uint8)).copy()
    for x in range(0, a.shape[1], 16):
        for y in (745, a.shape[0] - 1):
            if inv.getpixel((x, y)) == 255: ImageDraw.floodfill(inv, (x, y), 128)
    for y in range(745, a.shape[0], 16):
        for x in (0, a.shape[1] - 1):
            if inv.getpixel((x, y)) == 255: ImageDraw.floodfill(inv, (x, y), 128)
    b = np.asarray(inv); a = np.where((a > 0) | (b == 255), 255, 0).astype(np.uint8)
    im = Image.fromarray(a).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    m = f32(im) / 255
    m *= 1 - poligon(KRZESLO, o.shape[:2], dil=9)
    x1, y1, x2, y2 = NAROZNIK; m[y1:y2, x1:x2] = 0
    return m

def rodzina():
    w, o = f32(Image.open(WZ_V5).convert('RGB')), f32(Image.open(WZ_OR).convert('RGB'))
    m = maska_ludzi(w, o)
    u8(m * 255).save(os.path.join(SCR, 'maska_ludzi_v5.png'))
    for c in CELE:
        k = PRZES.get(c, 0)
        t = f32(Image.open(c + '.jpg').convert('RGB'))
        wk, ok, mk = np.roll(w, -k, axis=1), np.roll(o, -k, axis=1), np.roll(m, -k, axis=1)[..., None]
        ratio = np.clip(blur(t, 25) / np.maximum(blur(ok, 25), 8), 0.3, 3.0)
        out = t * (1 - mk) + (wk * ratio) * mk          # poza maska: oryginal wariantu (= _v4 bez rezydualnej delty)
        f = c + '_v5.jpg'; u8(out).save(f, quality=93)
        meta(f, {'id': c + '_v5', 'baza': c + '_v4.jpg', 'wzor': WZ_V5, 'przesuniecie_px': k,
                 'metoda': 'warstwa ludzi ze wzoru _v5 z pelnym kryciem, twarda maska (wypelniona sylwetka, piorko 1,5 px), '
                 'korekta swiatla: rozmyty (r 25) oryginal wariantu / oryginal wzoru; poza maska oryginal wariantu (krzeslo Marty i narozni blatu jak w _v4)'})
        print(f, 'maska %.1f%%' % (100 * m.mean()))

if __name__ == '__main__':
    a = sys.argv[1:]
    {'deska': lambda: deska(), 'wzor': lambda: wzor(a[1]), 'rodzina': lambda: rodzina()}[a[0]]()
