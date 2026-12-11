#!/usr/bin/env python3
"""Lokalna poprawka klipu UJ9-05 (0 USD, ffmpeg, bez API): klip ma byc bez mowy, a Marta porusza ustami ok. 4,7-7,4 s
(EVAL_KLIPY_SC8_1). Sklejka: klatki 0-110 (0-4,583 s) + klatki 182-216 (7,583-9,0 s), obie strony przy zamknietych ustach
(pomiar klatka po klatce w ROI ust: zamkniete 0-4,6 s i od 7,45 s). Wynik: UJ9-05_lokalny_v1.mp4 + .meta.json (SHA-256 zrodla i
wyniku, parametry). Nie nadpisuje zrodla ani istniejacego wyniku.
Uzycie: python3 -I media/E01_sc8/montaz/lokalne_poprawki_sc8.py"""
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc8/wideo')
SRC, OUT = f'{W}/UJ9-05.mp4', f'{W}/UJ9-05_lokalny_v1.mp4'
A0, A1 = 0, 110      # pierwsza czesc: klatki 0..110 wlacznie
B0, B1 = 182, 216    # druga czesc: klatki 182..216 wlacznie (ostatnia klatka zrodla)
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
pr = lambda p: json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
    'stream=width,height,r_frame_rate,nb_read_frames,duration', '-of', 'json', p], capture_output=True, text=True).stdout)['streams'][0]
if os.path.exists(OUT):
    sys.exit(f'{OUT} istnieje - nie nadpisuje (nowy numer _vN)')
n = (A1 - A0 + 1) + (B1 - B0 + 1)
vf = (f'select=between(n\\,{A0}\\,{A1})+between(n\\,{B0}\\,{B1}),setpts=N/24/TB,format=yuv420p')
r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-vf', vf, '-frames:v', str(n), '-r', '24', '-an',
                    '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', OUT])
if r.returncode:
    sys.exit('kodowanie nieudane')
au = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', OUT],
                    capture_output=True, text=True).stdout.strip()
meta = {'id': 'UJ9-05',
        'typ': 'lokalna poprawka (0 USD): sklejka dwoch odcinkow oryginalu przy zamknietych ustach, bez nowej generacji',
        'zrodlo': 'UJ9-05.mp4', 'zrodlo_sha256': sha(SRC), 'wynik': 'UJ9-05_lokalny_v1.mp4', 'wynik_sha256': sha(OUT),
        'parametry': {'czesc_1_klatki_zrodla': f'{A0}-{A1}', 'czesc_1_s': f'0-{(A1 + 1) / 24:.4f}',
                      'czesc_2_klatki_zrodla': f'{B0}-{B1}', 'czesc_2_s': f'{B0 / 24:.4f}-{(B1 + 1) / 24:.4f}',
                      'klatek_wyniku': n, 'dlugosc_s': round(n / 24, 4), 'cieto_s': round((B0 - A1 - 1) / 24, 4),
                      'szew_na_klatce_wyniku': A1 - A0 + 1,
                      'uzasadnienie': 'usta zamkniete 0-4,6 s i od 7,45 s (ROI ust, krok klatki); ruch ust ok. 4,7-7,4 s wyciety; '
                                      'roznica obrazu na szwie 3,7 (srednia |delta| szarosci, kadr bez lewej czesci) wobec 0,2 miedzy '
                                      'sasiednimi klatkami; ciecie proste'},
        'zrodlo_parametry': pr(SRC), 'wynik_parametry': pr(OUT), 'audio': bool(au),
        'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314); zrodlo nietkniete'}
json.dump(meta, open(OUT[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(OUT, meta['wynik_parametry'], 'audio' if au else 'bez audio')
