#!/usr/bin/env python3 -I
"""UJ9-08 START r3_lokalny_v2: Tomek dorysowany lokalnie na bazie UJ9-03 KONIEC r2 (Marta bez zmian), 0 USD (PIL/numpy/cv2), bez sieci.
Dawca: UJ9-08 START r2 - Tomek w calosci (obie nogi i buty na podlodze przejscia, glowa i wzrok w prawo), bez klonowania i bez dorysowywania ksztaltow.
Maska: GrabCut (deterministyczny) + recznie wyciete tlo (aureola przy glowie, krawedz cudzego biurka przy prawej nogawce), miekka krawedz,
lagodna korekta kolorystyki, miekki cien kontaktowy zgodny ze swiatlem z okien po prawej (cien pada w lewo-do przodu).
Zrodla nie sa nadpisywane. Uzycie: python3 -I retusz_UJ9-08_v2.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

BASE = os.path.join(D, "UJ9-03_KONIEC_5.5_r2.png")
DON = os.path.join(D, "UJ9-08_START_5.5_r2.png")
OUT = os.path.join(D, "UJ9-08_START_5.5_r3_lokalny_v2.png")
META = OUT[:-4] + ".meta.json"

BOX = (440, 580, 700, 1250)    # wycinek Tomka w dawcy (x0,y0,x1,y1)
SCALE = 1.06                   # perspektywa: stopy y~1055, Marta stopy y~1420 -> ok. 0,62 jej wzrostu
FOOT_SRC = (130, 611)          # punkt miedzy butami w wycinku (srodek, podeszwa)
FOOT_DST = (570, 1052)         # lewy koniec 3. rzedu, przejscie przy biurku
FEATHER = 1.0
SHADOW = 0.40

def tomek_mask(crop):
    cv2.setRNGSeed(0)
    m = np.full(crop.shape[:2], cv2.GC_BGD, np.uint8)
    m[15:640, 40:215] = cv2.GC_PR_BGD
    m[30:630, 55:195] = cv2.GC_PR_FGD
    cv2.fillPoly(m, [np.array([(100, 40), (170, 40), (175, 130), (160, 170), (95, 170), (85, 100)])], cv2.GC_FGD)
    cv2.fillPoly(m, [np.array([(80, 180), (170, 180), (170, 290), (90, 290)])], cv2.GC_FGD)
    cv2.fillPoly(m, [np.array([(88, 300), (170, 300), (165, 520), (130, 580), (100, 520)])], cv2.GC_FGD)
    cv2.fillPoly(m, [np.array([(90, 600), (180, 600), (175, 625), (90, 630)])], cv2.GC_FGD)
    cv2.grabCut(cv2.cvtColor(crop, cv2.COLOR_RGB2BGR), m, None, np.zeros((1, 65)), np.zeros((1, 65)), 10, cv2.GC_INIT_WITH_MASK)
    mk = ((m == 1) | (m == 3)).astype(np.uint8)
    # aureola jasnego tla przy glowie/szyi (niskie nasycenie, jasne) - tylko nad kolnierzem
    hsv = cv2.cvtColor(crop, cv2.COLOR_RGB2HSV)
    halo = (hsv[..., 1] < 55) & (hsv[..., 2] > 150)
    halo[330:] = False
    halo[125:, :164] = False     # nie ruszamy kolnierza, rekawa i koszuli; nizej tylko prawa krawedz
    halo[118:152, 150:164] = (hsv[118:152, 150:164, 1] < 70) & (hsv[118:152, 150:164, 2] > 140)   # biala drzazga tla przy kolnierzu
    halo[140:330, 164:] = (hsv[140:330, 164:, 1] < 60) & (hsv[140:330, 164:, 2] > 150)   # jasny pas tla przy prawej krawedzi koszuli
    mk[halo] = 0
    mk[140:330] = cv2.morphologyEx(mk[140:330], cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    # krawedz cudzego biurka przy prawej nogawce: klin na prawo od linii (167,363)->(140,560)
    yy, xx = np.mgrid[0:mk.shape[0], 0:mk.shape[1]]
    lim = 167 + (yy - 363) * (140 - 167) / (560 - 363.0)
    cut = (yy >= 363) & (yy <= 600) & (xx > lim + 1)
    mk[cut] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(mk)
    mk = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    return mk

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(BASE).convert("RGB")); r2 = np.array(Image.open(DON).convert("RGB"))
    assert a.shape == r2.shape
    H, W = a.shape[:2]
    x0, y0, x1, y1 = BOX
    crop = r2[y0:y1, x0:x1]
    mk = tomek_mask(crop)
    fx, fy = FOOT_SRC
    T = np.float32([[SCALE, 0, FOOT_DST[0] - SCALE * fx], [0, SCALE, FOOT_DST[1] - SCALE * fy]])
    M = cv2.warpAffine(mk.astype(np.float32), T, (W, H), flags=cv2.INTER_LINEAR)
    P = cv2.warpAffine(crop.astype(np.float32), T, (W, H), flags=cv2.INTER_LANCZOS4)
    M = (M > 0.5).astype(np.float32)
    M = cv2.erode(M, np.ones((3, 3), np.uint8))          # zjada pikselowa obwodke tla
    Ms = cv2.GaussianBlur(M, (0, 0), FEATHER)
    af = a.astype(np.float32)
    # lagodna korekta kolorystyki: pierscien tla wokol sylwetki w bazie vs. w dawcy (30%)
    ringb = (cv2.dilate(M, np.ones((61, 61), np.uint8)) - cv2.dilate(M, np.ones((13, 13), np.uint8))) > 0
    ringb[1080:] = False
    rd = (cv2.dilate(mk, np.ones((61, 61), np.uint8)) - cv2.dilate(mk, np.ones((13, 13), np.uint8))) > 0
    gain = (af[ringb].mean(0) + 8) / (crop[rd].astype(np.float32).mean(0) + 8)
    gain = 1 + 0.3 * (gain - 1)
    P = np.clip((P + 8) * gain - 8, 0, 255)
    # cien kontaktowy: swiatlo z okien z prawej -> cien miekko w lewo i do przodu; twardszy rdzen tuz pod podeszwami
    fxd, fyd = FOOT_DST
    sh = np.zeros((H, W), np.float32)
    cv2.ellipse(sh, (fxd - int(30 * SCALE), fyd + 2), (int(105 * SCALE), int(16 * SCALE)), -4, 0, 360, 0.7, -1)
    sh = cv2.GaussianBlur(sh, (0, 0), 8)
    core = np.zeros((H, W), np.float32)
    cv2.ellipse(core, (fxd - 4, fyd + 1), (int(62 * SCALE), int(7 * SCALE)), 0, 0, 360, 1.0, -1)
    core = cv2.GaussianBlur(core, (0, 0), 3.5)
    sh = np.clip(sh + 0.6 * core, 0, 1) * SHADOW * 2.2
    sh = np.clip(sh, 0, 0.55)
    base_sh = af * (1 - sh[..., None])
    res = base_sh * (1 - Ms[..., None]) + P * Ms[..., None]
    res = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    reg = (Ms > 0) | (sh > 0.003)
    res[~reg] = a[~reg]
    Image.fromarray(res).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1)
    ys_, xs_ = np.nonzero(diff)
    meta = {"zrodlo": os.path.relpath(BASE, HERE), "sha256_zrodlo": sha(BASE),
            "dawca_tomka": os.path.relpath(DON, HERE), "sha256_dawca": sha(DON),
            "skrypt": "retusz_UJ9-08_v2.py", "wynik": os.path.relpath(OUT, HERE), "sha256_wynik": sha(OUT),
            "droga": "retusz lokalny 0 USD (PIL/numpy/cv2), bez sieci, ECHO-283 wariant A, wersja v2",
            "metoda": "baza UJ9-03 KONIEC r2 (Marta bez zmian) + Tomek w calosci z UJ9-08 START r2 (obie nogi i buty z dawcy, bez klonowania; GrabCut + reczne wyciecie tla, miekka krawedz sigma 1,0 px, skala 1,06, stopy w przejsciu przy lewym koncu 3. rzedu, lagodna korekta koloru, miekki cien kontaktowy); wzrok w prawo ku Marcie z dawcy; bez drzwi",
            "pikseli_zmienionych": int(diff.sum()),
            "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(meta)

if __name__ == "__main__": main()
