#!/usr/bin/env python3
"""ECHO-316 UJ11-33 retusz lokalny v1 (0 USD, opencv/numpy, bez generatora, bez nadpisywania). Status: KANDYDAT.
Zadanie: usunac zdublowana Age w drzwiach w tle; pierwszy plan nietkniety.
Metoda: (1) BV3 v7 dopasowany do klatki ECC (homografia globalna + lokalna afiniczna dla skrzydla drzwi, plynne przejscie w x 1880-1960),
(2) gladka maska (wielokat sylwetki + dylatacja + elipsy cienia na podlodze), (3) wypelnienie geometria BV3 z korekta niskich czestotliwosci
(rozmyta roznica w pierscieniu wokol maski), (4) miekka krawedz tylko WEWNATRZ maski.
Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_UJ11-33_v1.py"""
import cv2, numpy as np, json, os, hashlib
D = 'media/grafika_seedream/E01_sc9_sc10/'
SRC = D+'E01_SC10_UJ11-33_start_flash_v1.png'; BASE = D+'E01_SC10_BV3_gabinet_Very_drzwi_r2_lokalny_v7.png'
OUT = D+'E01_SC10_UJ11-33_start_flash_v1_lokalny_v1'; p_out, p_m, p_j = OUT+'.png', OUT+'_maska.png', OUT+'.meta.json'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
for p in (p_out, p_m, p_j): assert not os.path.exists(p), p
a = cv2.imread(SRC); b = cv2.imread(BASE); H, Wd = a.shape[:2]
ga = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32); gb = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32)
crit = lambda n, e: (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, n, e)
# 1a. homografia globalna (obszar drzwi, bez sylwetki)
m_ref = np.zeros((H, Wd), np.uint8); m_ref[200:1400, 1500:2500] = 255; m_ref[480:1300, 1820:2120] = 0
_, Wh = cv2.findTransformECC(cv2.GaussianBlur(ga, (0, 0), 2), cv2.GaussianBlur(gb, (0, 0), 2), np.eye(3, dtype=np.float32), cv2.MOTION_HOMOGRAPHY, crit(300, 1e-7), m_ref, 5)
wg = cv2.warpPerspective(b, Wh, (Wd, H), flags=cv2.INTER_CUBIC+cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
# 2. maska: wielokat sylwetki (wspolrzedne wzgledem (1550,250)) + dylatacja + cien pod stopami i na podlodze
ox, oy = 1550, 250
P = [(355,300),(375,258),(430,252),(478,290),(486,360),(470,400),(515,430),(530,500),(530,670),(490,690),(486,900),(472,960),(462,1022),(416,1022),(420,965),
     (405,960),(396,1000),(395,1010),(340,1008),(338,960),(350,900),(335,680),(308,675),(300,570),(325,460),(370,410),(358,360)]
m = np.zeros((H, Wd), np.uint8); cv2.fillPoly(m, [np.array([(x+ox, y+oy) for x, y in P], np.int32)], 255)
m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (51, 51)))
cv2.ellipse(m, (ox+420, oy+1015), (110, 32), 0, 0, 360, 255, -1); cv2.ellipse(m, (ox+520, oy+985), (125, 50), 0, 0, 360, 255, -1)
cv2.fillPoly(m, [np.array([(ox+300, oy+360), (ox+360, oy+400), (ox+300, oy+460)], np.int32)], 255)
# 1b. lokalna afiniczna dla skrzydla drzwi (poza maska)
gw = cv2.cvtColor(wg, cv2.COLOR_BGR2GRAY).astype(np.float32)
box = np.zeros((H, Wd), np.uint8); box[250:1150, 1900:2260] = 255
use = cv2.bitwise_and(box, cv2.bitwise_not(cv2.dilate(m, np.ones((15, 15), np.uint8))))
_, Wl = cv2.findTransformECC(cv2.GaussianBlur(ga, (0, 0), 1.2), cv2.GaussianBlur(gw, (0, 0), 1.2), np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE, crit(400, 1e-8), use, 3)
wl = cv2.warpAffine(wg, Wl, (Wd, H), flags=cv2.INTER_CUBIC+cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
rr = np.clip((np.arange(Wd, dtype=np.float32)-1880)/80, 0, 1)[None, :, None]; wb = wg*(1-rr)+wl*rr
# 3. wypelnienie z korekta niskich czestotliwosci, 4. alfa tylko wewnatrz maski
af = a.astype(np.float32)
ring = cv2.dilate(m, np.ones((81, 81), np.uint8))-cv2.dilate(m, np.ones((25, 25), np.uint8)); w = (ring > 0).astype(np.float32)
corr = cv2.GaussianBlur((af-wb)*w[..., None], (0, 0), 18)/np.maximum(cv2.GaussianBlur(w, (0, 0), 18)[..., None], 1e-4)
al = cv2.GaussianBlur(cv2.erode(m, np.ones((9, 9), np.uint8)).astype(np.float32)/255, (0, 0), 3)*(m > 0)
fill = np.clip(wb+corr, 0, 255)
res = np.clip(af*(1-al[..., None])+fill*al[..., None]+0.5, 0, 255).astype(np.uint8)
cv2.imwrite(p_out, res); cv2.imwrite(p_m, m)
ch = (np.abs(a.astype(np.int16)-res.astype(np.int16)).sum(2) > 0); ys, xs = np.where(m > 0)
def lab(x): return cv2.cvtColor(x, cv2.COLOR_BGR2LAB).astype(np.float32)*np.array([100/255, 1, 1], np.float32)-np.array([0, 128, 128], np.float32)
la, lr, lb = lab(a), lab(res), lab(cv2.warpPerspective(b, Wh, (Wd, H), flags=cv2.INTER_CUBIC+cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE))
dE = np.linalg.norm(la-lr, axis=2); sh = (m > 0)
meta = {"klatka": os.path.basename(OUT), "status": "KANDYDAT", "koszt_usd": 0, "generacja": False, "narzedzia": "opencv, numpy", "skrypt": D+"retusz_UJ11-33_v1.py",
  "zadanie": "usuniecie zdublowanej Agi w drzwiach w tle (UJ11-33 FAIL), wypelnienie geometria drzwi/progu/korytarza/podlogi z BV3 v7; pierwszy plan nietkniety",
  "wejscie": SRC, "wejscie_sha256": sha(SRC), "baza_BV3": BASE, "baza_BV3_sha256": sha(BASE), "wyjscie": p_out, "wyjscie_sha256": sha(p_out), "maska": p_m, "maska_sha256": sha(p_m),
  "maska_kodowanie": "255 = obszar retuszu (miekka krawedz tylko wewnatrz); 0 = bez zmian",
  "bbox_x0y0x1y1": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1], "piksele_maski": int(sh.sum()), "piksele_poza_maska_0": int((~sh).sum()),
  "piksele_zmienione": int(ch.sum()), "zmienione_poza_maska": int((ch & ~sh).sum()),
  "dE76_zmiana_w_masce_srednia": round(float(dE[sh].mean()), 2), "dE76_zmiana_poza_maska_max": round(float(dE[~sh].max()), 2),
  "dE76_wypelnienie_vs_BV3_dopasowane_w_masce_srednia": round(float(np.linalg.norm(lr-lb, axis=2)[sh].mean()), 2), "rozmiar": [Wd, H]}
json.dump(meta, open(p_j, 'w'), indent=2, ensure_ascii=False)
print(json.dumps(meta, ensure_ascii=False, indent=1))
