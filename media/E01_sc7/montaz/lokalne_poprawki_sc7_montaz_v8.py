#!/usr/bin/env python3
"""Lokalny klip do montazu sceny 7 v8 (0 USD, ffmpeg, bez API; nie nadpisuje istniejacych plikow). Tworzy w ../wideo/:
UJ8-18_lokalny_v4.mp4 (120 kl., ECHO-343 + uwaga Evaluatora v7): wyjscie Very; Dabrowski w CALEJ sekwencji stoi (v3 mial go siedzacego 2,3 s i potem stojacego):
 A) UJ8-18 kl. 0-30 (31 kl.): Vera chwyta klamke, Dabrowski stoi przy biurku |
 B) UJ8-16 kl. 140-165 (26 kl.), kadr przyciety do Dabrowskiego przy biurku (crop 424x238 od x430,y40, skala x2): stoi, przeglada papiery, lampka i szare biurko |
 C) UJ8-17 kl. 0-25 (26 kl., nieuzywane w montazu), crop 384x216 od x470,y40 (x2,22): Dabrowski plecami przy tablicy, stoi z kartka |
 D) UJ8-18 kl. 111-120 zwolnione x2,7 + przytrzymanie (37 kl.): plan ogolny, drzwi zamkniete, Vera poza kadrem; Dabrowski stoi przy biurku.
 Crop wyklucza Vere (siedzi poza wycinkiem). Drzwi w ruchu niepokazane. 31 + 26 + 26 + 37 = 120.
Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7_montaz_v8.py"""
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
OUT = f'{W}/UJ8-18_lokalny_v4.mp4'
if os.path.exists(OUT):
    sys.exit(f'{OUT} istnieje - nie nadpisuje')
SRC = ['UJ8-18.mp4', 'UJ8-16.mp4', 'UJ8-17.mp4']


def seg(i, a, b, label, crop=None, slow=1.0, hold=0):
    f = f'[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,fps=24'
    if crop:
        w, h, x, y = crop
        f += f',crop={w}:{h}:{x}:{y},scale=854:480:flags=lanczos,unsharp=3:3:0.3'
    else:
        f += ',scale=854:480'
    if slow != 1.0:
        f += f',setpts={slow}*PTS,minterpolate=fps=24:mi_mode=blend'
    if hold:
        f += f',tpad=stop_mode=clone:stop_duration={hold / 24:.6f}'
    return f + f',setsar=1,format=yuv420p[{label}];'


plan = [(0, 0, 31, None, 1.0, 0), (1, 140, 166, (424, 238, 430, 40), 1.0, 0), (2, 0, 26, (384, 216, 470, 40), 1.0, 0), (0, 111, 121, None, 2.7, 10)]
f = ''.join(seg(i, a, b, f's{n}', c, s, h) for n, (i, a, b, c, s, h) in enumerate(plan))
f += ''.join(f'[s{n}]' for n in range(len(plan))) + f'concat=n={len(plan)}:v=1:a=0[v]'
cmd = ['ffmpeg', '-v', 'error', '-y'] + sum((['-i', f'{W}/{s}'] for s in SRC), []) + ['-filter_complex', f, '-map', '[v]', '-frames:v', '120',
       '-r', '24', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr)
nf = int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames',
                         '-of', 'csv=p=0', OUT], capture_output=True, text=True).stdout)
assert nf == 120, nf
json.dump({'id': 'UJ8-18', 'typ': 'lokalny montaz v4 (0 USD, ECHO-343 + EVAL v7): Dabrowski stoi w calej sekwencji wyjscia Very',
           'podzial': {'A_UJ8-18_kl_0_30': '31 kl. (os 86,917-88,208 s) Vera chwyta klamke',
                       'B_UJ8-16_kl_140_165_crop': '26 kl. (os 88,208-89,292 s) Dabrowski stoi przy szarym biurku z lampka',
                       'C_UJ8-17_kl_0_25_crop': '26 kl. (os 89,292-90,375 s) Dabrowski stoi plecami przy tablicy',
                       'D_UJ8-18_kl_111_120': '37 kl. (os 90,375-91,917 s) plan ogolny, drzwi zamkniete'},
           'zrodla': {k: sha(os.path.join(W, k)) for k in SRC}, 'wynik': os.path.basename(OUT), 'wynik_sha256': sha(OUT),
           'klatek_wyniku': 120, 'audio': False, 'koszt_USD': 0, 'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'},
          open(OUT[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('OK', OUT)
