#!/usr/bin/env python3 -I
"""UJ9-09 START r1_lokalny_v3 (0 USD, PIL/numpy/cv2, bez sieci). Baza: UJ9-09_START_5.5_r1_lokalny_v2.png (nie nadpisywana).
Usuwa tylko: (1) pionowy szew lewej sciany (x ok. 205, y 330-660): skok koloru wyrownany plynna rampa po lewej stronie + lekkie
rozmycie poziome na styku; (2) cyjanowy pas (x 205-252, y 618-658): odmieszanie do tonu sciany po lewej (bez ruszania konturu
koszuli). Pokoj, Marta, Tomek, roslina, szafka: bez zmian. Wszystko pod maska (poza nia piksele = baza).
Uzycie: python3 -I retusz_UJ9-09_v3.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ9-09_START_5.5_r1_lokalny_v2.png")
OUT = os.path.join(D, "UJ9-09_START_5.5_r1_lokalny_v3.png")
META = OUT[:-4] + ".meta.json"
MASKP = OUT[:-4] + "_maska.png"
X0, X1, Y0, Y1 = 120, 262, 330, 662   # prostokat maski

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB")); af = a.astype(np.float32)
    out = af.copy()
    ys = np.arange(Y0, Y1)
    # (1) szew: skok na styku x 203|208
    Lm = af[Y0:Y1, 199:204].mean(1); Rm = af[Y0:Y1, 208:213].mean(1)
    dl = Rm - Lm
    dl = cv2.GaussianBlur(dl[:, None, :], (0, 0), 10)[:, 0, :]
    xs = np.arange(X0, 206, dtype=np.float32)
    t = (xs - X0) / (206 - X0); ramp = t * t * (3 - 2 * t)
    sub = out[Y0:Y1, X0:206] + ramp[None, :, None] * dl[:, None, :]
    out[Y0:Y1, X0:206] = sub
    # lekkie rozmycie poziome na styku
    band = out[Y0:Y1, 192:222].copy()
    bl = cv2.GaussianBlur(band, (0, 0), sigmaX=3.0, sigmaY=0.01)
    w = np.zeros(band.shape[1], np.float32); xx = np.arange(192, 222)
    w = np.clip(1 - np.abs(xx - 206) / 12.0, 0, 1)
    out[Y0:Y1, 192:222] = band * (1 - w[None, :, None]) + bl * w[None, :, None]
    # (2) cyjanowy pas: tealowy piksel (b-r duze) w x 205-252, y 614-660, poza konturem koszuli
    PY0, PY1, PX0, PX1 = 610, 662, 186, 256
    reg = af[PY0:PY1, PX0:PX1]
    teal = ((reg[..., 2] - reg[..., 0]) > 28) & (reg.mean(-1) < 160) & (reg.mean(-1) > 45)
    # zostaw margines od konturu: dilatacja pikseli ciemnych/jasnych (koszula, obrys)
    edge = (reg.mean(-1) < 55) | (reg.mean(-1) > 150)
    edge = cv2.dilate(edge.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    teal &= ~edge
    m = cv2.GaussianBlur(teal.astype(np.float32), (0, 0), 2.0)
    m = np.clip(m * 1.6, 0, 1) * (~edge)
    xr = (np.arange(PX0, PX1, dtype=np.float32) - 190) / 24.0
    xr = np.clip(xr, 0, 1); xr = xr * xr * (3 - 2 * xr)
    m = m * xr[None, :]
    # ton docelowy: wiersz po wierszu, srednia z x 170-196 (lewa sciana), lekko wygladzona
    tgt = af[PY0:PY1, 170:196].mean(1)
    # lewa sciana w pasie jest tealowa: przytlum nasycenie do tonu gornego sasiada (y 596-612) mieszajac 50/50
    up = af[596:612, 170:196].mean((0, 1))
    tgt = 0.85 * tgt + 0.15 * up[None, :]
    tgt = cv2.GaussianBlur(tgt[:, None, :], (0, 0), 4)[:, 0, :]
    cur = out[PY0:PY1, PX0:PX1]
    out[PY0:PY1, PX0:PX1] = cur * (1 - m[..., None]) + tgt[:, None, :] * m[..., None]
    # sciskanie do maski prostokatnej (poza nia = baza)
    final = af.copy()
    mk = np.zeros(af.shape[:2], bool); mk[Y0:Y1, X0:X1] = True
    final[mk] = out[mk]
    final = np.clip(np.rint(final), 0, 255).astype(np.uint8)
    Image.fromarray(final).save(OUT)
    Image.fromarray((mk * 255).astype(np.uint8)).save(MASKP)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1); ys_, xs_ = np.nonzero(diff)
    poza = int(diff[~mk].sum())
    meta = {"zrodlo": os.path.relpath(SRC, HERE), "sha256_zrodlo": sha(SRC),
            "skrypt": "retusz_UJ9-09_v3.py", "wynik": os.path.relpath(OUT, HERE), "sha256_wynik": sha(OUT),
            "maska": os.path.relpath(MASKP, HERE), "sha256_maska": sha(MASKP),
            "bbox_maski": [X0, Y0, X1 - 1, Y1 - 1],
            "droga": "retusz lokalny 0 USD (PIL/numpy/cv2), bez sieci",
            "metoda": "(1) wyrownanie skoku koloru na szwie pionowym lewej sciany (rampa po lewej + rozmycie poziome na styku); (2) odmieszanie cyjanowego pasa do tonu sciany bez ruszania konturu koszuli",
            "pikseli_zmienionych_wzgledem_bazy": int(diff.sum()),
            "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "pikseli_zmienionych_poza_maska": poza, "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(meta)
    assert poza == 0

if __name__ == "__main__": main()
