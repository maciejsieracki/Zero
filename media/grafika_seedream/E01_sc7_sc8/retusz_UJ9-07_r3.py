#!/usr/bin/env python3 -I
"""Retusz lokalny UJ9-07 r3: usuniecie pseudo-napisu z telebimu (0 USD, bez sieci).
Uruchom z korzenia repo: python3 -I media/grafika_seedream/E01_sc7_sc8/retusz_UJ9-07_r3.py [--probe]"""
import sys, json, hashlib
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

D = "media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/"
SRC = D + "UJ9-07_START_5.5_r3.png"
OUT = D + "UJ9-07_START_5.5_r3_lokalny.png"
META = D + "UJ9-07_START_5.5_r3_lokalny.meta.json"
PODGLAD = "media/E01_sc8/PODGLAD_UJ9-07_START_r3_lokalny.png"
BOX = (812, 250, 1034, 322)  # x0,y0,x1,y1 obszar poszukiwania napisu
LINIE = [[(844, 332), (920, 316), (960, 307), (1016, 286), (1048, 272)],  # linia wezlow przy literze d
         [(956, 242), (978, 276), (986, 308), (976, 330), (966, 348)]]    # druga linia przecinajaca napis

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def main(probe=False):
    img = np.asarray(Image.open(SRC).convert("RGB")).astype(np.float64)
    H, W, _ = img.shape
    L = img.mean(2)
    x0, y0, x1, y1 = BOX
    # maska napisu: ciemniejsze niz lokalne tlo
    tlo = ndi.gaussian_filter(L, 14)
    txt = (tlo - L) > 9
    box = np.zeros((H, W), bool); box[y0:y1, x0:x1] = True
    txt &= box
    txt = ndi.binary_opening(txt, iterations=1) | (txt & ndi.binary_dilation(ndi.binary_erosion(txt, iterations=2), iterations=2))
    r = 13
    yy, xx = np.ogrid[-r:r+1, -r:r+1]
    dysk = (xx*xx + yy*yy) <= r*r
    mask = ndi.binary_dilation(txt, structure=dysk)
    mask = ndi.binary_closing(mask, structure=dysk, iterations=2)
    mask = ndi.binary_fill_holes(mask)
    mask = ndi.binary_dilation(mask, iterations=2)
    mask = ndi.gaussian_filter(mask.astype(float), 6) > 0.5   # gladki obrys
    known = ~ndi.binary_dilation(mask, iterations=2)
    ys, xs = np.nonzero(mask)
    bbox = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]

    # tlo: normalizowana konwolucja z pikseli znanych (sasiedztwo)
    kf = known.astype(float)
    def nconv(a, s):
        num = np.stack([ndi.gaussian_filter(a[..., c]*kf, s) for c in range(3)], -1)
        den = ndi.gaussian_filter(kf, s)[..., None]
        return num / np.maximum(den, 1e-6)
    bg = nconv(img, 9)
    R = img - bg                      # reszta (linie, szew, ziarno) na znanych
    R[~known] = 0

    # interpolacja pionowa reszty przez maske (szew paneli telebimu)
    Rv = np.zeros_like(R)
    for x in range(bbox[0]-2, bbox[2]+3):
        col = mask[:, x]
        if not col.any(): continue
        yy_ = np.nonzero(col)[0]; a, b = yy_.min()-4, yy_.max()+4
        # srednia reszta z kilku pikseli nad i pod
        top = R[max(a-4, 0):a, x].mean(0) if a > 0 else 0
        bot = R[b:b+4, x].mean(0)
        for y in range(a+4, b-3):
            t = (y-(a+4))/max(1, (b-3)-(a+4))
            Rv[y, x] = top*(1-t) + bot*t
    # wygladz poziomo reszte pionowa (zeby nie bylo smug kolumnowych poza szwem)
    # szew: pas x 916-938 zachowany ostrzej, reszta wygladzona
    Rv_s = ndi.gaussian_filter(Rv, (0, 3, 0))
    szew = np.zeros(W); szew[912:942] = 1; szew = ndi.gaussian_filter(szew, 3)
    Rv = Rv_s*(1-szew[None, :, None]) + ndi.gaussian_filter(Rv, (0, 0.8, 0))*szew[None, :, None]

    def linia_wzdluz(LIN):
        P = np.array(LIN, float)
        seg = np.diff(P, axis=0); sl = np.hypot(seg[:, 0], seg[:, 1]); cum = np.r_[0, np.cumsum(sl)]
        # najblizszy punkt polilinii dla kazdego piksela maski
        ys_m, xs_m = np.nonzero(mask)
        best_d = np.full(len(xs_m), 1e9); best_t = np.zeros(len(xs_m)); best_s = np.zeros(len(xs_m))
        for i in range(len(seg)):
            a = P[i]; v = seg[i]; l2 = (v**2).sum()
            u = np.clip(((xs_m-a[0])*v[0] + (ys_m-a[1])*v[1]) / l2, 0, 1)
            px = a[0]+u*v[0]; py = a[1]+u*v[1]
            d = np.hypot(xs_m-px, ys_m-py)
            s = np.sign((xs_m-px)*(-v[1]) + (ys_m-py)*v[0]) * d
            m = d < best_d
            best_d[m] = d[m]; best_t[m] = cum[i] + u[m]*sl[i]; best_s[m] = s[m]
        # profil poprzeczny w punkcie t: probkowanie R na znanych pikselach przy krawedziach maski
        def profil(t, smax=22):
            # punkt na polilinii
            i = min(np.searchsorted(cum, t, side="right")-1, len(seg)-1)
            u = (t-cum[i])/sl[i]; p = P[i]+u*seg[i]; n = np.array([-seg[i][1], seg[i][0]])/sl[i]
            out = []
            for s in range(-smax, smax+1):
                q = p + n*s; qx, qy = int(round(q[0])), int(round(q[1]))
                out.append(R[qy, qx] if known[qy, qx] else np.zeros(3))
            return np.array(out), p
        # znajdz t_in/t_out: zakres t pikseli maski bliskich polilinii
        near = best_d < 22
        t_lo, t_hi = best_t[near].min(), best_t[near].max()
        # sondy tuz poza maska: przesun t az punkt osi jest znany
        def znany_t(t, krok):
            while True:
                i = min(np.searchsorted(cum, t, side="right")-1, len(seg)-1)
                u = (t-cum[i])/sl[i]; p = P[i]+u*seg[i]
                if known[int(round(p[1])), int(round(p[0]))] and not mask[int(round(p[1])), int(round(p[0]))]:
                    return t
                t += krok
        ta = znany_t(max(t_lo-0.0, 0.0), -1.0) if False else None
        # prostsze: szukaj od t_lo w dol i od t_hi w gore
        def szukaj(t, krok):
            t = float(np.clip(t, 0, cum[-1]))
            while 0 < t < cum[-1]:
                i = min(np.searchsorted(cum, t, side="right")-1, len(seg)-1)
                u = (t-cum[i])/sl[i]; p = P[i]+u*seg[i]
                if known[int(round(p[1])), int(round(p[0]))]: return t
                t += krok
            return float(np.clip(t, 0, cum[-1]))
        ta = szukaj(t_lo, -1.0) - 2
        tb = szukaj(t_hi, +1.0) + 2
        ta = max(ta, 0.0); tb = min(tb, cum[-1])
        prA, pA = profil(ta); prB, pB = profil(tb)
        Rl = np.zeros_like(R)
        smax = 22
        tt = np.clip((best_t - ta)/max(tb-ta, 1e-6), 0, 1)
        si = np.clip(np.round(best_s).astype(int) + smax, 0, 2*smax)
        val = prA[si]*(1-tt[:, None]) + prB[si]*tt[:, None]
        waga_l = np.exp(-(best_d/12.0)**2)  # tylko w poblizu linii
        Rl[ys_m, xs_m] = val * waga_l[:, None]
        wl = np.zeros((H, W)); wl[ys_m, xs_m] = waga_l

        return Rl, wl
    Rl = np.zeros_like(R); wl = np.zeros((H, W))
    for LIN in LINIE:
        r_, w_ = linia_wzdluz(LIN)
        Rl += r_; wl = np.maximum(wl, w_)

    wyp = bg + Rv*(1-wl[..., None]) + Rl
    # ziarno z otoczenia
    pierscien = ndi.binary_dilation(mask, iterations=28) & ~ndi.binary_dilation(mask, iterations=3)
    hp = img - ndi.gaussian_filter(img, (1.2, 1.2, 0))
    sig = hp[pierscien].std(0)
    rng = np.random.default_rng(907)
    g = ndi.gaussian_filter(rng.standard_normal((H, W)), 0.6); g /= g.std()
    wyp = wyp + g[..., None]*sig[None, None, :]*0.9
    # krawedz miekka tylko wewnatrz maski
    alfa = np.clip(ndi.distance_transform_edt(mask)/6.0, 0, 1)
    alfa = alfa*alfa*(3-2*alfa)
    res = img.copy()
    res[mask] = (img*(1-alfa[..., None]) + wyp*alfa[..., None])[mask]
    res = np.clip(np.round(res), 0, 255).astype(np.uint8)
    orig = np.round(img).astype(np.uint8)
    res[~mask] = orig[~mask]
    zm = np.any(res != orig, axis=2)
    poza = int(zm[~mask].sum())
    print("bbox", bbox, "maska", int(mask.sum()), "zmienione", int(zm.sum()), "poza", poza)
    if probe:
        Image.fromarray(res).save(sys.argv[2]); return
    assert poza == 0
    Image.fromarray(res).save(OUT)
    Image.fromarray(res).resize((1280, 720), Image.LANCZOS).save(PODGLAD)
    json.dump({
        "zadanie": "UJ9-07 r3: usuniecie pseudo-napisu z telebimu (retusz lokalny, 0 USD, bez generacji); ECHO-339: czytelny tekst to osobna warstwa",
        "wejscie": SRC, "wejscie_sha256": sha(SRC),
        "wyjscie": OUT, "wyjscie_sha256": sha(OUT),
        "skrypt": "media/grafika_seedream/E01_sc7_sc8/retusz_UJ9-07_r3.py",
        "bbox_maski_xyxy": bbox, "piksele_maski": int(mask.sum()),
        "piksele_zmienione_razem": int(zm.sum()), "piksele_zmienione_poza_maska": poza,
        "obraz_px": [W, H],
        "metoda": "maska z ciemnych pikseli napisu, rozszerzona o 13 px, gladki obrys; tlo z normalizowanej konwolucji sasiedztwa; odtworzony szew paneli (interpolacja pionowa reszty) i linia wezlow sieci przy literze d (interpolacja wzdluz polilinii); ziarno z otoczenia; krawedz miekka tylko wewnatrz maski; bez rozmywania calej lacki; Marta i reszta kadru bez zmian",
        "koszt_usd": 0}, open(META, "w"), indent=2, ensure_ascii=False)

if __name__ == "__main__":
    main(probe="--probe" in sys.argv)
