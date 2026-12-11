#!/usr/bin/env python3 -I
"""UJ9-09 START r1_lokalny: zastapienie szklanej sciany z oscieznica (lewy pas kadru) pelna sciana w tonie sali, 0 USD (PIL/numpy/cv2), bez sieci.
Dawca skali nie jest uzyty: kadr UJ9-09 jest scisniety i bardzo rozmyty, a szafa z roslina stoja juz na swoim miejscu na prawo od pasa (x>~210),
wiec pas wypelniamy gladka sciana z koloru i faktury sasiedztwa (pas x 206-212 powielany w poziomie, wygladzony), bez nowych obiektow.
Rozmyta roslina w sasiedztwie jest pomijana (interpolacja pionowa), lekki gradient i ziarno dopasowane do otoczenia, miekki brzeg po prawej.
Postaci, monitor i reszta kadru: piksele bez zmian. Zrodlo nie jest nadpisywane. Uzycie: python3 -I retusz_UJ9-09.py"""
import hashlib, json, os
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "wyniki/przejecie")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = os.path.join(D, "UJ9-09_START_5.5_r1.png")
OUT = os.path.join(D, "UJ9-09_START_5.5_r1_lokalny.png")
META = OUT[:-4] + ".meta.json"

# wielokat maski: lewy pas nad konturem ramienia Tomka (kontur -4 px) i nad monitorem
POLY = [(0,0),(216,0),(216,650),(207,664),(200,668),(190,675),(180,683),(170,692),(160,697),(150,710),(140,720),(130,731),
        (120,738),(110,755),(100,769),(90,784),(80,794),(60,794),(0,794)]

def main():
    if os.path.exists(OUT): raise SystemExit("wyjscie istnieje - nie nadpisuje")
    a = np.array(Image.open(SRC).convert("RGB")); H, W = a.shape[:2]
    af = a.astype(np.float32)
    # kolor sciany: pas x 216-300, y 150-330 (czysta sciana), stala wartosc + lagodny spadek ku dolowi (jak ton sali w poblizu ramienia)
    wall = af[150:330, 216:300, :].reshape(-1, 3).mean(0)
    ys = np.arange(H, dtype=np.float32)
    k = 1.0 + 0.10 * np.clip((ys - 330) / 330.0, 0, 1) * 0 - 0.04 * np.clip((ys - 330) / 330.0, 0, 1)
    strip = wall[None, :] * k[:, None]
    strip = cv2.GaussianBlur(strip[:, None, :].astype(np.float32), (0, 0), 14)[:, 0, :]
    # przy brzegu maski kolor dopasowany do sasiedniej kolumny (x 218-226; roslina y 455-575 interpolowana), zanik ku lewej (tau 70 px)
    edge = af[:, 218:226, :].mean(1)
    for c in range(3):
        bad = (ys >= 455) & (ys <= 575)
        edge[bad, c] = np.interp(ys[bad], [450, 580], [edge[450, c], edge[580, c]])
    edge[640:] = edge[640]
    edge = cv2.GaussianBlur(edge[:, None, :].astype(np.float32), (0, 0), 6)[:, 0, :]
    wx = np.exp(-np.clip(216 - np.arange(W), 0, None) / 70.0).astype(np.float32)
    fill = strip[:, None, :] * (1 - wx[None, :, None]) + edge[:, None, :] * wx[None, :, None]
    # lagodny gradient poziomy: ku lewej krawedzi nieco ciemniej (sciana poza swiatlem z okien po prawej)
    xs = np.arange(W, dtype=np.float32)
    g = 1.0 - 0.10 * np.clip((207 - xs) / 207.0, 0, 1)
    fill = fill * g[None, :, None]
    # delikatne plamy swiatla: bardzo niskoczestotliwosciowy ruch pionowy, by nie bylo wstegi
    rng = np.random.RandomState(7)
    low = cv2.GaussianBlur(rng.randn(H, W).astype(np.float32), (0, 0), 60) * 40
    fill = fill + low[..., None] * 1.0
    # ziarno jak w sasiedztwie
    ref = af[100:420, 230:300, :]
    sig = float((ref - cv2.GaussianBlur(ref, (0, 0), 2)).std())
    fill = fill + rng.randn(H, W, 1).astype(np.float32) * sig * 0.9
    fill = cv2.GaussianBlur(fill, (0, 0), 1.2)
    # maska: wielokat, miekki brzeg (sigma 4) - ale nie wchodzi w kontur ramienia (wielokat jest 4 px nad konturem)
    m = np.zeros((H, W), np.float32)
    cv2.fillPoly(m, [np.array(POLY, np.int32)], 1.0)
    ms = cv2.GaussianBlur(m, (0, 0), 4.0)
    ms = np.where(m > 0, np.maximum(ms, 0.0), ms)
    # prawy brzeg: szerszy zanik (sigma 8) tylko dla x>200 i y<650
    mr = cv2.GaussianBlur(m, (0, 0), 9.0)
    mm = np.where(np.arange(W)[None, :] > 190, mr, ms)
    # dolny brzeg (kontur ramienia / monitor) - ostry, bez rozmycia w dol
    mm = np.minimum(mm, cv2.GaussianBlur(m, (0, 0), 1.0) + 0.0)
    mm[:, 216:] = np.minimum(mm[:, 216:], mr[:, 216:])
    mm = np.clip(mm, 0, 1)
    res = af * (1 - mm[..., None]) + fill * mm[..., None]
    res = np.clip(np.rint(res), 0, 255).astype(np.uint8)
    res[mm < 0.004] = a[mm < 0.004]
    Image.fromarray(res).save(OUT)
    b = np.array(Image.open(OUT).convert("RGB"))
    diff = (b != a).any(-1); ys_, xs_ = np.nonzero(diff)
    meta = {"zrodlo": os.path.relpath(SRC, HERE), "sha256_zrodlo": sha(SRC),
            "skrypt": "retusz_UJ9-09.py", "wynik": os.path.relpath(OUT, HERE), "sha256_wynik": sha(OUT),
            "droga": "retusz lokalny 0 USD (PIL/numpy/cv2), bez sieci",
            "metoda": "lewy pas kadru (szklana sciana z oscieznica) zastapiony gladka sciana z koloru i faktury sasiedztwa (stala barwa czystej sciany z pasa x 216-300 y 150-330, lekki gradient, ziarno), miekka maska brzegu; postacie, monitor i reszta bez zmian; usta Tomka nie ruszane",
            "pikseli_zmienionych": int(diff.sum()),
            "bbox_zmian": [int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())],
            "koszt_usd": 0}
    json.dump(meta, open(META, "w"), indent=1, ensure_ascii=False)
    print(meta)

if __name__ == "__main__": main()
