#!/usr/bin/env python3
"""Wstawka T-10, runda 1 poprawek klatek startowych (temat ZERO-E01-T10-KLATKI-009, ECHO-181).
WYLACZNIE latki lokalne: wycinek -> edycja Seedream -> wklejenie miekka maska; kolor i rozmycie dopasowane do
sasiedztwa w bazie. Poza maska obraz bitowo identyczny z baza; zapis bezstratny (PNG z rozszerzeniem .jpg, jak bazy).
Uzycie (z katalogu media/wstawkaT10):
  ARK_API_KEY=proxy-injected python3 -I klatki/gen_obrazy_T10_r1.py gen LATKA                 (platne, 1 wywolanie)
  python3 -I klatki/gen_obrazy_T10_r1.py sklej WYJSCIE LATKA=plik_wyniku [LATKA=...]          (lokalnie, bez kosztu)
Log kosztow tematu: klatki/T10_koszt_log_r1.json; twardy limit tematu 0,60 USD (sprawdzany przed kazdym wywolaniem)."""
import base64, io, json, os, re, sys, time, urllib.request, urllib.error
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
K, LOG = 'klatki/', 'klatki/T10_koszt_log_r1.json'
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = re.search(r"MODEL = '([^']+)'", open(K + 'gen_obrazy_T10.py').read()).group(1)   # ten sam model co klatki bazowe
USD_ZA_OBRAZ, LIMIT_USD = 0.04, 0.60
TMP = os.environ.get('T10_TMP', K)
STYL = (' Keep everything else in this image exactly the same: the same anime style, clean line art, soft cel shading, '
        'colours, cool studio light and composition. No text, letters, numbers, logos or brand marks anywhere.')
# LATKA: (baza, wycinek, maski [rect lub wielokat], sasiedztwo do koloru/ostrosci (rect), prompt)
L = {
 'T10-04-biurko': ('T10-04_start.jpg', (150, 330, 1000, 800),
   [[(262, 438), (482, 438), (482, 578), (752, 578), (755, 702), (690, 706), (610, 710), (604, 722), (448, 726), (300, 690),
     (262, 672), (220, 652), (218, 600), (262, 600)]],   # p2 maski: + cien laptopa pod dolna krawedzia i slad kabla z lewej,
   (60, 440, 270, 640),
   'Remove the computer monitor on its stand and the black laptop-tablet with its keyboard from the white news desk. '
   'Where they stood, the white desk top is completely EMPTY and clean, with the same smooth white surface and soft '
   'reflections as the rest of the desk; behind the desk only the dark studio background with the dark metal truss and '
   'the dark wall panels, continuing naturally. Do not add any object. Keep the sheets of paper and the woman\'s hands '
   'exactly the same.' + STYL),
}

# --- runda 3 (ECHO-182): wszedzie DOKLADNIE 2 kartki (jedna pod dlonmi, jedna po prawej rece prezenterki = lewa strona kadru) ---
KART = (' Keep both hands, fingers, sleeves and the remaining sheet(s) exactly the same. Plain white desk top where the removed '
        'paper was, same smooth white surface and soft light, no shadow, no mark.')
L['T10-02-kartki'] = ('T10-02_start.jpg', (420, 560, 1290, 800), [], (1180, 680, 1280, 720),
   'On the white news desk there must be EXACTLY TWO single sheets of paper: one single sheet in the centre under her '
   'hands, and one single sheet on the LEFT of the image. Remove completely the sheet of paper on the RIGHT of the image, '
   'and remove the extra sheets stacked under the centre sheet (the centre must be ONE flat single sheet with one clean '
   'outline).' + KART + STYL)
L['T10-04-kartki'] = ('T10-04_start_v3.jpg', (480, 560, 1120, 860), [], (500, 640, 600, 700),
   'On the white news desk there must be EXACTLY TWO single sheets of paper: one single sheet under her hands and one '
   'single sheet lying flat to the LEFT of it. Remove completely the sheet of paper in the lower right in front of her '
   'hands, the small sheet peeking out behind the left hand, and the extra layered sheets under the left sheet (each of '
   'the two sheets is ONE flat sheet with one clean outline).' + KART + STYL)

def _P(p):   # baza przeniesiona po akceptacji poprawki do odrzucone/
    return p if os.path.exists(p) else os.path.join(os.path.dirname(p), 'odrzucone', os.path.basename(p))

def wydane():
    try: return json.load(open(LOG))
    except Exception: return {'temat': 'ZERO-E01-T10-KLATKI-009', 'limit_usd': LIMIT_USD, 'wywolania': [], 'suma_usd': 0.0}

def gen(i):
    log = wydane()
    if log['suma_usd'] + USD_ZA_OBRAZ > LIMIT_USD + 1e-9:
        print('ODMOWA: limit tematu', LIMIT_USD, 'wydano', log['suma_usd']); return
    baza, wc, _, _, prompt = L[i]
    c = Image.open(_P(K + baza)).convert('RGB').crop(wc)
    s = 1280 / max(c.size); c = c.resize((round(c.size[0] * s), round(c.size[1] * s)), Image.LANCZOS)
    w, h = c.size
    if w * h < 921600:   # minimalna powierzchnia wyjscia
        s2 = (921600 / (w * h)) ** 0.5; c = c.resize((round(w * s2) + 1, round(h * s2) + 1), Image.LANCZOS)
    buf = io.BytesIO(); c.save(buf, 'JPEG', quality=95)
    body = {'model': MODEL, 'prompt': prompt, 'size': f'{c.size[0]}x{c.size[1]}', 'response_format': 'b64_json',
            'watermark': False, 'image': 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try: r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e: print('HTTP', e.code, e.read().decode()[:400]); return
    n = len([e for e in log['wywolania'] if e.get('latka') == i]) + 1
    out = f'{TMP}{i}_p{n}.png'
    Image.open(io.BytesIO(base64.b64decode(r['data'][0]['b64_json']))).save(out)
    for _ in range((r.get('usage') or {}).get('generated_images', 1)):
        log['wywolania'].append({'id': f'{i}_p{n}', 'latka': i, 'baza': baza, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'),
                                 'usd': USD_ZA_OBRAZ})
    log['suma_usd'] = round(sum(e['usd'] for e in log['wywolania']), 2)
    json.dump(log, open(LOG, 'w'), indent=1, ensure_ascii=False)
    print(out, 'temat lacznie USD', log['suma_usd'])

def _lapvar(a):
    a = a.astype(float); return np.var(a[1:-1, 1:-1] * 4 - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:])

def maska(size, maski, feather):
    m = Image.new('L', size, 0); d = ImageDraw.Draw(m)
    for b in maski:
        if isinstance(b, list): d.polygon(b, fill=255)
        else: d.rectangle([b[0], b[1], b[2] - 1, b[3] - 1], fill=255)
    if feather:   # wtapianie do WEWNATRZ maski: poza maska wartosc 0 (baza bitowo nietknieta)
        m = Image.fromarray(np.minimum(np.asarray(m), np.asarray(m.filter(ImageFilter.MinFilter(2 * feather + 1))
                            .filter(ImageFilter.GaussianBlur(feather / 1.5)))))
    return m

def latka(R, i, wynik, feather=3):
    baza, wc, maski, sas, prompt = L[i]
    E = Image.open(wynik).convert('RGB').resize((wc[2] - wc[0], wc[3] - wc[1]), Image.LANCZOS)
    full = R.copy(); full.paste(E, wc[:2]); full = np.asarray(full, float)
    o = np.asarray(R, float); x0, y0, x1, y1 = sas
    M = np.asarray(maska(R.size, maski, 0)) > 0
    dil = np.asarray(Image.fromarray((M * 255).astype('uint8')).filter(ImageFilter.MaxFilter(49))) > 0
    ref = np.zeros(M.shape, bool); ref[wc[1]:wc[3], wc[0]:wc[2]] = True; ref &= dil & ~M
    for ch in range(3):   # kolor: pas 24 px wokol maski w wyniku dopasowany do bazy
        a, b = full[..., ch][ref], o[..., ch][ref]
        full[..., ch] = (full[..., ch] - a.mean()) / (a.std() + 1e-6) * b.std() + b.mean()
    P = Image.fromarray(np.clip(full, 0, 255).astype('uint8'))
    cel = _lapvar(np.asarray(R.convert('L'))[y0:y1, x0:x1])
    ys, xs = np.where(M); bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    rr = 0.0
    for rr in [0, 0.5, 1, 1.5, 2, 2.5, 3, 4]:   # latka nie ostrzejsza od sasiedztwa
        Q = P.filter(ImageFilter.GaussianBlur(rr)) if rr else P
        if _lapvar(np.asarray(Q.convert('L'))[bb[1]:bb[3], bb[0]:bb[2]]) <= cel * 1.05: break
    m = maska(R.size, maski, feather)
    return Image.composite(Q, R, m), {'latka': i, 'wynik': os.path.basename(wynik), 'wycinek': wc, 'maski': maski,
                                      'sasiedztwo': sas, 'rozmycie_px': rr, 'prompt': prompt}

def sklej(wyj, pary):
    baza = L[pary[0][0]][0]
    B = Image.open(_P(K + baza)); fmt = B.format; R = B.convert('RGB'); meta = []
    for i, w in pary:
        R, m = latka(R, i, w); meta.append(m)
    R.save(K + wyj + '.jpg', format=fmt)
    A, Bn = np.asarray(B.convert('RGB'), int), np.asarray(Image.open(K + wyj + '.jpg').convert('RGB'), int)
    Mz = np.asarray(maska(R.size, [mm for i, _ in pary for mm in L[i][2]], 0)) > 0
    d = np.abs(A - Bn).max(2)
    info = {'temat': 'ZERO-E01-T10-KLATKI-009', 'baza': baza, 'format': fmt, 'metoda': 'latka lokalna', 'latki': meta,
            'poza_maska_max_roznica': int(d[~Mz].max()), 'w_masce_px_zmienione_gt8': int((d[Mz] > 8).sum())}
    json.dump(info, open(K + wyj + '.meta.json', 'w'), indent=1, ensure_ascii=False)
    print(wyj, 'poza maska max roznica', info['poza_maska_max_roznica'], 'rozmycie', [m['rozmycie_px'] for m in meta])

if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        for i in sys.argv[2:]: gen(i)
    elif sys.argv[1] == 'sklej':
        sklej(sys.argv[2], [tuple(a.split('=', 1)) for a in sys.argv[3:]])
