#!/usr/bin/env python3
# Lokalne poprawki v3 klipow sceny 7 (0 USD, ffmpeg, bez API): (a) UJ8-26_lokalny_v1 = zywe klatki do ostatniej czystej klatki
# przed dryfem kamery + przytrzymanie; (b) UJ8-09_zastepcze_v1 = przytrzymanie ostatniej klatki UJ8-08 wygaszane do czerni,
# oznaczone na obrazie jako ZASTEPCZE do decyzji Q25 (to NIE jest klip UJ8-09). Oryginalow i wczesniejszych wersji nie nadpisuje.
# Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7_v3.py
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
pr = lambda p: json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
    'stream=width,height,r_frame_rate,nb_read_frames,duration', '-of', 'json', p], capture_output=True, text=True).stdout)['streams'][0]
def enc(src, vf, n, out):
    if os.path.exists(out): sys.exit(f'{out} istnieje - nie nadpisuje')
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', vf, '-frames:v', str(n), '-r', '24', '-an', '-c:v', 'libx264',
                        '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', out])
    if r.returncode: sys.exit('kodowanie nieudane: ' + out)
# (a) UJ8-26: klatki 0-86 zywe (dryf kamery od ok. klatki 87, ok. 126,3-126,4 s sceny), potem przytrzymanie klatki 86 do 121 klatek
LAST, N = 86, 121
src, out = f'{W}/UJ8-26.mp4', f'{W}/UJ8-26_lokalny_v1.mp4'
enc(src, f'select=lte(n\\,{LAST}),setpts=N/24/TB,tpad=stop_mode=clone:stop={N - LAST - 1},format=yuv420p', N, out)
meta = {'id': 'UJ8-26', 'typ': 'lokalna poprawka v1 (0 USD): zywe klatki oryginalu + przytrzymanie ostatniej czystej klatki, bez nowej generacji',
        'zrodlo': 'UJ8-26.mp4', 'zrodlo_sha256': sha(src), 'wynik': 'UJ8-26_lokalny_v1.mp4', 'wynik_sha256': sha(out),
        'podzial': {'zywe_klatki_zrodla': f'0-{LAST}', 'zywych_klatek': LAST + 1, 'zywe_do_s': round((LAST + 1) / 24, 4),
                    'zamrozona_klatka_zrodla': LAST, 'zamrozonych_klatek': N - LAST - 1, 'klatek_wyniku': N, 'dlugosc_s': round(N / 24, 4),
                    'opis': 'klatki 0-86 czyste (roznica kolejnych <= 6, bez ruchu kamery); od klatki 87 gwaltowny dryf/cofniecie kamery (roznica 10-16, '
                            'przesuniecie fazowe do 14 px); klatki 79-90 obejrzane; ostatnia klatka mowy Very (okno do 3,54 s klipu = klatka 85) '
                            'zywa; przytrzymanie klatki 86 do konca klipu'},
        'zrodlo_parametry': pr(src), 'wynik_parametry': pr(out), 'audio': False,
        'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'}
json.dump(meta, open(f'{W}/UJ8-26_lokalny_v1.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('UJ8-26', meta['wynik_parametry'])
# (b) UJ8-09 zastepcze: ostatnia klatka UJ8-08 uzyta w montazu (klatka 89), 28 klatek (1,1667 s), wygaszanie do czerni od 0,29 s
src, out = f'{W}/UJ8-08.mp4', f'{W}/UJ8-09_zastepcze_v1.mp4'
etykieta = ("drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='ZASTEPCZE UJ8-09 (Q25 otwarte)':fontsize=16:"
            "fontcolor=0xFFD54F:x=0.03*w:y=h-0.05*h-th")
enc(src, f'select=eq(n\\,89),setpts=N/24/TB,tpad=stop_mode=clone:stop=27,fade=t=out:st=0.29:d=0.875:color=black,{etykieta},format=yuv420p', 28, out)
meta = {'id': 'UJ8-09', 'typ': 'ZASTEPCZE (nie klip ujecia): ostatnia klatka UJ8-08 przytrzymana i wygaszona do czerni, z etykieta na obrazie',
        'zrodlo': 'UJ8-08.mp4 klatka 89', 'zrodlo_sha256': sha(src), 'wynik': 'UJ8-09_zastepcze_v1.mp4', 'wynik_sha256': sha(out),
        'klatek_wyniku': 28, 'dlugosc_s': round(28 / 24, 4), 'wynik_parametry': pr(out), 'audio': False,
        'uwaga': 'ROBOCZE ZASTEPCZE do czasu decyzji Q25 (UJ8-09 niewygenerowane, blokada). Nie zatwierdza ujecia; po Q25 wymienic.'}
json.dump(meta, open(f'{W}/UJ8-09_zastepcze_v1.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('UJ8-09 zastepcze', meta['wynik_parametry'])
