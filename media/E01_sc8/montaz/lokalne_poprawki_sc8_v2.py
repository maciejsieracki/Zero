#!/usr/bin/env python3
"""Lokalna poprawka klipu UJ9-05, wersja 2 (0 USD, ffmpeg, bez API): jak v1 (klatki 0-110 + 182-216 oryginalu, usta zamkniete),
ale szew z przenikaniem 4 klatek (xfade fade) zamiast ciecia prostego (EVAL_MONTAZ_SC8 pkt 4). Wynik 142 kl. (5,917 s), szew ok. 4,46-4,63 s
klipu (w filmie ok. 28,5-28,6 s po przesunieciach). Nie nadpisuje zrodla ani v1. Wynik + .meta.json (SHA-256).
Uzycie: python3 -I media/E01_sc8/montaz/lokalne_poprawki_sc8_v2.py"""
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc8/wideo')
SRC, OUT = f'{W}/UJ9-05.mp4', f'{W}/UJ9-05_lokalny_v2.mp4'
A0, A1, B0, B1, X = 0, 110, 182, 216, 4     # X = klatek przenikania
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
if os.path.exists(OUT):
    sys.exit(f'{OUT} istnieje - nie nadpisuje (nowy numer _vN)')
na, nb = A1 - A0 + 1, B1 - B0 + 1
n = na + nb - X
filt = (f'[0:v]trim=start_frame={A0}:end_frame={A1 + 1},setpts=PTS-STARTPTS,fps=24[a];'
        f'[0:v]trim=start_frame={B0}:end_frame={B1 + 1},setpts=PTS-STARTPTS,fps=24[b];'
        f'[a][b]xfade=transition=fade:duration={X / 24:.6f}:offset={(na - X) / 24:.6f},format=yuv420p[v]')
r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-filter_complex', filt, '-map', '[v]', '-an', '-r', '24',
                    '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', OUT])
if r.returncode:
    sys.exit('kodowanie nieudane')
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
    'stream=width,height,r_frame_rate,nb_read_frames,duration', '-of', 'json', OUT], capture_output=True, text=True).stdout)['streams'][0]
if int(pr['nb_read_frames']) != n:
    sys.exit(f"klatek {pr['nb_read_frames']} != {n}")
meta = {'id': 'UJ9-05', 'typ': 'lokalna poprawka (0 USD): jak v1, szew z przenikaniem 4 klatek', 'zrodlo': 'UJ9-05.mp4',
        'zrodlo_sha256': sha(SRC), 'wynik': 'UJ9-05_lokalny_v2.mp4', 'wynik_sha256': sha(OUT),
        'parametry': {'czesc_1_klatki_zrodla': f'{A0}-{A1}', 'czesc_2_klatki_zrodla': f'{B0}-{B1}', 'przenikanie_klatek': X,
                      'szew_od_klatki_wyniku': na - X, 'klatek_wyniku': n, 'dlugosc_s': round(n / 24, 4)},
        'wynik_parametry': pr,
        'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314); zrodlo i v1 nietkniete'}
json.dump(meta, open(OUT[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(OUT, n, 'kl.')
