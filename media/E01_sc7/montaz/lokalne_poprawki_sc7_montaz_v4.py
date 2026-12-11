#!/usr/bin/env python3
"""Lokalne klipy do montazu sceny 7 v4 (0 USD, ffmpeg, bez API; nie nadpisuje istniejacych plikow). Tworzy:
 (1) UJ8-03_lokalny_v1.mp4 (291 kl.): r3 przyciete od klatki 36 (usta Very rusza od 3,0 s klipu -> od 9,5 s osi = start kwestii P2-001),
     zasloniecie martwych ust (od klatki 207 klipu) przecieciem na Marka sluchajacego (UJ8-10, klatki 192-264, nieuzyte w osi,
     spowolnione do 93 kl.), powrot do Very po koncu mowy; ciaglosc czasu klipu zachowana (klatki 300-326 po wstawce);
 (2) UJ8-18_lokalny_v2.mp4 (120 kl.): jak v1 (klatki 0-41, ciecie, 105-120), ale klatki 105-120 spowolnione (krotszy hold);
 (3) UJ8-30_lokalny_v1.mp4 (96 kl.): r2 klatki 0-22 (slaby usmiech, plan sredni), potem zblizenie Very z UJ8-26 (klatki 0-31 i 86-120,
     usmiech, miekkie przenikanie 5 kl.; 86-120 spowolnione x1,3);
 (4) meta SHA dla UJ8-02_r2 i UJ8-29_r2 (pliki generatora bez zmian).
Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7_montaz_v4.py"""
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
NOTE = 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'
MI = 'minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1'


def seg(i, a, b, label, slow=None, n_out=None):
    """klatki [a,b) wejscia i; slow = mnoznik dlugosci (>1), n_out = dokladna liczba klatek wyniku."""
    f = f'[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS'
    if slow:
        f += f',setpts={slow}*PTS,{MI},trim=end_frame={n_out},setpts=PTS-STARTPTS'
    return f + f',scale=854:480,setsar=1,fps=24,format=yuv420p[{label}];'


def render(path, inputs, filt, n):
    if os.path.exists(path):
        sys.exit(f'{path} istnieje - nie nadpisuje')
    cmd = ['ffmpeg', '-v', 'error', '-y']
    for p in inputs:
        cmd += ['-i', p]
    cmd += ['-filter_complex', filt, '-map', '[v]', '-frames:v', str(n), '-r', '24', '-an', '-c:v', 'libx264', '-crf', '16',
            '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    nf = int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
                             'stream=nb_read_frames', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout)
    assert nf == n, (path, nf, n)


def meta(out, typ, zrodla, podzial):
    json.dump({'id': os.path.basename(out).split('_')[0], 'typ': typ, 'zrodla': {k: sha(os.path.join(W, k)) for k in zrodla},
               'wynik': os.path.basename(out), 'wynik_sha256': sha(out), 'podzial': podzial, 'audio': False, 'uwaga': NOTE},
              open(out[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


# (1) UJ8-03: 291 kl. = 171 (r3 kl. 36-206) + 93 (Marek UJ8-10 kl. 192-264 x1,274) + 27 (r3 kl. 300-326)
o = f'{W}/UJ8-03_lokalny_v1.mp4'
if not os.path.exists(o):
    f = seg(0, 36, 207, 'a') + seg(1, 192, 265, 'b', 93 / 73, 93) + seg(0, 300, 327, 'c') + '[a][b][c]concat=n=3:v=1:a=0[v]'
    render(o, [f'{W}/UJ8-03_r3.mp4', f'{W}/UJ8-10.mp4'], f, 291)
    meta(o, 'lokalny montaz (0 USD): r3 od kl. 36, zasloniecie martwych ust przecieciem na Marka (UJ8-10 kl. 192-264, nieuzyte w osi), powrot do Very',
         ['UJ8-03_r3.mp4', 'UJ8-10.mp4'],
         {'r3_kl_36_206': '171 kl. (os kl. 192-362; usta Very ruszaja od kl. 72 klipu = os 9,5 s)',
          'wstawka_Marek': 'UJ8-10 kl. 192-264 (73 kl.) rozciagniete do 93 kl. (x1,274), os kl. 363-455 = 15,125-19,0 s',
          'r3_kl_300_326': '27 kl. (os kl. 456-482), Vera z zamknietymi ustami, mowa skonczona (18,91 s)', 'klatek_wyniku': 291})
# (2) UJ8-18 v2: 42 zywe + 38 (kl. 105-120 x2,4) + 40 hold ostatniej klatki = 120
o = f'{W}/UJ8-18_lokalny_v2.mp4'
if not os.path.exists(o):
    f = seg(0, 0, 42, 'a') + seg(0, 105, 121, 'b', 38 / 16, 38) + '[a][b]concat=n=2:v=1:a=0,tpad=stop_mode=clone:stop=40[v]'
    render(o, [f'{W}/UJ8-18.mp4'], f, 120)
    meta(o, 'lokalna poprawka drzwi v2 (0 USD): jak v1 (kl. 0-41, twarde ciecie, kl. 105-120), kl. 105-120 spowolnione x2,4, hold 40 kl. (v1: 62)',
         ['UJ8-18.mp4'], {'zywe_A': '0-41', 'ciecie': 'twarde (os 88,667 s)', 'zywe_B': '105-120 x2,4 = 38 kl.', 'hold_klatek': 40, 'klatek_wyniku': 120})
# (3) UJ8-30: 23 (r2 kl. 0-22) + 32 (UJ8-26 kl. 0-31) + 46 (UJ8-26 kl. 86-120 x1,3) - 5 przenikania = 96
o = f'{W}/UJ8-30_lokalny_v1.mp4'
if not os.path.exists(o):
    f = (seg(0, 0, 23, 'a') + seg(1, 0, 32, 'b') + seg(1, 86, 121, 'c', 46 / 35, 46) +
         '[b][c]xfade=transition=fade:duration=0.208333:offset=1.125[bc];[a][bc]concat=n=2:v=1:a=0[v]')
    render(o, [f'{W}/UJ8-30_r2.mp4', f'{W}/UJ8-26_lokalny_v1.mp4'], f, 96)
    meta(o, 'lokalny montaz (0 USD): r2 kl. 0-22 (slaby usmiech, plan sredni) + wstawka zblizenia Very z UJ8-26 (usmiech), bez nowej generacji',
         ['UJ8-30_r2.mp4', 'UJ8-26_lokalny_v1.mp4'],
         {'r2_kl_0_22': '23 kl. (plan sredni)', 'zblizenie_A': 'UJ8-26 kl. 0-31 (32 kl., usta zamkniete, lagodny usmiech, mrugniecie)',
         'przenikanie': '5 kl.', 'zblizenie_B': 'UJ8-26 kl. 86-120 x1,3 = 46 kl. (usmiech)', 'klatek_wyniku': 96})
# (4) UJ8-02_r2 i UJ8-29_r2: tylko meta SHA
for nm, typ in (('UJ8-02_r2', 'regeneracja r2 (plik generatora bez zmian), meta tylko do weryfikacji SHA w montazu'),
                ('UJ8-29_r2', 'regeneracja r2 (plik generatora bez zmian), meta tylko do weryfikacji SHA w montazu')):
    p = f'{W}/{nm}.mp4'
    mp = f'{W}/{nm}.meta.json'
    if not os.path.exists(mp):
        json.dump({'id': nm.split('_')[0], 'typ': typ, 'wynik': nm + '.mp4', 'wynik_sha256': sha(p), 'audio': False, 'uwaga': NOTE},
                  open(mp, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('OK')
