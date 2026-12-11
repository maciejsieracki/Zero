#!/usr/bin/env python3 -I
"""UJ8-28 START r6 -> lokalny retusz v3 (0 USD, PIL/numpy/cv2, bez API). Baza: v2 (nie nadpisywana).
Trzy lokalne poprawki z EVAL v2:
 1. miska na polce (x 170-264, y 434-490): zamalowana fakturą ściany z pasa nad nią (przesunięcie pionowe, korekta niskich częstotliwości);
 2. tynk przy firance (x 1728-1835, y 560-882): wyrównanie nasycenia (kanały a/b w Lab) do sąsiedniej ściany, rozmycie ukośnych smug
    chromatycznych, ziarno z lewej ściany, miękka maska;
 3. narożnik za lodówką (panel x 233-388, y ~545-926): ocieplenie do musztardy, gradient pionowy, ziarno ze ściany.
Marek i Aga: żadna maska nie wchodzi w obwiednię postaci; diff względem v2 weryfikowany. Wyjście istnieje -> błąd.
Użycie: python3 -I retusz_UJ8-28_v3.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ8-28_START_5.5_r6_lokalny_v2.png")
OUT = os.path.join(D, "UJ8-28_START_5.5_r6_lokalny_v3.png")
META = OUT[:-4] + ".meta.json"
CHAR_BBOX = (1255, 480, 1700, 1375)
rng = np.random.default_rng(2828)

def feather(m, s): return np.clip(cv2.GaussianBlur(m.astype(np.float32), (0, 0), s), 0, 1)
def hp(ch, s): return ch - cv2.GaussianBlur(ch, (0, 0), s)
def tile_to(p, h, w):
    p = np.concatenate([p, p[:, ::-1]], 1); p = np.concatenate([p, p[::-1]], 0)
    return np.tile(p, (h // p.shape[0] + 1, w // p.shape[1] + 1) + (1,) * (p.ndim - 2))[:h, :w]

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB"))
    H, W = a.shape[:2]
    res = a.astype(np.float32)

    # ===== 1. MISKA =====
    x0, x1, y0, y1 = 170, 265, 434, 490
    M = np.zeros((H, W), np.float32); M[y0:y1, x0:x1] = 1
    yg0 = np.arange(H)[:, None]; xg0 = np.arange(W)[None, :]
    M[yg0 > 467 + (xg0 - 167) * 0.507 - 4] = 0          # nie wchodzimy w polke (skosny brzeg gorny)
    af = a.astype(np.float32)
    sh = 56
    fill = af.copy(); fill[y0:y1, x0:x1] = af[y0 - sh:y1 - sh, x0:x1]
    ring = (cv2.dilate(M, np.ones((15, 15), np.uint8)) - M)
    ring[yg0 > 467 + (xg0 - 167) * 0.507 - 4] = 0
    diff = (af - fill) * ring[..., None]
    num = cv2.GaussianBlur(diff, (0, 0), 12); den = cv2.GaussianBlur(ring, (0, 0), 12)[..., None]
    fill = fill + num / np.maximum(den, 1e-3)
    mf = feather(M, 2.5)
    res = res * (1 - mf[..., None]) + fill * mf[..., None]

    # ===== wspolne: Lab =====
    def to_lab(img): return cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    def to_rgb(lab): return cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
    lab = to_lab(res)
    # ziarno ze sciany lewej przy oknie (x 1650-1722, y 300-560) i ze sciany nad lodowka (x 430-760, y 295-390)
    g1 = np.stack([hp(lab[300:560, 1650:1722, c], 3) for c in range(3)], -1)
    g2 = np.stack([hp(lab[295:390, 430:760, c], 3) for c in range(3)], -1)

    # ===== 2. TYNK PRZY FIRANKA =====
    xa, xb, ya, yb = 1728, 1836, 560, 882
    M2 = np.zeros((H, W), np.float32); M2[ya:yb, xa:xb] = 1
    M2 = feather(M2, 1.0)
    ramp = np.zeros((H, W), np.float32)               # miekkie wejscie od gory i od strony zaslony
    yy = np.arange(H)[:, None]; xx = np.arange(W)[None, :]
    ramp = np.clip((yy - 560) / 110.0, 0, 1) * np.clip((1836 - xx) / 10.0, 0, 1) * np.clip((882 - yy) / 4.0, 0, 1)
    m2 = (M2 * ramp).astype(np.float32); m2[:, :xa] = 0
    new = lab.copy()
    for c, tgt in ((1, 137.0), (2, 158.0)):
        low = cv2.GaussianBlur(lab[..., c], (0, 0), 7)          # usuniecie ukosnych smug chromatycznych
        new[..., c] = np.minimum(low, tgt)                      # tylko obnizenie nasycenia do celu
    new[..., 0] = cv2.GaussianBlur(lab[..., 0], (0, 0), 1.6)
    gt = tile_to(g1, H, W)
    new += gt * 0.9
    lab = lab * (1 - m2[..., None]) + new * m2[..., None]

    # ===== 3. NAROZNIK ZA LODOWKA =====
    xa, xb, ya, yb = 233, 389, 540, 927
    L0 = lab[..., 0]; a0 = lab[..., 1]
    box = np.zeros((H, W), bool); box[ya:yb, xa:xb] = True
    # gorna krawedz: skosna granica swiatla (233,~622) -> (392,~547), minus 3 px
    top = 622 - (xx - 233) * (75.0 / 159.0) + 3
    cand = box & (yy > top) & (L0 < 86) & (a0 < 137)
    M3 = cv2.morphologyEx(cand.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    M3 = cv2.morphologyEx(M3, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(np.float32)
    m3 = feather(M3, 1.6)
    new = lab.copy()
    t = np.clip((yy - 560) / 360.0, 0, 1).astype(np.float32)
    gain = 1.30 - 0.18 * t                                   # jasniej przy skosie swiatla, ciemniej u dolu
    low = cv2.GaussianBlur(rng.standard_normal((H // 40 + 2, W // 40 + 2)).astype(np.float32), (0, 0), 1.0)
    low = cv2.resize(low, (W, H), interpolation=cv2.INTER_CUBIC) * 0.05
    new[..., 0] = lab[..., 0] * (gain + low)
    new[..., 1] = 138.0 + (lab[..., 1] - 133.0) * 0.3 + 1.0 * t
    new[..., 2] = 148.0 + (lab[..., 2] - 140.0) * 0.3 - 2.0 * t
    new += tile_to(g2, H, W) * 1.1
    lab = lab * (1 - m3[..., None]) + new * m3[..., None]

    out = to_rgb(lab)
    # tylko maskowane obszary: poza nimi zachowaj dokladnie piksele v2 (brak dryfu konwersji Lab)
    mb = mf > 0.002                                        # miska: RGB (bez konwersji Lab)
    sel = (m2 > 0.002) | (m3 > 0.002)
    final = a.copy()
    final[sel] = np.clip(np.round(out[sel]), 0, 255).astype(np.uint8)
    final[mb & ~sel] = np.clip(np.round(res[mb & ~sel]), 0, 255).astype(np.uint8)

    Image.fromarray(final).save(OUT, optimize=True)
    chg = np.any(final != a, axis=2)
    ys, xs = np.nonzero(chg)
    cx0, cy0, cx1, cy1 = CHAR_BBOX
    inb = int(chg[cy0:cy1 + 1, cx0:cx1 + 1].sum())
    meta = {
        "zrodlo": "wyniki/przejecie/UJ8-28_START_5.5_r6_lokalny_v2.png",
        "sha256_wejscia": sha(SRC), "wynik": "wyniki/przejecie/UJ8-28_START_5.5_r6_lokalny_v3.png",
        "sha256_wyniku": sha(OUT),
        "metoda": "miska: zamalowanie fakturą ściany z pasa nad nią; tynk przy firance: wyrównanie nasycenia Lab + ziarno; narożnik za lodówką: ocieplenie, gradient, ziarno",
        "pikseli_zmienionych_wzgledem_v2": int(chg.sum()),
        "bbox_zmian": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
        "obszary_zmian_bbox": {"miska": [170, 434, 265, 490], "tynk_firanka": [1728, 560, 1836, 882], "naroznik_lodowka": [233, 540, 389, 927]},
        "obwiednia_postaci_Marek_Aga": list(CHAR_BBOX), "pikseli_zmienionych_w_obwiedni_postaci": inb,
        "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, indent=1, ensure_ascii=False))
    assert inb == 0

main()
