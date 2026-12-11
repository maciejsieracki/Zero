#!/usr/bin/env python3
"""Retusz lokalny sceny 7 v9 (0 USD, bez API): biurko z lampka przy drzwiach jest SZARE (kanon ECHO-349). Ujecia 08, 09, 11-17 i inne maja brazowe fronty szafek /
drewniany blat; UJ8-07 (v2) i lewa szafka w UJ8-15/16 maja stalowy szary mebel. Metoda: w obrebie recznie narysowanej maski (wielokat z miekka krawedzia 1,5 px,
statyczny: kamery nieruchome, drift <=1 px; wylaczenia: krzesla, lampa) chroma (a,b w Lab) sciagana do wartosci szarego mebla z UJ8-07 (a=2,9; b=6,3),
jasnosc L bez zmian (swiatlo, cien, ziarno zostaja); bramka kolorystyczna chroni piksele neutralne/niebieskie/blond. Poza maska 0 pikseli zmienionych (liczone na RGB
przed kodowaniem). Oryginalow nie nadpisuje. Uzycie: python3 -I media/E01_sc7/montaz/retusz_biurko_v9.py [--podglad KLIP KLATKA]"""
import hashlib, json, os, subprocess, sys, tempfile
import cv2, numpy as np
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
A_T, B_T, K = 0.5, 2.5, 0.12          # cel chromy szarego (chlodniejszy niz UJ8-07: a=2,9 b=6,3) i wspolczynnik zachowania chromy
FEATHER = 1.5

# --- maski (wspolrzedne 854x480) ---
CH_03 = [[(459, 296), (467, 284), (476, 281), (482, 292), (488, 332), (494, 352), (468, 352), (461, 352)],   # oparcie krzesla (przod)
         [(435, 334), (441, 318), (452, 309), (459, 316), (461, 352), (439, 352)]]                            # oparcie krzesla (tyl)
VIEWS = {
 'sz01': dict(inc=[[(162, 406), (218, 380), (219, 480), (162, 480)], [(70, 470), (126, 452), (126, 480), (70, 480)]], exc=[]),
 'sz02': dict(inc=[[(226, 246), (333, 246), (333, 343), (226, 341)], [(416, 247), (538, 247), (538, 338), (529, 338), (527, 300), (500, 292), (498, 338), (416, 338)]], exc=[]),
 'sz03': dict(inc=[[(252, 252), (340, 252), (340, 345), (252, 345)], [(417, 253), (528, 253), (528, 352), (417, 352)]], exc=CH_03),
 'sz08': dict(inc=[[(656, 240), (790, 237), (838, 242), (854, 242), (854, 480), (766, 480), (766, 396), (690, 396), (690, 277), (659, 277)]],
                exc=[[(790, 246), (800, 240), (826, 239), (838, 244), (836, 252), (822, 257), (800, 256)]], gate=False),
 'sz10': dict(inc=[[(0, 401), (58, 399), (115, 401), (114, 418), (102, 421), (102, 480), (0, 480)]], exc=[], gate=False),
 'sz11': dict(inc=[[(774, 287), (805, 283), (836, 285), (854, 291), (854, 402), (806, 405), (802, 446), (790, 446), (786, 404), (776, 400)]],
              exc=[[(834, 270), (854, 270), (854, 293), (834, 293)]], gate=False),
 'sz12': dict(inc=[[(384, 304), (764, 334), (766, 478), (384, 478)]], exc=[[(380, 368), (412, 372), (432, 420), (449, 480), (380, 480)]]),
 'sz13': dict(inc=[[(694, 328), (854, 333), (854, 480), (712, 480), (708, 440), (704, 400), (699, 366), (695, 345)]],
              exc=[[(806, 343), (816, 332), (850, 330), (854, 336), (854, 354), (830, 356), (812, 353)]], gate=False),
 'sz14': dict(inc=[[(666, 240), (697, 263), (728, 293), (733, 342), (735, 352), (746, 352), (745, 380), (790, 415), (854, 468), (854, 301), (760, 268)]],
              exc=[[(727, 347), (748, 347), (749, 432), (728, 432)]]),
 'sz15': dict(inc=[[(701, 343), (764, 375), (764, 480), (701, 480)]], exc=[]),
 'sz16': dict(inc=[[(782, 341), (854, 367), (854, 480), (767, 480)]], exc=[]),
 'sz17': dict(inc=[[(375, 227), (425, 227), (425, 300), (385, 300)], [(478, 228), (497, 228), (497, 306), (478, 306)]], exc=[], track=(0, 230, 0, 300)),
 'sz18': dict(inc=[[(320, 222), (433, 222), (433, 306), (335, 306)], [(486, 226), (506, 226), (506, 307), (486, 307)]],
              exc=[[(296, 275), (318, 268), (336, 276), (338, 312), (296, 312)]]),
 'sz18c': dict(inc=[[(18, 424), (68, 424), (68, 480), (18, 480)], [(150, 430), (172, 430), (172, 480), (150, 480)]], exc=[]),
 'sz0506': dict(inc=[[(222, 240), (316, 240), (316, 312), (224, 308)], [(405, 244), (458, 244), (458, 322), (405, 322)]], exc=[]),
}
# klip -> lista (od klatki, do klatki wlacznie, widok)
KLIPY = {
 'UJ8-01_lokalny_v1': [(0, 96, 'sz01')],
 'UJ8-02_r2': [(0, 96, 'sz02')],
 'UJ8-03_lokalny_v2': [(0, 170, 'sz03'), (171, 263, 'sz10'), (264, 290, 'sz03')],
 'UJ8-04_r2_lokalny_v1': [(97, 138, 'sz03'), (159, 183, 'sz03')],
 'UJ8-05-06': [(0, 168, 'sz0506')],
 'UJ8-08': [(0, 120, 'sz08')],
 'UJ8-09_zastepcze_v1': [(0, 27, 'sz08')],
 'UJ8-10': [(0, 264, 'sz10')],
 'UJ8-11': [(0, 96, 'sz11')],
 'UJ8-12': [(0, 144, 'sz12')],
 'UJ8-13': [(0, 144, 'sz13')],
 'UJ8-14': [(0, 96, 'sz14')],
 'UJ8-15': [(0, 120, 'sz15')],
 'UJ8-16': [(0, 168, 'sz16')],
 'UJ8-17': [(0, 168, 'sz17')],
 'UJ8-18_lokalny_v4': [(0, 30, 'sz18'), (57, 82, 'sz18c'), (83, 119, 'sz18')],
 'UJ8-19_lokalny_v1': [(0, 95, 'sz01')],
}

def smooth(x):
    x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def maska(view, H, Wd):
    m = np.zeros((H, Wd), np.uint8)
    for p in view['inc']: cv2.fillPoly(m, [np.array(p, np.int32)], 255)
    for p in view['exc']: cv2.fillPoly(m, [np.array(p, np.int32)], 0)
    return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), FEATHER)
def koryguj(f, alfa, gate_on=True):
    """f: BGR uint8; zwraca BGR uint8 z chroma sciagnieta w masce alfa."""
    lab = cv2.cvtColor(f.astype(np.float32) / 255, cv2.COLOR_BGR2LAB)
    ab = cv2.GaussianBlur(lab[..., 1:], (0, 0), 1.0)
    gate = smooth((ab[..., 0] - 3.5) / 2.5)                       # a > 6 => pelna korekta; neutralne/niebieskie/blond (a<3,5) bez zmian
    w = (alfa * (gate if gate_on else 1.0))[..., None]
    dl = np.clip(lab[..., :1] - 10, 0, None)                      # ciemne powierzchnie -> prawie neutralny szary; jasne (oswietlone) zachowuja lekko cieply odcien
    tgt = np.concatenate([np.minimum(A_T + 0.08 * dl, 4.5), np.minimum(B_T + 0.30 * dl, 16.0)], -1)
    nab = tgt + (lab[..., 1:] - tgt) * (1 - (1 - K) * w)
    out = lab.copy(); out[..., 1:] = nab
    res = np.clip(cv2.cvtColor(out, cv2.COLOR_LAB2BGR) * 255 + 0.5, 0, 255).astype(np.uint8)
    # pelna zgodnosc poza maska: tam gdzie w==0 zostaje oryginalny piksel (bez bledu konwersji)
    return np.where(w > 1e-3, res, f)
def wczytaj(p):
    cap = cv2.VideoCapture(p); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(f)
    return fr
def przesuniecia(fr, roi):
    """Przesuniecie kazdej klatki wzgledem klatki 0 (phase correlation na tle poza postaciami)."""
    x0, x1, y0, y1 = roi
    g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1].astype(np.float32) for f in fr]
    win = cv2.createHanningWindow((x1 - x0, y1 - y0), cv2.CV_32F)
    return [cv2.phaseCorrelate(g[0], x, win)[0] for x in g]
def przetworz(klip, segs, out):
    sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
    fr = wczytaj(f'{W}/{klip}.mp4'); H, Wd = fr[0].shape[:2]
    res = [f.copy() for f in fr]; zm_in = zm_out = 0; kadry = 0; maks_proc = 0.0
    cache = {}
    for a, b, vn in segs:
        v = VIEWS[vn]
        if vn not in cache: cache[vn] = maska(v, H, Wd)
        sh = przesuniecia(fr[a:b + 1], v['track']) if 'track' in v else None
        for k, i in enumerate(range(a, min(b, len(fr) - 1) + 1)):
            al = cache[vn]
            if sh is not None and (abs(sh[k][0]) > 0.3 or abs(sh[k][1]) > 0.3):
                al = cv2.warpAffine(al, np.float32([[1, 0, sh[k][0]], [0, 1, sh[k][1]]]), (Wd, H), flags=cv2.INTER_LINEAR)
            r = koryguj(fr[i], al, v.get('gate', True))
            ch = np.any(r != fr[i], -1)
            zm_out += int((ch & (al <= 1e-3)).sum()); zm_in += int(ch.sum()); kadry += 1
            maks_proc = max(maks_proc, 100 * ch.mean()); res[i] = r
    assert zm_out == 0, (klip, zm_out)
    with tempfile.TemporaryDirectory() as td:
        for i, o in enumerate(res): cv2.imwrite(f'{td}/{i:04d}.png', o)
        r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', f'{td}/%04d.png', '-vf', 'format=yuv420p', '-r', '24', '-an',
                            '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-movflags', '+faststart', out], capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr)
    json.dump({'id': klip, 'typ': 'retusz lokalny v9 (0 USD, bez generacji): biurko przy drzwiach SZARE (ECHO-349), korekta chromy w masce', 'zrodlo': klip + '.mp4',
               'zrodlo_sha256': sha(f'{W}/{klip}.mp4'), 'wynik': os.path.basename(out), 'wynik_sha256': sha(out),
               'segmenty': [{'klatki': [a, b], 'widok': vn} for a, b, vn in segs], 'klatek': len(fr), 'klatek_skorygowanych': kadry,
               'maks_proc_pikseli_zmienionych_w_klatce': round(maks_proc, 2), 'zmienione_piksele_poza_maska': zm_out,
               'koszt_USD': 0, 'audio': False, 'skrypt': 'media/E01_sc7/montaz/retusz_biurko_v9.py',
               'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'},
              open(out[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('OK', os.path.basename(out), len(fr), 'kl.; skorygowano', kadry, '; maks', round(maks_proc, 2), '% kadru; poza maska', zm_out, flush=True)
if __name__ == '__main__':
    wyb = {k: v for k, v in KLIPY.items() if len(sys.argv) < 2 or k in sys.argv[1:]}       # opcjonalnie lista klipow
    for klip, segs in wyb.items():
        out = f'{W}/{klip}_biurko_v9.mp4'
        if os.path.exists(out): sys.exit(f'{out} istnieje - nie nadpisuje')
    for klip, segs in wyb.items():
        przetworz(klip, segs, f'{W}/{klip}_biurko_v9.mp4')
