#!/usr/bin/env python3
"""Miks dzwieku ujec sceny 2 (podglad dla wlasciciela). Jedno zrodlo prawdy dla A-E (dalej dopisywac kolejne).
Glosy: Tomek = nagrania wlasciciela z historii ElevenLabs ("Maciej - Calm and Natural"); Marta = kwestie nagrane od nowa
glosem "Alicja" (media/elevenlabs_nowe/E01_S02_marta_czysta). Glos czysty, bez poglosu i efektow (decyzja wlasciciela).
Tlo: S2_tlo_biuro_bez_buczenia.mp3 (ElevenLabs: tylko klawiatury, klikniecia, kartki; po filtrze: 2x gornoprzepustowy 250 Hz,
odszumianie afftdn -60 dB, dolnoprzepustowy 12 kHz - zero buczenia), zapetlone -stream_loop. Efekty: filtr 120 Hz.
Po miksie: kontrola, ze kazde ujecie ma sciezke audio (rejestr bledow). Uzycie: python3 miks_podglad_scena2.py"""
import os, subprocess, json
H = os.path.dirname(os.path.abspath(__file__))
MED = os.path.dirname(H)
EF = os.path.join(MED, 'elevenlabs_nowe/efekty')
HI = os.path.join(MED, 'elevenlabs_historia')
TLO = os.path.join(EF, 'S2_tlo_biuro_bez_buczenia.mp3')
MC = os.path.join(MED, 'elevenlabs_nowe/E01_S02_marta_czysta/izolowane')
OUT = os.path.join(H, 'montaz')
TMP = '/tmp/claude-0/s2_miks'
os.makedirs(TMP, exist_ok=True)
GLOS = 'highpass=f=70,pan=stereo|c0=c0|c1=c0'
# Marta: nagrania po izolatorze glosu ElevenLabs (usuwa poglos/odbicia) + korekcja 'pudelka': -4 dB w 400 Hz, +2 dB w 3,5 kHz
MARTA_EQ = 'equalizer=f=400:t=q:w=1.2:g=-4,equalizer=f=3500:t=q:w=1:g=2'  # czysty glos, bez poglosu (wlasciciel 2026-12-05)
# id: (zapas_s, dlugosc_s, tlo_od_s, [(plik, glosnosc, start_s_po_wycieciu, czy_glos)])
U = {
    'A': (0, 10.04, 0.0, [(os.path.join(EF, 'S2_drzwi_otwarcie.mp3'), 0.2, 5.41, False),
                          (os.path.join(EF, 'S2_drzwi_zamkniecie.mp3'), 0.2, 8.20, False)]),
    'B': (0, 5.085, 10.04, [(os.path.join(HI, '022_1795776945_T9VMZBk9HnTVi7GigAYv.mp3'), 0.67, 1.78, True)]),
    'C': (1.0, 5.0, 15.09, [(os.path.join(MC, 'S2_MARTA_C_wiem.mp3'), 0.67, 1.20, 'marta'),
                            (os.path.join(MED, 'dzwieki_dodatkowe/S2_krzeslo.mp3'), 0.6, 0.03, False)]),
    'D': (1.0, 5.0, 20.09, [(os.path.join(HI, '021_1795776943_WxOSkn8rclTHofDX38aS.mp3'), 0.67, 0.17, True)]),
    'E': (1.0, 3.0, 25.09, [(os.path.join(MC, 'S2_MARTA_E_raport.mp3'), 0.67, 0.10, 'marta')]),
    'F': (1.0, 3.2, 28.09, [(os.path.join(HI, '030_1795776968_tPchUh1XZ1VlSF13Xutz.mp3'), 0.67, 0.25, True)]),
    'G': (0, 5.0, 31.29, [(os.path.join(EF, 'S2_teczka_papiery.mp3'), 0.35, 2.84, False)]),
    'H': (0, 5.0, 36.29, [(os.path.join(EF, 'S2_szafa_zamkniecie.mp3'), 0.1, 2.90, False),
                          (os.path.join(EF, 'S2_raport_podanie.mp3'), 0.6, 3.95, False)]),
    # I: nowa kwestia Marty (ECHO-111 12A, take3, ECHO-120): klip S2-I_aga.mp4 = S2-I od 1,0 s, 0-3,75 s zwolnione x1,3
    # (ruch ust 1,75-3,6 s -> 2,28-4,68 s) + 3,75-4,25 s bez zmian; mowa od 2,28 s (plik: mowa od 0,11 s)
    'I': (0, 5.375, 41.29, [(os.path.join(MC, 'S2_MARTA_I_aga.mp3'), 0.67, 2.17, 'marta')]),
    'J': (0.5, 5.5, 46.665, [(os.path.join(HI, '031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3'), 0.67, 0.20, True),
                            (os.path.join(MC, 'S2_MARTA_J_niewazne.mp3'), 0.67, 1.90, 'marta')]),
    'L': (0, 10.0, 52.165, [(os.path.join(MED, 'dzwieki_dodatkowe/S2_krzeslo.mp3'), 0.6, 5.35, False)]),
}

# przytrzymanie ostatniej klatki (s), gdy kwestia jest dluzsza niz ruch ust w klipie
EXT = {}  # wczesniej {'I': 0.4} dla starej, dlugiej kwestii
SRC = {'I': 'S2-I_aga.mp4'}  # klip zrodlowy inny niz S2-{k}.mp4


def run(c):
    subprocess.run(c, check=True)


parts = []
for k, (zap, dl, t0, ev) in U.items():
    v = os.path.join(H, 'wideo', SRC.get(k, f'S2-{k}.mp4'))
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(zap), '-i', v, '-stream_loop', '2', '-i', TLO]
    fc = [f'[1:a]atrim={t0}:{t0 + dl},asetpts=PTS-STARTPTS,volume=1.8' + (',afade=t=in:d=0.6' if k == 'A' else '') + (f',afade=t=out:st={dl - 1.5}:d=1.5' if k == list(U)[-1] else '') + '[bg]']
    labs = ['[bg]']
    for i, (p, vol, st, glos) in enumerate(ev):
        cmd += ['-i', p]
        n = i + 2
        ms = int(round(st * 1000))
        if glos:
            eq = (MARTA_EQ + ',') if glos == 'marta' else ''
            fc.append(f'[{n}:a]volume={vol},{eq}{GLOS},adelay={ms}|{ms}[e{i}]')
        else:
            fc.append(f'[{n}:a]volume={vol},highpass=f=120,pan=stereo|c0=c0|c1=c0,adelay={ms}|{ms}[e{i}]')
        labs.append(f'[e{i}]')
    fc.append(''.join(labs) + f'amix=inputs={len(labs)}:normalize=0:duration=first[a]')
    o = os.path.join(OUT, f'S2-{k}_z_dzwiekiem.mp4')
    if k in EXT:
        fc.append(f'[0:v]tpad=stop_mode=clone:stop_duration={EXT[k]}[v]')
    run(cmd + ['-filter_complex', ';'.join(fc), '-map', '[v]' if k in EXT else '0:v', '-map', '[a]', '-t', str(dl), '-c:v', 'libx264', '-crf', '18',
               '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-ac', '2', o])
    parts.append(o)
lst = os.path.join(TMP, 'lista.txt')
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
pod = os.path.join(OUT, f'S2_podglad_A-{list(U)[-1]}.mp4')
run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', pod])
for p in parts + [pod]:
    a = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=duration', '-of', 'csv=p=0', p],
                       capture_output=True, text=True).stdout.strip()
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-vn', '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True,
                       text=True).stderr
    mv = [l.split(':')[-1].strip() for l in m.split('\n') if 'mean_volume' in l]
    assert a and mv and float(mv[0].split()[0]) > -60, ('BRAK DZWIEKU', p)
    print(os.path.basename(p), 'audio', a, 's, srednio', mv[0])
