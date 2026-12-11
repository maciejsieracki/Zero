#!/usr/bin/env python3 -I
"""UJ8-12 START v6 lokalny (0 USD, PIL/numpy/cv2) na bazie v5 (v5 NIE jest nadpisywany).
Jedna wada = jedna maska: pozostalosc kabla lampy (pomaranczowy, postrzepiony 'robak' na blacie na prawo od podstawy lampy).
Kabel wycinany w calosci; w to miejsce kolor blatu interpolowany poziomo wiersz po wierszu z czystych kolumn po obu stronach.
Chronione (0 zmian): wszystko poza maska, w tym podstawa lampy (y<=583 oraz jej dolny brzeg), stos kartek, Vera, tablica.
Uzycie: python3 -I retusz_UJ8-12_v6.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
D = os.path.join(HERE, "wyniki/przejecie")
SRC = os.path.join(D, "UJ8-12_START_v5_lokalny.png")
OUT = os.path.join(D, "UJ8-12_START_v6_lokalny.png")
MASK = os.path.join(D, "UJ8-12_START_v6_lokalny_maska.png")
META = os.path.join(D, "UJ8-12_START_v6_lokalny.meta.json")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

BOX = (1133, 584, 1193, 601)       # x0,y0,x1,y1 wlacznie: obszar poszukiwania kabla (pod podstawa lampy)
BOX_UPPER = [(1167, 572, 1193, 580), (1161, 581, 1193, 583)]  # pasy przy podstawie, tylko na prawo od niej
LREF = (1124, 1130)                # kolumny odniesienia po lewej (czysty blat)
RREF = (1196, 1202)                # kolumny odniesienia po prawej

def main():
    for p in (OUT, MASK, META):
        if os.path.exists(p): raise SystemExit("wyjscie istnieje - nie nadpisuje: " + p)
    a = np.array(Image.open(SRC).convert("RGB")); H, W = a.shape[:2]
    af = a.astype(np.float32); lum = af.mean(2)
    blat = 166.0                      # luminancja czystego blatu (mediana 160-172)
    m = np.zeros((H, W), bool)
    x0, y0, x1, y1 = BOX
    m[y0:y1 + 1, x0:x1 + 1] = np.abs(lum[y0:y1 + 1, x0:x1 + 1] - blat) > 14
    m[:, :] &= True
    # waski pas pod brzegiem podstawy: tylko ciemne/pomaranczowe piksele kabla na prawo od x=1150, nie sama podstawa
    for ux0, uy0, ux1, uy1 in BOX_UPPER:
        sl = (slice(uy0, uy1 + 1), slice(ux0, ux1 + 1))
        m[sl] = (np.abs(lum[sl] - blat) > 14)
    mu8 = m.astype(np.uint8)
    mu8 = cv2.dilate(mu8, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    # nie dotykamy podstawy lampy: piksele podstawy to ciemne (lum<75) powyzej y=583
    keep = np.zeros_like(m); keep[584:, :] = True
    for ux0, uy0, ux1, uy1 in BOX_UPPER: keep[uy0:uy1 + 1, ux0:ux1 + 1] = True
    mu8[~keep] = 0
    m2 = mu8 > 0
    res = af.copy()
    ys, xs = np.nonzero(m2)
    for y in np.unique(ys):
        l = af[y, LREF[0]:LREF[1] + 1].mean(0); r = af[y, RREF[0]:RREF[1] + 1].mean(0)
        if y < 584: l = r.copy()   # powyzej y=584 lewa strona to podstawa lampy: odniesienie tylko z prawej strony
        row = m2[y]
        xr = np.nonzero(row)[0]
        t = (xr - LREF[1]) / float(RREF[0] - LREF[1])
        res[y, xr] = l[None, :] * (1 - t[:, None]) + r[None, :] * t[:, None]
    rng = np.random.RandomState(7)
    res[m2] += rng.randn(int(m2.sum()), 1).astype(np.float32) * 0.8
    # miekkie krawedzie wypelnienia (wtapianie w blat)
    w = cv2.GaussianBlur(m2.astype(np.float32), (0, 0), 0.9)
    w = np.where(m2, 1.0, np.clip(w * 1.2, 0, 1) * 0.0)
    out = np.clip(np.rint(af * (1 - w[..., None]) + res * w[..., None]), 0, 255).astype(np.uint8)
    Image.fromarray(out).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB")); diff = (b != a).any(-1)
    Image.fromarray((diff * 255).astype(np.uint8)).save(MASK)
    yy, xx = np.nonzero(diff)
    meta = {"wejscie_v5": os.path.relpath(SRC, ROOT), "sha256_wejscia_v5": sha(SRC),
            "skrypt": os.path.relpath(os.path.abspath(__file__), ROOT), "sha256_skryptu": sha(os.path.abspath(__file__)),
            "wynik": os.path.relpath(OUT, ROOT), "sha256_wynik": sha(OUT),
            "maska_zmian_vs_v5": os.path.relpath(MASK, ROOT), "sha256_maski": sha(MASK),
            "wada": "pozostalosc kabla lampy na blacie (pomaranczowy postrzepiony ksztalt)",
            "pikseli_maski": int(m2.sum()), "pikseli_zmienionych_vs_v5": int(diff.sum()),
            "bbox_zmian": [int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())],
            "zmian_poza_maska": int((diff & ~m2).sum()),
            "zmian_w_Verze_x_lt_762": int(diff[:, :762].sum()),
            "droga": "edycja lokalna 0 USD (PIL/numpy/cv2), bez sieci", "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, indent=1, ensure_ascii=False))

if __name__ == "__main__":
    main()
