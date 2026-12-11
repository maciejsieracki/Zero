#!/usr/bin/env python3
# Lokalne poprawki klipow sceny 7 (0 USD, ffmpeg): ucieciena wadzie + zamrozenie klatki. Oryginalow nie rusza.
# Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7.py
import hashlib, json, os, subprocess, sys, tempfile
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
# id: (indeks klatki zrodlowej do zamrozenia, liczba klatek wyniku, uzasadnienie)
PLAN = {
    'UJ8-01': (0, 97, 'karta: nieruchomy schemat; wada (kreska) od ok. 1,5 s; zamrozona klatka START (klatka 0)'),
    'UJ8-19': (0, 97, 'karta: nieruchomo; wada (kreska) od ok. 1,2 s; zamrozona klatka START (klatka 0)'),
    'UJ8-04': (171, 211, 'twarde ciecie do innego pokoju na klatce 172 (7,1667 s); zamrozona ostatnia czysta klatka 171; dlugosc = out montazu 8,7917 s'),
    'UJ8-25': (112, 124, 'twarde ciecie do innej kuchni na klatce 113 (4,7083 s); zamrozona ostatnia czysta klatka 112; dlugosc = out montazu 5,1667 s'),
}
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
for uj, (kl, n, opis) in PLAN.items():
    src, out = f'{W}/{uj}.mp4', f'{W}/{uj}_lokalny_v1.mp4'
    with tempfile.TemporaryDirectory() as t:
        png = f'{t}/f.png'
        r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'select=eq(n\\,{kl})', '-frames:v', '1', '-vsync', '0', png])
        if r.returncode: sys.exit(f'{uj}: wyciecie klatki nieudane')
        r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '24', '-i', png, '-frames:v', str(n),
                            '-vf', 'format=yuv420p', '-r', '24', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow',
                            '-movflags', '+faststart', out])
        if r.returncode: sys.exit(f'{uj}: kodowanie nieudane')
    pr = lambda p: json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
        'stream=width,height,r_frame_rate,nb_read_frames,duration', '-of', 'json', p], capture_output=True, text=True).stdout)['streams'][0]
    au = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', out],
                        capture_output=True, text=True).stdout.strip()
    meta = {'id': uj, 'typ': 'lokalna poprawka (0 USD): zamrozenie klatki, bez nowej generacji', 'zrodlo': f'{uj}.mp4',
            'zrodlo_sha256': sha(src), 'wynik': f'{uj}_lokalny_v1.mp4', 'wynik_sha256': sha(out),
            'ciecie': {'zamrozona_klatka_zrodla': kl, 'zamrozona_klatka_s': round(kl / 24, 4), 'klatek_wyniku': n,
                       'dlugosc_s': round(n / 24, 4), 'opis': opis},
            'zrodlo_parametry': pr(src), 'wynik_parametry': pr(out), 'audio': bool(au),
            'uwaga': 'caly klip to jedna nieruchoma klatka (brak ruchu); ocena: niezaleznie, FC'}
    json.dump(meta, open(f'{W}/{uj}_lokalny_v1.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(uj, meta['wynik_parametry'], 'audio' if au else 'bez audio')
