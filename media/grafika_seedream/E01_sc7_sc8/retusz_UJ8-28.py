#!/usr/bin/env python3 -I
"""UJ8-28 START r6: lokalny retusz 0 USD (PIL/numpy/cv2), wzor: retusz_UJ8-19.py.
1) platki za kuchenka/lodowka (lewa sciana) i szerokie pole platek przy oknie (prawo) -> goly tynk musztardowy
   (inpainting niskoczestotliwosciowy + tekstura tynku z czystego fragmentu sciany); waski pas za zlewem zostaje;
2) zloty pojemnik i kosz na lodowke (wyciete z UJ8-29 START, grabcut, skala 1.07);
3) usuniecie jednej z 4 lu znych kartek (tylna prawa) -> drewno blatu.
Postaci (Marek, Aga) nie sa dotykane (maski ograniczone luminancja/ksztaltem). Zrodla nie sa nadpisywane.
Uzycie: python3 -I retusz_UJ8-28.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ8-28_START_5.5_r6.png")
DON = os.path.join(D, "UJ8-29_START_5.5_r1.png")
OUT = os.path.join(D, "UJ8-28_START_5.5_r6_lokalny.png")
META = OUT[:-4] + ".meta.json"
rng = np.random.default_rng(7)

def poly_mask(shape, pts):
    m = np.zeros(shape[:2], np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 1); return m

def plaster_fill(img, mask, tex_box, soft=3, protect=None):
    """mask uint8 {0,1}. Zwraca obraz z wypelnionym tynkiem + miekka maska float."""
    H, W = mask.shape
    f = img.astype(np.float32)
    # niskie czestotliwosci: inpainting w 1/4 skali, silne rozmycie
    sm = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    mm = cv2.dilate(mask, np.ones((9, 9), np.uint8))
    if protect is not None: mm = np.maximum(mm, cv2.dilate(protect.astype(np.uint8), np.ones((25, 25), np.uint8)))
    mk = cv2.resize(mm, (W // 4, H // 4), interpolation=cv2.INTER_NEAREST)
    inp = cv2.inpaint(sm, mk, 9, cv2.INPAINT_TELEA)
    inp = cv2.GaussianBlur(inp, (0, 0), 3)
    low = cv2.resize(inp, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    # tekstura tynku z czystego fragmentu
    x0, y0, x1, y1 = tex_box
    patch = f[y0:y1, x0:x1]
    hf = patch - cv2.GaussianBlur(patch, (0, 0), 6)
    ph, pw = hf.shape[:2]
    tex = np.tile(hf, (H // ph + 1, W // pw + 1, 1))[:H, :W]
    tex = np.roll(tex, (137, 211), (0, 1))
    fill = np.clip(low + tex * 1.0, 0, 255)
    m = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), soft)
    m = np.maximum(m, mask.astype(np.float32))  # wnetrze = 1
    return fill, np.clip(m, 0, 1)

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB")); d = np.array(Image.open(DON).convert("RGB"))
    H, W = a.shape[:2]
    res = a.astype(np.float32)
    lum = a.astype(np.float32).mean(2)

    # ---- 1a. lewa sciana: platki za kuchenka i lodowka ----
    L = poly_mask(a.shape, [(58, 872), (96, 862), (104, 872), (108, 930), (120, 940), (122, 1000),
                            (412, 921), (412, 812), (236, 810), (232, 812), (200, 822), (120, 849), (60, 866)])
    stove = np.zeros((H, W), np.uint8); stove[:, :125] = (lum[:, :125] < 120)
    L[stove == 1] = 0                                  # nie ruszaj kuchenki
    # ---- 1b. prawa strona: pole platek przy oknie (wak i pas za zlewem zostaje) ----
    R = poly_mask(a.shape, [(1686, 738), (1836, 738), (1836, 868), (1840, 892), (1690, 878)])
    marek = (lum < 90).astype(np.uint8); marek[:, 1900:] = 0; marek[:700] = 0
    R[marek == 1] = 0                                  # nie ruszaj Marka
    for M, tb, pr in ((L, (300, 150, 700, 450), stove), (R, (300, 150, 700, 450), marek)):
        fill, m = plaster_fill(a, M, tb, 2, pr)
        if M is L:   # blok za kuchenka (x>=234): kolor z pasa nad nim (cien naroznika), nie z jasnej sciany
            band = a[776:806, :, :].astype(np.float32).mean(0)
            band = cv2.GaussianBlur(band[None], (0, 0), 25)[0]
            yy = np.clip((np.arange(H) - 810) / 120.0, 0, 1)[:, None, None]
            blk = band[None, :, :] * (1.0 - 0.08 * yy)
            tx2 = fill - cv2.GaussianBlur(fill, (0, 0), 6)
            blk = np.clip(blk + tx2, 0, 255)
            fill[:, 234:] = blk[:, 234:]
        if M is L and False:   # (wylaczone) zwroc kolor musztardowy (cien rogu byl szaro-oliwkowy): chroma z jasnej sciany, jasnosc z wypelnienia
            ref = a[300:450, 300:700].reshape(-1, 3).astype(np.float32).mean(0)
            ln = fill.mean(2, keepdims=True) / ref.mean()
            fill = np.clip(0.35 * fill + 0.65 * (ref[None, None, :] * ln), 0, 255)
        res = res * (1 - m[..., None]) + fill * m[..., None]

    # ocieplenie cienia naroznika (x 234-412): szaro-oliwkowy -> musztardowy, z miekkim przejsciem u gory
    ref = a[300:450, 300:700].reshape(-1, 3).astype(np.float32).mean(0)
    tw = np.zeros((H, W), np.float32)
    tw[690:930, 236:412] = np.clip((np.arange(690, 930) - 690) / 110.0, 0, 1)[:, None]
    tw = cv2.GaussianBlur(tw, (0, 0), 3) * 0.7
    lnum = res.mean(2, keepdims=True)
    warm = np.clip(lnum / ref.mean() * ref[None, None, :], 0, 255)
    res = res * (1 - tw[..., None]) + warm * tw[..., None]

    # kontynuacja naroznika scian (x=232) w dol do blatu - miekka ciemna linia
    ln_ = np.zeros((H, W), np.float32); cv2.line(ln_, (232, 810), (232, 968), 1, 2)
    ln_ = cv2.GaussianBlur(ln_, (0, 0), 0.9) * 0.55
    res = res * (1 - ln_[..., None]) + np.array([60, 45, 30], np.float32) * ln_[..., None]

    # ---- 3. usuniecie tylnej prawej kartki ----
    Pp = poly_mask(a.shape, [(2034, 1121), (2073, 1108), (2160, 1136), (2098, 1153), (2046, 1166), (2024, 1157), (2064, 1150), (2089, 1143)])
    af_ = a.astype(int)
    paperish = ((af_.mean(2) > 170) & ((af_.max(2) - af_.min(2)) < 80)).astype(np.uint8)
    S = cv2.dilate(Pp & paperish, np.ones((7, 7), np.uint8)) & cv2.dilate(Pp, np.ones((5, 5), np.uint8))
    S = cv2.morphologyEx(S, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    dark = ((af_.mean(2) < 175) & (paperish == 0)).astype(np.uint8)
    Sd = cv2.dilate(S, np.ones((9, 9), np.uint8)) | (cv2.dilate(S, np.ones((21, 21), np.uint8)) & dark)   # kontur i cien kartki
    woodpx = ((af_.max(2) - af_.min(2)) > 75) & (af_.mean(2) < 235)
    wm = (woodpx & (Sd == 0)).astype(np.float32)
    wm[:1085] = 0; wm[1215:] = 0; wm[:, :1960] = 0; wm[:, 2230:] = 0
    # odrzuc ciemne piksele (krawedz/cien) - zostaje tylko jasne drewno blatu
    wm[af_.mean(2) < 170] = 0
    num = cv2.GaussianBlur(a.astype(np.float32) * wm[..., None], (0, 0), 14)
    den = cv2.GaussianBlur(wm, (0, 0), 14)[..., None]
    fillw = num / np.maximum(den, 1e-3)
    wd = a[1100:1150, 2180:2270].astype(np.float32); wh = wd - cv2.GaussianBlur(wd, (0, 0), 4)
    fillw += np.tile(wh, (H // 50 + 1, W // 90 + 1, 1))[:H, :W] * 0.7
    mw = cv2.GaussianBlur(Sd.astype(np.float32), (0, 0), 3)
    mw[(1 - cv2.dilate(Sd, np.ones((21, 21), np.uint8))) == 1] = 0
    # nie ruszaj pozostalych kartek
    keep = (paperish & (1 - Sd)).astype(np.uint8); keep[:1090] = 0; keep[1230:] = 0; keep[:, :1900] = 0; keep[:, 2200:] = 0
    mw = mw * (1 - cv2.dilate(keep, np.ones((3, 3), np.uint8)))
    res = res * (1 - mw[..., None]) + fillw * mw[..., None]

    # ---- 2. pojemnik i kosz z UJ8-29 ----
    bgr = cv2.cvtColor(d, cv2.COLOR_RGB2BGR)
    def P(pts): return np.array([[380 + x / 3, 420 + y / 3] for x, y in pts], np.int32)
    # pojemnik
    m = np.full((H, W), cv2.GC_BGD, np.uint8); m[465:540, 405:500] = cv2.GC_PR_BGD
    cv2.fillPoly(m, [P([(108, 235), (318, 235), (318, 335), (108, 335)])], cv2.GC_PR_FGD)
    cv2.fillPoly(m, [P([(97, 190), (328, 190), (328, 240), (97, 240)])], cv2.GC_PR_FGD)
    cv2.fillPoly(m, [P([(190, 160), (240, 160), (240, 190), (190, 190)])], cv2.GC_PR_FGD)
    cv2.fillPoly(m, [P([(130, 250), (300, 250), (300, 320), (130, 320)])], cv2.GC_FGD)
    cv2.grabCut(bgr, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    jar = ((m == 1) | (m == 3)).astype(np.uint8)
    # wypelnij dziury
    jar = cv2.morphologyEx(jar, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    cnts, _ = cv2.findContours(jar, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    jar[:] = 0; cv2.drawContours(jar, cnts, -1, 1, -1)
    # kosz
    m = np.full((H, W), cv2.GC_BGD, np.uint8); m[435:545, 480:665] = cv2.GC_PR_BGD
    cv2.fillPoly(m, [P([(340, 180), (820, 180), (820, 300), (500, 340), (340, 230)])], cv2.GC_PR_FGD)
    cv2.fillPoly(m, [P([(560, 200), (780, 200), (780, 290), (560, 300)])], cv2.GC_FGD)
    hair = (d[..., 0].astype(int) > 185) & (d[..., 1].astype(int) > 165) & (d[..., 2] < 150)
    m[hair] = cv2.GC_BGD
    cv2.grabCut(bgr, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    bas = ((m == 1) | (m == 3)).astype(np.uint8)
    bas[:, :478] = 0
    # dolna lewa czesc kosza zasloniona wlosami: wypelnij syntetyczna plecionka (kafel z prawej-dolnej czesci, odbijany)
    hairz = cv2.dilate(hair.astype(np.uint8), np.ones((5, 5), np.uint8))
    bas = bas * (1 - hairz)
    body = poly_mask(a.shape, [(488, 484), (504, 535), (600, 535), (600, 484)])
    occ = body.copy()
    tile = d[498:524, 598:636].astype(np.float32)
    tl = np.concatenate([np.concatenate([tile, tile[:, ::-1]], 1)] * 3, 1)
    tl = np.concatenate([tl, tl[::-1]] * 2, 0) * 0.82
    tx = np.zeros((H, W, 3), np.float32)
    tx[480:480 + tl.shape[0], 480:480 + tl.shape[1]] = tl[:min(tl.shape[0], H - 480), :min(tl.shape[1], W - 480)]
    dd = d.astype(np.float32); dd[occ == 1] = tx[occ == 1]
    # kontur po lewej krawedzi
    ol = np.zeros((H, W), np.uint8); cv2.line(ol, (488, 486), (504, 535), 1, 3)
    dd[ol == 1] = (70, 40, 25)
    bas = np.maximum(bas, occ); bas = np.maximum(bas, ol)
    bas = cv2.morphologyEx(bas, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    dd = np.clip(dd, 0, 255).astype(np.uint8)
    # usun szary ogonek pojemnika (niskonasycone piksele z prawej strony)
    jar[(d.max(2).astype(int) - d.min(2).astype(int) < 45) & (np.arange(W)[None, :] > 478)] = 0
    jar[:, 487:] = 0
    jar = cv2.morphologyEx(jar, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))

    def paste(obj_mask, bbox_src, scale, dest_bl, name):
        x0, y0, x1, y1 = bbox_src
        rgb = dd[y0:y1, x0:x1]; mk = obj_mask[y0:y1, x0:x1].astype(np.float32)
        w, h = int((x1 - x0) * scale), int((y1 - y0) * scale)
        rgb = cv2.resize(rgb, (w, h), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
        mk = cv2.resize(mk, (w, h), interpolation=cv2.INTER_LINEAR)
        mk = cv2.GaussianBlur(cv2.erode((mk > 0.5).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 0.8)
        # miekki cien kontaktowy
        ox, oy = dest_bl[0], dest_bl[1] - h
        sh = np.zeros((H, W), np.float32)
        cv2.ellipse(sh, (ox + w // 2 + 6, oy + h - 3), (int(w * 0.52), 7), 0, 0, 360, 1, -1)
        sh = cv2.GaussianBlur(sh, (0, 0), 5)
        ys = np.nonzero(obj_mask[y0:y1, x0:x1].any(1))[0]
        cur = res
        cur *= (1 - 0.35 * sh[..., None])
        reg = cur[oy:oy + h, ox:ox + w]
        cur[oy:oy + h, ox:ox + w] = reg * (1 - mk[..., None]) + rgb * mk[..., None]
        return (ox, oy, ox + w, oy + h)
    bj = paste(jar, (405, 465, 500, 540), 1.07, (450, 527), "jar")
    bb = paste(bas, (478, 435, 665, 545), 1.07, (585, 532), "bask")

    out = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    out[(np.abs(out.astype(int) - a.astype(int)).max(2) == 0)] = a[(np.abs(out.astype(int) - a.astype(int)).max(2) == 0)]
    Image.fromarray(out).save(OUT)
    o2 = np.array(Image.open(OUT).convert("RGB"))
    diff = (o2 != a).any(-1)
    ys_, xs_ = np.nonzero(diff)
    meta = {"zrodlo": os.path.relpath(SRC, HERE), "sha256_wejscia": sha(SRC),
            "dawca_obiektow": os.path.relpath(DON, HERE), "sha256_dawca": sha(DON),
            "wynik": os.path.relpath(OUT, HERE), "sha256_wyniku": sha(OUT),
            "metoda": "inpainting+tekstura tynku (platki lewa sciana i pole przy oknie), grabcut pojemnika i kosza z UJ8-29 na lodowke, usuniecie tylnej prawej kartki",
            "pikseli_zmienionych": int(diff.sum()), "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "bbox_pojemnik": list(bj), "bbox_kosz": list(bb), "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(meta)

if __name__ == "__main__": main()
