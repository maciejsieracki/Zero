#!/usr/bin/env python3
"""Montaz wstawki T-10 v2 (ZERO-E01-T10-WIDEO-010 runda 2; ocena OCENA_wideo_T10_v1.md K3a/K5). Koszt 0.
Zmiany wzgledem v1 (reszta bez zmian, ponizej opis v1): (1) dzingiel BEZ filtra "telewizor" i POZA limiterem: stale
wzmocnienie -18,8 dB wzgledem pliku dzingla (wariant A orkiestratora; pomiar metoda Evaluatora: regresja (z muzyka - bez
muzyki) wzgledem surowego pliku), dokladany do gotowej sciezki bez muzyki (amix bez normalizacji, bez limitera); rampa 0,5 s;
(2) UJ6-03: tempo 0,878x (x1,135) przez interpolacje ruchu (minterpolate mci) zamiast powtarzania klatek.
Opis v1:
Obraz (28,5 s, 854x480, 24 kl/s): UJ6-01 0-4 (klip 0-4,0) | UJ6-02 4-16 (klip 0-12,0) | UJ6-03 16-23,5 (klip zwolniony
x1,135, wycinek 0,40-7,90 czasu zwolnionego = 0,352-6,960 klipu) | UJ6-04 23,5-28,5 (klip 0-5,0).
UJ6-03 zwolnione, bo ruch ust w klipie (0,79-5,67 s = 4,88 s, pomiar_ust_T10.py) jest krotszy od kwestii w nagraniu
(plik 104: 11,41-16,95 = 5,54 s); 5,54/4,88 = 1,135. Dzwiek nie jest rozciagany.
Pasek "WHO — POSIEDZENIE KRYZYSOWE" (ECHO-186) przez CALA wstawke: dolny pasek serwisu, bez logo kanalu i marek.
Dzwiek (zrodla jak zloz_audio_T10.py / T10_audio.mp3, ale z nowym dzinglem i ulozeniem fraz do ust):
 - glos: plik 104 (Melania PL, "Wu Ha O"), piec kawalkow przesunietych TYLKO w ciszy (ciecia w pauzach pliku):
   A plik 0-4,58 od 4,45 s (mowa 4,51; usta od 4,46 wg klatek, 4,63 wg detektora - srodek); B plik 4,58-5,45 od 9,44 s ("Temat" 9,71); C plik 5,55-9,28 od 10,33 s
   ("niezidentyfikowane" 10,72; o 0,08 s wczesniej niz B); D plik 9,45-11,20 od 14,095 s ("i Skandynawii" 14,175; pauza
   po "Francji" 0,25 -> 0,13 s, bo usta otwieraja sie na 14,12 s - kontrola_ust_T10_v1.py, obejrzane klatki);
   E plik 11,20-17,20 od 16,287 s ("Rzecznik" 16,497).
 - dzingiel TV E01_M_wstawkaT10_dzingiel_TV_v1 (Q11 B, ECHO-166): od 0 s, filtr "telewizor" 200-6000 Hz, poziom wzorca
   sceny 5 przed dialogiem (-18,84 dB, ECHO-184), rampa wejscia 0,5 s; konczy sie (4,0 s) przed pierwszym slowem (4,51 s).
 - tlo studia S6_tlo_studio_TV (to samo co w T10_audio) o polowe ciszej niz w T10_audio (x3,0 -> x1,5; ECHO-185).
 - szelest kartki S2_teczka_papiery na zmierzonym odwroceniu kartki w UJ6-04 (klip 0,4-1,8 s).
Wyjscia: media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV.mp4 (+.json), media/wstawkaT10/montaz/
T10_v1_bez_muzyki.mp4 (bez dzingla), T10_os_v1.json. Uruchamiac z katalogu repozytorium: python3 -I media/wstawkaT10/montaz/zloz_T10_v2.py"""
import json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 854, 480, 24
V = 'media/wstawkaT10/wideo/'
G = 'media/elevenlabs_historia/104_1796462217_PQw4j7YWyRPYDj4mf6uC.mp3'
TLO = 'media/elevenlabs_projekt/tla/S6_tlo_studio_TV_2026-12-05T09-01-58.mp3'
JING = 'media/muzyka/E01/E01_M_wstawkaT10_dzingiel_TV_v1.mp3'
PAP = 'media/elevenlabs_nowe/efekty/S2_teczka_papiery.mp3'
OUT = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v2'
BEZ = 'media/wstawkaT10/montaz/T10_v2_bez_muzyki.mp4'
OS = 'media/wstawkaT10/montaz/T10_os_v2.json'
SLOW = 1.135
# ujecie, plik, setpts, wycinek (czas po zwolnieniu), start w wstawce
SHOTS = [('UJ6-01', 'UJ6-01_v1.mp4', 1.0, 0.0, 4.0, 0.0),
         ('UJ6-02', 'UJ6-02_v1.mp4', 1.0, 0.0, 12.0, 4.0),
         ('UJ6-03', 'UJ6-03_v1.mp4', SLOW, 0.40, 7.90, 16.0),
         ('UJ6-04', 'UJ6-04_v1.mp4', 1.0, 0.0, 5.0, 23.5)]
T = 28.5
# kawalki glosu: (plik od, plik do, start w wstawce)
VOICE = [(0.0, 4.58, 4.45), (4.58, 5.45, 9.44), (5.55, 9.28, 10.33), (9.45, 11.20, 14.095), (11.20, 17.20, 16.287)]
GV = 0.85                    # glos jak w T10_audio
TLO_V = 1.5                  # T10_audio: 3.0; ECHO-185: o polowe ciszej
JING_DB = -18.8              # wzgledem surowego pliku dzingla (ECHO-184, wariant A orkiestratora)
PAP_AT, PAP_V = 23.5 + 0.45, 0.2
TEXT = 'WHO — POSIEDZENIE KRYZYSOWE'
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def run(c):
    subprocess.run(c, check=True)


def pasek(p):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0, y1 = 384, 446                                   # pasek 62 px (13% wysokosci kadru)
    d.rectangle([0, y0, W, y1], fill=(14, 30, 74, 235))  # granat
    d.rectangle([0, y0 - 4, W, y0 - 1], fill=(200, 24, 32, 255))  # czerwona linia nad paskiem
    d.rectangle([0, y0, 16, y1], fill=(200, 24, 32, 255))         # czerwony akcent z lewej
    f = ImageFont.truetype(FONT, 33)
    bb = d.textbbox((0, 0), TEXT, font=f)
    d.text((34, (y0 + y1) / 2 - (bb[1] + bb[3]) / 2), TEXT, font=f, fill=(255, 255, 255, 255))
    im.save(p)


def main():
    tmp = tempfile.mkdtemp(prefix='t10_')
    png = os.path.join(tmp, 'pasek.png'); pasek(png)
    # obraz
    parts = []
    for i, (u, f, sp, a, b, st) in enumerate(SHOTS):
        q = os.path.join(tmp, f'{i}.mp4'); n = round((b - a) * FPS)
        run(['ffmpeg', '-v', 'error', '-y', '-i', V + f, '-vf',
             (f'setpts={sp}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' if sp != 1.0 else f'setpts={sp}*PTS,fps={FPS},') +
             f'trim={a}:{b + 1},setpts=PTS-STARTPTS,scale={W}:{H},setsar=1', '-an',
             '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', q])
        parts.append(q)
    lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    raw = os.path.join(tmp, 'raw.mp4'); run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', raw])
    vid = os.path.join(tmp, 'v.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-loop', '1', '-framerate', str(FPS), '-i', png, '-filter_complex',
         '[0][1]overlay=0:0:shortest=1,format=yuv420p[o]', '-map', '[o]', '-frames:v', str(round(T * FPS)),
         '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p', vid])
    # dzwiek
    jg = 10 ** (JING_DB / 20)
    fl = [f'[1]atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,volume={TLO_V},afade=t=in:d=0.3,afade=t=out:st={T - 0.5}:d=0.5[tlo]',
          f'[3]atrim=0.6:2.0,asetpts=PTS-STARTPTS,aresample=48000,volume={PAP_V},afade=t=out:st=1.0:d=0.4,adelay={int(PAP_AT * 1000)}|{int(PAP_AT * 1000)}[p]']
    lab = ['[tlo]', '[p]']
    for i, (a, b, st) in enumerate(VOICE):
        fl.append(f'[2]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,volume={GV},adelay={int(round(st * 1000))}|{int(round(st * 1000))}[g{i}]')
        lab.append(f'[g{i}]')
    base = ['-f', 'lavfi', '-t', str(T), '-i', 'anullsrc=r=48000:cl=stereo', '-stream_loop', '-1', '-i', TLO, '-i', G, '-i', PAP]
    a_bez = os.path.join(tmp, 'a_bez.wav')
    run(['ffmpeg', '-v', 'error', '-y'] + base + ['-filter_complex', ';'.join(fl) + ';[0]' + ''.join(lab) +
         f'amix=inputs={len(lab) + 1}:normalize=0:duration=first,alimiter=limit=0.9:level=0[a]', '-map', '[a]', a_bez])
    a_muz = os.path.join(tmp, 'a_muz.wav')  # dzingiel dokladany PO limiterze sciezki bez muzyki, bez filtra i normalizacji
    run(['ffmpeg', '-v', 'error', '-y', '-i', a_bez, '-i', JING, '-filter_complex',
         f'[1]aresample=48000,volume={jg:.6f},afade=t=in:d=0.5,apad[j];[0][j]amix=inputs=2:normalize=0:duration=first[a]',
         '-map', '[a]', '-c:a', 'pcm_f32le', a_muz])
    for a, o in ((a_bez, BEZ), (a_muz, OUT + '.mp4')):
        run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
             '-b:a', '192k', '-t', str(T), '-movflags', '+faststart', o])
    os_ = dict(opis='Wstawka T-10 v2: os montazu (ZERO-E01-T10-WIDEO-010 runda 2)', dlugosc_s=T, fps=FPS,
               ujecia=[dict(ujecie=u, plik=f, zwolnienie=sp, wycinek_po_zwolnieniu_s=[a, b], wycinek_klipu_s=[round(a / sp, 3), round(b / sp, 3)],
                            od_s=st, do_s=round(st + b - a, 3)) for u, f, sp, a, b, st in SHOTS],
               glos=dict(plik=G, wzmocnienie=GV, kawalki=[dict(plik_od_s=a, plik_do_s=b, start_s=st) for a, b, st in VOICE]),
               frazy_mowy_s=[[4.51, 8.76, 'Światowa Organizacja Zdrowia zwołała dziś nadzwyczajne posiedzenie w Genewie.'],
                             [9.71, 10.10, 'Temat:'], [10.72, 14.06, 'niezidentyfikowane zachorowania wśród mężczyzn w Niemczech, Francji'],
                             [14.175, 15.435, 'i Skandynawii.'], [16.497, 22.037, 'Rzecznik WHO zapewnił, że sytuacja jest monitorowana i nie ma podstaw do niepokoju.']],
               pasek=dict(tekst=TEXT, od_s=0.0, do_s=T, y_px=[384, 446], font='DejaVu Sans Bold 33 px'),
               dzingiel=dict(plik=JING, od_s=0.0, do_s=4.05, poziom_dB_wzgledem_pliku=JING_DB, filtr='brak', limiter='brak (dokladany po limiterze)', rampa_wejscia_s=0.5),
               tlo=dict(plik=TLO, wzmocnienie=TLO_V, uwaga='T10_audio x3,0; ECHO-185 o polowe ciszej'),
               szelest=dict(plik=PAP, od_s=PAP_AT, wzmocnienie=PAP_V, ruch_kartki_w_obrazie_s=[23.9, 25.3]))
    json.dump(os_, open(OS, 'w'), ensure_ascii=False, indent=1)
    json.dump(dict(plik=os.path.basename(OUT) + '.mp4', temat='ZERO-E01-T10-WIDEO-010', wersja='v2', os=OS,
                   bez_muzyki=BEZ, skrypt='media/wstawkaT10/montaz/zloz_T10_v2.py', **{k: os_[k] for k in ('dlugosc_s', 'pasek', 'dzingiel', 'tlo')}),
              open(OUT + '.json', 'w'), ensure_ascii=False, indent=1)
    print('OK', OUT + '.mp4', BEZ)


if __name__ == '__main__':
    main()
