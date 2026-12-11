#!/usr/bin/env python3 -I
"""UJ9-08 START r3_lokalny: Tomek dorysowany lokalnie na bazie UJ9-03 KONIEC r2 (Marta ustawiona poprawnie), 0 USD (PIL/numpy/cv2).
Wycinek Tomka z UJ9-08 START r3 (ta sama kamera co baza; skalowanie i przesuniecie do przejscia przy lewym koncu 3. rzedu), maska = GrabCut (deterministyczny) + przyciecie o pierwszoplanowe biurko z telefonem,
miekka krawedz, korekta jasnosci/koloru na pierscieniu przy sylwetce, delikatny cien kontaktowy na podlodze.
Zrodla nie sa nadpisywane; poza maska roznica = 0 (weryfikowane). Uzycie: python3 -I retusz_UJ9-08.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

BASE = os.path.join(D, "UJ9-03_KONIEC_5.5_r2.png")
DON = os.path.join(D, "UJ9-08_START_5.5_r3.png")
OUT = os.path.join(D, "UJ9-08_START_5.5_r3_lokalny.png")
META = OUT[:-4] + ".meta.json"

BOX = (500, 280, 1000, 1160)   # wycinek Tomka w r3 (x0,y0,x1,y1)
SCALE = 0.92                   # skala Tomka (perspektywa: stopy w bazie ok. y=1050, horyzont ok. y=400 -> ok. 0,92 skali z r3)
FOOT_SRC = (165, 815)          # punkt stop w wycinku (lewy but)
FOOT_DST = (470, 1050)         # docelowy punkt stop w bazie: lewy koniec 3. rzedu, przejscie srodkowe
LEG_SHIFT = (56, -6)           # prawa noga (w r3 zasloniete biurkiem) = klon dolnej czesci lewej nogi, przesuniety
FEATHER = 1.3                  # sigma miekkiej krawedzi [px]
SHADOW = 0.22                  # sila cienia kontaktowego

def tomek_mask(crop):
    cv2.setRNGSeed(0)
    m = np.full(crop.shape[:2], cv2.GC_BGD, np.uint8)
    m[40:830, 100:380] = cv2.GC_PR_BGD
    m[60:810, 125:365] = cv2.GC_PR_FGD
    m[100:140, 215:280] = cv2.GC_FGD; m[200:400, 180:340] = cv2.GC_FGD; m[420:760, 185:260] = cv2.GC_FGD
    m[580:880, 195:500] = cv2.GC_BGD; m[0:60, :] = cv2.GC_BGD
    cv2.grabCut(cv2.cvtColor(crop, cv2.COLOR_RGB2BGR), m, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    mk = ((m == 1) | (m == 3)).astype(np.uint8)
    mk[578:, 192:] = 0          # pierwszoplanowe biurko (naroze) - prawa noga dorabiana nizej
    mk[528:, 238:] = 0          # telefon na biurku
    mk[:215, 325:] = 0          # odprysk jasnego tla przy ramieniu
    n, lab, st, _ = cv2.connectedComponentsWithStats(mk)
    mk = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    return mk

def dorob_noge(crop, mk):
    """Nogi nizej bioder w r3 zaslania biurko (x>=192, y>=578). Dorabiam obie nogi wielokatami wypelnionymi kolorem spodni
    (srednia wiersz po wierszu z widocznej czesci y 540-575, lekko przyciemniana ku dolowi) + prawy but = klon lewego (przesuniety)."""
    crop = crop.copy(); mk = mk.copy()
    vis = (mk > 0)
    # kolor spodni: widoczny fragment tuz nad zaslonieciem
    patch = crop[505:527, 180:290][vis[505:527, 180:290]]
    base_col = np.median(patch, axis=0)
    ext = np.zeros(mk.shape, np.uint8)
    # dwie nogi (wsp. wycinka), wspolna szczelina (szew) wzdluz x ~ 232 -> 222 ku dolowi
    xs_row = np.nonzero(mk[520])[0]; xl, xr = int(xs_row.min()), int(xs_row.max())   # krawedzie spodni na wysokosci konca widocznosci
    xm = (xl + xr) // 2 + 3
    cv2.fillPoly(ext, [np.array([(xl, 480), (xm + 4, 480), (xm - 2, 640), (221, 788), (172, 788), (168, 640)], np.int32)], 1)
    cv2.fillPoly(ext, [np.array([(xm - 4, 480), (xr, 480), (xr - 6, 640), (272, 788), (221, 788), (xm - 8, 640)], np.int32)], 1)
    add = (ext > 0) & (mk == 0)
    ys = np.arange(mk.shape[0])[:, None]
    shade = 1.0 - 0.10 * np.clip((ys - 520) / 270.0, 0, 1)      # lekkie przyciemnienie ku dolowi (podloga)
    fill = np.clip(base_col[None, None, :] * shade[..., None], 0, 255)
    crop[add] = np.broadcast_to(fill, crop.shape)[add].astype(crop.dtype)
    # szew miedzy nogami + rozjasnienie zewnetrznej krawedzi prawej nogi (jak w r3)
    seam = np.zeros(mk.shape, np.float32)
    cv2.line(seam, (xm, 520), (222, 788), 1.0, 3)
    seam = cv2.GaussianBlur(seam, (0, 0), 1.2) * 0.55
    crop = np.where(add[..., None], crop * (1 - seam[..., None]), crop).astype(crop.dtype)
    mk[add] = 1
    # prawy but = klon lewego (y 785-832, x 125-198), przesuniety za lewy
    sh = np.zeros(mk.shape, np.uint8); sh[784:834, 122:200] = 1
    sh = sh & (mk > 0)
    # lewy but istnieje w maskach z GrabCut? jesli nie, mk juz go zawiera (x<192); klonujemy wg jego pikseli
    M = np.float32([[1, 0, 72], [0, 1, -10]])
    h, w = mk.shape
    m2 = cv2.warpAffine(sh, M, (w, h), flags=cv2.INTER_NEAREST); c2 = cv2.warpAffine(crop, M, (w, h))
    add = (m2 > 0) & (mk == 0)
    crop[add] = c2[add]; mk[add] = 1
    # wygladzenie granicy dorobionej czesci
    return crop, mk

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(BASE).convert("RGB")); r3 = np.array(Image.open(DON).convert("RGB"))
    assert a.shape == r3.shape
    H, W = a.shape[:2]
    x0, y0, x1, y1 = BOX
    crop = r3[y0:y1, x0:x1]
    mk = tomek_mask(crop)
    crop, mk = dorob_noge(crop, mk)
    # skala + przesuniecie na plotno bazy: FOOT_SRC (we wspolrzednych wycinka) -> FOOT_DST
    fx, fy = FOOT_SRC
    T = np.float32([[SCALE, 0, FOOT_DST[0] - SCALE * fx], [0, SCALE, FOOT_DST[1] - SCALE * fy]])
    M = cv2.warpAffine(mk.astype(np.float32), T, (W, H), flags=cv2.INTER_LINEAR)
    P = cv2.warpAffine(crop.astype(np.float32), T, (W, H), flags=cv2.INTER_AREA if SCALE < 1 else cv2.INTER_LINEAR)
    M = (M > 0.5).astype(np.float32)
    # miekka krawedz: lekka erozja + rozmycie
    M = cv2.erode(M, np.ones((3, 3), np.uint8))
    Ms = cv2.GaussianBlur(M, (0, 0), FEATHER)
    af = a.astype(np.float32)
    # korekta koloru: pierscien (6-30 px) wokol sylwetki - r3 vs baza, tlo podobne (ta sama sala), tylko mala korekta niskoczestotliwosciowa
    ring = (cv2.dilate(M, np.ones((61, 61), np.uint8)) - cv2.dilate(M, np.ones((13, 13), np.uint8))) > 0
    ring &= (np.arange(H)[:, None] < 1030)
    # dla pierscienia uzywamy r3 przesunietego o (DX,DY)
    # pierscien w r3: ta sama pozycja wzgledem sylwetki - przyblizenie: srednie tla w r3 wokol wycinka (poza maska)
    rc = (cv2.dilate(mk, np.ones((61, 61), np.uint8)) - cv2.dilate(mk, np.ones((13, 13), np.uint8))) > 0
    rc[560:] = False
    r3bg = crop[rc].astype(np.float32)
    ring_a = af[ring]
    gain = (ring_a.mean(0) + 8) / (r3bg.mean(0) + 8)
    gain = 1 + 0.6 * (gain - 1)   # tylko czesciowa korekta, by nie wyplaszczyc postaci
    P = np.clip((P + 8) * gain - 8, 0, 255)
    # cien kontaktowy: elipsa pod stopami (stopy ok. y=1090-1110 w bazie), rozmyty
    sh = np.zeros((H, W), np.float32)
    cv2.ellipse(sh, (FOOT_DST[0] + int(25 * SCALE), FOOT_DST[1] - 6), (int(70 * SCALE), int(14 * SCALE)), 0, 0, 360, 1.0, -1)
    sh = cv2.GaussianBlur(sh, (0, 0), 9) * SHADOW
    base_sh = af * (1 - sh[..., None] * (1 - Ms[..., None]))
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
            "skrypt": "retusz_UJ9-08.py", "wynik": os.path.relpath(OUT, HERE), "sha256_wynik": sha(OUT),
            "droga": "retusz lokalny 0 USD (PIL/numpy/cv2), bez sieci, ECHO-283 wariant A",
            "metoda": "baza UJ9-03 KONIEC r2 (Marta bez zmian) + wycinek Tomka z UJ9-08 START r3 (GrabCut, miekka krawedz sigma 1,3 px, skala 0,92 i przesuniecie do lewego konca 3. rzedu, prawa noga z klonu lewej, czesciowa korekta koloru z pierscienia, cien kontaktowy); bez drzwi",
            "pikseli_zmienionych": int(diff.sum()),
            "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(meta)

if __name__ == "__main__": main()
