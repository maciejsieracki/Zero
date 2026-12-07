#!/usr/bin/env python3
"""Scena 6, runda 6c (ten sam temat; ocena OCENA_klatek_S6_runda6.md). WYLACZNIE latki lokalne:
wycinek tla -> Seedream -> wklejenie z miekka maska; kolor i ROZMYCIE dopasowane do wskazanego sasiedztwa
(latka nie moze byc ostrzejsza od tla). Poza maska obraz bitowo identyczny z baza (zapis w formacie bazy).
Uzycie (z media/scena5):
  ARK_API_KEY=proxy-injected python3 -I klatki/gen_obrazy_S6_r6c.py gen LATKA          (platne, 1 wywolanie)
  python3 -I klatki/gen_obrazy_S6_r6c.py sklej WYJSCIE LATKA=plik_wyniku [LATKA=...]   (lokalnie, bez kosztu)
Log wspolny tematu: klatki/S6_koszt_log_r6.json, twardy limit tematu 1,00 USD (limit prob zdjety przez wlasciciela)."""
import base64, io, json, os, sys, time, urllib.request, urllib.error
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
USD_ZA_OBRAZ, LIMIT_USD = 0.04, 1.00
K, LOG = 'klatki/', 'klatki/S6_koszt_log_r6.json'
TMP = os.environ.get('S6_TMP', K)
STYL = (' Keep everything else in this image exactly the same: the same soft out-of-focus blur, colours, warm afternoon '
        'light, composition and anime style. Nobody standing. No readable text.')
OP = ('varied ordinary office worker (NOT a young man with light-brown hair in a light-blue shirt, NOT a woman with a dark '
      'low bun, NOT a dark zip-up jacket)')
# LATKA: (baza, wycinek, maski [rect lub wielokat], sasiedztwo do koloru/ostrosci (rect), prompt)
L = {
 'UJ7-01-rzad3': ('UJ7-01_start_v2.jpg', (712, 470, 892, 570), [(760, 480, 836, 537)], (700, 480, 900, 540),
   'In the CENTRE of this image there is an empty dark office chair back with nobody on it, between two seated men in '
   'grey shirts. Put a seated person on that chair: a woman with short grey hair in a light grey blouse, seen from '
   'behind, her head and shoulders clearly visible ABOVE the chair back, facing the monitors in front of her, working. '
   'Same soft drawing and colours as the two men beside her.' + STYL),
 'UJ7-01-lewy': ('UJ7-01_start_v2.jpg', (0, 520, 420, 960), [[(0, 640), (250, 640), (250, 960), (0, 960)]], (0, 560, 330, 700),
   'The black office chair in the bottom-left corner, at the desk with the coffee mug and papers, is empty. Seat a ' + OP +
   ' on it: a middle-aged woman with short grey hair in a grey cardigan, seen from behind and slightly from the side, '
   'reading the papers on the desk, seated.' + STYL),
 'UJ7-01-prawy': ('UJ7-01_start_v2.jpg', (1100, 540, 1500, 960), [[(1194, 590), (1480, 590), (1480, 960), (1128, 960), (1128, 885), (1194, 850)]],   # p2: caly fotel z mezczyzna; omija Marte i gorna czesc jej krzesla
   (1250, 570, 1480, 700),
   'The big black office chair in the bottom-centre foreground, in front of the desk with papers on the right, is empty. '
   'Seat a man on it, sitting upright: short dark-grey hair, white shirt, seen from behind; his head, neck and BOTH '
   'shoulders are clearly visible ABOVE the top of the chair back, his right arm reaching to the papers on the desk. '
   'Do not change the woman in the dark jacket on the left or her chair.' + STYL),
 'UJ7-07-prawa': ('UJ7-07_start_v3.jpg', (1400, 380, 1708, 780), [(1560, 420, 1708, 705)], (1440, 400, 1708, 520),
   'Replace the woman with the brown hair bun on the right with a grey-haired man (about 60, short grey hair) in a beige '
   'cardigan over a light shirt, wearing a headset, holding a desk phone receiver to his ear, seated in the same chair, '
   'facing left towards the monitors, softly out of focus like the rest of the background.' + STYL),
 'UJ7-09-10-lewa': ('UJ7-09-10_start_v4.jpg', (0, 330, 700, 960), [[(0, 340), (662, 340), (662, 820), (612, 850), (572, 885), (540, 920), (526, 960), (0, 960)]], (100, 400, 600, 600),
   'The background is completely out of focus. The dark empty office chair on the left edge is now occupied by a seated '
   'person working at the desk (only a soft blurred silhouette, no face details). The rounded dark shape at the bottom '
   'edge becomes the blurred edge of a desk. Very strong bokeh, nothing sharp, NO wall screen, NO map, NO green shape.' + STYL),
 'UJ7-08-prawa': ('UJ7-08_start_v3.jpg', (1300, 330, 1708, 800),
   [[(1368, 430), (1708, 400), (1708, 800), (1632, 800), (1632, 548), (1606, 522), (1560, 505), (1368, 505)]], (1300, 340, 1600, 500),
   'Behind the big dark chair in the foreground there are empty office chairs in the background: one in the middle between '
   'the man on the phone and the woman, and one on the right edge in front of the monitor. Seat a different ' + OP +
   ' on each of them, seated, facing LEFT towards their monitors, working, softly out of focus like the other people.' + STYL),
 'UJ7-11-prawa': ('UJ7-11_start_v3.jpg', (1380, 330, 1708, 800),
   [[(1570, 400), (1708, 400), (1708, 800), (1610, 800), (1610, 562), (1594, 530), (1570, 512)]], (1400, 380, 1600, 500),
   'On the right edge there is an empty office chair in front of a monitor. Seat a ' + OP + ' on it: a woman with short '
   'grey-blond hair in a pale blouse, seated, facing LEFT towards her monitor, working, softly out of focus.' + STYL),
}

# --- poprawki po pierwszym przebiegu (08: dwie mniejsze latki zamiast jednej) ---
L['UJ7-08-srodek'] = ('UJ7-08_start_v3.jpg', (1330, 400, 1530, 530), [(1368, 425, 1490, 507)], (1300, 340, 1600, 500),
   'In the CENTRE of this image there is an empty dark office chair back with nobody on it. Put a seated person on that '
   'chair: a man with short grey hair in a light grey shirt, seen from behind, his head and shoulders clearly visible '
   'ABOVE the chair back, facing the monitors, working. Same soft blur and colours as the people beside him.' + STYL)
L['UJ7-08-krawedz'] = ('UJ7-08_start_v3.jpg', (1540, 380, 1708, 800),
   [[(1590, 400), (1708, 400), (1708, 800), (1632, 800), (1632, 548), (1606, 522), (1590, 515)]], (1480, 380, 1600, 500),
   'On the right there is an empty office chair in front of a monitor. Put a seated man on it: about 50, short dark-grey '
   'hair, glasses, a light beige sweater, facing the monitor on the right, typing, softly out of focus like the background.' + STYL)

# --- runda 4 (ocena r7): puste krzeslo za szklanymi drzwiami w UJ7-01 (baza 01_v4) ---
L['UJ7-01-szyba'] = ('UJ7-01_start_v4.jpg', (1540, 470, 1708, 910), [[(1630, 598), (1708, 598), (1708, 836), (1630, 828)]],
   (1630, 520, 1708, 600),
   'On the right, behind the closed glass door pane, there is an empty black office chair (bottom right, behind the glass). '
   'Put a seated person on that chair: a man with short dark hair in a grey shirt, seen from behind, his head and shoulders '
   'above the chair back, working at the desk behind the glass. He is seen THROUGH the glass: slightly darker, hazier and '
   'softer than the room. The glass door stays closed; the door frame, handle and everything left of the glass unchanged.' + STYL)

def _P(p):   # bazy przeniesione po ocenie r7 do odrzucone/
    return p if os.path.exists(p) else os.path.join(os.path.dirname(p), 'odrzucone', os.path.basename(p))

def wydane():
    try: return json.load(open(LOG))
    except Exception: return []

def gen(i):
    log = wydane()
    if (len(log) + 1) * USD_ZA_OBRAZ > LIMIT_USD + 1e-9: print('ODMOWA: limit tematu', LIMIT_USD); return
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
    n = len([e for e in log if e.get('klatka') == i]) + 1
    out = f'{TMP}{i}_p{n}.png'
    Image.open(io.BytesIO(base64.b64decode(r['data'][0]['b64_json']))).save(out)
    for _ in range((r.get('usage') or {}).get('generated_images', 1)):
        log.append({'id': f'{i}_p{n}', 'klatka': i, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': USD_ZA_OBRAZ})
    json.dump(log, open(LOG, 'w'), indent=1)
    print(out, 'temat lacznie USD', round(len(log) * USD_ZA_OBRAZ, 2))

def _lapvar(a):
    a = a.astype(float); return np.var(a[1:-1, 1:-1] * 4 - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:])

def maska(size, maski, feather):
    m = Image.new('L', size, 0); d = ImageDraw.Draw(m)
    for b in maski:
        if isinstance(b, list): d.polygon(b, fill=255)
        else: d.rectangle([b[0], b[1], b[2] - 1, b[3] - 1], fill=255)
    if feather:   # wtapianie do WEWNATRZ maski: poza maska wartosc 0 (obraz bazy bitowo nietkniety)
        m = Image.fromarray(np.minimum(np.asarray(m), np.asarray(m.filter(ImageFilter.MinFilter(2 * feather + 1))
                            .filter(ImageFilter.GaussianBlur(feather / 1.5)))))
    return m

def latka(R, i, wynik, feather=5):
    baza, wc, maski, sas, prompt = L[i]
    E = Image.open(wynik).convert('RGB').resize((wc[2] - wc[0], wc[3] - wc[1]), Image.LANCZOS)
    full = R.copy(); full.paste(E, wc[:2]); full = np.asarray(full, float)
    o = np.asarray(R, float); x0, y0, x1, y1 = sas
    M = np.asarray(maska(R.size, maski, 0)) > 0
    # kolor: srednia/odchylenie latki w pasie wokol maski dopasowane do bazy; ostrosc wg prostokata 'sasiedztwo' w bazie
    # pas 24 px wokol maski (wewnatrz wycinka, poza maska) jako wzor koloru
    dil = np.asarray(Image.fromarray((M * 255).astype('uint8')).filter(ImageFilter.MaxFilter(49))) > 0
    ref = np.zeros(M.shape, bool); ref[wc[1]:wc[3], wc[0]:wc[2]] = True; ref &= dil & ~M
    for ch in range(3):
        a, b = full[..., ch][ref], o[..., ch][ref]
        full[..., ch] = (full[..., ch] - a.mean()) / (a.std() + 1e-6) * b.std() + b.mean()
    P = Image.fromarray(np.clip(full, 0, 255).astype('uint8'))
    # ostrosc: rozmywaj latke, az wariancja laplasjanu w masce <= sasiedztwa w bazie
    cel = _lapvar(np.asarray(R.convert('L'))[y0:y1, x0:x1])
    ys, xs = np.where(M); bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    rr = 0.0
    for rr in [0, 0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]:
        Q = P.filter(ImageFilter.GaussianBlur(rr)) if rr else P
        if _lapvar(np.asarray(Q.convert('L'))[bb[1]:bb[3], bb[0]:bb[2]]) <= cel * 1.05: break
    m = maska(R.size, maski, feather)
    return Image.composite(Q, R, m), {'latka': i, 'wynik': os.path.basename(wynik), 'wycinek': wc, 'maski': maski,
                                      'sasiedztwo': sas, 'rozmycie_px': rr, 'prompt': prompt}

def sklej(wyj, pary, baza=None):
    baza = baza or L[pary[0][0]][0]
    B = Image.open(_P(K + baza)); fmt = B.format; R = B.convert('RGB'); meta = []
    for i, w in pary:
        R, m = latka(R, i, w); meta.append(m)
    R.save(K + wyj + '.jpg', format=fmt)          # format bazy (PNG z rozszerzeniem .jpg jak pozostale klatki)
    A, Bn = np.asarray(B.convert('RGB'), int), np.asarray(Image.open(K + wyj + '.jpg').convert('RGB'), int)
    Mz = np.asarray(maska(R.size, [mm for i, _ in pary for mm in L[i][2]], 0)) > 0
    d = np.abs(A - Bn).max(2)
    info = {'baza': baza, 'format': fmt, 'latki': meta, 'poza_maska_max_roznica': int(d[~Mz].max()),
            'w_masce_px_zmienione_gt8': int((d[Mz] > 8).sum())}
    json.dump(info, open(K + wyj + '.meta.json', 'w'), indent=1)
    print(wyj, 'poza maska max roznica', info['poza_maska_max_roznica'], 'rozmycie', [m['rozmycie_px'] for m in meta])

if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        for i in sys.argv[2:]: gen(i)
    elif sys.argv[1] == 'sklej':
        args = sys.argv[3:]; baza = None
        if args and args[0].startswith('baza='): baza = args[0][5:]; args = args[1:]
        sklej(sys.argv[2], [tuple(a.split('=', 1)) for a in args], baza)
