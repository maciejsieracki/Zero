#!/usr/bin/env python3
"""ECHO-383 (etap 0C): kontrola geometrii rzutu kuchni sc7 liczona Z PLIKU SVG, bez sieci i bez kosztu.
Uzycie: python3 -I kontrola_wachlarzy_v4.py [v3|v4]   (domyslnie v4; kod wyjscia 0 = zero niezgodnosci)
1. Wachlarze (R1, R2, R4 z SVG; KA z SVG, promienie przedluzone do scian) -> katy brzegow, lista elementow w kadrze.
2. Lodowka a przeszkody: promienie kamery do 31 punktow frontu i boku lodowki, test na stol (okrag) i 3 krzesla (kwadraty);
   plus ile punktow zaslania szafka/kuchenka W4.
3. Dla kazdego wachlarza: elementy w kadrze vs prompt (czesc JEST, lista NOT, lista AVOID) i vs wiersz tabeli ze sciana w .md.
   Niezgodnosc = element w kadrze, a brak w JEST / jest w NOT lub AVOID; albo element poza kadrem, a opisany w JEST.
Pozycje elementow sa kontrolowane wzgledem SVG (asercja: wspolrzedne musza wystepowac w pliku)."""
import importlib.util, math, os, re, sys

TU = os.path.dirname(os.path.abspath(__file__))
WER = sys.argv[1] if len(sys.argv) > 1 else 'v4'
SVG = open(os.path.join(TU, f'POKOJ_KUCHNIA_sc7_{WER}.svg'), encoding='utf-8').read()
MD = open(os.path.join(TU, f'POKOJ_KUCHNIA_sc7_{WER}.md'), encoding='utf-8').read()
sp = importlib.util.spec_from_file_location('kg', os.path.join(TU, f'klatki_kuchnia_gen_{WER}.py'))
KG = importlib.util.module_from_spec(sp); sp.loader.exec_module(KG)
ROOM = (190, 170, 630, 670)  # x0, y0, x1, y1 (sciany: W1 y=170, W2 x=630, W3 y=670, W4 x=190)

# ---- elementy (wspolrzedne z SVG, px; 1 m = 100 px) ----
# typ: box (x0,y0,x1,y1) | circle (cx,cy,r) | pts [(x,y)...]; svg = fragmenty, ktore musza byc w SVG
EL = {
 'fridge':   dict(box=(195, 172, 270, 242), svg=['x="195.0" y="172.0" width="75.0" height="70.0"']),
 'hanging':  dict(box=(305, 168, 333, 176), svg=['x="305.0" y="168" width="28.000000000000004" height="8"']),
 'picture':  dict(box=(350, 168, 395, 176), svg=['x="350.0" y="168" width="45.0" height="8"']),
 'switch':   dict(pts=[(408, 172)], svg=[]),  # szacunek: miedzy obrazem a futryna (karta: obraz, wlacznik, futryna)
 'highchair': dict(box=(335, 188, 377, 230), svg=['x="335.0" y="188.0" width="42.0" height="42.0"']),
 'doorway':  dict(box=(420, 168, 500, 180), svg=['x1="420.0" y1="170" x2="500.0" y2="170"']),
 'hutch':    dict(box=(510, 172, 590, 222), svg=['x="510.0" y="172" width="80.0" height="50.0"']),
 'window':   dict(box=(624, 260, 636, 370), svg=['x="624.0" y="260.0" width="12" height="110.00000000000001"']),
 'sink':     dict(box=(570, 230, 628, 400), svg=['x="570.0" y="230.0" width="57.99999999999999" height="170.0"']),
 'bin':      dict(box=(592, 445, 622, 475), svg=['x="592.0" y="445.0" width="30.0" height="30.0"']),
 'stove':    dict(box=(192, 385, 254, 465), svg=['x="192.0" y="385.0" width="62.0" height="80.0"']),
 'cabinet':  dict(box=(192, 302, 254, 385), svg=['x="192.0" y="302.0" width="62.0" height="83.0"']),
 'shelf':    dict(box=(200, 300, 204, 390), svg=['x1="202.0" y1="300.0" x2="202.0" y2="390.0"']),
 'gap':      dict(box=(190, 242, 194, 302), svg=['y1="242" x2="282" y2="302"']),
 'table':    dict(circle=(490, 410, 55), svg=['cx="490.0" cy="410.0" r="55.00000000000001"']),
 'chair_L':  dict(box=(392, 392, 428, 428), svg=['x="392.0" y="392.0" width="36" height="36"']),
 'chair_T':  dict(box=(472, 307, 508, 343), svg=['x="472.0" y="307.0" width="36" height="36"']),
 'chair_R':  dict(box=(537, 457, 573, 493), svg=['x="537.0" y="457.0" width="36" height="36"']),
 'rug':      dict(box=(340, 440, 500, 530), svg=['x="340.0" y="440.0" width="160.0" height="90.0"']),
}
# slowa kluczowe: prompt (EN, sprawdzane w czesci JEST), tabela .md (PL), regex dla list NOT/AVOID (EN) i NIE MA (PL)
KW = {
 'fridge':   dict(en=r'fridge', pl=r'lod[oó]wk', neg=r'\bXXX\b', negpl=r'\bXXX\b'),
 'hanging':  dict(en=r'wall hanging', pl=r'gobelin', neg=r'wall hanging', negpl=r'gobelin'),
 'picture':  dict(en=r'picture', pl=r'obraz', neg=r'picture', negpl=r'obraz'),
 'switch':   dict(en=r'switch', pl=r'w[łl][aą]cznik', neg=r'switch', negpl=r'w[łl][aą]cznik'),
 'highchair': dict(en=r'high chair', pl=r'krzese[łl]k', neg=r'high chair', negpl=r'krzese[łl]k'),
 'doorway':  dict(en=r'doorway', pl=r'futryn|przej[sś]ci', neg=r'\bdoors?\b(?! leaf)', negpl=r'\bdrzwi(?! lod)(?!\w)'),
 'hutch':    dict(en=r'hutch', pl=r'kredens', neg=r'hutch', negpl=r'kredens'),
 'window':   dict(en=r'window|curtain', pl=r'okn|firank', neg=r'(?<!second )(?<!extra )windows?', negpl=r'\bokn\w*|firank'),
 'sink':     dict(en=r'\bsink\b', pl=r'zlew', neg=r'\bsink\b', negpl=r'zlew'),
 'bin':      dict(en=r'waste bin', pl=r'kosz na [sś]mieci', neg=r'waste bin', negpl=r'kosz na [sś]mieci'),
 'stove':    dict(en=r'(?<!gas )stove', pl=r'kuchenk', neg=r'(?<!gas )stove', negpl=r'kuchenk'),
 'cabinet':  dict(en=r'straight (low )?(wooden )?(base )?cabinet', pl=r'prost\w+ szafk|szafk\w* prost|szafk\w* PROST', neg=r'\bXXX\b', negpl=r'\bXXX\b'),
 'shelf':    dict(en=r'wooden shelf', pl=r'p[óo][łl]k', neg=r'wooden shelf', negpl=r'p[óo][łl]k'),
 'gap':      dict(en=r'0\.6 m|sixty centimetres', pl=r'przerw', neg=r'\bXXX\b', negpl=r'\bXXX\b'),
 'table':    dict(en=r'\btable\b', pl=r'st[óo][łl]|stol', neg=r'(?<!second )(?<!two )\btables?\b', negpl=r'st[óo][łl]|stol'),
 'chairs':   dict(en=r'(?<!high )\bchairs?\b', pl=r'krzes[łl]|krzese[łl](?!k)', neg=r'(?<!four )(?<!fourth )(?<!high )\bchairs?\b', negpl=r'krzes[łl]|krzese[łl](?!k)'),
 'rug':      dict(en=r'\brug\b', pl=r'dywanik', neg=r'\brug\b', negpl=r'dywanik'),
}
GRUPY = {'chairs': ['chair_L', 'chair_T', 'chair_R']}  # kilka elementow rzutu = jedno slowo kluczowe
SKIP_ITEM = re.compile(r'on the back wall|on W2|on W4|not on W|NA tej [sś]cianie|NA [sś]cianie|NA W\d|poza kadrem|\bfourth\b|\bfour\b|\bsecond\b|\bextra\b|\btwo\b|NIE stoj|skrzyd|drugiego|czwartego|dodatkow', re.I)

# ---- geometria ----
def pts_of(el):
    if 'box' in el:
        x0, y0, x1, y1 = el['box']
        return [(x, y) for x in (x0, (x0 + x1) / 2, x1) for y in (y0, (y0 + y1) / 2, y1)]
    if 'circle' in el:
        cx, cy, r = el['circle']
        return [(cx, cy)] + [(cx + r * math.cos(a * math.pi / 8), cy + r * math.sin(a * math.pi / 8)) for a in range(16)]
    return list(el['pts'])
def in_poly(p, poly):
    x, y = p; c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def ang(C, p):  # kat od pionu w gore (W1) w stopniach; dodatni = w lewo (W4)
    return math.degrees(math.atan2(C[0] - p[0], C[1] - p[1]))
def hit_circle(a, b, c, r):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((c[0] - a[0]) * dx + (c[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(a[0] + t * dx - c[0], a[1] + t * dy - c[1]), (a[0] + t * dx, a[1] + t * dy)
def hit_box(a, b, bx):
    for i in range(401):
        t = i / 400; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t
        if bx[0] <= x <= bx[2] and bx[1] <= y <= bx[3]: return True
    return False
def ray_to_room(C, d):
    best = None
    for t_axis in ((0, ROOM[0]), (0, ROOM[2]), (1, ROOM[1]), (1, ROOM[3])):
        ax, val = t_axis
        if abs(d[ax]) < 1e-9: continue
        t = (val - C[ax]) / d[ax]
        if t <= 1e-6: continue
        p = (C[0] + t * d[0], C[1] + t * d[1])
        if ROOM[0] - 1e-6 <= p[0] <= ROOM[2] + 1e-6 and ROOM[1] - 1e-6 <= p[1] <= ROOM[3] + 1e-6:
            if best is None or t < best[0]: best = (t, p)
    return best[1]

def svg_polys():
    out = {}
    for m in re.finditer(r'<polygon points="([^"]+)" fill="#888"[^>]*/>\s*<circle cx="([\d.]+)" cy="([\d.]+)"[^>]*/>\s*<text[^>]*>(R\d)', SVG):
        poly = [tuple(float(v) for v in pt.split(',')) for pt in m.group(1).split()]
        out[m.group(4)] = poly
    # KA: czerwony stozek (kamera + 2 punkty); promienie przedluzone do scian
    m = re.search(r'<polygon points="([^"]+)" fill="#b3261e" fill-opacity="0.10"', SVG)
    p = [tuple(float(v) for v in pt.split(',')) for pt in m.group(1).split()]
    C, a, b = p
    pa = ray_to_room(C, (a[0] - C[0], a[1] - C[1])); pb = ray_to_room(C, (b[0] - C[0], b[1] - C[1]))
    poly = [C, pa]
    corners = [(190, 170), (630, 170)]
    # kierunek: od lewego promienia (W4) przez W1 do prawego (W2); dodaj rogi pomiedzy
    poly += [c for c in corners if ang(C, c) < ang(C, pa) and ang(C, c) > ang(C, pb)] + [pb]
    out['KA'] = poly
    return out
FANS = svg_polys()
CAM = {k: v[0] for k, v in FANS.items()}

def edges_info(k):
    C = CAM[k]; poly = FANS[k]
    a = [ang(C, p) for p in poly[1:]]
    return max(a), min(a)

def in_fan(name, k):
    el = EL[name]; return any(in_poly(p, FANS[k]) for p in pts_of(el))

def fridge_check(k):
    C = CAM[k]
    sam = [(px, 242) for px in range(195, 271, 5)] + [(270, py) for py in range(172, 243, 5)]
    tab = EL['table']['circle']; ch = [EL[c]['box'] for c in ('chair_L', 'chair_T', 'chair_R')]
    bl = 0; mind = 1e9; cb = 0
    for p in sam:
        d, _ = hit_circle(C, p, tab[:2], tab[2])
        mind = min(mind, d - tab[2])
        if d < tab[2] or any(hit_box(C, p, b) for b in ch): bl += 1
        if hit_box(C, p, EL['cabinet']['box']) or hit_box(C, p, EL['stove']['box']): cb += 1
    # najblizsze katowe przeszkody (promien do srodka frontu lodowki, srodek stolu)
    fa = [ang(C, p) for p in sam]
    return bl, cb, len(sam), mind, min(fa), max(fa)

# ---- prompty i tabela ----
def czesci(prompt):
    i = prompt.find('DOES NOT HAVE'); j = prompt.find('AVOID (must not appear):')
    pos = prompt[:i] if i >= 0 else prompt[:j]
    nots = prompt[i:j] if i >= 0 else ''
    avoid = prompt[j:] if j >= 0 else ''
    return pos, nots, avoid
def items(txt):
    txt = re.sub(r'^[^:]*:', '', txt, count=1)
    return [s.strip(' .') for s in re.split(r'[,;.]', txt) if s.strip(' .')]
def md_row(sciana):
    for l in MD.splitlines():
        if l.startswith(f'| **{sciana}**'):
            c = [x.strip() for x in l.strip('|').split('|')]
            return c[1] + ' ' + c[2], c[3]
    raise SystemExit('brak wiersza ' + sciana)

def sprawdz(nazwa, k, prompt_id, sciana):
    bl = []
    prompt = KG.prompt(prompt_id).replace(KG.STYL, '')
    pos, nots, avoid = czesci(prompt)
    pos_m = re.sub(r'high chair', 'HIGHCH', pos, flags=re.I)
    jest_md, nie_md = md_row(sciana) if sciana else ('', '')
    w_kadrze = []
    for kw in KW:
        names = GRUPY.get(kw, [kw])
        inf = any(in_fan(n, k) for n in names)
        if inf: w_kadrze.append(kw)
        # prompt: JEST
        txt = pos.replace('high chair', 'HIGHCH').replace('High chair', 'HIGHCH') if kw == 'chairs' else pos
        okp = bool(re.search(KW[kw]['en'], txt, re.I))
        if inf and not okp: bl.append(f'{nazwa}: {kw} w kadrze, brak w JEST promptu')
        if not inf and okp: bl.append(f'{nazwa}: {kw} poza kadrem, a prompt go opisuje')
        # NOT i AVOID
        for src, tx in (('NOT', nots), ('AVOID', avoid)):
            for it in items(tx):
                if SKIP_ITEM.search(it): continue
                it2 = it.replace('high chair', 'HIGHCH')
                if inf and re.search(KW[kw]['neg'], it2, re.I): bl.append(f'{nazwa}: {kw} w kadrze, a {src} zakazuje ("{it}")')
        if sciana:
            okm = bool(re.search(KW[kw]['pl'], jest_md if kw != 'chairs' else jest_md, re.I))
            if inf and not okm: bl.append(f'{nazwa}: {kw} w kadrze, brak w tabeli .md ({sciana}, JEST)')
            if not inf and okm: bl.append(f'{nazwa}: {kw} poza kadrem, a tabela .md go opisuje ({sciana}, JEST)')
            for it in re.split(r';', nie_md):
                it = it.strip(' .')
                if SKIP_ITEM.search(it) or not it: continue
                if inf and re.search(KW[kw]['negpl'], it, re.I): bl.append(f'{nazwa}: {kw} w kadrze, a tabela .md zakazuje ({sciana}, NIE MA: "{it}")')
    return w_kadrze, bl

def main():
    print(f'KONTROLA GEOMETRII KUCHNI sc7 ({WER}); 0 zadan sieciowych, 0 USD; plik SVG: POKOJ_KUCHNIA_sc7_{WER}.svg')
    bledy = []
    # asercja SVG
    for n, e in EL.items():
        for frag in e['svg']:
            if frag not in SVG: bledy.append(f'SVG nie zawiera elementu {n}: {frag}')
    print('\n1. WACHLARZE (katy od pionu w gore; + = w strone W4, - = w strone W2)')
    for k in ('R1', 'R2', 'R4', 'KA'):
        C = CAM[k]; l, r = edges_info(k)
        pol = FANS[k]
        print(f'  {k}: kamera ({C[0]:.0f},{C[1]:.0f}); brzeg lewy {l:+.1f} st, prawy {r:+.1f} st, rozwarcie {l - r:.1f} st; wielokat {[(round(x), round(y)) for x, y in pol]}')
    print('\n2. LODOWKA a STOL i KRZESLA (31 promieni do frontu i boku lodowki; promien stolu 55 px)')
    for k in ('R4', 'R1', 'R2', 'KA'):
        b, c, n, md, a0, a1 = fridge_check(k)
        print(f'  {k}: zasloniete przez stol/krzesla {b}/{n}; minimalny odstep promienia od okregu stolu {md:+.0f} px (ujemny = promien przechodzi przez stol); zasloniete przez szafke/kuchenke W4 {c}/{n}; katy lodowki {a0:+.1f}..{a1:+.1f} st')
        if k == 'R4' and b: bledy.append(f'R4: stol/krzesla zaslaniaja lodowke ({b}/{n} promieni)')
    # linia wzroku R4 na srodek frontu lodowki vs stol (jak w EVAL: odleglosc od srodka stolu)
    for k in ('R4',):
        C = CAM[k]; d, _ = hit_circle(C, (232.5, 242), (490, 410), 55)
        print(f'  {k}: linia wzroku na srodek frontu lodowki (232,242) mija srodek stolu o {d:.0f} px (promien 55)')
        if d < 55: bledy.append(f'{k}: linia wzroku na lodowke przechodzi przez stol ({d:.0f} < 55)')
    print('\n3. KATY ELEMENTOW OD KAMER (do kontroli kuchenki w R1 i KA)')
    for k in ('R1', 'KA', 'R4'):
        C = CAM[k]
        for n in ('stove', 'cabinet', 'fridge', 'sink'):
            a = [ang(C, p) for p in pts_of(EL[n])]
            print(f'  {k} {n:8}: {min(a):+.1f}..{max(a):+.1f} st')
    print('\n4. ELEMENTY W KADRZE I ZGODNOSC Z PROMPTAMI / TABELA')
    PL = [('R1', 'W1v2', 'W1', 'W1'), ('R2', 'W2v2', 'W2', 'W2'), ('R4', 'W4v2', 'W4', 'W4'),
          ('KA', 'UJ8-24v2', 'UJ8-24 (KA)', None), ('KA', 'UJ8-28v2', 'UJ8-28 (KA)', None)]
    for k, pid, naz, sc in PL:
        wk, bl = sprawdz(naz, k, pid, sc)
        print(f'  {naz} ({k}), w kadrze: {", ".join(wk)}')
        print(f'    niezgodnosci: {len(bl)}')
        for b in bl: print('      -', b)
        bledy += bl  # KA (UJ8-24/28): lista JEST z promptu vs wachlarz; brak tabeli .md dla ujecia
    print(f'\nWYNIK: niezgodnosci w wachlarzach R1/R2/R4 + geometria lodowki: {len(bledy)}')
    for b in bledy: print('  *', b)
    return 1 if bledy else 0
if __name__ == '__main__': sys.exit(main())
