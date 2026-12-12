#!/usr/bin/env python3
"""Retusz lokalny 0 USD (ECHO-393) klatek sceny 8: usuniecie zbednego monitora tylem i budynkow w oknach.
Uzycie (z korzenia repo): python3 -I media/E01_sc8/przebudowa/retusz/retusz_poprawa_sc8.py KLATKA [--debug KAT]
Zmiana tylko wewnatrz masek; poza maska piksele identyczne (sprawdzane i zapisane w .meta.json).
Monitor: wypelnienie rownaniem Laplace'a z pikseli sasiednich (osobno nad i pod krawedzia blatu),
krawedz blatu dorysowana, ziarno z otoczenia. Okna: przemapowanie jasnosci budynku na ton listowia
z prawych okien tej samej klatki (bez budynku), z miekka krawedzia horyzontu wewnatrz maski."""
import sys, json, hashlib, os, time
import numpy as np, cv2
from PIL import Image
import scipy.sparse as sp, scipy.sparse.linalg as spl

D = 'media/E01_sc8/przebudowa/'
CFG = {
 'G2': dict(inp=D+'obrazy_A/G2_START_r3.png', out=D+'obrazy_A/G2_START_r3_lokalny_v1.png', mon=True, win=True, win_boxes=[(850, 1700, 390, 566, 412, 18)]),
 'G4': dict(inp=D+'obrazy_A/G4_START_r1.png', out=D+'obrazy_A/G4_START_r1_lokalny_v1.png', mon=True, win=True, win_boxes=[(850, 1700, 390, 566, 412, 18)]),
 'RST': dict(inp=D+'obrazy_B/RST_START_r3.png', out=D+'obrazy_B/RST_START_r3_lokalny_v1.png', mon=True, win=True, win_boxes=[(850, 1700, 390, 566, 412, 18)]),
 'G3': dict(inp=D+'obrazy_A/G3_START_r1.png', out=D+'obrazy_A/G3_START_r1_lokalny_v1.png', mon=False, win=True, win_boxes=[(1030, 1360, 500, 780, 545, 20), (2340, 2560, 400, 780, 440, 22)]),
}
key = sys.argv[1]
cfg = CFG[key]
dbg = sys.argv[sys.argv.index('--debug') + 1] if '--debug' in sys.argv else None
IN, OUT = cfg['inp'], cfg['out']
META = OUT[:-4] + '.meta.json'
if os.path.exists(OUT):
    sys.exit('STOP: wynik juz istnieje (nie nadpisuje): ' + OUT)

def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
a = np.array(Image.open(IN).convert('RGB'))
f = a.astype(np.float32)
H, W = a.shape[:2]
g = cv2.GaussianBlur(f, (0, 0), 1.2)
lum = g.mean(2)
rng = np.random.default_rng(393)

def poly(pts):
    z = np.zeros((H, W), np.uint8); cv2.fillPoly(z, [np.array(pts, np.int32)], 1); return z > 0
def V(pts, ox=440, oy=780, s=2): return [(int(x / s + ox), int(y / s + oy)) for x, y in pts]

def laplace_fill(img, region, known):
    """wypelnia 'region' rownaniem Laplace'a z wartosci 'known' (3 kanaly)."""
    ys, xs = np.where(region)
    y0, y1, x0, x1 = ys.min() - 2, ys.max() + 3, xs.min() - 2, xs.max() + 3
    reg = region[y0:y1, x0:x1]; kn = known[y0:y1, x0:x1]; im = img[y0:y1, x0:x1]
    idx = -np.ones(reg.shape, np.int64); idx[reg] = np.arange(reg.sum())
    n = reg.sum(); rows, cols, vals = [], [], []
    b = np.zeros((n, 3))
    diag = np.zeros(n)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        sy = np.roll(np.roll(np.arange(reg.shape[0]), 0), 0)
        Y, X = np.where(reg)
        Y2, X2 = Y + dy, X + dx
        ok = (Y2 >= 0) & (Y2 < reg.shape[0]) & (X2 >= 0) & (X2 < reg.shape[1])
        i = idx[Y[ok], X[ok]]; Y2o, X2o = Y2[ok], X2[ok]
        inreg = reg[Y2o, X2o]; isk = kn[Y2o, X2o]
        diag[i] += (inreg | isk)
        rr = i[inreg]; cc = idx[Y2o[inreg], X2o[inreg]]
        rows.append(rr); cols.append(cc); vals.append(-np.ones(len(rr)))
        ik = i[isk]
        b[ik] += im[Y2o[isk], X2o[isk]]
    rows.append(np.arange(n)); cols.append(np.arange(n)); vals.append(np.maximum(diag, 1))
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    out = img.copy()
    for c in range(3):
        x = spl.spsolve(A.tocsc(), b[:, c])
        tmp = out[y0:y1, x0:x1, c]; tmp[reg] = x; out[y0:y1, x0:x1, c] = tmp
    return out

def sweep_fill(img, region, known, slope, sigma_perp=5.0):
    """rozciaga kolor z lewego sasiedztwa wzdluz kierunku (1, slope) (slope<0: w gore); smuga rownolegla do rantu."""
    out = img.copy()
    ys, xs = np.where(region)
    x0, x1 = xs.min(), xs.max()
    Hh = img.shape[0]
    filled = ~region   # piksele juz okreslone: spoza regionu (znane i nie)
    for x in range(x0, x1 + 1):
        col = np.where(region[:, x])[0]
        if len(col) == 0: continue
        py = col - slope                      # poprzednik w kolumnie x-1: y_prev = y - slope
        py = np.clip(py, 0, Hh - 1)
        lo = np.floor(py).astype(int); hi = np.minimum(lo + 1, Hh - 1); w = (py - lo)[:, None]
        prev = out[lo, x - 1] * (1 - w) + out[hi, x - 1] * w
        out[col, x] = prev
    # wygladzenie wzdluz poprzek (pion) wewnatrz regionu, tylko z pikseli regionu
    reg = region.astype(np.float32)
    num = cv2.GaussianBlur(out * reg[..., None], (0, 0), sigma_perp)
    den = cv2.GaussianBlur(reg, (0, 0), sigma_perp)[..., None]
    sm = num / np.maximum(den, 1e-3)
    return np.where(region[..., None], sm, out)

res = f.copy()
M_all = np.zeros((H, W), bool)
notes = {}

# ---------------- 1. monitor tylem (G2, G4, R-ST: ten sam kadr) ----------------
if cfg['mon']:
    P = poly(V([(290,208),(604,133),(628,300),(646,450),(650,520),(640,535),(525,542),(330,625),(240,690),(185,668),(110,640),(100,590),(150,575),(215,585),(225,560)]))
    P = cv2.dilate(P.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27))) > 0
    P &= ~poly([(744, 780), (900, 780), (900, 1040), (768, 1040)])   # nie wchodz w ramke prawdziwego monitora
    tan = (lum > 140) & ((g[..., 0] - g[..., 2]) > 25)            # prześwit plamy słońca między nogami: tło, zostaje
    dark = (lum < 112) & P
    M1 = cv2.dilate(dark.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))) > 0
    M1 |= (P & tan & cv2.dilate(M1.astype(np.uint8), np.ones((61, 61), np.uint8)).astype(bool) & (np.arange(W)[None, :] > 560) & (np.arange(W)[None, :] < 745) & (np.arange(H)[:, None] > 960))
    M1 &= P
    M1 = cv2.morphologyEx(M1.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) > 0
    M1 &= P
    # krawedz blatu: prosta przez (555,1025) o nachyleniu -0.245
    xs = np.arange(W)[None, :].repeat(H, 0); ys = np.arange(H)[:, None].repeat(W, 1)
    edge = 1025 - 0.245 * (xs - 555)
    above = ys < edge - 1.5
    below = ys > edge + 4.5
    ring = cv2.dilate(M1.astype(np.uint8), np.ones((41, 41), np.uint8)) > 0
    known_base = ~M1 & ring & (lum > 62) & (xs < 738)
    # prawa strona: nie bierz pikseli prawdziwego monitora (jasnosc ekranu/ramka) jako warunku brzegowego
    realmon = poly([(752, 780), (780, 780), (800, 1040), (752, 1040)]) | poly([(756, 1030), (900, 1030), (900, 1080), (756, 1080)])
    known_base &= ~realmon
    rA = M1 & above; rB = M1 & below; rE = M1 & ~above & ~below
    base = cv2.GaussianBlur(f, (0, 0), 1.0)
    # tlo nad rantem: odbicie lustrzane lewego sasiedztwa wzgledem lewej granicy maski (ciagla tekstura podlogi i rozmytych mebli)
    res = base.copy()
    for y in range(H):
        xr = np.where(rA[y])[0]
        if len(xr) == 0: continue
        xL = xr.min() - 1
        src = np.clip(2 * xL - xr, 0, W - 1)
        res[y, xr] = base[y, src]
    res = np.where(rA[..., None], cv2.GaussianBlur(res, (0, 0), 3.0), res)
    ringB = cv2.dilate(M1.astype(np.uint8), np.ones((61, 61), np.uint8)) > 0
    kB = ~M1 & ringB & (lum > 62) & ~realmon & (xs < 900) & (below | (ys > 1030))
    resL = laplace_fill(f.copy(), rB | rE, kB)
    resS = sweep_fill(base.copy(), rB | rE, None, -0.245, 4.0)
    regB = rB | rE
    xLr = np.full(H, W)
    for y in range(H):
        xx = np.where(regB[y])[0]
        if len(xx): xLr[y] = xx.min()
    wS = np.exp(-np.clip(xs - xLr[:, None], 0, None) / 55.0)[..., None]
    resB = resS * wS + resL * (1 - wS)
    res = np.where((rB | rE)[..., None], resB, res)
    res = np.where(rA[..., None] | rB[..., None] | rE[..., None], res, f)
    # linia krawedzi blatu (jasny rant): kolor z lewej (przed slabem) do prawej (plama slonca)
    cl = f[int(1025 - 0.245 * (535 - 555)) - 3:int(1025 - 0.245 * (535 - 555)) + 3, 520:540].reshape(-1, 3)
    cl = np.median(cl, 0)
    cr = np.median(f[978:984, 737:745].reshape(-1, 3), 0) if True else cl
    t = np.clip((xs - 555) / 200.0, 0, 1)[..., None]
    line_col = cl[None, None, :] * (1 - t) + cr[None, None, :] * t
    # na krawedzi: najpierw interpolacja pionowa miedzy nad i pod
    lw = (np.clip(1 - np.abs(ys - (edge + 1.5)) / 3.4, 0, 1) * M1)[..., None].astype(np.float32)
    res = res * (1 - 0.85 * lw) + line_col * 0.85 * lw
    # ziarno z otoczenia (sasiednia kolumna: odchylenie od rozmycia)
    hf = f - cv2.GaussianBlur(f, (0, 0), 2.0)
    sd = float(np.std(hf[1075:1100, 640:760]))
    noise = rng.normal(0, sd * 0.3, (H, W, 1)).astype(np.float32)
    res = np.where(M1[..., None], res + noise, res)
    M_all |= M1
    notes['monitor'] = dict(maska_px=int(M1.sum()), ziarno_sd=round(sd, 2))

# ---------------- 2. okna: budynek -> listowie ----------------
if cfg['win']:
    # LUT jasnosc -> kolor listowia z prawych okien klatki G2 r3 (bez budynku): ta sama zielen we wszystkich klatkach
    r0 = np.array(Image.open(D + 'obrazy_A/G2_START_r3.png').convert('RGB')).astype(np.float32)
    g0 = cv2.GaussianBlur(r0, (0, 0), 1.2); l0 = g0.mean(2)
    yy, xx = np.mgrid[0:H, 0:W]
    refm = (l0 > 150) & (xx > 1900) & (xx < 2480) & (yy > 430) & (yy < 540) & ((g0[..., 1] - 0.5 * (g0[..., 0] + g0[..., 2])) > 6)
    L = l0[refm]; C = g0[refm]
    bins = np.arange(150, 256, 6); lut = []
    for i in range(len(bins) - 1):
        sel = (L >= bins[i]) & (L < bins[i + 1])
        lut.append(np.median(C[sel], 0) if sel.sum() > 30 else None)
    for i in range(len(lut)):
        if lut[i] is None:
            lut[i] = lut[i - 1] if i and lut[i - 1] is not None else np.array([205, 200, 165.])
    lut = np.array(lut)
    bi = np.clip(((lum - 150) // 6).astype(int), 0, len(lut) - 1)
    leaf = lut[bi]
    nz = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 28)
    nz = nz / (nz.std() + 1e-6)
    leaf = leaf * (1 + 0.035 * nz[..., None])
    hzn = cv2.GaussianBlur(rng.normal(0, 1, (1, W)).astype(np.float32), (0, 0), 40)[0]
    hzn = hzn / (hzn.std() + 1e-6)
    alpha = np.zeros((H, W), np.float32)
    ys = np.arange(H)[:, None].repeat(W, 1)
    for (x_lo, x_hi, y_lo, y_hi, hz0, ramp) in cfg['win_boxes']:
        box = np.zeros((H, W), bool); box[y_lo:y_hi, x_lo:x_hi] = True
        pane = (lum > 178) & box
        pane = cv2.erode(pane.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0
        hz = hz0 + 6 * hzn
        al = np.clip((ys - (hz[None, :] - ramp)) / (2.0 * ramp), 0, 1) * pane
        alpha = np.maximum(alpha, al)
    Mw = alpha > 0.004
    res = res * (1 - alpha[..., None]) + leaf * alpha[..., None]
    M_all |= Mw
    notes['okna'] = dict(maska_px=int(Mw.sum()), pola=cfg['win_boxes'])

out = np.clip(res.round(), 0, 255).astype(np.uint8)
out = np.where(M_all[..., None], out, a)
chg = np.any(out != a, axis=2)
outside = int((chg & ~M_all).sum())
assert outside == 0, outside
Image.fromarray(out).save(OUT)
ys_, xs_ = np.where(M_all)
meta = dict(klatka=key, zadanie='ECHO-393 retusz lokalny: usuniecie zbednego monitora tylem i budynkow w oknach', plik_wejscia=IN, sha256_wejscia=sha(IN),
            plik_wyjscia=OUT, sha256_wyjscia=sha(OUT), skrypt='media/E01_sc8/przebudowa/retusz/retusz_poprawa_sc8.py',
            bbox_maski=[int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())], maska_px=int(M_all.sum()),
            zmienione_px=int(chg.sum()), pikseli_poza_maska_zmienionych=outside, koszt_usd=0.0, szczegoly=notes,
            status_oceny='oczekuje na niezalezna ocene (Evaluator, FC); wlasna ocena operatora nie jest werdyktem')
json.dump(meta, open(META, 'w'), indent=1, ensure_ascii=False)
if dbg:
    os.makedirs(dbg, exist_ok=True)
    cv2.imwrite(dbg + '/maska_%s.png' % key, (M_all * 255).astype(np.uint8))
print(json.dumps(meta, ensure_ascii=False)[:600])
