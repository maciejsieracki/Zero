#!/usr/bin/env python3
"""Montaz wstawki T-10 v3 (ZERO-E01-T10-WIDEO-010 runda 3; ECHO-189, ECHO-190, ECHO-191). Koszt montazu 0.
Zmiany wzgledem v2 (zloz_T10_v2.py):
 1. ECHO-189: kwestia F5 z "WHO" z nowego nagrania media/wstawkaT10/audio/WHO_T10_proba1.mp3 (zapis "wu-ha-o", ten sam glos,
    model i ustawienia co take 104), wzmocnienie dobrane do LUFS F5 z take'u 104 (-22,4 vs -21,1 LUFS -> -1,3 dB).
    Mowa w pliku 0,12-5,73 s (5,61 s); ruch ust UJ6-03 0,79-5,67 s klipu -> tempo obrazu x1,15 (minterpolate mci).
 2. ECHO-190 (bez uklonu): UJ6-01 - w klipie prezenterka opuszcza glowe 0,25-2,4 s (patrzy w kartki; wlasciciel odebral to jak
    uklon). Uzyty tylko neutralny fragment 2,75-4,0 s (siedzi prosto, patrzy w kamere), odtwarzany tam i z powrotem do 4,75 s
    (prawie nieruchomy kadr - zawrocenie ruchu niewidoczne). UJ6-03: lekkie kiwniecie/opuszczenie brody 6,25-7,0 s klipu
    wyciete (wycinek konczy sie na 6,20 s klipu). Dlugosc calosci zachowana (28,47 s), wszystko po UJ6-01 przesuniete o +0,75 s.
 3. ECHO-191: dzingiel E01_M_wstawkaT10_dzingiel_TV_v2c (rytmiczne pipniecia + akord), -18,8 dB wzgledem pliku, bez filtra
    i limitera, rampa 0,5 s, wygaszenie 3,9-4,0 s; konczy sie przed pierwszym slowem (5,26 s).
 4. Szelest: podniesienie kartki (plik papierow 0,6-1,1 s) + ciche odlozenie (1,05-1,45 s, uderzenie 1,2 s) na zmierzonym
    momencie z klatek (UJ6-04 klip ok. 1,7 s).
Pasek WHO, tlo studia, glos F1-F4 jak v2. Uruchamiac z katalogu repozytorium: python3 -I media/wstawkaT10/montaz/zloz_T10_v3.py"""
import json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 854, 480, 24
V = 'media/wstawkaT10/wideo/'
G = 'media/elevenlabs_historia/104_1796462217_PQw4j7YWyRPYDj4mf6uC.mp3'
G2 = 'media/wstawkaT10/audio/WHO_T10_proba1.mp3'
TLO = 'media/elevenlabs_projekt/tla/S6_tlo_studio_TV_2026-12-05T09-01-58.mp3'
JING = 'media/muzyka/E01/E01_M_wstawkaT10_dzingiel_TV_v2c.mp3'
PAP = 'media/elevenlabs_nowe/efekty/S2_teczka_papiery.mp3'
OUT = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v3'
BEZ = 'media/wstawkaT10/montaz/T10_v3_bez_muzyki.mp4'
OS = 'media/wstawkaT10/montaz/T10_os_v3.json'
SLOW = 1.15
D1 = 0.75                    # wydluzenie UJ6-01 (4,0 -> 4,75 s)
# ujecie, plik, tempo (setpts), wycinek (czas po zwolnieniu), start w wstawce
SHOTS = [('UJ6-02', 'UJ6-02_v1.mp4', 1.0, 0.0, 12.0, 4.0 + D1),
         ('UJ6-03', 'UJ6-03_v1.mp4', SLOW, 0.41, 7.13, 16.0 + D1),
         ('UJ6-04', 'UJ6-04_v1.mp4', 1.0, 0.0, 5.0, 16.0 + D1 + 6.72)]
U1 = (2.75, 4.0, 4.0 + D1)   # UJ6-01: neutralny fragment klipu, tam i z powrotem, dlugosc ujecia
T = round(SHOTS[-1][5] + 5.0, 3)
# kawalki glosu: (plik, plik od, plik do, start w wstawce, wzmocnienie)
GV = 0.85; GV2 = round(GV * 10 ** (-1.3 / 20), 4)
VOICE = [(G, 0.0, 4.58, 4.45 + D1, GV), (G, 4.58, 5.45, 9.44 + D1, GV), (G, 5.55, 9.28, 10.33 + D1, GV),
         (G, 9.45, 11.20, 14.095 + D1, GV), (G2, 0.0, 6.16, 16.0 + D1 + 0.5 - 0.12, GV2)]
TLO_V = 1.5
JING_DB = -18.8
U4 = SHOTS[2][5]
PAP1 = (0.6, 1.1, U4 + 0.45, 0.2)      # podniesienie i odwrocenie kartki (klip 0,4-1,3)
PAP2 = (1.05, 1.45, U4 + 1.55, 0.12)   # odlozenie (uderzenie pliku 1,2 s -> klip 1,70 s)
TEXT = 'WHO — POSIEDZENIE KRYZYSOWE'
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MCI = 'minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1'


def run(c):
    subprocess.run(c, check=True)


def pasek(p):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0, y1 = 384, 446
    d.rectangle([0, y0, W, y1], fill=(14, 30, 74, 235))
    d.rectangle([0, y0 - 4, W, y0 - 1], fill=(200, 24, 32, 255))
    d.rectangle([0, y0, 16, y1], fill=(200, 24, 32, 255))
    f = ImageFont.truetype(FONT, 33)
    bb = d.textbbox((0, 0), TEXT, font=f)
    d.text((34, (y0 + y1) / 2 - (bb[1] + bb[3]) / 2), TEXT, font=f, fill=(255, 255, 255, 255))
    im.save(p)


def main():
    tmp = tempfile.mkdtemp(prefix='t10v3_')
    png = os.path.join(tmp, 'pasek.png'); pasek(png)
    parts = []
    # UJ6-01: fragment neutralny tam i z powrotem
    a, b, L = U1; n = round(L * FPS)
    q = os.path.join(tmp, 'u1.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-i', V + 'UJ6-01_v1.mp4', '-filter_complex',
         f'[0]fps={FPS},trim={a}:{b},setpts=PTS-STARTPTS,split=2[f][r0];[r0]reverse[r];[f][r]concat=n=2,split=2[c1][c2];'
         f'[c1][c2]concat=n=2,scale={W}:{H},setsar=1[o]', '-map', '[o]', '-frames:v', str(n),
         '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', q])
    parts.append(q)
    for i, (u, f, sp, a, b, st) in enumerate(SHOTS):
        q = os.path.join(tmp, f'{i}.mp4'); n = round((b - a) * FPS)
        run(['ffmpeg', '-v', 'error', '-y', '-i', V + f, '-vf',
             (f'setpts={sp}*PTS,{MCI},' if sp != 1.0 else f'fps={FPS},') + f'trim={a}:{b + 1},setpts=PTS-STARTPTS,scale={W}:{H},setsar=1',
             '-an', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', q])
        parts.append(q)
    lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    raw = os.path.join(tmp, 'raw.mp4'); run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', raw])
    vid = os.path.join(tmp, 'v.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-loop', '1', '-framerate', str(FPS), '-i', png, '-filter_complex',
         '[0][1]overlay=0:0:shortest=1,format=yuv420p[o]', '-map', '[o]', '-frames:v', str(round(T * FPS)),
         '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p', vid])
    # dzwiek
    ms = lambda s: int(round(s * 1000))
    fl = [f'[1]atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,volume={TLO_V},afade=t=in:d=0.3,afade=t=out:st={T - 0.5}:d=0.5[tlo]']
    lab = ['[tlo]']
    for k, (a, b, st, v) in enumerate((PAP1, PAP2)):
        fl.append(f'[3]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,volume={v},afade=t=in:d=0.03,afade=t=out:st={b - a - 0.1:.2f}:d=0.1,adelay={ms(st)}|{ms(st)}[p{k}]')
        lab.append(f'[p{k}]')
    for i, (src, a, b, st, v) in enumerate(VOICE):
        idx = 2 if src == G else 4
        fl.append(f'[{idx}]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,volume={v},aformat=channel_layouts=stereo,adelay={ms(st)}|{ms(st)}[g{i}]')
        lab.append(f'[g{i}]')
    base = ['-f', 'lavfi', '-t', str(T), '-i', 'anullsrc=r=48000:cl=stereo', '-stream_loop', '-1', '-i', TLO, '-i', G, '-i', PAP, '-i', G2]
    a_bez = os.path.join(tmp, 'a_bez.wav')
    run(['ffmpeg', '-v', 'error', '-y'] + base + ['-filter_complex', ';'.join(fl) + ';[0]' + ''.join(lab) +
         f'amix=inputs={len(lab) + 1}:normalize=0:duration=first,alimiter=limit=0.9:level=0[a]', '-map', '[a]', a_bez])
    jg = 10 ** (JING_DB / 20)
    a_muz = os.path.join(tmp, 'a_muz.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', a_bez, '-i', JING, '-filter_complex',
         f'[1]aresample=48000,volume={jg:.6f},afade=t=in:d=0.5,afade=t=out:st=3.9:d=0.1,apad[j];[0][j]amix=inputs=2:normalize=0:duration=first[a]',
         '-map', '[a]', '-c:a', 'pcm_f32le', a_muz])
    for a, o in ((a_bez, BEZ), (a_muz, OUT + '.mp4')):
        run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
             '-b:a', '192k', '-t', str(T), '-movflags', '+faststart', o])
    uj = [dict(ujecie='UJ6-01', plik='UJ6-01_v1.mp4', wycinek_klipu_s=[U1[0], U1[1]], tryb='tam i z powrotem (bez uklonu 0,25-2,4 s)', od_s=0.0, do_s=U1[2])]
    uj += [dict(ujecie=u, plik=f, zwolnienie=sp, wycinek_po_zwolnieniu_s=[a, b], wycinek_klipu_s=[round(a / sp, 3), round(b / sp, 3)],
                od_s=round(st, 3), do_s=round(st + b - a, 3)) for u, f, sp, a, b, st in SHOTS]
    os_ = dict(opis='Wstawka T-10 v3: os montazu (ZERO-E01-T10-WIDEO-010 runda 3)', dlugosc_s=T, fps=FPS, ujecia=uj,
               glos=dict(kawalki=[dict(plik=s, plik_od_s=a, plik_do_s=b, start_s=round(st, 3), wzmocnienie=v) for s, a, b, st, v in VOICE]),
               frazy_mowy_s=[[round(4.51 + D1, 3), round(8.76 + D1, 3), 'Światowa Organizacja Zdrowia zwołała dziś nadzwyczajne posiedzenie w Genewie.'],
                             [round(9.71 + D1, 3), round(10.10 + D1, 3), 'Temat:'],
                             [round(10.72 + D1, 3), round(14.06 + D1, 3), 'niezidentyfikowane zachorowania wśród mężczyzn w Niemczech, Francji'],
                             [round(14.175 + D1, 3), round(15.435 + D1, 3), 'i Skandynawii.'],
                             [round(16.5 + D1, 3), round(16.5 + D1 + 5.61, 3), 'Rzecznik WHO (wu-ha-o) zapewnił, że sytuacja jest monitorowana i nie ma podstaw do niepokoju.']],
               pasek=dict(tekst=TEXT, od_s=0.0, do_s=T, y_px=[384, 446], font='DejaVu Sans Bold 33 px'),
               dzingiel=dict(plik=JING, od_s=0.0, do_s=4.0, poziom_dB_wzgledem_pliku=JING_DB, filtr='brak', limiter='brak', rampa_wejscia_s=0.5, wygaszenie_s=[3.9, 4.0]),
               tlo=dict(plik=TLO, wzmocnienie=TLO_V),
               szelest=[dict(plik=PAP, wycinek_s=[a, b], od_s=round(st, 3), wzmocnienie=v) for a, b, st, v in (PAP1, PAP2)])
    json.dump(os_, open(OS, 'w'), ensure_ascii=False, indent=1)
    json.dump(dict(plik=os.path.basename(OUT) + '.mp4', temat='ZERO-E01-T10-WIDEO-010', wersja='v3', os=OS, bez_muzyki=BEZ,
                   skrypt='media/wstawkaT10/montaz/zloz_T10_v3.py', **{k: os_[k] for k in ('dlugosc_s', 'pasek', 'dzingiel', 'tlo')}),
              open(OUT + '.json', 'w'), ensure_ascii=False, indent=1)
    print('OK', OUT + '.mp4', BEZ, T)


if __name__ == '__main__':
    main()
