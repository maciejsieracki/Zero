#!/usr/bin/env python3
# Lokalne poprawki v2 klipow sceny 7 (0 USD, ffmpeg): zywe klatki oryginalu do ostatniej czystej klatki przed ciecieem, potem przytrzymanie.
# v1 (lokalne_poprawki_sc7.py) zostaje bez zmian (UJ8-01, UJ8-19 uzywaja v1). Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7_v2.py
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
# id: (ostatnia zywa klatka zrodla, liczba klatek wyniku, uzasadnienie)
PLAN = {
    'UJ8-04': (171, 211, 'zywe klatki 0-171; twarde ciecie do innego pokoju na klatce 172 (roznica 44,6 vs <=1,9 miedzy czystymi); klatki 164-171 obejrzane, bez artefaktu; przytrzymanie klatki 171 do 8,7917 s'),
    'UJ8-25': (112, 124, 'zywe klatki 0-112; twarde ciecie do innej kuchni na klatce 113 (roznica 55,7 vs <=1,4 miedzy czystymi); klatki 107-112 obejrzane, bez artefaktu; przytrzymanie klatki 112 do 5,1667 s'),
}
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
pr = lambda p: json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
    'stream=width,height,r_frame_rate,nb_read_frames,duration', '-of', 'json', p], capture_output=True, text=True).stdout)['streams'][0]
for uj, (last, n, opis) in PLAN.items():
    src, out = f'{W}/{uj}.mp4', f'{W}/{uj}_lokalny_v2.mp4'
    zywe, zam = last + 1, n - (last + 1)
    vf = f'select=lte(n\\,{last}),setpts=N/24/TB,tpad=stop_mode=clone:stop={zam},format=yuv420p'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', vf, '-frames:v', str(n), '-r', '24', '-an',
                        '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', out])
    if r.returncode: sys.exit(f'{uj}: kodowanie nieudane')
    au = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', out],
                        capture_output=True, text=True).stdout.strip()
    meta = {'id': uj, 'typ': 'lokalna poprawka v2 (0 USD): zywe klatki oryginalu + przytrzymanie ostatniej czystej klatki, bez nowej generacji',
            'zrodlo': f'{uj}.mp4', 'zrodlo_sha256': sha(src), 'wynik': f'{uj}_lokalny_v2.mp4', 'wynik_sha256': sha(out),
            'podzial': {'zywe_klatki_zrodla': f'0-{last}', 'zywych_klatek': zywe, 'zywe_do_s': round(zywe / 24, 4),
                        'zamrozona_klatka_zrodla': last, 'zamrozonych_klatek': zam, 'klatek_wyniku': n,
                        'dlugosc_s': round(n / 24, 4), 'opis': opis},
            'zrodlo_parametry': pr(src), 'wynik_parametry': pr(out), 'audio': bool(au),
            'zastepuje': f'{uj}_lokalny_v1 (v1 nietkniete)', 'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'}
    json.dump(meta, open(f'{W}/{uj}_lokalny_v2.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(uj, meta['wynik_parametry'], 'audio' if au else 'bez audio')
