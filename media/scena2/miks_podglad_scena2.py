#!/usr/bin/env python3
"""Miks dzwieku ujec sceny 2 (podglad dla wlasciciela). Jedno zrodlo prawdy dla A-E (dalej dopisywac kolejne).
Glosy: nagrania wlasciciela z historii ElevenLabs (media/elevenlabs_historia; Tomek = "Maciej - Calm and Natural",
Marta = "Alicja"). Glos przechodzi przez "pokoj" (filtr wysokich 90 Hz + krotkie odbicia sali rozne w L/P), zeby nie
brzmial sucho jak "z pudelka" na tle szerokiego stereo biura. Tlo biura zapetlone -stream_loop, ciagle przez ujecia.
Po miksie: kontrola, ze kazde ujecie ma sciezke audio (rejestr bledow). Uzycie: python3 miks_podglad_scena2.py"""
import os, subprocess, json
H = os.path.dirname(os.path.abspath(__file__))
MED = os.path.dirname(H)
EF = os.path.join(MED, 'elevenlabs_nowe/efekty')
HI = os.path.join(MED, 'elevenlabs_historia')
TLO = os.path.join(EF, 'S2_tlo_dyspozytornia_biuro.mp3')
OUT = os.path.join(H, 'montaz')
TMP = '/tmp/claude-0/s2_miks'
os.makedirs(TMP, exist_ok=True)
GLOS = ('highpass=f=90,pan=stereo|c0=c0|c1=c0,asplit=2[l0][r0];'
        '[l0]pan=mono|c0=c0,aecho=1:0.9:23|47|79:0.22|0.14|0.08[l];'
        '[r0]pan=mono|c0=c0,aecho=1:0.9:31|59|97:0.22|0.14|0.08[r];'
        '[l][r]join=inputs=2:channel_layout=stereo')
# id: (zapas_s, dlugosc_s, tlo_od_s, [(plik, glosnosc, start_s_po_wycieciu, czy_glos)])
U = {
    'A': (0, 10.04, 0.0, [(os.path.join(EF, 'S2_drzwi_otwarcie.mp3'), 0.2, 5.41, False),
                          (os.path.join(EF, 'S2_drzwi_zamkniecie.mp3'), 0.2, 8.20, False)]),
    'B': (0, 5.085, 10.04, [(os.path.join(HI, '022_1795776945_T9VMZBk9HnTVi7GigAYv.mp3'), 0.67, 1.78, True)]),
    'C': (1.0, 5.0, 15.09, [(os.path.join(HI, '028_1795776956_MtGKSuqgq1GiKRDtMfMm.mp3'), 0.67, 1.20, True),
                            (os.path.join(MED, 'dzwieki_dodatkowe/S2_krzeslo.mp3'), 0.6, 0.03, False)]),
    'D': (1.0, 5.0, 20.09, [(os.path.join(HI, '021_1795776943_WxOSkn8rclTHofDX38aS.mp3'), 0.67, 0.17, True)]),
    'E': (1.0, 3.0, 25.09, [(os.path.join(HI, '024_1795776947_kqGr5EpSABg2ZxByjKN5.mp3'), 0.67, 0.10, True)]),
    'F': (1.0, 3.2, 28.09, [(os.path.join(HI, '030_1795776968_tPchUh1XZ1VlSF13Xutz.mp3'), 0.67, 0.25, True)]),
    'G': (0, 5.0, 31.29, [(os.path.join(EF, 'S2_teczka_papiery.mp3'), 0.35, 2.84, False)]),
}


def run(c):
    subprocess.run(c, check=True)


parts = []
for k, (zap, dl, t0, ev) in U.items():
    v = os.path.join(H, 'wideo', f'S2-{k}.mp4')
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(zap), '-i', v, '-stream_loop', '2', '-i', TLO]
    fc = [f'[1:a]atrim={t0}:{t0 + dl},asetpts=PTS-STARTPTS,volume=2.8' + (',afade=t=in:d=0.6' if k == 'A' else '') + '[bg]']
    labs = ['[bg]']
    for i, (p, vol, st, glos) in enumerate(ev):
        cmd += ['-i', p]
        n = i + 2
        ms = int(round(st * 1000))
        if glos:
            g = GLOS.replace('[l0]', f'[l0{i}]').replace('[r0]', f'[r0{i}]').replace('[l]', f'[l{i}]').replace('[r]', f'[r{i}]')
            fc.append(f'[{n}:a]volume={vol},{g}[g{i}];[g{i}]adelay={ms}|{ms}[e{i}]')
        else:
            fc.append(f'[{n}:a]volume={vol},pan=stereo|c0=c0|c1=c0,adelay={ms}|{ms}[e{i}]')
        labs.append(f'[e{i}]')
    fc.append(''.join(labs) + f'amix=inputs={len(labs)}:normalize=0:duration=first[a]')
    o = os.path.join(OUT, f'S2-{k}_z_dzwiekiem.mp4')
    run(cmd + ['-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[a]', '-t', str(dl), '-c:v', 'libx264', '-crf', '18',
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
