#!/usr/bin/env python3 -I
"""UJ8-28 START -> lokalny retusz v4 (0 USD, PIL/numpy/cv2, bez API). Baza: v3 (nie nadpisywana).
Cel: panel sciany na lewo od lodowki (x 183-395, y 545-930) - plaski, brunatny, drobne ziarno, szary pas przy rogu.
Metoda: w Lab, tylko w masce panelu (cien lodowki na scianie): ocieplenie b (zolcien tynku), nisko-czestotliwosciowe
plamy jasnosci i ziarno przeniesione z sasiedniej sciany (x 430-760, y 295-390), miekka maska. Kontury (ciemne kreski) nietkniete.
Uzycie: python3 -I retusz_UJ8-28_v4.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ8-28_START_5.5_r6_lokalny_v3.png")
OUT = os.path.join(D, "UJ8-28_START_5.5_r6_lokalny_v4.png")
META = OUT[:-4] + ".meta.json"
CHAR_BBOX = (1255, 480, 1700, 1375)
rng = np.random.default_rng(2829)

def feather(m, s): return np.clip(cv2.GaussianBlur(m.astype(np.float32), (0, 0), s), 0, 1)
def tile_to(p, h, w):
    p = np.concatenate([p, p[:, ::-1]], 1); p = np.concatenate([p, p[::-1]], 0)
    return np.tile(p, (h // p.shape[0] + 1, w // p.shape[1] + 1) + (1,) * (p.ndim - 2))[:h, :w]

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB"))
    H, W = a.shape[:2]
    lab = cv2.cvtColor(a, cv2.COLOR_RGB2LAB).astype(np.float32)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    yy = np.arange(H)[:, None]; xx = np.arange(W)[None, :]
    # maska: panel (cien lodowki) + szary pas przy rogu
    top = 622 - (xx - 233) * (75.0 / 159.0) + 8
    box = (xx >= 196) & (xx < 392) & (yy > 640) & (yy < 928)
    panel = (xx >= 236) & (xx < 392) & (yy > top) & (yy < 928)
    cand = (box | panel) & (L > 68) & (L < 108) & (A < 139) & (B < 150)
    M = cv2.morphologyEx(cand.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    M = cv2.erode(M, np.ones((3, 3), np.uint8)).astype(np.float32)
    m = feather(M, 1.4)
    # tekstura referencyjna: sciana nad lodowka (ziarno + plamy), przeksztalcona do statystyk panelu
    ref = lab[295:390, 430:760, 0]
    grain = ref - cv2.GaussianBlur(ref, (0, 0), 3)
    mott = cv2.GaussianBlur(ref, (0, 0), 3) - cv2.GaussianBlur(ref, (0, 0), 25)
    gt = tile_to(grain, H, W); mt = tile_to(mott, H, W)
    low = cv2.GaussianBlur(rng.standard_normal((H // 30 + 2, W // 30 + 2)).astype(np.float32), (0, 0), 1.2)
    low = cv2.resize(low, (W, H), interpolation=cv2.INTER_CUBIC) * 2.2
    new = lab.copy()
    new[..., 0] = L + gt * 1.0 + mt * 0.7 + low
    t = np.clip((yy - 560) / 370.0, 0, 1).astype(np.float32)
    new[..., 1] = A + 0.8
    new[..., 2] = B + (6.0 - 1.5 * t)                     # wiecej zolci tynku (b: 146 -> ~152)
    out = cv2.cvtColor(np.clip(new, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
    sel = m > 0.002
    final = a.copy()
    blend = a.astype(np.float32) * (1 - m[..., None]) + out * m[..., None]
    final[sel] = np.clip(np.round(blend[sel]), 0, 255).astype(np.uint8)
    Image.fromarray(final).save(OUT, optimize=True)
    chg = np.any(final != a, axis=2)
    ys, xs = np.nonzero(chg)
    outside = int((chg & ~sel).sum())
    cx0, cy0, cx1, cy1 = CHAR_BBOX
    inb = int(chg[cy0:cy1 + 1, cx0:cx1 + 1].sum())
    ys_m, xs_m = np.nonzero(sel)
    meta = {
        "zrodlo": "wyniki/przejecie/UJ8-28_START_5.5_r6_lokalny_v3.png", "sha256_wejscia": sha(SRC),
        "wynik": "wyniki/przejecie/UJ8-28_START_5.5_r6_lokalny_v4.png", "sha256_wyniku": sha(OUT),
        "metoda": "Lab: ocieplenie b, plamy jasnosci i ziarno ze sciany nad lodowka, miekka maska panelu; kontury nietkniete",
        "pikseli_w_masce": int(sel.sum()), "pikseli_zmienionych": int(chg.sum()),
        "bbox_maski": [int(xs_m.min()), int(ys_m.min()), int(xs_m.max()), int(ys_m.max())],
        "bbox_zmian": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
        "pikseli_zmienionych_poza_maska": outside,
        "obwiednia_postaci_Marek_Aga": list(CHAR_BBOX), "pikseli_zmienionych_w_obwiedni_postaci": inb,
        "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, indent=1, ensure_ascii=False))
    assert outside == 0 and inb == 0

main()
