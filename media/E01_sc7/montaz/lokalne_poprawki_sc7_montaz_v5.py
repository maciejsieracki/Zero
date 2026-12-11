#!/usr/bin/env python3
"""Lokalny klip do montazu sceny 7 v5 (0 USD, ffmpeg, bez API; nie nadpisuje istniejacych plikow). Tworzy UJ8-03_lokalny_v2.mp4 (291 kl.):
jak UJ8-03_lokalny_v1 (r3 kl. 36-206 | wstawka Marka UJ8-10 kl. 192-264 x1,274 = 93 kl. | r3 kl. 300-326), ale CALA wstawka Marka
(klatki klipu 171-263 = os 15,125-19,0 s) ma korekte koloru do sasiednich ujec (EVAL v4 pkt 2: cieplejsze, pomaranczowe swiatlo wstawki).
Korekta: colorchannelmixer (wzmocnienia kanalow RGB), bez maski, tylko na wstawce; r3 bez zmian (te same polecenia co v1).
Wzmocnienia z pomiaru sredniej RGB calej klatki: wstawka 81,3/59,0/46,8; sasiedzi (Vera przed 81,7/65,5/49,1, Vera po 82,3/66,5/49,6,
UJ8-04 78,8/62,5/56,2) -> cel srednia sasiadow 80,9/64,8/51,6.
Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7_montaz_v5.py"""
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
NOTE = 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'
MI = 'minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1'
RR, GG, BB = (float(x) for x in (os.environ.get('KOR_RGB') or '1.01,1.12,1.12').split(','))
KOR = f'colorchannelmixer=rr={RR}:gg={GG}:bb={BB}'


def seg(i, a, b, label, slow=None, n_out=None, kor=None):
    f = f'[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS'
    if slow:
        f += f',setpts={slow}*PTS,{MI},trim=end_frame={n_out},setpts=PTS-STARTPTS'
    if kor:
        f += ',' + kor
    return f + f',scale=854:480,setsar=1,fps=24,format=yuv420p[{label}];'


o = os.environ.get('WYJ') or f'{W}/UJ8-03_lokalny_v2.mp4'
if os.path.exists(o):
    sys.exit(f'{o} istnieje - nie nadpisuje')
f = seg(0, 36, 207, 'a') + seg(1, 192, 265, 'b', 93 / 73, 93, KOR) + seg(0, 300, 327, 'c') + '[a][b][c]concat=n=3:v=1:a=0[v]'
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', f'{W}/UJ8-03_r3.mp4', '-i', f'{W}/UJ8-10.mp4', '-filter_complex', f, '-map', '[v]',
       '-frames:v', '291', '-r', '24', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr)
nf = int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames',
                         '-of', 'csv=p=0', o], capture_output=True, text=True).stdout)
assert nf == 291, nf
if not os.environ.get('WYJ'):
    json.dump({'id': 'UJ8-03', 'typ': 'lokalny montaz v2 (0 USD): jak v1 plus korekta koloru calej wstawki Marka do sasiednich ujec (colorchannelmixer, bez maski)',
               'zrodla': {k: sha(os.path.join(W, k)) for k in ('UJ8-03_r3.mp4', 'UJ8-10.mp4')}, 'wynik': os.path.basename(o), 'wynik_sha256': sha(o),
               'podzial': {'r3_kl_36_206': '171 kl. bez zmian (os 8,0-15,125 s)',
                           'wstawka_Marek': f'UJ8-10 kl. 192-264 x1,274 = 93 kl. (os 15,125-19,0 s) z {KOR}',
                           'r3_kl_300_326': '27 kl. bez zmian', 'klatek_wyniku': 291},
               'audio': False, 'uwaga': NOTE}, open(o[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('OK', o)
