#!/usr/bin/env python3
"""ECHO-389 (v6), wczesniej etap 0D: kontrola geometrii rzutu kuchni sc7 liczona Z PLIKU SVG, bez sieci i bez kosztu.
Uzycie: python3 -I kontrola_wachlarzy_v6.py [v4|v5|v6]   (domyslnie v6; kod wyjscia 0 = zero niezgodnosci)
Zmiany wzgledem v4 (punkt 3 EVAL 0C: kontrola ma sprawdzac KAZDE krzeslo osobno i KAZDY mebel z list):
1. Kazdy element rzutu (takze kazde z trzech krzesel) jest klasyfikowany OSOBNO w kazdym wachlarzu gestym probkowaniem
   (co 2 px): pelny / czesciowy / poza kadrem. Dawniej krzesla byly zlaczone w jedna grupe (wystarczylo jedno w kadrze).
2. Liczba krzesel zadeklarowana w prompcie (i w tabeli .md) musi rowac sie liczbie krzesel PELNO w kadrze (z marginesem 4 px);
   krzeslo czesciowo w kadrze lub na granicy to niezgodnosc. Przy 0 krzesel kazde krzeslo musi byc POZA kadrem z marginesem.
3. Lodowka: gesto (co 1 px front i bok), katowo, z odstepem od krawedzi zaslaniajacej; zaslaniaja szafka, kuchenka, stol i
   KAZDE krzeslo osobno. W R4 (W4), R1 (W1) i KA (UJ8-24/28) zaslonieta czesc musi wynosic 0 i odstep >= 1,0 st.
4. Kazdy mebel z list JEST / NIE MA / AVOID / tabeli .md jest mapowany na element rzutu; nieznane slowo mebla = niezgodnosc.
5. Jeden opis dywanika (striped) we wszystkich promptach i tabeli; limit slow promptow.
Pozycje elementow sa kontrolowane wzgledem SVG (asercja: wspolrzedne musza wystepowac w pliku).
Dodane w v6 (ECHO-389):
6. Zaslanianie KREDENSU, KRZESELKA DZIECIECEGO i FUTRYNY w R1, R2 i KA przez kazde krzeslo, szafke i kuchenke (azymut x elewacja, kamera 1,6 m): tylne
   krzeslo chair_T 0 zaslonietej powierzchni kredensu; kredens <= 15%, krzeselko i futryna <= 25% zaslaniane przez dowolne krzeslo, szafke lub kuchenke (stol informacyjnie).
7. Odleglosc stolu od W1: jedna wartosc 2,4 m (SVG: wymiar 2,4 m i srodek stolu y=410 przy scianie y=170; tabela .md; prompt W1 '240 centimetres').
8. Zakaz 'corner cabinet' w promptach z kredensem w kadrze (W1, W2, UJ8-24, UJ8-28) i w tabeli .md."""
import importlib.util, math, os, re, sys

TU = os.path.dirname(os.path.abspath(__file__))
WER = sys.argv[1] if len(sys.argv) > 1 else 'v6'
SVG = open(os.path.join(TU, f'POKOJ_KUCHNIA_sc7_{WER}.svg'), encoding='utf-8').read()
MD = open(os.path.join(TU, f'POKOJ_KUCHNIA_sc7_{WER}.md'), encoding='utf-8').read()
sp = importlib.util.spec_from_file_location('kg', os.path.join(TU, f'klatki_kuchnia_gen_{WER}.py'))
KG = importlib.util.module_from_spec(sp); sp.loader.exec_module(KG)
ROOM = (190, 170, 630, 670)  # x0, y0, x1, y1 (sciany: W1 y=170, W2 x=630, W3 y=670, W4 x=190)
MARGIN_PX = 4      # margines dla krzesel i stolu przy ocenie "pelny" / "poza"
MIN_ODSTEP = 1.0   # st: minimalny odstep promienia do lodowki od krawedzi zaslaniajacej

# ---- elementy (wspolrzedne z SVG, px; 1 m = 100 px) ----
# typ: box (x0,y0,x1,y1) | circle (cx,cy,r) | pts [(x,y)...]; svg = fragmenty, ktore musza byc w SVG
if WER in ('v5', 'v6'):
    CAB = dict(box=(192, 342, 237, 385), svg=['x="192.0" y="342.0" width="45.0" height="43.0"'])
    SHELF = dict(box=(200, 340, 204, 390), svg=['x1="202.0" y1="340.0" x2="202.0" y2="390.0"'])
    GAP = dict(box=(190, 242, 194, 342), svg=['y1="242" x2="282" y2="342"'])
    CHF = dict(box=(458, 470, 494, 506), svg=['x="458.0" y="470.0" width="36" height="36"'])
    CHT = dict(box=(472, 307, 508, 343), svg=['x="472.0" y="307.0" width="36" height="36"'])
    if WER == 'v6':  # ECHO-389: tylne krzeslo odsuniete poza linie widzenia kredensu
        CHT = dict(box=(388, 336, 424, 372), svg=['x="388.0" y="336.0" width="36" height="36"'])
else:  # v4: stare wartosci (dla porownania)
    CAB = dict(box=(192, 302, 254, 385), svg=['x="192.0" y="302.0" width="62.0" height="83.0"'])
    SHELF = dict(box=(200, 300, 204, 390), svg=['x1="202.0" y1="300.0" x2="202.0" y2="390.0"'])
    GAP = dict(box=(190, 242, 194, 302), svg=['y1="242" x2="282" y2="302"'])
    CHF = dict(box=(537, 457, 573, 493), svg=['x="537.0" y="457.0" width="36" height="36"'])
    CHT = dict(box=(472, 307, 508, 343), svg=['x="472.0" y="307.0" width="36" height="36"'])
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
 'cabinet':  CAB,
 'shelf':    SHELF,
 'gap':      GAP,
 'table':    dict(circle=(490, 410, 55), svg=['cx="490.0" cy="410.0" r="55.00000000000001"']),
 'chair_L':  dict(box=(392, 392, 428, 428), svg=['x="392.0" y="392.0" width="36" height="36"']),
 'chair_T':  CHT,
 'chair_F':  CHF,
 'rug':      dict(box=(340, 440, 500, 530), svg=['x="340.0" y="440.0" width="160.0" height="90.0"']),
}
CHAIRS = ['chair_L', 'chair_T', 'chair_F']
# slowa kluczowe: prompt (EN, sprawdzane w czesci JEST), tabela .md (PL), regex dla list NOT/AVOID (EN) i NIE MA (PL)
# 'chairs' to slowo z listy; stan w kadrze KAZDEGO krzesla jest liczony osobno (patrz sprawdz_krzesla)
KW = {
 'fridge':   dict(en=r'fridge', pl=r'lod[oó]wk', neg=r'\bXXX\b', negpl=r'\bXXX\b', el=['fridge']),
 'hanging':  dict(en=r'wall hanging', pl=r'gobelin', neg=r'wall hanging', negpl=r'gobelin', el=['hanging']),
 'picture':  dict(en=r'picture', pl=r'obraz', neg=r'picture', negpl=r'obraz', el=['picture']),
 'switch':   dict(en=r'switch', pl=r'w[łl][aą]cznik', neg=r'switch', negpl=r'w[łl][aą]cznik', el=['switch']),
 'highchair': dict(en=r'high chair', pl=r'krzese[łl]k', neg=r'high chair', negpl=r'krzese[łl]k', el=['highchair']),
 'doorway':  dict(en=r'doorway', pl=r'futryn|przej[sś]ci', neg=r'\bdoors?\b(?! leaf)', negpl=r'\bdrzwi(?! lod)(?!\w)', el=['doorway']),
 'hutch':    dict(en=r'hutch', pl=r'kredens', neg=r'hutch', negpl=r'kredens', el=['hutch']),
 'window':   dict(en=r'window|curtain', pl=r'okn|firank', neg=r'(?<!second )(?<!extra )windows?', negpl=r'\bokn\w*|firank', el=['window']),
 'sink':     dict(en=r'\bsink\b', pl=r'zlew', neg=r'\bsink\b', negpl=r'zlew', el=['sink']),
 'bin':      dict(en=r'waste bin', pl=r'kosz na [sś]mieci', neg=r'waste bin', negpl=r'kosz na [sś]mieci', el=['bin']),
 'stove':    dict(en=r'(?<!gas )stove', pl=r'kuchenk', neg=r'(?<!gas )stove', negpl=r'kuchenk', el=['stove']),
 'cabinet':  dict(en=r'straight (low )?(wooden )?(base )?cabinet', pl=r'prost\w+ szafk|szafk\w* prost|szafk\w* PROST|szafk\w* z szuflad', neg=r'\bXXX\b', negpl=r'\bXXX\b', el=['cabinet']),
 'shelf':    dict(en=r'wooden shelf', pl=r'p[óo][łl]k', neg=r'wooden shelf', negpl=r'p[óo][łl]k', el=['shelf']),
 'gap':      dict(en=r'one metre|hundred centimetres', pl=r'przerw', neg=r'\bXXX\b', negpl=r'\bXXX\b', el=['gap']),
 'table':    dict(en=r'\btable\b', pl=r'st[óo][łl]|stol', neg=r'(?<!second )(?<!two )\btables?\b', negpl=r'st[óo][łl]|stol', el=['table']),
 'chairs':   dict(en=r'(?<!high )\bchairs?\b', pl=r'krzes[łl]|krzese[łl](?!k)', neg=r'(?<!four )(?<!fourth )(?<!high )\bchairs?\b', negpl=r'krzes[łl]|krzese[łl](?!k)', el=CHAIRS),
 'rug':      dict(en=r'\brug\b', pl=r'dywanik', neg=r'\brug\b', negpl=r'dywanik', el=['rug']),
}
# slowa meblowe, ktorych NIE wolno uzyc w prompcie bez mapowania na element rzutu (kontrola nieznanych mebli)
VOCAB = r'\b(wardrobe|sofa|couch|bed|desk|bench|stool|armchair|dresser|bookcase|radiator|mirror|clock|sideboard|drawer chest|bar stool)\b'
SKIP_ITEM = re.compile(r'on the back wall|on W2|on W4|not on W|NA tej [sś]cianie|NA [sś]cianie|NA W\d|poza kadrem|\bfourth\b|\bfour\b|\bsecond\b|\bextra\b|\btwo\b|NIE stoj|skrzyd|drugiego|czwartego|dodatkow', re.I)

# ---- geometria ----
def dense(el, step=2, infl=0):
    """Gesty zbior punktow elementu (opcjonalnie powiekszonego o infl px)."""
    if 'box' in el:
        x0, y0, x1, y1 = el['box']; x0 -= infl; y0 -= infl; x1 += infl; y1 += infl
        xs = list(range(int(x0), int(x1) + 1, step)) + [x1]; ys = list(range(int(y0), int(y1) + 1, step)) + [y1]
        return [(x, y) for x in xs for y in ys]
    if 'circle' in el:
        cx, cy, r = el['circle']; r += infl; out = [(cx, cy)]
        for rr in range(step, int(r) + 1, step):
            n = max(8, int(2 * math.pi * rr / step))
            out += [(cx + rr * math.cos(2 * math.pi * i / n), cy + rr * math.sin(2 * math.pi * i / n)) for i in range(n)]
        n = max(16, int(2 * math.pi * r / step))
        return out + [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    return list(el['pts'])
def in_poly(p, poly):
    x, y = p; c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def ang(C, p):  # kat od pionu w gore (W1) w stopniach; dodatni = w lewo (W4)
    return math.degrees(math.atan2(C[0] - p[0], C[1] - p[1]))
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
    poly += [c for c in corners if ang(C, c) < ang(C, pa) and ang(C, c) > ang(C, pb)] + [pb]
    out['KA'] = poly
    return out
FANS = svg_polys()
CAM = {k: v[0] for k, v in FANS.items()}
CAMS = ('R1', 'R2', 'R4', 'KA')

def edges_info(k):
    C = CAM[k]; poly = FANS[k]
    a = [ang(C, p) for p in poly[1:]]
    return max(a), min(a)

def stan(name, k, infl=0):
    """(ulamek punktow elementu w wachlarzu k) przy gestym probkowaniu."""
    pts = dense(EL[name], infl=infl)
    return sum(in_poly(p, FANS[k]) for p in pts) / len(pts)
def klasa(name, k):
    f = stan(name, k)
    return 'poza' if f == 0 else ('pelny' if f == 1 else 'czesc')
def klasa_m(name, k):
    """z marginesem: 'pelny' tylko gdy powiekszony o MARGIN_PX tez caly w kadrze; 'poza' tylko gdy powiekszony caly poza; inaczej 'granica'."""
    f = stan(name, k, infl=MARGIN_PX)
    if f == 1: return 'pelny'
    if f == 0: return 'poza'
    return 'granica' if klasa(name, k) != 'czesc' else 'czesc'
def in_fan(name, k):
    return stan(name, k) > 0

# ---- zaslanianie lodowki (katowo, gesto) ----
def interval(C, el):
    if 'circle' in el:
        cx, cy, r = el['circle']; d = math.hypot(C[0] - cx, C[1] - cy); a = ang(C, (cx, cy)); h = math.degrees(math.asin(r / d))
        return a - h, a + h, d - r
    x0, y0, x1, y1 = el['box']
    cs = [(x0, y0), (x1, y0), (x0, y1), (x1, y1)]
    a = [ang(C, p) for p in cs]
    dmin = min(math.hypot(C[0] - p[0], C[1] - p[1]) for p in dense(el, step=2))
    return min(a), max(a), dmin
OCCL = ['cabinet', 'stove', 'table'] + CHAIRS
def fridge_check(k):
    """Zwraca: punkty lodowki w kadrze, ile zaslonietych, minimalny odstep katowy, zaslaniajacy (lista), ulamek frontu zaslonietego."""
    C = CAM[k]
    pts = [(x, 242) for x in range(195, 271)] + [(270, y) for y in range(172, 243)]
    front = set(p for p in pts if p[1] == 242)
    vis = [p for p in pts if in_poly(p, FANS[k])]
    ivs = {n: interval(C, EL[n]) for n in OCCL}
    hid = 0; hidf = 0; mind = 1e9; who = set()
    for p in vis:
        a = ang(C, p); dp = math.hypot(C[0] - p[0], C[1] - p[1]); blocked = False
        for n, (lo, hi, dm) in ivs.items():
            if dm >= dp: continue  # przeslona dalej niz punkt
            if lo <= a <= hi: blocked = True; who.add(n)
            else: mind = min(mind, min(abs(a - lo), abs(a - hi)))
        if blocked:
            hid += 1; hidf += (p in front)
    return len(vis), hid, (mind if mind < 1e9 else 99.0), sorted(who), hidf, len(front & set(vis))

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
def zadeklarowane_krzesla(tekst, pl=False):
    """Liczba krzesel zadeklarowana w tekscie (None = krzesla wspomniane bez liczby; 0 = nie wspomniane)."""
    if pl:
        if re.search(r'(dok[łl]adnie|z)\s*(3|trzema)\s*krzes', tekst, re.I) or re.search(r'\b3 krzes', tekst, re.I): return 3
        return None if re.search(r'krzes[łl]|krzese[łl](?!k)', tekst, re.I) else 0
    t = tekst.replace('high chair', 'HIGHCH').replace('High chair', 'HIGHCH')
    if re.search(r'\bthree( wooden)? chairs\b', t, re.I): return 3
    return None if re.search(r'\bchairs?\b', t, re.I) else 0

def sprawdz_krzesla(nazwa, k, pos, jest_md):
    """KAZDE krzeslo osobno: stan w kadrze k z marginesem; liczba pelnych musi rownac sie deklaracji w prompcie i tabeli."""
    bl = []; stany = {c: klasa_m(c, k) for c in CHAIRS}
    dp = zadeklarowane_krzesla(pos); dm = zadeklarowane_krzesla(jest_md, pl=True) if jest_md else dp
    pelne = [c for c, s in stany.items() if s == 'pelny']
    if dp is None: bl.append(f'{nazwa}: prompt wspomina krzesla bez liczby')
    if dm is None: bl.append(f'{nazwa}: tabela .md wspomina krzesla bez liczby')
    for c, s in stany.items():
        if s in ('czesc', 'granica'): bl.append(f'{nazwa}: {c} jest {"tylko czesciowo w kadrze" if s == "czesc" else "na granicy kadru (margines " + str(MARGIN_PX) + " px)"} ({k})')
    if dp is not None and len(pelne) != dp: bl.append(f'{nazwa}: prompt deklaruje {dp} krzesla, a w kadrze {k} jest ich pelnych {len(pelne)} ({", ".join(pelne) or "-"})')
    if dm is not None and len(pelne) != dm: bl.append(f'{nazwa}: tabela .md deklaruje {dm} krzesla, a w kadrze {k} jest ich pelnych {len(pelne)}')
    return stany, bl

def sprawdz(nazwa, k, prompt_id, sciana):
    bl = []
    prompt = KG.prompt(prompt_id).replace(KG.STYL, '')
    pos, nots, avoid = czesci(prompt)
    jest_md, nie_md = md_row(sciana) if sciana else ('', '')
    w_kadrze = []
    # nieznane meble w prompcie
    for m in re.finditer(VOCAB, pos, re.I): bl.append(f'{nazwa}: slowo mebla "{m.group(0)}" bez elementu w rzucie')
    for kw in KW:
        inf = any(in_fan(n, k) for n in KW[kw]['el'])
        if inf: w_kadrze.append(kw)
        txt = pos.replace('high chair', 'HIGHCH').replace('High chair', 'HIGHCH') if kw == 'chairs' else pos
        okp = bool(re.search(KW[kw]['en'], txt, re.I))
        if inf and not okp: bl.append(f'{nazwa}: {kw} w kadrze, brak w JEST promptu')
        if not inf and okp: bl.append(f'{nazwa}: {kw} poza kadrem, a prompt go opisuje')
        for src, tx in (('NOT', nots), ('AVOID', avoid)):
            for it in items(tx):
                if SKIP_ITEM.search(it): continue
                it2 = it.replace('high chair', 'HIGHCH')
                if inf and re.search(KW[kw]['neg'], it2, re.I): bl.append(f'{nazwa}: {kw} w kadrze, a {src} zakazuje ("{it}")')
        if sciana:
            okm = bool(re.search(KW[kw]['pl'], jest_md, re.I))
            if inf and not okm: bl.append(f'{nazwa}: {kw} w kadrze, brak w tabeli .md ({sciana}, JEST)')
            if not inf and okm: bl.append(f'{nazwa}: {kw} poza kadrem, a tabela .md go opisuje ({sciana}, JEST)')
            for it in re.split(r';', nie_md):
                it = it.strip(' .')
                if SKIP_ITEM.search(it) or not it: continue
                if inf and re.search(KW[kw]['negpl'], it, re.I): bl.append(f'{nazwa}: {kw} w kadrze, a tabela .md zakazuje ({sciana}, NIE MA: "{it}")')
    stany, b2 = sprawdz_krzesla(nazwa, k, pos, jest_md if sciana else '')
    bl += b2
    return w_kadrze, bl, stany

HK = 1.60   # wysokosc kamery (m), "standing eye height"
H_EL = {'hutch': 1.9, 'highchair': 0.9, 'doorway': 2.1, 'chair_L': 0.9, 'chair_T': 0.9, 'chair_F': 0.9, 'cabinet': 0.9, 'stove': 0.9, 'table': 0.75}
def pokrycie(blok, cel, k):
    """Ulamek POWIERZCHNI widocznej celu (azymut x elewacja, kamera na wysokosci HK) zakryty przez blizszy element 'blok'.
    Elewacja: dol celu = -atan(HK/d), gora = atan((H-HK)/d), d = odleglosc srodka celu; blok: dol przy d najblizszym, gora przy d najdalszym
    (konserwatywnie). Zwraca (pokrycie, odstep w st gdy rozlaczne w azymucie lub elewacji, 99 gdy blok nie jest blizej celu)."""
    C = CAM[k]; lo, hi, dmn = interval(C, EL[blok])
    pb = dense(EL[blok], step=2); dmx = max(math.hypot(C[0] - p[0], C[1] - p[1]) for p in pb) / 100.0; dmn = dmn / 100.0
    pc = dense(EL[cel], step=2); a = [ang(C, p) for p in pc]; tl, th = min(a), max(a)
    dcn = min(math.hypot(C[0] - p[0], C[1] - p[1]) for p in pc) / 100.0
    dct = math.hypot(C[0] - sum(p[0] for p in pc) / len(pc), C[1] - sum(p[1] for p in pc) / len(pc)) / 100.0
    if dmn >= dcn: return 0.0, 99.0
    el = lambda h, d: math.degrees(math.atan((h - HK) / d))
    cb, ct = el(0, dct), el(H_EL[cel], dct)            # cel: elewacja dol/gora
    bb, bt = el(0, dmn), el(H_EL[blok], dmx)           # blok: dol/gora
    oa = max(0.0, min(hi, th) - max(lo, tl)); oe = max(0.0, min(bt, ct) - max(bb, cb))
    cov = (oa * oe) / ((th - tl) * (ct - cb))
    gap = 99.0 if cov > 0 else max(0.0, max(tl - hi, lo - th, cb - bt, bb - ct))
    return cov, gap
def kontrola_v6():
    bl = []
    print('\n7. ZASLANIANIE KREDENSU, KRZESELKA I FUTRYNY (R1, R2, KA; pokrycie POWIERZCHNI widocznej celu: azymut x elewacja, kamera 1,6 m, wysokosci kredens 1,9 / krzeselko 0,9 / futryna 2,1 / krzesla, szafka, kuchenka 0,9 / stol 0,75; odstep w st gdy rozlaczne)')
    PROG = {'hutch': 0.15, 'highchair': 0.25, 'doorway': 0.25}   # prog pokrycia przez dowolny blokujacy element; dla chair_T i kredensu 0
    for k in ('R1', 'R2', 'KA'):
        for cel in ('hutch', 'highchair', 'doorway'):
            row = []
            for blok in CHAIRS + ['cabinet', 'stove', 'table']:
                ov, od = pokrycie(blok, cel, k)
                row.append(f'{blok}={ov:.2f}' + (f'/{od:.1f}st' if ov == 0 and od < 99 else ''))
                if blok == 'table': continue  # stol niski, informacyjnie
                if ov > PROG[cel]: bl.append(f'{k}: {blok} zaslania {cel} w {ov:.0%} (prog {PROG[cel]:.0%})')
                if cel == 'hutch' and blok == 'chair_T' and ov > 0.005: bl.append(f'{k}: tylne krzeslo chair_T zaslania kredens w {ov:.0%} (wymagane 0)')
            print(f'  {k} {cel:9}: ' + ', '.join(row))
    # odleglosc stolu od W1: jedna wartosc 2,4 m
    d = (EL['table']['circle'][1] - ROOM[1]) / 100.0
    print(f'  odleglosc srodka stolu od W1 w rzucie: {d:.1f} m')
    if abs(d - 2.4) > 1e-6: bl.append(f'odleglosc stolu w rzucie {d} m, ma byc 2,4 m')
    if '2,4 m (W1 - środek stołu)' not in SVG: bl.append('SVG: brak wymiaru 2,4 m')
    w1 = KG.prompt('W1v2')
    if '240 centimetres' not in w1 or 'two point four metres' not in w1: bl.append('prompt W1: brak jednej wartosci 2,4 m (240 centimetres)')
    for pid in KG.PLAN:
        if re.search(r'two and a half|2\.5 m|2,5 m|250 centimetres', KG.prompt(pid)): bl.append(f'{pid}: stara odleglosc stolu 2,5 m w prompcie')
    tab = '\n'.join(l for l in MD.splitlines() if l.startswith('| **W'))
    if '2,4 m' not in tab or re.search(r'2,5 m', tab): bl.append('tabela .md: odleglosc stolu ma byc 2,4 m (nie 2,5 m)')
    # corner cabinet
    for pid in ('W1v2', 'W2v2', 'UJ8-24v2', 'UJ8-28v2'):
        if re.search(r'corner cabinet', KG.prompt(pid), re.I): bl.append(f'{pid}: "corner cabinet" w prompcie, a kredens stoi w rogu W1/W2')
    for sc in ('W1', 'W2'):
        if re.search(r'szafk\w* narożn', md_row(sc)[0] + ' ' + md_row(sc)[1], re.I): bl.append(f'tabela .md {sc}: "szafka narozna" przy kredensie w rogu')
    w1t = md_row('W1')[1]
    if re.search(r'narożn', w1t, re.I): bl.append('tabela .md W1 NIE MA: slowo "narozn"')
    return bl

def main():
    print(f'KONTROLA GEOMETRII KUCHNI sc7 ({WER}); 0 zadan sieciowych, 0 USD; plik SVG: POKOJ_KUCHNIA_sc7_{WER}.svg')
    bledy = []
    for n, e in EL.items():
        for frag in e['svg']:
            if frag not in SVG: bledy.append(f'SVG nie zawiera elementu {n}: {frag}')
    # krzesla nie nachodza na stol ani na siebie (geometria rzutu)
    tab = EL['table']['circle']
    for c in CHAIRS:
        x0, y0, x1, y1 = EL[c]['box']
        nx = min(max(tab[0], x0), x1); ny = min(max(tab[1], y0), y1)
        d = math.hypot(nx - tab[0], ny - tab[1]) - tab[2]
        print(f'  {c}: odstep od okregu stolu {d:+.0f} px (>= 0: nie nachodzi)')
        if d < 0: bledy.append(f'{c} nachodzi na stol ({d:.0f} px)')
    print('\n1. WACHLARZE (katy od pionu w gore; + = w strone W4, - = w strone W2)')
    for k in CAMS:
        C = CAM[k]; l, r = edges_info(k)
        print(f'  {k}: kamera ({C[0]:.0f},{C[1]:.0f}); brzeg lewy {l:+.1f} st, prawy {r:+.1f} st, rozwarcie {l - r:.1f} st; wielokat {[(round(x), round(y)) for x, y in FANS[k]]}')
    print('\n2. LODOWKA (front i bok, co 1 px, tylko punkty w kadrze) a szafka, kuchenka, stol i KAZDE krzeslo osobno')
    CLAIM = {'R4': 'W4', 'R1': 'W1', 'KA': 'UJ8-24/28'}  # kadry, w ktorych prompt twierdzi, ze lodowka jest widoczna i nic jej nie zaslania
    for k in ('R4', 'R1', 'KA', 'R2'):
        n, h, md_, who, hf, nf = fridge_check(k)
        txt = f'  {k}: punktow lodowki w kadrze {n}, zasloniete {h}, w tym front {hf}/{nf}; minimalny odstep katowy od zaslaniajacego {md_:.1f} st; zaslaniaja: {", ".join(who) or "nic"}'
        if k in CLAIM:
            txt += f'; wymagane 0 zaslonietych i odstep >= {MIN_ODSTEP} st ({CLAIM[k]})'
            if h: bledy.append(f'{k}: lodowka zaslonieta ({h}/{n} punktow, przez: {", ".join(who)}) a prompt {CLAIM[k]} mowi, ze nic jej nie zaslania')
            if md_ < MIN_ODSTEP: bledy.append(f'{k}: odstep katowy od zaslaniajacego {md_:.1f} st < {MIN_ODSTEP} st')
        else:
            txt += ' (informacyjnie, prompt W2 nie twierdzi pelnej widocznosci)'
        print(txt)
    print('\n3. KATY ELEMENTOW OD KAMER (kuchenka w R1 i KA)')
    for k in ('R1', 'KA', 'R4'):
        C = CAM[k]
        for nm in ('stove', 'cabinet', 'fridge', 'sink'):
            a = [ang(C, p) for p in dense(EL[nm])]
            print(f'  {k} {nm:8}: {min(a):+.1f}..{max(a):+.1f} st')
    print('\n4. KAZDY ELEMENT RZUTU OSOBNO w kazdym wachlarzu (gesto co 2 px; P = pelny, c = czesciowy [ulamek], - = poza)')
    print('  ' + 'element'.ljust(11) + ''.join(k.ljust(10) for k in CAMS))
    for nm in EL:
        row = ''
        for k in CAMS:
            f = stan(nm, k); row += ('P' if f == 1 else '-' if f == 0 else f'c {f:.2f}').ljust(10)
        print('  ' + nm.ljust(11) + row)
    print('\n5. ELEMENTY W KADRZE I ZGODNOSC Z PROMPTAMI / TABELA / KRZESLA OSOBNO')
    PL = [('R1', 'W1v2', 'W1', 'W1'), ('R2', 'W2v2', 'W2', 'W2'), ('R4', 'W4v2', 'W4', 'W4'),
          ('KA', 'UJ8-24v2', 'UJ8-24 (KA)', None), ('KA', 'UJ8-28v2', 'UJ8-28 (KA)', None)]
    for k, pid, naz, sc in PL:
        wk, bl, st = sprawdz(naz, k, pid, sc)
        print(f'  {naz} ({k}), w kadrze: {", ".join(wk)}')
        print('    krzesla: ' + ', '.join(f'{c}={s}' for c, s in st.items()))
        print(f'    niezgodnosci: {len(bl)}')
        for b in bl: print('      -', b)
        bledy += bl
    print('\n6. DYWANIK, LIMIT SLOW, STARE WARTOSCI')
    for k, pid, naz, sc in PL:
        full = KG.prompt(pid)
        opis = set(m.group(1).lower() for m in re.finditer(r'(\w+)\s+rugs?\b', full))
        w = len(full.split())
        print(f'  {naz}: opis dywanika {sorted(opis) or "-"}; slow {w} (limit {KG.g.LIMIT_SLOW})')
        if opis - {'striped'}: bledy.append(f'{naz}: dywanik opisany inaczej niz "striped": {sorted(opis)}')
        if 'patterned' in full.lower(): bledy.append(f'{naz}: slowo "patterned" w prompcie')
        if w > KG.g.LIMIT_SLOW: bledy.append(f'{naz}: {w} slow > {KG.g.LIMIT_SLOW}')
        if WER in ('v5', 'v6') and re.search(r'0\.6 m|sixty centimetres', full): bledy.append(f'{naz}: stara przerwa 0,6 m w prompcie')
    if WER in ('v5', 'v6'):
        tab = '\n'.join(l for l in MD.splitlines() if l.startswith('| **W'))
        if re.search(r'wzorzyst', tab, re.I): bledy.append('tabela .md: dywanik wzorzysty (ma byc w paski)')
        if re.search(r'0,6 m', tab): bledy.append('tabela .md: stara przerwa 0,6 m')
        if 'przerwa 1,0 m' not in tab and 'przerwa 1,0 m'.replace(' ', ' ') not in tab: bledy.append('tabela .md: brak "przerwa 1,0 m"')
        if EL['cabinet']['box'][1] - EL['fridge']['box'][3] != 100: bledy.append('przerwa w rzucie != 100 px')
    if WER == 'v6': bledy += kontrola_v6()
    print(f'\nWYNIK: niezgodnosci: {len(bledy)}')
    for b in bledy: print('  *', b)
    return 1 if bledy else 0
if __name__ == '__main__': sys.exit(main())
