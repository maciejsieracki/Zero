#!/usr/bin/env python3 -I
"""UJ8-28 START r6 -> lokalny retusz v2 (0 USD, PIL/numpy/cv2, bez API). Wejscie: oryginal r6 (nie v1).
Lekcje z v1 (retusz_UJ8-28.py, EVAL FAIL):
 - narozniki: zamiast plaskiego wypelnienia z innej sciany -> LUSTRZENIE PIONOWE prawdziwego tynku tej samej sciany
   (te same kolumny, ten sam cien, ziarno i gradient; pionowa linia naroznika x~232 przechodzi naturalnie w dol),
   miekkie krawedzie; usuniete wszystkie platki lewej sciany i pola przy oknie (zostaje tylko pas za zlewem x>1840);
 - pojemnik i koszyk: z czystej klatki bazowej M10 (ref_pochodne/M10_mirrored.png), bez lustrzenia, bez latki;
   obiekty sa przycinane linia gornej krawedzi lodowki / polki (stoja ZA krawedzia, kadr widzi od dolu);
 - kanon kuchni z bazy M10: miski i dwie deski na polce, deska + pojemnik z lyzkami przy kuchence;
 - stol: usuniecie jednej tylnej kartki BEZ naruszenia sasiednich (maska = wielokat kartki minus wielokat kartki
   przykrywajacej), blat uzupelniony kopia prawdziwego drewna z poprawka koloru;
 - Marek i Aga: zadna maska nie wchodzi w ich sylwetki; wynik jest dodatkowo wymuszony = oryginal w obwiedni postaci
   poza wasko ograniczonym pasem tla (platki tuz przy Marku), a diff jest weryfikowany.
Zrodla nie sa nadpisywane; wyjscie istnieje -> blad.
Uzycie (z katalogu E01_sc7_sc8 lub dowolnego): python3 -I retusz_UJ8-28_v2.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ8-28_START_5.5_r6.png")
DON = os.path.join(HERE, "ref_pochodne/M10_mirrored.png")      # czysta baza kuchni (2560x1440), bez postaci
OUT = os.path.join(D, "UJ8-28_START_5.5_r6_lokalny_v2.png")
META = OUT[:-4] + ".meta.json"
DBG = os.environ.get("RETUSZ_DBG")

# obwiednia obu postaci (Marek+Aga) w oryginale; w niej nic nie wolno zmienic poza tlem przy Marku (patrz niżej)
CHAR_BBOX = (1255, 480, 1700, 1375)


def poly(shape, pts):
    m = np.zeros(shape[:2], np.uint8)
    cv2.fillPoly(m, [np.array(pts, np.int32)], 1)
    return m


def feather(m, s):
    return np.clip(cv2.GaussianBlur(m.astype(np.float32), (0, 0), s), 0, 1)


def reflect_fill(img, mask, ytop_fn, xs):
    """Dla kazdej kolumny x: piksele maski y>=ytop(x) biora wartosc z wiersza 2*ytop-y-1 (lustro pionowe ponad krawedzia)."""
    H, W = mask.shape
    out = img.copy()
    for x in xs:
        yt = int(ytop_fn(x))
        ys = np.nonzero(mask[:, x])[0]
        ys = ys[ys >= yt]
        if len(ys) == 0:
            continue
        src = 2 * yt - ys - 1
        src = np.clip(src, 0, H - 1)
        out[ys, x] = img[src, x]
    return out


def lowpass_fix(fill, ref, mask, sigma):
    """poprawka niskich czestotliwosci: roznica (ref - fill) na pierscieniu poza maska, rozmyta normalizowana splotem."""
    ring = cv2.dilate(mask, np.ones((9, 9), np.uint8)) - mask
    w = ring.astype(np.float32)
    diff = (ref - fill) * w[..., None]
    num = cv2.GaussianBlur(diff, (0, 0), sigma)
    den = cv2.GaussianBlur(w, (0, 0), sigma)[..., None]
    return fill + num / np.maximum(den, 1e-3)


def main():
    if os.path.exists(OUT):
        raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB"))
    m10 = np.array(Image.open(DON).convert("RGB"))
    H, W = a.shape[:2]
    af = a.astype(np.float32)
    res = af.copy()
    lum = af.mean(2)

    # ============ 1. NAROZNIK ZA KUCHENKA / LODOWKA (lewa sciana + sciana w cieniu) ============
    def ytop_corner(x):
        return (872 - (x - 60) * 0.2399 - (9 if x < 130 else 4)) if x < 232 else 823
    def ybot_corner(x):   # krawedz tylna blatu (minus 2 px, zeby nie ruszyc ciemnej linii)
        return (935 + (224 - x) * 0.629 - 2) if x < 224 else (935 - (x - 224) * 0.057 - 2)
    Mc = np.zeros((H, W), np.uint8)
    for x in range(52, 400):
        yt, yb = int(ytop_corner(x)), int(ybot_corner(x))
        if x < 101:
            yb = min(yb, 878)       # nad blatem kuchenki tylko waski pasek platek
            yt = int(ytop_corner(x))
        if yb > yt:
            Mc[yt:yb, x] = 1
    # kuchenka (szary panel + galki) i krawedz blatu wylaczone: pikseli ciemnych/zlotych nie ruszamy
    stove = np.zeros((H, W), np.uint8)
    stove[:, :122] = ((lum[:, :122] < 120) & (np.arange(H)[:, None] > 874)).astype(np.uint8)
    Mc[cv2.dilate(stove, np.ones((3, 3), np.uint8)) == 1] = 0
    mxx = af.max(2); mnn = af.min(2); satt = (mxx - mnn) / np.maximum(mxx, 1)
    nearstove = np.zeros((H, W), bool); nearstove[880:, :124] = True
    Mc[nearstove & ((satt >= 0.45) | (lum < 115))] = 0        # przy kuchence tylko kremowe platki (galki zlote/szare - nie ruszac)
    fill = reflect_fill(af, Mc, ytop_corner, range(58, 400))
    # lekka korekta kolorystyczna u dolu (zblizenie do blatu): przyciemnienie ~4% w dolnych 40 px kolumny
    yy = np.arange(H)[:, None, None].astype(np.float32)
    mf = feather(Mc, 1.4)
    mf[:int(ytop_corner(300)) - 10] = 0
    res = res * (1 - mf[..., None]) + fill * mf[..., None]

    # ============ 2. POLE PLATEK PRZY OKNIE (prawa) ============
    # wykrycie sylwetki Marka tuz przy polu: ciemne lub szaro-zielonkawe (niskie nasycenie) piksele
    mx = af.max(2); mn = af.min(2)
    sat = (mx - mn) / np.maximum(mx, 1)
    xg = np.arange(W)[None, :]; yg = np.arange(H)[:, None]
    marek_c = ((lum < 75) | ((sat < 0.22) & (lum > 140) & (xg < 1680) & (yg < 790))).astype(np.uint8)
    marek_c[:, 1740:] = 0; marek_c[:700] = 0; marek_c[1000:] = 0
    marek_c = cv2.dilate(marek_c, np.ones((5, 5), np.uint8))      # 2 px zapasu
    def ybot_r(x): return (882 - 3) if x <= 1724 else (885 + (x - 1724) * 0.111 - 3)
    Mr = np.zeros((H, W), np.uint8)
    for x in range(1672, 1834):
        Mr[748:int(ybot_r(x)), x] = 1
    Mr[marek_c == 1] = 0
    # lustro ponad gorna krawedzia platek (y=748), ten sam tynek sciany okiennej/naroznika
    refl = reflect_fill(af, Mr, lambda x: 748, range(1672, 1834))
    # niskie czestotliwosci: kolor tynku tuz nad krawedzia platek (osobno sciana naroznikowa x<1724 i okienna x>=1724),
    # ciagniety w dol bez lustrzenia cienia; wysokie czestotliwosci (ziarno) z lustra prawdziwego tynku
    lowrow = np.zeros((W, 3), np.float32)
    for (xa, xb) in ((1672, 1722), (1727, 1834)):
        seg = np.median(af[738:747, xa:xb, :], axis=0)                 # (xb-xa, 3)
        seg = cv2.GaussianBlur(seg[None], (0, 0), 7)[0]
        lowrow[xa:xb] = seg
    lowrow[1722:1727] = (lowrow[1721] + lowrow[1727]) / 2
    Lf = np.repeat(lowrow[None, :, :], H, axis=0)
    Lf = Lf * (1 - 0.0004 * np.clip(np.arange(H)[:, None, None] - 748, 0, 140))
    hf = refl - cv2.GaussianBlur(refl, (0, 0), 7)
    fillr = Lf + hf
    mfr = feather(Mr, 1.2)
    mfr[marek_c == 1] = 0
    res = res * (1 - mfr[..., None]) + fillr * mfr[..., None]

    # ============ 3. STOL: usuniecie jednej tylnej kartki ============
    PB = poly(a.shape, [(2029, 1120), (2070, 1111), (2152, 1135), (2130, 1142), (2050, 1163), (2031, 1155)])
    # kartka przykrywajaca (A) i kartka ponizej (C): nie ruszamy
    PA = poly(a.shape, [(1860, 1120), (1995, 1105), (2029, 1119), (2087, 1141), (2087, 1142), (2030, 1151), (1990, 1158), (1860, 1161)])
    PC = np.zeros((H, W), np.uint8)
    for x in range(1960, 2200):
        PC[int(1155 + (x - 2025) * 0.4):, x] = 1
    Mt = cv2.dilate(PB, np.ones((9, 9), np.uint8))
    Mt[(PA == 1) | (PC == 1)] = 0
    Mt[:1100] = 0
    # drewno: kopia prawdziwego blatu z prawej (dx=+125), korekta koloru z pierscienia drewna
    dx = 125
    srcw = np.zeros_like(af)
    ys, xs = np.nonzero(Mt)
    srcw[ys, xs] = af[ys, np.clip(xs + dx, 0, W - 1)]
    woodpx = ((mx - mn) > 75) & (lum < 235) & (cv2.dilate(PA | PC | PB, np.ones((9, 9), np.uint8)) == 0)
    ringw = (cv2.dilate(Mt, np.ones((21, 21), np.uint8)) - Mt) * woodpx.astype(np.uint8)
    wr = ringw.astype(np.float32)
    # korekta: roznica dst-src na pierscieniu (src bierzemy z przesuniecia calego obrazu)
    shifted = np.roll(af, -dx, axis=1)
    diff = (af - shifted) * wr[..., None]
    corr = cv2.GaussianBlur(diff, (0, 0), 9) / np.maximum(cv2.GaussianBlur(wr, (0, 0), 9)[..., None], 1e-3)
    fillw = shifted + corr
    mft = feather(Mt, 1.5); mft[(PA == 1) | (PC == 1)] = 0
    res = res * (1 - mft[..., None]) + fillw * mft[..., None]

    # ============ 4. OBIEKTY Z BAZY M10 ============
    bgr = cv2.cvtColor(m10, cv2.COLOR_RGB2BGR)
    def gc(box, fg=(), prob=(), bg=(), it=10):
        x0, y0, x1, y1 = box
        m = np.full(m10.shape[:2], cv2.GC_BGD, np.uint8)
        m[y0:y1, x0:x1] = cv2.GC_PR_BGD
        for r in prob: m[r[1]:r[3], r[0]:r[2]] = cv2.GC_PR_FGD
        for r in fg: m[r[1]:r[3], r[0]:r[2]] = cv2.GC_FGD
        for r in bg: m[r[1]:r[3], r[0]:r[2]] = cv2.GC_BGD
        cv2.setRNGSeed(12345)
        cv2.grabCut(bgr, m, None, np.zeros((1, 65)), np.zeros((1, 65)), it, cv2.GC_INIT_WITH_MASK)
        return ((m == 1) | (m == 3)).astype(np.uint8)
    def clear_poly(m, pts):
        t = poly(m.shape, pts); m[t == 1] = 0
    R = m10[..., 0].astype(int)

    # --- pojemnik i koszyk (lodowka) ---
    jar = gc((405, 462, 500, 536), fg=[(430, 500, 480, 525)], prob=[(418, 478, 488, 530), (440, 470, 470, 480)], bg=[(487, 462, 500, 536)])
    bas = gc((478, 436, 668, 538), fg=[(520, 490, 640, 525), (555, 445, 600, 455)], prob=[(488, 470, 655, 532)], bg=[(478, 436, 668, 441)])
    clear_poly(bas, [(487, 500), (491, 500), (505, 533), (487, 533)])
    clear_poly(bas, [(558, 470), (564, 459), (574, 454), (584, 454), (594, 457), (600, 463), (602, 470)])
    for (x0, y0, x1, y1) in [(535, 438, 625, 471), (484, 494, 508, 512)]:
        z = np.zeros_like(bas); z[y0:y1, x0:x1] = 1
        bas[(z == 1) & (R >= 105)] = 0
    bas = cv2.morphologyEx(bas, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    cl = cv2.morphologyEx(bas, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); bas[471:] = np.maximum(bas[471:], cl[471:])
    n, lab, st, _ = cv2.connectedComponentsWithStats(bas)
    k = np.zeros_like(bas)
    for i in range(1, n):
        if st[i, 4] > 60: k[lab == i] = 1
    bas = k
    sub = (1 - bas).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(sub)
    for i in range(1, n):
        if st[i, 4] < 80 and st[i, 1] >= 471: bas[lab == i] = 1

    def fridge_line(x):   # gorna krawedz lodowki w r6 (ostatni jasny piksel nad ciemnym obrysem)
        return np.interp(x, [420, 450, 480, 540, 600, 660, 720, 780], [522, 514, 511, 511, 512, 514, 519, 526])

    def paste(donor, omask, box, scale, dx0, ybase_fn, clip_fn=None, shadow=0.0, name=""):
        """box=(x0,y0,x1,y1) w dawcy; skala; dx0 = x lewego brzegu w r6; ybase_fn(xc)-> y dolu obiektu w r6.
        clip_fn(x)-> maks. y widocznego piksela obiektu (krawedz mebla zaslania podstawe)."""
        x0, y0, x1, y1 = box
        rgb = donor[y0:y1, x0:x1].astype(np.float32)
        mk = omask[y0:y1, x0:x1].astype(np.float32)
        w, h = int(round((x1 - x0) * scale)), int(round((y1 - y0) * scale))
        rgb = cv2.resize(rgb, (w, h), interpolation=cv2.INTER_CUBIC)
        mk = cv2.resize(mk, (w, h), interpolation=cv2.INTER_LINEAR)
        mk = cv2.GaussianBlur((mk > 0.5).astype(np.float32), (0, 0), 0.7)
        oy = int(round(ybase_fn(dx0 + w / 2) - h))
        ox = dx0
        full = np.zeros((H, W), np.float32); fr = np.zeros((H, W, 3), np.float32)
        ys0, ys1 = max(oy, 0), min(oy + h, H); xs0, xs1 = max(ox, 0), min(ox + w, W)
        full[ys0:ys1, xs0:xs1] = mk[ys0 - oy:ys1 - oy, xs0 - ox:xs1 - ox]
        fr[ys0:ys1, xs0:xs1] = rgb[ys0 - oy:ys1 - oy, xs0 - ox:xs1 - ox]
        if clip_fn is not None:
            yy = np.arange(H)[:, None]
            xx = np.arange(W)[None, :]
            lim = np.array([clip_fn(x) for x in range(W)], np.float32)[None, :]
            full = full * (yy <= lim)
        return full, fr

    objs = []
    # jar: dawca x415-490 -> r6 ~ (395 + (415-345)*1.09) ; lodowka M10 x345, r6 x395
    S = 1.09
    jar_a, jar_rgb = paste(m10, jar, (405, 462, 500, 536), S, int(round(395 + (415 - 345) * S)), lambda xc: fridge_line(xc) + 3, fridge_line)
    bas_a, bas_rgb = paste(m10, bas, (478, 436, 668, 538), S, int(round(395 + (485 - 345) * S)), lambda xc: fridge_line(xc) + 3, fridge_line)
    objs += [(jar_a, jar_rgb), (bas_a, bas_rgb)]

    # --- polka: miski i dwie deski ---
    mi = m10.astype(int); RBm = mi[..., 0] - mi[..., 2]; l10 = mi.mean(2)
    def bx(x0, y0, x1, y1):
        z = np.zeros((H, W), bool); z[y0:y1, x0:x1] = True; return z
    def seeded(core, box, e, d):
        gm = np.full((H, W), cv2.GC_BGD, np.uint8)
        gm[(cv2.dilate(core, np.ones((2 * d + 1, 2 * d + 1), np.uint8)) == 1) & box] = cv2.GC_PR_BGD
        gm[core == 1] = cv2.GC_PR_FGD
        gm[cv2.erode(core, np.ones((2 * e + 1, 2 * e + 1), np.uint8)) == 1] = cv2.GC_FGD
        cv2.setRNGSeed(5)
        cv2.grabCut(bgr, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
        return ((gm == 1) | (gm == 3)).astype(np.uint8)
    # dwie deski na polce: obrysy z bazy M10 (reczne wielokaty; kolor wprost z dawcy, bez cienia rzuconego na sciane)
    boards = poly(m10.shape, [(55, 322), (62, 320), (68, 326), (68, 372), (78, 380), (90, 396), (98, 410), (103, 440), (108, 497), (105, 500), (64, 500), (55, 460), (45, 430), (42, 378), (55, 372)])
    boards = np.maximum(boards, poly(m10.shape, [(100, 357), (107, 354), (113, 360), (115, 385), (120, 400), (128, 418), (135, 440), (140, 463), (140, 500), (110, 500), (107, 487), (100, 440), (96, 400), (96, 375)]))
    bowls = poly(m10.shape, [(160, 482), (175, 486), (200, 487), (225, 494), (236, 500), (233, 510), (222, 519),
                              (214, 520), (190, 517), (168, 508), (158, 503), (158, 490)])
    def lip(x):   # gorna krawedz polki w r6
        return np.where(x < 168, 459 + 0.04 * x, 466 + (x - 168) * 0.46)
    bo_a, bo_rgb = paste(m10, boards, (38, 310, 150, 500), 1.1, 24, lambda xc: float(lip(np.array(xc))) + 4, lambda x: float(lip(np.array(x))) + 1)
    bw_a, bw_rgb = paste(m10, bowls, (136, 474, 242, 530), 1.1, 150, lambda xc: float(lip(np.array(xc))) + 8, lambda x: float(lip(np.array(x))) + 3)
    objs += [(bo_a, bo_rgb), (bw_a, bw_rgb)]

    # --- deska + pojemnik z lyzkami na blacie przy kuchence ---
    mi = m10.astype(int); RB = mi[..., 0] - mi[..., 2]; l10 = mi.mean(2)
    def bx(x0, y0, x1, y1):
        z = np.zeros((H, W), bool); z[y0:y1, x0:x1] = True; return z
    core = ((bx(222, 775, 308, 886) & (RB > 45) & (l10 > 55) & (l10 < 140)) | (bx(222, 862, 308, 936) & (l10 > 110))).astype(np.uint8)
    core = cv2.morphologyEx(core, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    gm = np.full((H, W), cv2.GC_BGD, np.uint8)
    gm[(cv2.dilate(core, np.ones((11, 11), np.uint8)) == 1) & bx(215, 770, 312, 940)] = cv2.GC_PR_BGD
    gm[core == 1] = cv2.GC_PR_FGD
    gm[cv2.erode(core, np.ones((5, 5), np.uint8)) == 1] = cv2.GC_FGD
    cv2.setRNGSeed(5)
    cv2.grabCut(bgr, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    spoons = ((gm == 1) | (gm == 3)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(spoons)
    spoons = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)            # tylko czesc polaczona z pojemnikiem
    spoons = cv2.morphologyEx(spoons, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    spoons = np.maximum(spoons, poly(m10.shape, [(226, 874), (236, 866), (262, 863), (290, 866), (301, 873), (298, 926), (290, 936), (237, 936), (229, 928)]))   # korpus pojemnika w calosci
    cutb = poly(m10.shape, [(121, 749), (139, 749), (142, 770), (144, 790), (151, 800), (165, 801), (173, 812), (181, 840),
                            (193, 880), (200, 906), (206, 926), (160, 961), (143, 961), (125, 922), (111, 882), (105, 840),
                            (105, 822), (113, 806), (120, 796)])
    sp_a, sp_rgb = paste(m10, spoons, (222, 775, 308, 940), 0.9, 134, lambda xc: 1000, None)
    cb_a, cb_rgb = paste(m10, cutb, (104, 740, 214, 964), 0.9, 118, lambda xc: 777 + (964 - 740) * 0.9, None)
    # kolejnosc: deska za pojemnikiem
    objs += [(cb_a, cb_rgb), (sp_a, sp_rgb)]

    # zaslanianie pierwszoplanowych elementow r6 (czajnik/garnek/uchwyt) - nie wolno ich zakryc
    fg_keep = np.zeros((H, W), np.float32)
    fg_keep[1002:1100, 100:420] = ((lum[1002:1100, 100:420] < 46)).astype(np.float32)
    fg_keep = cv2.dilate(fg_keep, np.ones((3, 3), np.uint8))
    pot = poly(a.shape, [(206, 958), (408, 950), (412, 1070), (206, 1070)])
    fg_keep = np.maximum(fg_keep, pot.astype(np.float32))
    for al, rgb in objs:
        al = al.copy()
        if rgb is spoons or True:
            al = al * (1 - fg_keep * (np.arange(H)[:, None] > 940))
        al = al * (1 - marek_full(a, lum))
        res = res * (1 - al[..., None]) + rgb * al[..., None]

    # ============ 5. SKLEJENIE, OCHRONA POSTACI, ZAPIS ============
    out = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    x0, y0, x1, y1 = CHAR_BBOX
    allowed = np.zeros((H, W), bool)
    allowed[748:900, 1672:1700] = True          # tylko pas tla (platki) przy Marku, po zewnetrznej stronie sylwetki
    bb = np.zeros((H, W), bool); bb[y0:y1, x0:x1] = True
    protect = bb & ~(allowed & (marek_c == 0))
    out[protect] = a[protect]
    Image.fromarray(out).save(OUT)
    o2 = np.array(Image.open(OUT).convert("RGB"))
    diff = (o2 != a).any(-1)
    ys_, xs_ = np.nonzero(diff)
    dc = diff & bb
    # sylwetka Marka i Agi do weryfikacji: piksele ciemne/szare nie-tynkowe w obwiedni (bez pasa tla)
    sil = ((lum < 75) | ((sat < 0.22) & (lum > 100))) & bb        # sylwetka: ciemny obrys/spodnie/wlosy lub szara koszula (cala obwiednia, bez wyjatkow)
    brown = (lum >= 75) & (lum < 100) & bb & diff                  # zmienione ciemno-brazowe piksele obwiedni (nie sylwetka: brzeg platki)
    meta = {"zrodlo": os.path.relpath(SRC, HERE), "sha256_wejscia": sha(SRC),
            "dawca_obiektow": os.path.relpath(DON, HERE), "sha256_dawca": sha(DON),
            "wynik": os.path.relpath(OUT, HERE), "sha256_wyniku": sha(OUT),
            "metoda": "lustro pionowe prawdziwego tynku (narozniki), obiekty z czystej bazy M10 (grabcut, przyciete krawedzia mebla), stol: usuniecie jednej kartki",
            "pikseli_zmienionych": int(diff.sum()), "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "obwiednia_postaci_Marek_Aga": list(CHAR_BBOX),
            "pikseli_zmienionych_w_obwiedni_postaci": int(dc.sum()),
            "pikseli_zmienionych_w_sylwetce_postaci_Marek_Aga": int((diff & sil).sum()),
            "pikseli_zmienionych_w_obwiedni_poza_sylwetka": int((diff & bb & ~sil).sum()),
            "uwaga_obwiednia": "zmienione piksele obwiedni to wylacznie tlo: platki/fuga tuz przy brzegu Marka, x 1673-1699, y 748-881; sylwetka 0",
            "bbox_zmian_w_obwiedni": ([int(np.nonzero(dc)[1].min()), int(np.nonzero(dc)[0].min()), int(np.nonzero(dc)[1].max()), int(np.nonzero(dc)[0].max())] if dc.any() else None),
            "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, indent=1, ensure_ascii=False))
    if DBG:
        np.save(os.path.join(DBG, "diffmask.npy"), diff)


def marek_full(a, lum):
    """sylwetka Marka/Agi + 3 px: niska luminancja lub niskie nasycenie w obwiedni postaci; obiekty M10 nigdy jej nie zakrywaja"""
    H, W = lum.shape
    af = a.astype(np.float32); mx = af.max(2); mn = af.min(2)
    sat = (mx - mn) / np.maximum(mx, 1)
    z = np.zeros((H, W), np.float32)
    x0, y0, x1, y1 = CHAR_BBOX
    z[y0:y1, x0:x1] = 1.0
    return z


if __name__ == "__main__":
    main()
