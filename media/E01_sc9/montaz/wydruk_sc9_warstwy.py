#!/usr/bin/env python3
"""Sc. 9, wydruk: trzy ujecia (W1 plan ogolny, W2 nazwisko, W3 przypis) z WYMIENNA warstwa tekstu (ECHO-339/340/354). 0 USD, lokalnie.
Tekst jest renderowany czcionka (PIL) z plikow naklad_sc9/WYDRUK_<klucz>_<jezyk>.txt i wklejany w klatke w perspektywie (mnozenie z jasnoscia papieru);
generator obrazu dostarcza tylko papier bez liter. Konfiguracja: wydruk_sc9_konfig_v4.json (kadr, crop, quad pasa tekstu w pikselach KADRU, czas).
Uzycie (z korzenia repo):
  python3 -I media/E01_sc9/montaz/wydruk_sc9_warstwy.py [--jezyk pl|en] [--konfig PLIK] [--wyjscie KATALOG] [--debug-quad] [--tylko ID] [--bez-klipow]
Wyniki w KATALOG (domyslnie media/E01_sc9/montaz/wydruk_v4/): <ID>_<jezyk>.png (854x480), <ID>_<jezyk>.mp4 (nieruchomy kadr, delikatne ziarno, dlugosc z konfiguracji),
  wydruk_<jezyk>.meta.json (SHA wejsc i wyjsc, tryb zastepczy). --debug-quad: obrys pasa (kolor) zamiast tekstu - do ustawienia quad na nowych klatkach.
Podmiana na klatki platnego operatora: w JSON zmien 'kadr', 'crop': null, 'quad' (4 rogi pasa TL,TR,BR,BL), 'zastepcze': false, 'czysc_pas': false."""
import sys, os, json, hashlib, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
NAK = 'media/E01_sc9/montaz/naklad_sc9/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def arg(a, k, d=None): return a[a.index(k) + 1] if k in a else d

def czysc_pas(img, quad, margines=6):
    """usuwa rozmyte kreski druku w pasie: wypelnienie rozmyciem z otoczenia (znormalizowana splotka) + ziarno z otoczenia; tylko tryb zastepczy."""
    h, w = img.shape[:2]
    m = np.zeros((h, w), np.uint8); cv2.fillConvexPoly(m, np.round(np.array(quad, np.float32)).astype(np.int32), 255)
    m = cv2.dilate(m, np.ones((2 * margines + 1, 2 * margines + 1), np.uint8))
    ring = cv2.dilate(m, np.ones((61, 61), np.uint8)) & ~m
    ok = (ring > 0).astype(np.float32)
    f = img.astype(np.float32)
    s = max(20, int(0.8 * np.sqrt(m.sum() / 255.0)))
    num = cv2.GaussianBlur(f * ok[..., None], (0, 0), s); den = cv2.GaussianBlur(ok, (0, 0), s)[..., None] + 1e-4
    fill = num / den
    hp = f - cv2.GaussianBlur(f, (0, 0), 1.5)
    sig = float(np.std(hp[ring > 0]))
    fill = fill + np.random.default_rng(9).normal(0, sig, f.shape).astype(np.float32) * 0.6
    al = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 2.5)[..., None]
    return np.clip(f * (1 - al) + fill * al, 0, 255).astype(np.uint8), int((m > 0).sum())

def warstwa(tekst, quad, szer_kadru, wys_kadru, pogrubiona, cfg, wys_wzgl, ss=1):
    """RGBA (alfa = kryjacosc tuszu) tekstu wpasowanego w pas quad (TL,TR,BR,BL) w perspektywie; rozmiar czcionki stały (z wysokosci pasa), zmniejszany tylko gdy tekst nie miesci sie."""
    q = np.array(quad, np.float32)
    bw = float(np.linalg.norm(q[1] - q[0]) + np.linalg.norm(q[2] - q[3])) / 2; bh = float(np.linalg.norm(q[3] - q[0]) + np.linalg.norm(q[2] - q[1])) / 2
    cw, ch = int(round(bw * ss)), int(round(bh * ss))
    fp = cfg['czcionka_pogrubiona'] if pogrubiona else cfg['czcionka']
    fs = max(8, int(ch * wys_wzgl))
    while True:
        f = ImageFont.truetype(fp, fs)
        if f.getlength(tekst) <= 0.94 * cw or fs <= 8: break
        fs -= 1
    can = Image.new('L', (cw, ch), 0); d = ImageDraw.Draw(can)
    bb = d.textbbox((0, 0), tekst, font=f, anchor='ls')
    d.text((cw / 2, ch / 2), tekst, font=f, fill=255, anchor='mm')
    src = np.array([[0, 0], [cw - 1, 0], [cw - 1, ch - 1], [0, ch - 1]], np.float32)
    M = cv2.getPerspectiveTransform(src, q)
    a = cv2.warpPerspective(np.asarray(can), M, (szer_kadru, wys_kadru), flags=cv2.INTER_CUBIC)
    return a.astype(np.float32) / 255.0, fs / ss

def quad_pasa(l):
    """quad (TL,TR,BR,BL) z opisu pasa: 'pas': {srodek:[x,y], szer, wys, kat_deg} (kat ujemny = pas rosnie w prawo, wspolrzedne obrazu) albo gotowe 'quad'."""
    if 'quad' in l: return l['quad']
    p = l['pas']; a = np.radians(p['kat_deg']); u = np.array([np.cos(a), np.sin(a)]); v = np.array([-np.sin(a), np.cos(a)]); c = np.array(p['srodek'], float)
    return [list(map(float, c - u * p['szer'] / 2 - v * p['wys'] / 2)), list(map(float, c + u * p['szer'] / 2 - v * p['wys'] / 2)),
            list(map(float, c + u * p['szer'] / 2 + v * p['wys'] / 2)), list(map(float, c - u * p['szer'] / 2 + v * p['wys'] / 2))]

def zloz_ujecie(u, cfg, j, debug):
    img = cv2.imread(os.path.join(REPO, u['kadr']))
    if img is None: raise SystemExit('brak kadru ' + u['kadr'])
    h, w = img.shape[:2]; info = {'kadr': u['kadr'], 'kadr_sha256': sha(os.path.join(REPO, u['kadr'])), 'rozmiar_kadru': [w, h], 'warstwy': []}
    if u.get('czysc_pas'):
        for l in u['warstwy']: img, n = czysc_pas(img, quad_pasa(l))
    kolor = np.array(cfg['kolor_tuszu'], np.float32)[::-1]   # BGR
    out = img.astype(np.float32)
    for l in u['warstwy']:
        tekst = open(os.path.join(REPO, NAK, f"WYDRUK_{l['klucz']}_{j}.txt"), encoding='utf-8').read().strip()
        if debug:
            cv2.polylines(out, [np.round(np.array(quad_pasa(l))).astype(np.int32)], True, (0, 0, 255), 3); info['warstwy'].append({'klucz': l['klucz'], 'quad': quad_pasa(l)}); continue
        a, fs = warstwa(tekst, quad_pasa(l), w, h, l['pogrubiona'], cfg, l['wys_czcionki_wzgl'])
        if u.get('rozmycie_tekstu_px'): a = cv2.GaussianBlur(a, (0, 0), u['rozmycie_tekstu_px'] * (w / 2560.0))   # v5: miekkie krawedzie (sigma w px kadru 2560), tekst jak rozmyty wydruk
        elif u.get('rozmycie_px'): a = cv2.GaussianBlur(a, (0, 0), u['rozmycie_px'] * (w / 2560.0) * 1.0 + 0.3)
        a = a * u.get('krycie', cfg['krycie'])
        out = out * (1 - a[..., None]) + out * kolor[None, None, :] * a[..., None]   # mnozenie: tusz zachowuje oswietlenie papieru
        info['warstwy'].append({'klucz': l['klucz'], 'tekst': tekst, 'quad': quad_pasa(l), 'czcionka_px_w_kadrze': round(fs, 1)})
    out = np.clip(out, 0, 255).astype(np.uint8)
    if u.get('crop'):
        x, y, cw, ch = u['crop']; out = out[y:y + ch, x:x + cw]
    out = cv2.resize(out, (cfg['wyjscie']['w'], cfg['wyjscie']['h']), interpolation=cv2.INTER_AREA)
    return out, info

def main(a):
    j = arg(a, '--jezyk', 'pl'); debug = '--debug-quad' in a
    cfg = json.load(open(os.path.join(REPO, arg(a, '--konfig', 'media/E01_sc9/montaz/wydruk_sc9_konfig_v4.json')), encoding='utf-8'))
    wy = arg(a, '--wyjscie', 'media/E01_sc9/montaz/wydruk_v4'); os.makedirs(os.path.join(REPO, wy), exist_ok=True)
    tylko = arg(a, '--tylko'); meta = {'status': 'NIEZATWIERDZONY (ECHO-314)', 'jezyk': j, 'koszt_usd': 0.0, 'debug_quad': debug, 'ujecia': []}
    for u in cfg['ujecia']:
        if tylko and u['id'] != tylko: continue
        out, info = zloz_ujecie(u, cfg, j, debug)
        suf = '_debug' if debug else ''
        png = f"{wy}/{u['id']}_{j}{suf}.png"; cv2.imwrite(os.path.join(REPO, png), out)
        info.update(id=u['id'], dlugosc_s=u['dlugosc_s'], zastepcze=bool(u.get('zastepcze')), png=png, png_sha256=sha(os.path.join(REPO, png)))
        if '--bez-klipow' not in a and not debug:
            mp4 = f"{wy}/{u['id']}_{j}.mp4"; W, H, F = cfg['wyjscie']['w'], cfg['wyjscie']['h'], cfg['wyjscie']['fps']
            r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(F), '-i', os.path.join(REPO, png), '-t', f"{u['dlugosc_s']:.4f}",
                                '-vf', 'noise=alls=2:allf=t,format=yuv420p', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-r', str(F), '-movflags', '+faststart',
                                os.path.join(REPO, mp4)], capture_output=True, text=True)
            if r.returncode: raise SystemExit(r.stderr)
            info.update(mp4=mp4, mp4_sha256=sha(os.path.join(REPO, mp4)))
        meta['ujecia'].append(info); print(info['id'], j, 'zastepcze' if info['zastepcze'] else 'KLATKA DOSTARCZONA', png)
    if not debug and not tylko:
        json.dump(meta, open(os.path.join(REPO, f'{wy}/wydruk_{j}.meta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__': main(sys.argv[1:])
