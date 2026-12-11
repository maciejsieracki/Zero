#!/usr/bin/env python3
"""Lokalny klip do montazu sceny 7 v6 (0 USD, ffmpeg, bez API; nie nadpisuje istniejacych plikow). Tworzy ../wideo/UJ8-04_r2_lokalny_v1.mp4 (211 kl.):
UJ8-04_r2 (zblizenie Marka) z dwiema wstawkami reakcji Very (z ISTNIEJACYCH klipow UJ8-03_r2 i UJ8-03, nowych generacji brak) w miejscach,
gdzie usta Marka sa zamkniete przy trwajacej mowie P2-002 (pomiar crop ust: kl. 97-138 = os 24,17-25,92 s i kl. 159-183 = os 26,75-27,79 s; os = 20,125 s + kl./24).
Skladanie (klatki klipu): r2 0-96 | UJ8-03_r2 14-55 (42 kl., Vera slucha, usta zamkniete, ruch w ROI ust <= 0,3) | r2 139-158 |
UJ8-03 29-53 (25 kl., Vera slucha, usta zamkniete) | r2 184-210 = 97+42+20+25+27 = 211.
Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7_montaz_v6.py"""
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
NOTE = 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'
SRC = ['UJ8-04_r2.mp4', 'UJ8-03_r2.mp4', 'UJ8-03.mp4']
PLAN = [(0, 0, 97), (1, 14, 56), (0, 139, 159), (2, 29, 54), (0, 184, 211)]   # (zrodlo, od kl., do kl. wyl.)


def seg(i, a, b, label):
    return (f'[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,scale=854:480,setsar=1,fps=24,format=yuv420p[{label}];')


o = os.environ.get('WYJ') or f'{W}/UJ8-04_r2_lokalny_v1.mp4'
if os.path.exists(o):
    sys.exit(f'{o} istnieje - nie nadpisuje')
f = ''.join(seg(i, a, b, f's{n}') for n, (i, a, b) in enumerate(PLAN)) + ''.join(f'[s{n}]' for n in range(len(PLAN))) + f'concat=n={len(PLAN)}:v=1:a=0[v]'
cmd = ['ffmpeg', '-v', 'error', '-y'] + sum((['-i', f'{W}/{s}'] for s in SRC), []) + ['-filter_complex', f, '-map', '[v]', '-frames:v', '211',
       '-r', '24', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr)
nf = int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames',
                         '-of', 'csv=p=0', o], capture_output=True, text=True).stdout)
assert nf == 211, nf
if not os.environ.get('WYJ'):
    json.dump({'id': 'UJ8-04', 'typ': 'lokalny montaz v1 z UJ8-04_r2 (0 USD): wstawki reakcji Very z istniejacych klipow na fragmenty z zamknietymi ustami Marka',
               'zrodla': {k: sha(os.path.join(W, k)) for k in SRC}, 'wynik': os.path.basename(o), 'wynik_sha256': sha(o),
               'podzial': {'r2_kl_0_96': '97 kl. Marek bez zmian (os 20,125-24,167 s)',
                           'wstawka_A': 'UJ8-03_r2 kl. 14-55 = 42 kl. (os 24,167-25,917 s), Vera slucha',
                           'r2_kl_139_158': '20 kl. Marek (os 25,917-26,75 s)',
                           'wstawka_B': 'UJ8-03 kl. 29-53 = 25 kl. (os 26,75-27,792 s), Vera slucha',
                           'r2_kl_184_210': '27 kl. Marek (os 27,792-28,917 s)', 'klatek_wyniku': 211},
               'audio': False, 'uwaga': NOTE}, open(o[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('OK', o)
