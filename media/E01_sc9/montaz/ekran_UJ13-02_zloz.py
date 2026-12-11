#!/usr/bin/env python3
"""ECHO-335: lokalne (0 USD) wstawienie nowego obrazu ekranu portalu w klip UJ13-02 (kamera statyczna, ekran nieruchomy).
Naglowek TE01 jest OSOBNA warstwa (RGBA) renderowana czcionka z pliku naklad_sc9/TE01_<jezyk>.txt; generator tekstu nie rysuje.
Uzycie (z korzenia repo): python3 -I media/E01_sc9/montaz/ekran_UJ13-02_zloz.py --wariant A|B [--jezyk pl] [--jasnosc G]
--jasnosc G (domyslnie 1.0 = zachowanie v1): mnozy jasnosc obrazu ekranu przez G, tylko w masce; wynik z G != 1 trafia do pliku _lokalny_v2 (v1 nie jest nadpisywany).
Wynik: media/E01_sc9/wideo/UJ13-02_ekran_<W>_lokalny_v1.mp4 (+ .meta.json, maska, warstwa naglowka)."""
import sys, os, json, hashlib, subprocess, shutil, tempfile
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
G = 'media/grafika_seedream/E01_sc9_sc10/'
KLIP = 'media/E01_sc9/wideo/UJ13-02.mp4'
NAK = 'media/E01_sc9/montaz/naklad_sc9/'
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
OBRAZ = {'A': G + 'E01_SC09_UJ13-02_ekran_A_v1.png', 'B': G + 'E01_SC09_UJ13-02_ekran_B_v1.png'}
BAND = {'A': (96, 886, 2464, 1080), 'B': (190, 890, 2464, 1076)}   # (x0,y0,x1,y1) w obrazie ekranu 2560x1440: puste pole na naglowek
QUAD = [[151.76, 91.48], [714.16, 89.60], [725.71, 425.08], [132.70, 419.67]]  # TL,TR,BR,BL w klatce 854x480 (z mediany klatek, przejscia progu jasnosci 80 / 255)
SS = 4
def sha(p): return hashlib.sha256(open(os.path.join(REPO, p) if not os.path.isabs(p) else p, 'rb').read()).hexdigest()

def warstwa_naglowka(wariant, jezyk):
    tekst = open(os.path.join(REPO, NAK, f'TE01_{jezyk}.txt'), encoding='utf-8').read().strip()
    x0, y0, x1, y1 = BAND[wariant]; w, h = x1 - x0, y1 - y0
    best = None
    for fs in range(120, 30, -2):
        f = ImageFont.truetype(FONT, fs)
        if ' -- ' in tekst:   # podzial po "--" jak w karcie (naglowek dwuwierszowy)
            a_, b_ = tekst.split(' -- ', 1); lines = [a_ + ' --', b_]
            if any(f.getlength(l) > w for l in lines): continue
        else:   # zawijanie wywazone: podzial na <=2 wiersze o mozliwie rownej szerokosci (bez sieroty w drugim wierszu)
            words = tekst.split(' ')
            if f.getlength(tekst) <= w: lines = [tekst]
            else:
                cand = [(max(f.getlength(' '.join(words[:i])), f.getlength(' '.join(words[i:]))), [' '.join(words[:i]), ' '.join(words[i:])]) for i in range(1, len(words))]
                lines = min(cand, key=lambda c: c[0])[1]
                if any(f.getlength(l) > w for l in lines): continue
        lh = int(fs * 1.18)
        if len(lines) <= 2 and lh * len(lines) <= h: best = (f, lines, lh, fs); break
    f, lines, lh, fs = best
    # rownomierny podzial na 2 wiersze przy tym rozmiarze (pierwszy wiersz nie krotszy niz drugi)
    lay = Image.new('RGBA', (2560, 1440), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    y = y0 + (h - lh * len(lines)) // 2
    for ln in lines:
        d.text((x0, y), ln, font=f, fill=(35, 37, 43, 255)); y += lh
    return lay, tekst, lines, fs

def main(a):
    W = a[a.index('--wariant') + 1]; J = a[a.index('--jezyk') + 1] if '--jezyk' in a else 'pl'
    G_J = float(a[a.index('--jasnosc') + 1]) if '--jasnosc' in a else 1.0
    wer = 'v1' if G_J == 1.0 else 'v2'
    suf = '' if J == 'pl' else '_' + J
    tmp = tempfile.mkdtemp(prefix='uj1302_')
    os.makedirs(tmp + '/in'); os.makedirs(tmp + '/out')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-i', os.path.join(REPO, KLIP), tmp + '/in/f_%03d.png'])
    fr = [cv2.imread(f'{tmp}/in/f_{i:03d}.png').astype(np.float32) for i in range(1, 98)]
    fr = np.stack(fr); T, H, Wd, _ = fr.shape
    med = np.median(fr, axis=0)
    # --- obraz ekranu + warstwa naglowka
    base = Image.open(os.path.join(REPO, OBRAZ[W])).convert('RGB')
    if base.size != (2560, 1440): base = base.resize((2560, 1440), Image.LANCZOS)
    lay, tekst, lines, fs = warstwa_naglowka(W, J)
    lay_p = G + f'E01_SC09_UJ13-02_naglowek_TE01_{J}_{W}_warstwa.png'; lay.save(os.path.join(REPO, lay_p))
    comp = Image.alpha_composite(base.convert('RGBA'), lay).convert('RGB')
    S = np.asarray(comp).astype(np.float32)[:, :, ::-1] / 255.0   # BGR 0-1
    # --- geometria (nadprobkowanie SS x)
    q = np.array(QUAD, np.float32)
    src = np.array([[0, 0], [2559, 0], [2559, 1439], [0, 1439]], np.float32)
    M = cv2.getPerspectiveTransform(src, (q + 0.5) * SS - 0.5)
    Sw = cv2.warpPerspective(S, M, (Wd * SS, H * SS), flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    Sw = cv2.resize(cv2.GaussianBlur(Sw, (0, 0), SS * 0.45), (Wd, H), interpolation=cv2.INTER_AREA)
    cov = np.zeros((H * SS, Wd * SS), np.uint8)
    cv2.fillConvexPoly(cov, np.round(((q + 0.5) * SS - 0.5) * 16).astype(np.int32), 255, lineType=cv2.LINE_AA, shift=4)
    cov = cv2.resize(cov, (Wd, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
    inner = cov > 0.999
    M1 = cv2.dilate((cov > 0).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2).astype(bool)   # maska zmian = ekran + 2 px
    # --- oswietlenie ekranu z oryginalu: kolor i pole jasnosci "bialej" strony
    gm = cv2.cvtColor(med.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
    er = cv2.erode(inner.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    ref = np.median(med[er & (gm > 170)], axis=0)
    ok = (er & (np.abs(gm - np.median(gm[er & (gm > 170)])) < 14)).astype(np.float32)
    num = cv2.GaussianBlur(med * ok[..., None], (0, 0), 30); den = cv2.GaussianBlur(ok, (0, 0), 30)[..., None] + 1e-4
    illum = num / den; illum = illum / ref   # pole wzgledne ~1
    illum = np.where(den > 0.02, illum, 1.0)
    illum = np.clip(illum, 0.85, 1.1)
    new0 = Sw * ref[None, None, :] * illum * 0.97 * G_J   # 255 -> kolor bieli oryginalnego ekranu
    # ziarno statyczne: dopasowane do ziarna wysokiej czestotliwosci oryginalnej strony
    hp = med - cv2.GaussianBlur(med, (0, 0), 1.5)
    sig_static = float(np.std(hp[er & (ok > 0.5)]))
    rng = np.random.default_rng(1302)
    grain = rng.normal(0, sig_static, (H, Wd, 1)).astype(np.float32) * 0.8
    new0 = new0 + grain
    # --- tlo-bezel (poza ekranem) do krawedzi: inpaint spoza maski
    out_max = {'tl': 0}
    deg = []; outside_changed = 0; max_out = 0
    gain_mask = er & (ok > 0.5)
    for t in range(T):
        f = fr[t]
        gt = float(np.mean(f[gain_mask]) / np.mean(med[gain_mask]))
        resid = f - gt * med
        resid_hp = resid - cv2.GaussianBlur(resid, (0, 0), 2.0)
        new = new0 * gt + resid_hp
        hole = cv2.dilate(M1.astype(np.uint8), np.ones((3, 3), np.uint8)) * 255
        bez = cv2.inpaint(np.clip(f, 0, 255).astype(np.uint8), hole, 3, cv2.INPAINT_TELEA).astype(np.float32)
        c3 = cov[..., None]
        mixed = c3 * new + (1 - c3) * bez
        out = f.copy(); out[M1] = mixed[M1]
        out = np.clip(np.round(out), 0, 255).astype(np.uint8)
        cv2.imwrite(f'{tmp}/out/f_{t+1:03d}.png', out)
        ch = np.any(out != np.clip(np.round(f), 0, 255).astype(np.uint8), axis=2)
        outside_changed += int(ch[~M1].sum())
    # --- skladanie w przestrzeni YUV 4:2:0: poza maska bajty ORYGINALNEGO dekodu bez zmian; w masce wynik; kodowanie bezstratne (qp 0)
    ysz = Wd * H; fsz = ysz * 3 // 2
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(REPO, KLIP), '-f', 'rawvideo', '-pix_fmt', 'yuv420p', tmp + '/orig.yuv'])
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', tmp + '/out/f_%03d.png', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', tmp + '/edit.yuv'])
    O = np.fromfile(tmp + '/orig.yuv', np.uint8).reshape(T, fsz); E = np.fromfile(tmp + '/edit.yuv', np.uint8).reshape(T, fsz)
    Mc = M1[::2, ::2]; R = O.copy()
    for t in range(T):
        Y = R[t, :ysz].reshape(H, Wd); Y[M1] = E[t, :ysz].reshape(H, Wd)[M1]
        for k in range(2):
            o = ysz + k * (ysz // 4); P = R[t, o:o + ysz // 4].reshape(H // 2, Wd // 2); P[Mc] = E[t, o:o + ysz // 4].reshape(H // 2, Wd // 2)[Mc]
    R.tofile(tmp + '/res.yuv')
    wyj = f'media/E01_sc9/wideo/UJ13-02_ekran_{W}_lokalny_{wer}{suf}.mp4'
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{Wd}x{H}', '-framerate', '24', '-i', tmp + '/res.yuv',
                           '-c:v', 'libx264', '-preset', 'slow', '-qp', '0', '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart', os.path.join(REPO, wyj)])
    # pomiar: dekod wyniku vs dekod oryginalu (surowe YUV i RGB), poza maska
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(REPO, wyj), '-f', 'rawvideo', '-pix_fmt', 'yuv420p', tmp + '/dec.yuv'])
    D = np.fromfile(tmp + '/dec.yuv', np.uint8).reshape(T, fsz)
    d_out_max = 0; d_out_mean = 0.0; n_diff_px = 0
    for t in range(T):
        dy = np.abs(D[t, :ysz].astype(np.int16) - O[t, :ysz]).reshape(H, Wd)[~M1]
        du = np.abs(D[t, ysz:].astype(np.int16) - O[t, ysz:])
        dcm = np.concatenate([du[:ysz // 4].reshape(H // 2, Wd // 2)[~Mc], du[ysz // 4:].reshape(H // 2, Wd // 2)[~Mc]])
        d_out_max = max(d_out_max, int(dy.max()), int(dcm.max())); n_diff_px += int((dy > 0).sum() + (dcm > 0).sum())
    d_in = float(np.mean(np.abs(D[:, :ysz].astype(np.int16) - O[:, :ysz]).reshape(T, H, Wd)[:, M1]))
    maska_p = G + f'E01_SC09_UJ13-02_ekran_maska.png'
    cv2.imwrite(os.path.join(REPO, maska_p), (M1.astype(np.uint8) * 255))
    ys, xs = np.where(M1)
    meta = {'zadanie': 'ECHO-335 UJ13-02: lokalne wstawienie obrazu ekranu portalu, wariant ' + W, 'koszt_usd_lokalnie': 0.0,
            'skrypt': 'media/E01_sc9/montaz/ekran_UJ13-02_zloz.py', 'klip_wejscie': KLIP, 'klip_wejscie_sha256': sha(KLIP), 'klip_wyjscie': wyj, 'klip_wyjscie_sha256': sha(wyj),
            'obraz_ekranu': OBRAZ[W], 'obraz_ekranu_sha256': sha(OBRAZ[W]), 'warstwa_naglowka': lay_p, 'warstwa_naglowka_sha256': sha(lay_p),
            'naglowek': {'jezyk': J, 'plik_tekstu': NAK + f'TE01_{J}.txt', 'tekst': tekst, 'wiersze': lines, 'czcionka': 'DejaVu Sans Bold', 'rozmiar_px_w_obrazie_2560': fs},
            'prostokat_ekranu_klatka_854x480_TL_TR_BR_BL': QUAD, 'maska': maska_p, 'maska_sha256': sha(maska_p),
            'bbox_maski_x0_y0_x1_y1': [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], 'piksele_maski': int(M1.sum()), 'maska_opis': 'wielokat ekranu (antyaliasing) + 2 px marginesu na krawedz',
            'klatki': int(T), 'zmienione_piksele_poza_maska_RGB_przed_skladaniem': outside_changed,
            'po_kodowaniu_poza_maska': {'max_roznica_poziomow_YUV': d_out_max, 'probki_YUV_rozne_lacznie': n_diff_px, 'metoda': 'skladanie w YUV 4:2:0 z oryginalnego dekodu, kodowanie bezstratne qp 0'}, 'srednia_zmiana_jasnosci_w_masce': round(d_in, 2),
            'ziarno_statyczne_sigma': round(sig_static, 3), 'kolor_bieli_ekranu_BGR': [round(float(v), 1) for v in ref], 'nakladka_montazowa': 'patrz RAPORT_EKRAN_UJ13-02.md', 'jasnosc_wspolczynnik': G_J, 'wersja': wer}
    if wer == 'v2':
        sel = np.zeros((H, Wd), bool); sel[M1] = True
        def luma_klipu(path):
            subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(REPO, path), '-f', 'rawvideo', '-pix_fmt', 'gray', tmp + '/g.raw'])
            g = np.fromfile(tmp + '/g.raw', np.uint8).reshape(-1, H, Wd)[:, M1]; return float(g.mean()), float((g >= 250).mean())
        l0, s0 = luma_klipu(KLIP); l2, s2 = luma_klipu(wyj)
        meta['luma_w_masce'] = {'oryginal': round(l0, 2), 'v2': round(l2, 2), 'udzial_pikseli_ge250_oryginal': round(s0, 5), 'udzial_pikseli_ge250_v2': round(s2, 5)}
    json.dump(meta, open(os.path.join(REPO, wyj.replace('.mp4', '.meta.json')), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({k: meta[k] for k in ('klip_wyjscie', 'bbox_maski_x0_y0_x1_y1', 'piksele_maski', 'zmienione_piksele_poza_maska_RGB_przed_skladaniem', 'po_kodowaniu_poza_maska', 'naglowek')}, ensure_ascii=False))
    shutil.rmtree(tmp)
if __name__ == '__main__': main(sys.argv[1:])
