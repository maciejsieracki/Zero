#!/usr/bin/env python3
"""Sc. 9 v5b, lokalnie (0 USD): podmiana zdjecia na ekranie telefonu w klipie UJ13-09 (169 kl.; zdjecie widac w kl. 0-101, potem telefon odwrocony/odlozony)
- to samo zatwierdzone zdjecie babci z wnuczkami co w UJ13-07 (E01_SC09_FOTO_Aga_z_wnuczkami_flash_r1.png, ECHO-358 P11=A) zamiast zdjecia z corkami.
Telefon w tym klipie sie obraca (kolo staje sie elipsa, w kl. 99-101 bardzo wasko), wiec: (1) elipsa kola w kazdej klatce z progowania (kolo jest jasne na ciemnym ekranie),
(2) afiniczne dopasowanie ECC starej zawartosci kola do klatki 0 (kanoniczne kolo 160 px, pionowe) - daje obrot, pochylenie i skale, (3) nowe zdjecie (kolo o promieniu 800 px
z centrum, bez mgly) wstawione ta sama afinia z antyaliasingiem. Poza kolem 0 zmian pikseli (kontrola w meta). Kl. 102+ bez zmian (kola nie ma).
Wejscie: wideo/UJ13-09.mp4 (nietkniete). Wyjscie: wideo/UJ13-09_foto_wnuczki_lokalny_v1.mp4 + .meta.json + podglad_v5b/.
Uzycie (z korzenia repo): python3 -I media/E01_sc9/montaz/foto_wnuczki_podmien_UJ13-09.py"""
import os, json, hashlib, subprocess, tempfile, shutil, numpy as np, cv2
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
IN = 'media/E01_sc9/wideo/UJ13-09.mp4'; OUT = 'media/E01_sc9/wideo/UJ13-09_foto_wnuczki_lokalny_v1.mp4'
FOTO = 'media/grafika_seedream/E01_sc9_sc10/E01_SC09_FOTO_Aga_z_wnuczkami_flash_r1.png'
POD = 'media/E01_sc9/podglad_v5b/'
sha = lambda p: hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
if os.path.exists(os.path.join(REPO, OUT)): raise SystemExit(OUT + ' istnieje (nie nadpisuje)')
tmp = tempfile.mkdtemp(prefix='uj09_')
subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(REPO, IN), os.path.join(tmp, 'f_%03d.png')], check=True)
NF = len([f for f in os.listdir(tmp) if f.startswith('f_')]); NC = 102      # kola szukamy w kl. 0..101
fr = [cv2.imread(os.path.join(tmp, f'f_{i:03d}.png')) for i in range(1, NF + 1)]
# 1) elipsa kola: nasiona (srodek x, y, promien) wstawione z przegladu klatek, miedzy nimi interpolacja liniowa
seeds = {0: (466, 166, 48), 86: (468, 169, 48), 90: (505, 188, 48), 93: (520, 200, 48), 96: (555, 245, 50), 99: (560, 280, 50), 101: (560, 280, 50)}
ks = sorted(seeds)
def seed(i):
    for a, b in zip(ks, ks[1:]):
        if a <= i <= b:
            t = (i - a) / (b - a); return tuple(seeds[a][j] * (1 - t) + seeds[b][j] * t for j in range(3))
def fit(i):
    cx, cy, r = seed(i); g = fr[i].astype(np.float32).max(axis=2); f = 1.15 if 90 <= i <= 92 else 1.4
    x0, x1, y0, y1 = int(cx - r * f), int(cx + r * f), int(cy - r * f), int(cy + r * f)
    for thr in ((110,) if i < 90 or i >= 96 else (150, 170, 130)):
        m = (g[y0:y1, x0:x1] > thr).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        if 90 <= i <= 92: m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
        n, lab, st, cen = cv2.connectedComponentsWithStats(m); best, bd = None, 1e9
        for k in range(1, n):
            if st[k, 4] < 150: continue
            d = np.hypot(cen[k][0] + x0 - cx, cen[k][1] + y0 - cy)
            if d < bd: bd, best = d, k
        if best is None: continue
        cnt, _ = cv2.findContours((lab == best).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        e = cv2.fitEllipse(cv2.convexHull(max(cnt, key=len) + np.array([x0, y0])))
        if max(e[1]) < 130 and min(e[1]) > 12: return e
    raise SystemExit(f'brak elipsy kola w kl. {i}')
ell = [fit(i) for i in range(NC)]
S = 160
def ellmat(e):
    (cx, cy), (w, h), ang = e; a = np.deg2rad(ang); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    return R @ np.diag([w / 2, h / 2]), np.array([cx, cy])
def c2f(L, c):
    A = L / (S / 2); t = c - A @ np.array([S / 2, S / 2]); return np.hstack([A, t[:, None]]).astype(np.float32)
L0, c0 = ellmat(ell[0]); a0 = np.deg2rad(ell[0][2])
L0 = L0 @ np.array([[np.cos(a0), np.sin(a0)], [-np.sin(a0), np.cos(a0)]])       # bez obrotu: kanoniczne kolo jest pionowe
W0 = c2f(L0, c0)
gr = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
P0 = cv2.warpAffine(gr(fr[0]), W0, (S, S), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP)
yy, xx = np.mgrid[0:S, 0:S]; P0 = np.where(np.hypot(xx - S / 2 + .5, yy - S / 2 + .5) < S / 2 * 0.97, P0, 25).astype(np.float32)
def ecc(i, W):
    gi = cv2.GaussianBlur(gr(fr[i]), (0, 0), 1.0)
    try:
        cc, Wn = cv2.findTransformECC(P0, gi, W.copy(), cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5), None, 5)
        return cc, Wn
    except cv2.error: return -1, W
Ws = [W0]; ccs = [1.0]; prev = W0
for i in range(1, NC):
    L, c = ellmat(ell[i]); cands = [c2f(prev[:, :2] * (S / 2), c)]
    for th in range(0, 360, 20):
        a = np.deg2rad(th); Rt = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
        for fl in (1, -1): cands.append(c2f(L @ Rt @ np.diag([1, fl]), c))
    best = (-2, None)
    for W in cands:
        cc, Wn = ecc(i, W)
        if cc > best[0]: best = (cc, Wn)
    ccs.append(best[0]); Ws.append(best[1]); prev = best[1]
if min(ccs) < 0.80: raise SystemExit(f'ECC: korelacja {min(ccs):.3f} < 0,80')
# 2) nowe zdjecie i podmiana
foto = cv2.imread(os.path.join(REPO, FOTO)); H, W = foto.shape[:2]; R = 800
crop = foto[H // 2 - R:H // 2 + R, W // 2 - R:W // 2 + R]; K = 4; SZ = S * K
big = cv2.GaussianBlur(cv2.resize(crop, (SZ, SZ), interpolation=cv2.INTER_AREA), (0, 0), 0.9 * K / 2)
y4, x4 = np.mgrid[0:SZ, 0:SZ].astype(np.float32); RO = 80 * 1.07       # +7%: pokrywa stary brzeg kola
alpha = np.clip((RO - np.hypot(x4 - SZ / 2 + .5, y4 - SZ / 2 + .5) / K) * 2 + 0.5, 0, 1).astype(np.float32)
S4 = np.diag([1 / K, 1 / K, 1]); png = os.path.join(tmp, 'out'); os.makedirs(png)
outs = []; maski = []
for i, im in enumerate(fr):
    if i < NC:
        M = (np.vstack([Ws[i], [0, 0, 1]]) @ S4)[:2].astype(np.float32)
        sh = cv2.warpAffine(big, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_LINEAR); al = cv2.warpAffine(alpha, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_LINEAR)
        o = np.clip(im.astype(np.float32) * (1 - al[..., None]) + sh.astype(np.float32) * al[..., None] + .5, 0, 255).astype(np.uint8); maski.append(al > 0.001)
    else: o = im
    outs.append(o); cv2.imwrite(os.path.join(png, f'f_{i + 1:03d}.png'), o)
dst = os.path.join(REPO, OUT)
subprocess.run(['ffmpeg', '-v', 'error', '-n', '-framerate', '24', '-i', os.path.join(png, 'f_%03d.png'), '-c:v', 'libx264', '-crf', '12', '-preset', 'slow',
                '-pix_fmt', 'yuv420p', '-r', '24', '-movflags', '+faststart', dst], check=True)
os.makedirs(os.path.join(REPO, POD), exist_ok=True)
for n, i in (('kl000', 0), ('kl060', 60), ('kl090', 90), ('kl094', 94), ('kl097', 97), ('kl100', 100), ('kl130', 130)):
    cv2.imwrite(os.path.join(REPO, POD, f'UJ13-09_{n}_przed.png'), fr[i]); cv2.imwrite(os.path.join(REPO, POD, f'UJ13-09_{n}_po.png'), outs[i])
chg = 0                                    # zmiany piksela poza maska kola (przed kodowaniem), 0 oczekiwane
for i in range(NF):
    d = np.abs(outs[i].astype(int) - fr[i].astype(int)).max(axis=2)
    if i < NC: d = np.where(maski[i], 0, d)
    chg = max(chg, int(d.max()))
meta = dict(klip=OUT, status='po operatorze, niezatwierdzone', koszt_usd=0, generacja=False, wejscie=IN, wejscie_sha256=sha(IN), foto=FOTO, foto_sha256=sha(FOTO),
            skrypt='media/E01_sc9/montaz/foto_wnuczki_podmien_UJ13-09.py', klatek=NF, klatki_z_kolem='0-101', korelacja_ecc_min=round(min(ccs), 3),
            max_roznica_poza_maska_kola_0_255=chg, wyjscie_sha256=sha(OUT))
json.dump(meta, open(os.path.join(REPO, OUT[:-4] + '.meta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
shutil.rmtree(tmp); print(json.dumps(meta, ensure_ascii=False, indent=1))
