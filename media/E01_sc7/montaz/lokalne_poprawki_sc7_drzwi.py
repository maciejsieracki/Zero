#!/usr/bin/env python3
# Lokalna poprawka drzwi UJ8-18 (0 USD, ffmpeg, bez API): zywe klatki 0-41 (Vera przy drzwiach, reka na klamce, skrzydlo jeszcze nieruchome),
# twarde ciecie, zywe klatki 105-120 (drzwi zamkniete, Vera poza kadrem), potem przytrzymanie ostatniej klatki do 120 klatek (5,0 s, jak w montazu).
# Pomija bledny ruch skrzydla (otwarcie 1,75-3,0 s, zamkniecie 3,4-4,3 s). Dzwiek drzwi zostaje na osi audio bez zmian.
# Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7_drzwi.py   (nie nadpisuje)
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo'); src, out = f'{W}/UJ8-18.mp4', f'{W}/UJ8-18_lokalny_v1.mp4'
if os.path.exists(out): sys.exit('istnieje - nie nadpisuje')
A_END, B_START, SRC_LAST, N = 41, 105, 120, 120
live_b = SRC_LAST - B_START + 1; hold = N - (A_END + 1) - live_b
vf = (f"select='lte(n\\,{A_END})+between(n\\,{B_START}\\,{SRC_LAST})',setpts=N/24/TB,"
      f"tpad=stop_mode=clone:stop={hold},format=yuv420p")
r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', vf, '-frames:v', str(N), '-r', '24', '-an', '-c:v', 'libx264',
                    '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', out])
if r.returncode: sys.exit('kodowanie nieudane')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
json.dump({'id': 'UJ8-18', 'typ': 'lokalna poprawka drzwi v1 (0 USD): cieto z pominieciem ruchu skrzydla, bez nowej generacji',
           'zrodlo': 'UJ8-18.mp4', 'zrodlo_sha256': sha(src), 'wynik': 'UJ8-18_lokalny_v1.mp4', 'wynik_sha256': sha(out),
           'podzial': {'zywe_A': f'0-{A_END}', 'ciecie': 'twarde', 'zywe_B': f'{B_START}-{SRC_LAST}', 'przytrzymanie_klatek': hold, 'klatek_wyniku': N},
           'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314); wymaga mapowania v4 i montazu, nie wlaczone'},
          open(out[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('OK', out)
