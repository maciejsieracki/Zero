#!/usr/bin/env python3
"""Montaz roboczy sceny 7, WERSJA v3 (0 USD, bez API, bez nadpisywania v1). Zmiany wzgledem v1:
NIE URUCHOMIONY (finalny montaz to osobny krok po ocenie). Roznica wzgledem v2: mapowanie v3 (UJ8-04_r2, UJ8-25_r2_lokalny_v1), nowe nazwy wynikow; OFFSETY audio bez zmian (do ponownego pomiaru ust po ocenie).
(1) przesuniecie sciezki kwestii (audio w osi miksu, nie wideo) wg tabeli OFFSETY - kwestia zaczyna sie z ruchem ust (+-0,2 s),
    jesli miesci sie w klipie i nie nakłada na inne kwestie; mowa = stem mowy v6 z wycietymi i przesunietymi kwestiami, reszta stemow v6;
(2) UJ8-26_lokalny_v1 (bez dryfu kamery), mapowanie klipow v2;
(3) UJ8-09 = ZASTEPCZE (UJ8-08 przyciemniona do czerni, etykieta na obrazie) do decyzji Q25.
Uzycie: python3 -I media/E01_sc7/montaz/zloz_sc7_v3.py"""
import hashlib, json, os, subprocess, sys
import numpy as np
KAT = 'media/E01_sc7'; AU = 'media/audio_scen/E01/'
OS = AU + 'E01_SCENA07_os_v6.json'
MON = f'{KAT}/montaz/'
FPS, SR = 24, 48000
OUT_MIX = MON + 'E01_SCENA07_audio_v3_offsety.flac'
OUT_STEM = MON + 'E01_SCENA07_stem_mowa_v3_offsety.flac'
OUT_TAB = MON + 'offsety_kwestii_v3.json'
OUT_VID = MON + 'E01_SCENA07_v3_zastepcze_UJ8-09.mp4'
# offset audio kwestii [s] (+ = pozniej); uzasadnienie pomiarow w RAPORT_MONTAZ_SC7_V2.md
OFFSETY = {'E01-P2-007': 0.52, 'E01-P2-008': 0.48, 'E01-P2-009': -0.22}
for p in (OUT_MIX, OUT_VID):
    if os.path.exists(p): sys.exit(f'{p} istnieje - nie nadpisuje')
def raw(path, ch=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ar', str(SR)] + (['-ac', str(ch)] if ch else []) + ['-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, '<f4').copy()
o = json.load(open(OS, encoding='utf-8')); kw = {k['id']: k for k in o['kwestie']}
st = {n: raw(f'{AU}E01_SCENA07_stem_{n}_v6.flac') for n in ('mowa', 'tlo', 'efekty', 'muzyka')}
mowa = st['mowa'].copy(); tab = []
for k, off in OFFSETY.items():
    a, b = int(round(kw[k]['start_pliku_s'] * SR)), int(round(kw[k]['koniec_pliku_s'] * SR))
    seg = mowa[a:b].copy(); mowa[a:b] = 0; kw[k]['_seg'] = (a, seg, off)
for k, (a, seg, off) in ((k, kw[k]['_seg']) for k in OFFSETY):
    i = a + int(round(off * SR)); mowa[i:i + len(seg)] += seg
    tab.append(dict(id=k, ujecie=kw[k]['ujecie'], offset_s=off, mowa_od_v1_s=kw[k]['mowa_od_s'], mowa_do_v1_s=kw[k]['mowa_do_s'],
                    mowa_od_v2_s=round(kw[k]['mowa_od_s'] + off, 3), mowa_do_v2_s=round(kw[k]['mowa_do_s'] + off, 3)))
mix = mowa + st['tlo'] + st['efekty'] + st['muzyka']
def flac(x, p, ch):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-c:a', 'flac', p],
                   input=(np.repeat(x[:, None], 2, 1) if ch == 2 else x).astype('<f4').tobytes(), check=True)
flac(mowa, OUT_STEM, 1); flac(mix, OUT_MIX, 2)
json.dump(dict(opis='Offsety audio kwestii v2 (os miksu; wideo bez zmian). Zrodlo: os v6 + pomiar ruchu ust pomiar_ust_sc7_v2.py',
               offsety=tab, mix=OUT_MIX, stem_mowa=OUT_STEM), open(OUT_TAB, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# --- wideo ---
mp = json.load(open(f'{MON}mapowanie_klipow_lokalnych_v3.json', encoding='utf-8'))['mapowanie']
uj = o['ujecia']
def klip(cid):
    if cid in mp:
        p = f'{KAT}/wideo/{mp[cid]}'
        assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == json.load(open(p[:-4] + '.meta.json', encoding='utf-8'))['wynik_sha256'], cid
        return p
    return f"{KAT}/wideo/{cid.replace('/', '-')}.mp4"
wej, filt, N = [], '', len(uj)
for n, u in enumerate(uj):
    wej += ['-i', klip(u['ujecie'])]
    if u['ujecie'] == 'UJ8-09':   # zastepcze: 28 klatek od 0
        filt += f"[{n}:v]fps={FPS},trim=start_frame=0:end_frame={u['out_klatka'] - u['in_klatka']},setpts=PTS-STARTPTS,scale=854:480,setsar=1,format=yuv420p[v{n}];"
    else:
        filt += (f"[{n}:v]fps={FPS},trim=start_frame={u['in_klatka']}:end_frame={u['out_klatka']},setpts=PTS-STARTPTS,"
                 f"scale=854:480,setsar=1,format=yuv420p[v{n}];")
filt += ''.join(f'[v{n}]' for n in range(N)) + f'concat=n={N}:v=1:a=0[v]'
dur = sum(u['out_klatka'] - u['in_klatka'] for u in uj) / FPS
bez = OUT_VID.replace('.mp4', '_tmp_bez_napisu.mp4')
r = subprocess.run(['ffmpeg', '-v', 'error', '-y', *wej, '-i', OUT_MIX, '-filter_complex', filt, '-map', '[v]', '-map', f'{N}:a',
    '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', f'{dur:.4f}',
    '-movflags', '+faststart', bez], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
r = subprocess.run(['bash', 'narzedzia/napis_czasu.sh', bez, OUT_VID, 'WARSAW. 29 YEARS AGO', '0.5', '4.5'], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
os.remove(bez)
print('OK', OUT_VID, f'{dur:.4f} s', f'{os.path.getsize(OUT_VID)/1048576:.1f} MB')
