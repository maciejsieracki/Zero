#!/usr/bin/env python3
"""Sc. 9 v5, lokalnie (0 USD): podmiana zdjecia na ekranie telefonu w klipie UJ13-07 (97 klatek) - zatwierdzone zdjecie babci z wnuczkami
(E01_SC09_FOTO_Aga_z_wnuczkami_flash_r1.png, ECHO-358 P11=A) zamiast zdjecia z corkami. Uzyte TYLKO wykadrowane kolo (promien 800 px ze srodka 2048x2048,
czyli srednica 1600 px; mgla generatora zaczyna sie ok. 1000-1050 px od srodka i nie wchodzi do kadru). Pozycja kola w kazdej klatce wykrywana z oryginalu
(lewa/prawa/gorna krawedz jasnego kola, podpiksel), tor wygladzony srednia ruchoma. Brzegi kola z antyaliasingiem, lekkie zmiekczenie jak w wideo.
Wejscie: wideo/UJ13-07.mp4 (nietkniete). Wyjscie: wideo/UJ13-07_foto_wnuczki_lokalny_v1.mp4 + .meta.json (+ podglad przed/po w podglad_v5/).
Uzycie (z korzenia repo): python3 -I media/E01_sc9/montaz/foto_wnuczki_podmien_UJ13-07.py"""
import os, json, hashlib, subprocess, tempfile, shutil, numpy as np, cv2
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
IN = 'media/E01_sc9/wideo/UJ13-07.mp4'; OUT = 'media/E01_sc9/wideo/UJ13-07_foto_wnuczki_lokalny_v1.mp4'
FOTO = 'media/grafika_seedream/E01_sc9_sc10/E01_SC09_FOTO_Aga_z_wnuczkami_flash_r1.png'
POD = 'media/E01_sc9/podglad_v5/'
sha = lambda p: hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
R_KROP = 800   # promien kola wykadrowanego z foto (<= 1600 px srednicy; mgla od ~1000 px)
if os.path.exists(os.path.join(REPO, OUT)): raise SystemExit(OUT + ' istnieje (nie nadpisuje)')
tmp = tempfile.mkdtemp(prefix='uj07_')
subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(REPO, IN), os.path.join(tmp, 'f_%03d.png')], check=True)
fr = [cv2.imread(os.path.join(tmp, f'f_{i:03d}.png')) for i in range(1, 98)]
def cross(v, thr, rev=False):
    idx = range(len(v) - 1, 0, -1) if rev else range(1, len(v))
    for i in idx:
        a, b = (v[i], v[i - 1]) if not rev else (v[i], v[i + 1]) if i + 1 < len(v) else (v[i], v[i])
        j = i - 1 if not rev else i + 1
        if v[i] > thr >= v[j] or (not rev and v[j] <= thr < v[i]):
            pass
    return None
def edge_x(row, thr=95):   # pierwsze i ostatnie przekroczenie progu w wierszu (podpiksel)
    above = np.nonzero(row > thr)[0]; l, r = above[0], above[-1]
    xl = l - 1 + (thr - row[l - 1]) / (row[l] - row[l - 1]); xr = r + (row[r] - thr) / (row[r] - row[r + 1])
    return xl + 0.5, xr + 0.5
trk = []
for im in fr:
    g = im.astype(np.float32).mean(axis=2)
    roi = g[100:240, 370:520]
    xs = [edge_x(g[y, 370:520]) for y in range(160, 181)]
    xl = np.median([a for a, b in xs]) + 370; xr = np.median([b for a, b in xs]) + 370
    col = np.median(g[100:160, 435:456], axis=1); t = np.nonzero(col > 95)[0][0]
    yt = 100 + t - 1 + (95 - col[t - 1]) / (col[t] - col[t - 1]) + 0.5
    r = (xr - xl) / 2; trk.append([(xl + xr) / 2, yt + r, r])
trk = np.array(trk)
k = 9; pad = np.pad(trk, ((k // 2, k // 2), (0, 0)), mode='edge')
sm = np.array([np.convolve(pad[:, c], np.ones(k) / k, mode='valid') for c in range(3)]).T
foto = cv2.imread(os.path.join(REPO, FOTO)); H, W = foto.shape[:2]; cx0, cy0 = W / 2, H / 2
SS = 4; r_out = float(np.median(sm[:, 2])) + 0.8     # +0.8 px: pokrywa stary brzeg kola
D4 = int(round(2 * r_out * SS)) + 8
crop = foto[int(cy0 - R_KROP):int(cy0 + R_KROP), int(cx0 - R_KROP):int(cx0 + R_KROP)]
big = cv2.resize(crop, (D4 - 8, D4 - 8), interpolation=cv2.INTER_AREA)
big = cv2.copyMakeBorder(big, 4, 4, 4, 4, cv2.BORDER_REPLICATE)
big = cv2.GaussianBlur(big, (0, 0), 0.9 * SS / 2)     # zmiekczenie do ostrosci reszty wideo
yy, xx = np.mgrid[0:D4, 0:D4].astype(np.float32); c4 = (D4 - 1) / 2
alpha4 = np.clip((r_out * SS - np.hypot(xx - c4, yy - c4)) / SS * 2 + 0.5, 0, 1)
png = os.path.join(tmp, 'out'); os.makedirs(png)
cover = []
for i, im in enumerate(fr):
    cx, cy = sm[i, 0], sm[i, 1] + 0.0
    # srodek duzego obrazu (c4) -> (cx, cy) w klatce; skala 1/SS
    M = np.array([[1 / SS, 0, cx - c4 / SS], [0, 1 / SS, cy - c4 / SS]], np.float32)
    sh = cv2.warpAffine(big, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP if False else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    # warpAffine mapuje src->dst: M jest przeksztalceniem src->dst
    al = cv2.warpAffine(alpha4, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_LINEAR)
    out = im.astype(np.float32) * (1 - al[..., None]) + sh.astype(np.float32) * al[..., None]
    cv2.imwrite(os.path.join(png, f'f_{i + 1:03d}.png'), np.clip(out + 0.5, 0, 255).astype(np.uint8))
    cover.append(float(al.sum()))
dst = os.path.join(REPO, OUT)
subprocess.run(['ffmpeg', '-v', 'error', '-n', '-framerate', '24', '-i', os.path.join(png, 'f_%03d.png'), '-c:v', 'libx264', '-crf', '12', '-preset', 'slow',
                '-pix_fmt', 'yuv420p', '-r', '24', '-movflags', '+faststart', dst], check=True)
os.makedirs(os.path.join(REPO, POD), exist_ok=True)
for n, i in (('start', 0), ('srodek', 48), ('koniec', 96)):
    cv2.imwrite(os.path.join(REPO, POD, f'UJ13-07_{n}_przed.png'), fr[i]); cv2.imwrite(os.path.join(REPO, POD, f'UJ13-07_{n}_po.png'), cv2.imread(os.path.join(png, f'f_{i + 1:03d}.png')))
# zmiana poza kolem (kontrola): max roznica poza promieniem r_out+4 od srodka toru
chg = 0
for i in range(97):
    a = cv2.imread(os.path.join(png, f'f_{i + 1:03d}.png')).astype(int); b = fr[i].astype(int)
    yy2, xx2 = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    outside = np.hypot(xx2 - sm[i, 0], yy2 - sm[i, 1]) > r_out + 3
    chg = max(chg, int(np.abs(a - b)[outside].max()))
meta = dict(klip=OUT, status='po operatorze, niezatwierdzone', koszt_usd=0, generacja=False, wejscie=IN, wejscie_sha256=sha(IN), foto=FOTO, foto_sha256=sha(FOTO),
            skrypt='media/E01_sc9/montaz/foto_wnuczki_podmien_UJ13-07.py', klatek=97, kolo_wykadrowane_srednica_px=2 * R_KROP, kolo_srodek_w_foto=[cx0, cy0],
            kolo_w_klatce_promien_px=round(r_out, 2), tor_srodek_zakres_x=[round(float(sm[:, 0].min()), 2), round(float(sm[:, 0].max()), 2)],
            tor_srodek_zakres_y=[round(float(sm[:, 1].min()), 2), round(float(sm[:, 1].max()), 2)], max_roznica_poza_kolem_0_255=chg, wyjscie_sha256=sha(OUT))
json.dump(meta, open(os.path.join(REPO, OUT[:-4] + '.meta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
shutil.rmtree(tmp)
print(json.dumps(meta, ensure_ascii=False, indent=1))
