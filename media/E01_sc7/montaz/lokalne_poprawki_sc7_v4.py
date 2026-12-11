#!/usr/bin/env python3
# Lokalne poprawki v4 sceny 7 (0 USD, ffmpeg, bez API): (a) UJ8-25_r2_lokalny_v1 = zywe klatki regeneracji UJ8-25_r2 do ostatniej
# czystej klatki przed twardym ciecieem (klatka 123 = pts 5,125 s) + przytrzymanie do 124 klatek (5,1667 s, os montazu);
# (b) UJ8-04_r2.meta.json = tylko opis i SHA pliku UJ8-04_r2.mp4 (bez cieca, bez ponownego kodowania; montaz bierze klatki 0-210 wg osi).
# Nie nadpisuje istniejacych plikow. Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7_v4.py
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
pr = lambda p: json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
    'stream=width,height,r_frame_rate,nb_read_frames,duration', '-of', 'json', p], capture_output=True, text=True).stdout)['streams'][0]
# (a) UJ8-25_r2: klatki 0-122 zywe (roznica kolejnych <= 3,5; ciecie 122->123 = 54,6), klatka 122 przytrzymana do 124 klatek
LAST, N = 122, 124
src, out = f'{W}/UJ8-25_r2.mp4', f'{W}/UJ8-25_r2_lokalny_v1.mp4'
if os.path.exists(out): sys.exit(f'{out} istnieje - nie nadpisuje')
vf = f'select=lte(n\\,{LAST}),setpts=N/24/TB,tpad=stop_mode=clone:stop={N - LAST - 1},format=yuv420p'
r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', vf, '-frames:v', str(N), '-r', '24', '-an', '-c:v', 'libx264',
                    '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', out])
if r.returncode: sys.exit('kodowanie nieudane')
meta = {'id': 'UJ8-25', 'typ': 'lokalna poprawka (0 USD): zywe klatki regeneracji r2 + przytrzymanie ostatniej czystej klatki, bez nowej generacji',
        'zrodlo': 'UJ8-25_r2.mp4', 'zrodlo_sha256': sha(src), 'wynik': 'UJ8-25_r2_lokalny_v1.mp4', 'wynik_sha256': sha(out),
        'podzial': {'zywe_klatki_zrodla': f'0-{LAST}', 'zywych_klatek': LAST + 1, 'zywe_do_s': round((LAST + 1) / 24, 4),
                    'zamrozona_klatka_zrodla': LAST, 'zamrozonych_klatek': N - LAST - 1, 'klatek_wyniku': N, 'dlugosc_s': round(N / 24, 4),
                    'opis': 'twarde ciecie do innej kuchni miedzy klatkami 122 i 123 (pts 5,125 s; scene score 0,46; roznica 54,6 vs <= 3,5 w klatkach 0-122); '
                            'klatka 122 czysta, margines nie byl potrzebny; przytrzymanie tylko 1 klatka (0,04 s), bo ciecie jest tuz przy koncu okna mowy (5,15 s)'},
        'zrodlo_parametry': pr(src), 'wynik_parametry': pr(out), 'audio': False,
        'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'}
json.dump(meta, open(f'{W}/UJ8-25_r2_lokalny_v1.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('UJ8-25_r2_lokalny_v1', meta['wynik_parametry'])
# (b) UJ8-04_r2: tylko meta (plik bez zmian)
p, mp = f'{W}/UJ8-04_r2.mp4', f'{W}/UJ8-04_r2.meta.json'
if os.path.exists(mp): sys.exit(f'{mp} istnieje - nie nadpisuje')
m4 = {'id': 'UJ8-04', 'typ': 'regeneracja r2 (plik generatora bez zmian), meta tylko do weryfikacji SHA w montazu',
      'wynik': 'UJ8-04_r2.mp4', 'wynik_sha256': sha(p), 'wynik_parametry': pr(p), 'audio': False,
      'uzycie_w_montazu': 'klatki 0-210 (in 0, out 211 wg osi, 8,7917 s); w klatkach 0-210 brak ciecia (maks. roznica kolejnych klatek 1,9; scene score < 0,1 w calym klipie)',
      'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'}
json.dump(m4, open(mp, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('UJ8-04_r2 meta', m4['wynik_parametry'])
