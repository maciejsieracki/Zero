#!/usr/bin/env python3 -I
"""UJ9-09 START r1_lokalny_v2 (0 USD, PIL/numpy/cv2, bez sieci). Baza: UJ9-09_START_5.5_r1_lokalny.png (nie nadpisywana).
(1) Jasny prostokat za roslina (x ok. 203-262, y ok. 335-560): odjecie skladnika 'panel' (projekcja piksela na kierunek
    sciana->panel, wygladzona), zamiast zastepowania obiektow: roslina, doniczka i szafka zostaja, ich brzegi sa odmieszane.
    Sciana docelowa = interpolacja pozioma koloru lewego i prawego sasiedztwa (x 186-194 / 266-272) w kazdym wierszu.
(2) Usta Tomka: otwor (zeby + ciemna czerwien) wypelniony pionowa interpolacja skory (gorna i dolna warga) + cienka
    ciemna linia zamknietych ust od kata ust do prawego konca; kontur twarzy (x>=849) nietkniety.
    Dawca z innej klatki nie uzyty: Tomek w UJ9-08/UJ9-11-12 jest za maly (kilkadziesiat px), brak uzytecznej gestosci.
Wszystko pod maska (poza nia piksele = baza). Uzycie: python3 -I retusz_UJ9-09_v2.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ9-09_START_5.5_r1_lokalny.png")
OUT = os.path.join(D, "UJ9-09_START_5.5_r1_lokalny_v2.png")
META = OUT[:-4] + ".meta.json"

def panel(af):
    H, W = af.shape[:2]
    X0, X1, Y0, Y1 = 190, 280, 320, 580
    sub = af[Y0:Y1, X0:X1]
    xs = np.arange(X0, X1, dtype=np.float32)
    ys = np.arange(Y0, Y1)
    L = af[Y0:Y1, 186:195].mean(1); R = af[Y0:Y1, 266:273].mean(1)
    L = cv2.GaussianBlur(L[:, None, :], (0, 0), 6)[:, 0, :]; R = cv2.GaussianBlur(R[:, None, :], (0, 0), 6)[:, 0, :]
    t = np.clip((xs - 196) / (268 - 196), 0, 1)
    wall = L[:, None, :] * (1 - t[None, :, None]) + R[:, None, :] * t[None, :, None]
    # panel: mediana wiersza po x 214-240, bez pikseli obiektow (ciemne/zielone) -> odrzucone przez prog jasnosci wzgl. sciany
    P = np.zeros((len(ys), 3), np.float32)
    for i, y in enumerate(ys):
        seg = af[y, 214:241]
        wseg = wall[i, 214 - X0:241 - X0]
        ok = (seg.sum(1) > wseg.sum(1) - 6)
        P[i] = np.median(seg[ok], 0) if ok.sum() > 6 else wall[i, 30]
    P = cv2.GaussianBlur(P[:, None, :], (0, 0), 10)[:, 0, :]
    d = P[:, None, :] - wall
    d = d * 1.0
    dd = (d * d).sum(-1) + 1e-3
    sm = cv2.GaussianBlur(sub, (0, 0), 1.6)
    w = ((sm - wall) * d).sum(-1) / dd
    proj = wall + np.clip(w, 0, 1.3)[..., None] * d
    resid = np.abs(sm - proj).sum(-1)
    w = np.clip(w, 0, 1.15)
    w[resid > 30] = 0
    w[(d * d).sum(-1) < 16] = 0          # tam gdzie panel prawie nie rozni sie od sciany
    # obszar: pas x 203-262, y 335-560, miekkie brzegi
    m = np.zeros(sub.shape[:2], np.float32)
    cv2.rectangle(m, (198 - X0, 336 - Y0), (266 - X0, 560 - Y0), 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), 3)
    w = cv2.GaussianBlur(w, (0, 0), 1.5) * m
    out = af.copy()
    new = sub - w[..., None] * d
    # ciemny pionowy pas (prawa ramka panelu, x 246-266, y 336-470): bezposrednie wyrownanie do sciany, tylko gdzie roznica mala
    mr = np.zeros(sub.shape[:2], np.float32)
    cv2.rectangle(mr, (247 - X0, 338 - Y0), (265 - X0, 468 - Y0), 1.0, -1)
    mr = cv2.GaussianBlur(mr, (0, 0), 3)
    ok = (np.abs(sm - wall).sum(-1) < 45).astype(np.float32)
    mr *= cv2.GaussianBlur(ok, (0, 0), 1.5)
    new = new + mr[..., None] * (wall - cv2.GaussianBlur(new, (0, 0), 1.6))
    out[Y0:Y1, X0:X1] = new
    return out

def usta(af, base):
    out = af.copy()
    X0, X1, Y0, Y1 = 797, 861, 530, 560
    sub = base[Y0:Y1, X0:X1]
    lum = sub.mean(-1)
    # otwor: ciemne wnetrze lub jasne zeby, w boxie ust, lewo od konturu twarzy (x<=850)
    skin = np.median(base[534:537, 810:840].reshape(-1, 3), 0)
    sat = sub.max(-1) - sub.min(-1)
    hole = (lum < skin.mean() * 0.72) | ((lum > skin.mean() * 1.1) & (sat < 70))
    hole[:, 849 - X0:] = False
    hole[:6, :] = False
    hole[22:, :] = False
    hole = cv2.dilate(hole.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    hole[:, 849 - X0:] = False
    n, lab = cv2.connectedComponents(hole.astype(np.uint8))
    # tylko skladowa zawierajaca kat ust (802,541)
    keep = lab == lab[541 - Y0, 803 - X0]
    assert lab[541 - Y0, 803 - X0] > 0
    hole = keep
    # wypelnienie: kolumnami, interpolacja pionowa miedzy skora nad i pod otworem
    fill = cv2.inpaint(np.clip(sub, 0, 255).astype(np.uint8), hole.astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA).astype(np.float32)
    fill = cv2.GaussianBlur(fill, (0, 0), 0.8)
    # linia zamknietych ust: od kata (802,541) do (848,543.5), polowa grubosci ~0.9 px
    line = np.zeros(sub.shape[:2], np.float32)
    ys_, xs_ = np.nonzero(hole)
    x_end = xs_.max() + X0
    p0 = np.array([802.0, 540.8]); p1 = np.array([min(x_end, 848) + 0.0, 543.4])
    S = 8
    big = np.zeros((sub.shape[0] * S, sub.shape[1] * S), np.uint8)
    pt = lambda p: (int((p[0] - X0) * S), int((p[1] - Y0) * S))
    cv2.line(big, pt(p0), pt(p1), 255, int(1.7 * S))
    line = cv2.resize(big, (sub.shape[1], sub.shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    # zwezenie ku koncom: waga maleje na koncach
    xx = np.arange(sub.shape[1]) + X0
    taper = np.clip(np.minimum((xx - 802) / 8.0, (p1[0] - xx) / 10.0), 0.25, 1.0)
    line *= taper[None, :]
    linec = np.array([105, 48, 40], np.float32)
    fill = fill * (1 - 0.85 * line[..., None]) + linec * 0.85 * line[..., None]
    # pasek lekko ciemniejszej dolnej wargi tuz pod linia (cien), bardzo delikatny
    msk = cv2.dilate(hole.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32)
    msk = cv2.GaussianBlur(msk, (0, 0), 0.9); msk = np.maximum(msk, line)
    msk[:, 849 - X0:] = 0
    out[Y0:Y1, X0:X1] = sub * (1 - msk[..., None]) + fill * msk[..., None]
    return out, hole

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB")); af = a.astype(np.float32)
    p = panel(af)
    res, hole = usta(p, af) if False else usta(af.copy(), af)
    # polacz: panel (z p) + usta (z res); obszary rozlaczne
    final = p.copy()
    final[525:565, 795:865] = res[525:565, 795:865]
    final = np.clip(np.rint(final), 0, 255).astype(np.uint8)
    Image.fromarray(final).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1); ys_, xs_ = np.nonzero(diff)
    meta = {"zrodlo": os.path.relpath(SRC, HERE), "sha256_zrodlo": sha(SRC),
            "skrypt": "retusz_UJ9-09_v2.py", "wynik": os.path.relpath(OUT, HERE), "sha256_wynik": sha(OUT),
            "droga": "retusz lokalny 0 USD (PIL/numpy/cv2), bez sieci",
            "metoda": "(1) odmieszanie skladnika panelu za roslina do tonu sciany (bez ruszania rosliny/doniczki/szafki); (2) wypelnienie otworu ust skora i cienka linia zamknietych ust, bez dawcy",
            "pikseli_zmienionych_wzgledem_bazy": int(diff.sum()),
            "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "koszt_usd": 0}
    # bboxy osobno
    pm = diff.copy(); pm[:, 795:] = False
    um = diff.copy(); um[:, :795] = False
    for k, mm in (("panel", pm), ("usta", um)):
        yy, xx = np.nonzero(mm)
        meta["zmienione_" + k] = int(mm.sum()); meta["bbox_" + k] = [int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())]
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(meta)

if __name__ == "__main__": main()
