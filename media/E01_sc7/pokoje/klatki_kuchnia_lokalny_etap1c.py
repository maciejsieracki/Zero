#!/usr/bin/env python3
"""Etap 1C: retusze lokalne klatek kuchni sc. 7 (0 USD, bez sieci, nie nadpisuje, zmiany tylko w masce).
 w4 : KUCHNIA_W4_gen_r1_lokalny_v2 -> _lokalny_v3 (maska na cale drzwi piekarnika z pasem pod raczka; wyjatek od BG-016, ECHO-379)
 uj24: KUCHNIA_UJ8-24_START_gen_r2 -> _lokalny_v1 (ciemny front piekarnika BG-006, plytki za kuchenka i blatem BG-007)
 w1 : KUCHNIA_W1_gen_r2 -> _lokalny_v1 (jak W4: front i plytki)
Uzycie: python3 -I media/E01_sc7/pokoje/klatki_kuchnia_lokalny_etap1c.py [w4|uj24|w1]
Zapisuje: wynik PNG, <wynik>_maska.png (alfa retuszu), <wynik>.meta.json (SHA wejscia/wyjscia/maski, kontrola zmian poza maska)."""
import os, sys, json, hashlib, cv2, numpy as np
TU = os.path.join(os.path.dirname(os.path.abspath(__file__)), '')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
FRONT_RGB = np.array([57, 48, 44], np.float32)  # cieplo-ciemnoszary front kuchenki (jak W4 v2 pod szwem, W1 r2 wg BG-006)
FRONT_BGR = FRONT_RGB[::-1]
PLASTER_RGB = np.array([1.0, 0.82, 0.64], np.float32)  # chroma tynku w cieniu za kuchenka

def poly(shape, pts, blur=0):
    m = np.zeros(shape[:2], np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 255)
    return m

def front_recolor(a, sel, detail=0.8):
    """sel: float32 alfa (0..1) frontu. Jednolity kolor FRONT z zachowaniem drobnego szczegolu (mediana usuwa szew/stopien)."""
    lum = a.astype(np.float32).mean(2)
    med = cv2.medianBlur(np.clip(lum, 0, 255).astype(np.uint8), 11).astype(np.float32)
    rel = np.clip((lum - med) / np.maximum(med, 30), -0.5, 0.5)
    out = FRONT_BGR[None, None, :] * (1 + detail * rel[..., None])
    return out

def tiles_recolor(a, sel, flat=0.25):
    """plytki -> tynk w cieniu: chroma tynku, jasnosc wygladzona (szwy plytek znikaja), 25% szczegolu."""
    lum = a.astype(np.float32).mean(2)
    sm = cv2.GaussianBlur(lum, (0, 0), 8)
    l2 = sm + flat * (lum - sm)
    return np.clip(l2[..., None] * PLASTER_RGB[::-1][None, None, :], 0, 255)

def zapisz(id_, src, out, a, r, alfa, opis, skrypt_arg):
    cv2.imwrite(out, np.clip(r + 0.5, 0, 255).astype(np.uint8))
    mp = out[:-4] + '_maska.png'
    cv2.imwrite(mp, np.clip(alfa * 255, 0, 255).astype(np.uint8))
    b = cv2.imread(out)
    zm = np.any(b != a, axis=2)
    poza = int(np.count_nonzero(zm & (alfa <= 0)))
    d = dict(id=id_, typ='retusz lokalny (0 USD, bez generacji)', zrodlo=os.path.basename(src), zrodlo_sha256=sha(src),
             wynik_sha256=sha(out), maska=os.path.basename(mp), maska_sha256=sha(mp), koszt_USD=0,
             piksele_zmienione=int(zm.sum()), piksele_w_masce=int(np.count_nonzero(alfa > 0)), piksele_zmienione_poza_maska=poza,
             skrypt='media/E01_sc7/pokoje/klatki_kuchnia_lokalny_etap1c.py ' + skrypt_arg, opis=opis,
             uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)')
    json.dump(d, open(out[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False)
    print('OK', out, 'zmienione poza maska:', poza)
    if poza: sys.exit('BLAD: zmiany poza maska')

def bialy_front(a, box, polygon, lo=70):
    """front z bialego/kremowego: jasne, malo nasycone piksele w poligonie (raczka mosiezna - nasycona - zostaje)."""
    f = a.astype(np.float32); lum = f.mean(2); sat = f.max(2) - f.min(2)
    sel = ((lum > lo) & (sat < 80)).astype(np.float32)
    pm = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(pm, [np.array(polygon, np.int32)], 1.0)
    sel *= pm
    sel = cv2.morphologyEx(sel, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(sel, (0, 0), 1.0) * pm

def plytki_maska(a, czesci, excl, lum_min=50, lum_max=240):
    """czesci: lista (poligon, rb_max). Plytki = piksele malo czerwone wzgledem niebieskiego (drewno i garnek maja duze R-B)."""
    f = a.astype(np.float32); R, B = f[..., 2], f[..., 0]; lum = f.mean(2)
    sel = np.zeros(a.shape[:2], np.float32)
    for pg, rb in czesci:
        pm = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(pm, [np.array(pg, np.int32)], 1.0)
        sel = np.maximum(sel, pm * ((R - B < rb) & (lum > lum_min) & (lum < lum_max)))
    ex = np.zeros(a.shape[:2], np.float32)
    for e in excl: cv2.fillPoly(ex, [np.array(e, np.int32)], 1.0)
    sel = sel * (ex == 0)
    sel = cv2.morphologyEx(sel, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    sel = cv2.morphologyEx(sel, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(sel, (0, 0), 1.2) * (ex == 0)

def wall_extend(a, alfa, top_pts, bot_y, dark=0.18):
    """Przedluza sciane znad plytek w dol (jak W4 v2): kolor z wiersza tuz nad gorna krawedzia plytek, wygladzony w poziomie,
    lagodne sciemnienie ku blatowi, lekki szum. top_pts: [(x, y_gora)] - gorna krawedz plytek."""
    H, W = a.shape[:2]; f = a.astype(np.float32)
    xs = np.arange(W); tops = np.interp(xs, [p[0] for p in top_pts], [p[1] for p in top_pts])
    cols = np.zeros((W, 3), np.float32)
    for x in range(W):
        ty = int(tops[x]); cols[x] = np.median(f[ty - 16:ty - 5, x], axis=0)
    cols = cv2.GaussianBlur(cols[None], (0, 0), 6)[0]
    yy = np.arange(H)[:, None]
    t = np.clip((yy - tops[None, :]) / max(bot_y - 830, 1), 0, 1) ** 1.6
    fill = cols[None, :, :] * (1 - dark * t[..., None])
    fill += np.random.RandomState(5).normal(0, 1.4, (H, W, 1))
    return fill

def nowy(out):
    if os.path.exists(out): sys.exit(out + ' istnieje - nie nadpisuje')

def w4():
    SRC = TU + 'KUCHNIA_W4_gen_r1_lokalny_v2.png'; OUT = TU + 'KUCHNIA_W4_gen_r1_lokalny_v3.png'; nowy(OUT)
    a = cv2.imread(SRC); f = a.astype(np.float32)
    # drzwi piekarnika: caly front razem z pasem pod raczka (y ok. 895-1105), bez raczki, bez wnetrza okna
    door = poly(a.shape, [(876, 897), (1166, 893), (1172, 1100), (878, 1104)])
    okno = poly(a.shape, [(916, 942), (1134, 934), (1136, 1074), (918, 1082)])
    lum = f.mean(2); sat = f.max(2) - f.min(2)
    raczka = ((f[..., 2] - f[..., 0] > 28) & (lum > 60)).astype(np.uint8)
    raczka[:, :890] = 0; raczka[:, 1160:] = 0; raczka[:890] = 0; raczka[945:] = 0
    raczka = cv2.dilate(raczka, np.ones((7, 7), np.uint8))
    sel = ((door > 0) & (okno == 0) & (raczka == 0)).astype(np.float32)
    sel = cv2.GaussianBlur(sel, (0, 0), 1.2) * (door > 0)
    sel[raczka > 0] = 0
    r = f * (1 - sel[..., None]) + front_recolor(a, sel) * sel[..., None]
    zapisz('KUCHNIA_W4_gen_r1_lokalny_v3', SRC, OUT, a, r, sel,
           'W4 v3: maska na cale drzwi piekarnika razem z pasem pod raczka, jednolity front cieplo-ciemnoszary bez szwu (wyjatek od BG-016, ECHO-379); raczka i szyba bez zmian', 'w4')

def uj24():
    SRC = TU + 'KUCHNIA_UJ8-24_START_gen_r2.png'; OUT = TU + 'KUCHNIA_UJ8-24_START_gen_r2_lokalny_v1.png'; nowy(OUT)
    a = cv2.imread(SRC); f = a.astype(np.float32)
    # front piekarnika (BG-006)
    fr = bialy_front(a, None, [(352, 1092), (482, 1070), (482, 1440), (352, 1440)])
    # plytki za kuchenka i blatem (BG-007): pas plytek od lewej scianki po pionowy zakonczenie przy lodowce; bez garnka, czajnika, drewna
    pas = [(116, 880), (198, 846), (222, 834), (330, 826), (440, 824), (440, 910), (116, 914)]
    garnek = [(214, 880), (222, 862), (250, 855), (300, 852), (346, 857), (354, 876), (354, 1000), (214, 1000)]
    raczka_g = [(340, 866), (372, 866), (372, 890), (340, 890)]
    pokrywka = cv2.ellipse2Poly((408, 900), (58, 19), 0, 0, 360, 10).tolist() + []
    knob = [(396, 876), (420, 876), (420, 892), (396, 892)]
    pl = plytki_maska(a, [(pas, 80)], [garnek, raczka_g, pokrywka, knob], lum_min=58)
    # lewa czesc (x<290): przedluzenie sciany znad plytek; prawa (x>310, pod reka i para): plytki -> tynk w cieniu; plynne przejscie 280-310
    fl = wall_extend(a, pl, [(116, 876), (198, 846), (222, 834), (330, 826), (440, 824)], 912)
    fr_ = tiles_recolor(a, pl, 0.15)
    wR = np.clip((np.arange(a.shape[1]) - 280) / 30.0, 0, 1)[None, :, None]
    fill = fl * (1 - wR) + fr_ * wR
    alfa = np.maximum(fr, pl)
    r = f * (1 - fr[..., None]) + front_recolor(a, fr) * fr[..., None]
    r = r * (1 - pl[..., None]) + fill * pl[..., None]
    zapisz('KUCHNIA_UJ8-24_START_gen_r2_lokalny_v1', SRC, OUT, a, r, alfa,
           'UJ8-24 START lokalny_v1: front piekarnika bialy->cieplo-ciemnoszary (BG-006), szare plytki za kuchenka i blatem zamalowane przedluzeniem sciany (BG-007); Vera, lodowka i reszta kadru bez zmian', 'uj24')

def w1():
    SRC = TU + 'KUCHNIA_W1_gen_r2.png'; OUT = TU + 'KUCHNIA_W1_gen_r2_lokalny_v1.png'; nowy(OUT)
    a = cv2.imread(SRC); f = a.astype(np.float32)
    fr = bialy_front(a, None, [(358, 1096), (476, 1090), (476, 1440), (358, 1440)])
    pas = [(205, 834), (386, 834), (386, 914), (205, 914)]
    garnek = [(226, 896), (240, 880), (275, 871), (290, 866), (290, 860), (320, 860), (320, 866), (352, 871), (375, 883), (386, 892), (398, 893), (398, 908), (375, 912), (375, 1000), (238, 1000), (238, 912), (226, 910)]
    pl = plytki_maska(a, [(pas, 24)], [garnek], lum_min=45)
    fill = wall_extend(a, pl, [(205, 838), (386, 838)], 914)
    alfa = np.maximum(fr, pl)
    r = f * (1 - fr[..., None]) + front_recolor(a, fr) * fr[..., None]
    r = r * (1 - pl[..., None]) + fill * pl[..., None]
    zapisz('KUCHNIA_W1_gen_r2_lokalny_v1', SRC, OUT, a, r, alfa,
           'W1 r2 lokalny_v1: ta sama korekta co W4 - front piekarnika cieplo-ciemnoszary (BG-006), szare plytki za kuchenka i blatem zamalowane przedluzeniem sciany (BG-007)', 'w1')

if __name__ == '__main__':
    for c in (sys.argv[1:] or ['w4', 'uj24', 'w1']): {'w4': w4, 'uj24': uj24, 'w1': w1}[c]()
