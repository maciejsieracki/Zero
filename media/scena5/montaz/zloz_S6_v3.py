#!/usr/bin/env python3
"""Scena 6 v3 (ZERO-E01-S6-WIDEO-007 runda 3; ECHO-185). Koszt 0, obraz i czasy jak v2 (zloz_S6_v2.py). Zmiany:
 1) tlo sali (A.bed(), tam sa tez klawiatury wplecione w tlo) -6 dB oraz oba osobne efekty klawiatury
    ('Marta pisze na klawiaturze (notatka)', 'klawisze - powrot do pracy') -6 dB (cel -47 -> -53 LUFS);
    dialog, radio, efekty zdarzen bez zmian;
 2) napis "Karolina" w plaszczyznie ekranu telefonu UJ7-04: zmierzone na klatkach K 1,3/1,5/1,8 (maska bieli ekranu):
    os dluga (krawedzie boczne ekranu) 17 st. od pionu (dol w prawo), krawedz dolna ekranu 10 st. (wznosi sie w prawo);
    linia pisma wzdluz krotkiej osi (10 st.), pionowe kreski liter wzdluz osi dlugiej (17 st.) -> przeksztalcenie afiniczne
    (perspektywa ekranu), ten sam srodek, rozmiar i czas co v2.
Muzyka: miks_muzyka_S6_v3.py (rampa wejscia 0,5 s od faktycznego poczatku dzwieku w pliku muzyki).
Uruchamiac z katalogu repozytorium: python3 media/scena5/montaz/zloz_S6_v3.py"""
import json, math, os, sys
sys.path.insert(0, 'media/scena5/montaz'); sys.path.insert(0, 'narzedzia')
import zloz_S6_v2 as V2
from PIL import Image, ImageDraw, ImageFont
A = V2.A; V1 = V2.V1
OUTV = 'media/scena5/montaz/SCENA6_v3_bez_muzyki.mp4'
OUTJ = 'media/scena5/montaz/S6_os_v3.json'
TLO_DB = -6.0
KLAWISZE = ('Marta pisze na klawiaturze (notatka)', 'klawisze - powrot do pracy')
V2.NAPIS = dict(V2.NAPIS, kat=None, kat_linii_pisma=10.0, kat_osi_dlugiej_od_pionu=17.0)
NAPIS = V2.NAPIS

def napis_png():
    s = 4; f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', NAPIS['rozmiar'] * s)
    w, h = 120 * s, 40 * s; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bb = d.textbbox((0, 0), NAPIS['tekst'], font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text(((w - tw) / 2 - bb[0], (h - th) / 2 - bb[1]), NAPIS['tekst'], font=f, fill=NAPIS['kolor'])
    a_s = math.radians(NAPIS['kat_linii_pisma']); a_l = math.radians(NAPIS['kat_osi_dlugiej_od_pionu'])
    # wyjscie (x,y) = srodek + u*(cos a_s, -sin a_s) + v*(sin a_l, cos a_l); PIL potrzebuje odwrotnosci
    m11, m12, m21, m22 = math.cos(a_s), math.sin(a_l), -math.sin(a_s), math.cos(a_l)
    det = m11 * m22 - m12 * m21; i11, i12, i21, i22 = m22 / det, -m12 / det, -m21 / det, m11 / det
    W, H = 140 * s, 80 * s; cx, cy = W / 2, H / 2
    data = (i11, i12, w / 2 - i11 * cx - i12 * cy, i21, i22, h / 2 - i21 * cx - i22 * cy)
    out = im.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)
    out = out.crop(out.getbbox()) if out.getbbox() else out
    # wysrodkowanie wg srodka prostokata tekstu (bbox po przeksztalceniu jest symetryczny wzgledem srodka)
    out = out.resize((max(1, out.width // s), max(1, out.height // s)), Image.LANCZOS)
    p = os.path.join(A.TMP, 'karolina3.png'); out.save(p)
    return p, (NAPIS['srodek'][0] - out.width // 2, NAPIS['srodek'][1] - out.height // 2)

V2.napis_png = napis_png

_build = A.Z.build
def build_tlo(out, total, bg, bg_gain, dialog_groups, events):
    return _build(out, total, bg, bg_gain + TLO_DB, dialog_groups, events)

def ef_klawisze(lst):
    return [(o, src, a, b, u, tc, (cl + TLO_DB if o in KLAWISZE and cl is not None else cl), cp)
            for o, src, a, b, u, tc, cl, cp in lst]

def main():
    A.EF[:] = ef_klawisze(A.EF); A.EF_V2[:] = ef_klawisze(A.EF_V2)
    A.Z.build = build_tlo
    v, rows = V2.wideo(); a, tl = V2.dzwiek()
    V1.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
            '-ar', '48000', '-t', str(V2.TOTAL), '-movflags', '+faststart', OUTV])
    json.dump(dict(opis='Scena 6 v3: os montazu (obraz + dzwiek), ZERO-E01-S6-WIDEO-007 runda 3 (ECHO-185)', dlugosc_s=V2.TOTAL,
                   fps=V2.FPS, zmiany_wzgledem_v2=dict(tlo_sali_dB=TLO_DB, klawisze_dB=TLO_DB, klawisze=list(KLAWISZE),
                   napis='przeksztalcenie afiniczne w plaszczyzne ekranu (linia pisma 10 st., os dluga 17 st.)'),
                   przesuniecia_obrazu_w_klipie_s={k: round(x, 3) for k, x in V2.D.items()}, napis=NAPIS, ujecia=rows,
                   zdarzenia=sorted(tl, key=lambda e: e['start_s'])), open(OUTJ, 'w'), ensure_ascii=False, indent=1)
    print('OK', OUTV, V2.TOTAL)

if __name__ == '__main__':
    main()
