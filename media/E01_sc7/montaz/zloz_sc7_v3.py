#!/usr/bin/env python3
"""Montaz sceny 7, WERSJA v3 (0 USD, bez API, v1/v2 nietkniete). Zmiany wzgledem v2:
(1) klipy wg mapowanie_klipow_lokalnych_v3.json: UJ8-04_r2 w calosci (klatki 0-210, 8,7917 s) z krotkim dissolve (6 kl. = 0,25 s) na koncu
    zamiast twardego ciecia; UJ8-25_r2_lokalny_v1; UJ8-26 lokalny v1; UJ8-01 i UJ8-19 v1; UJ8-09 ZASTEPCZE (Q25 otwarte); reszta oryginaly;
(2) offsety kwestii z offsety_kwestii_v3.json (dobor_offsetow_sc7_v3.py; P2-002 i P2-015 z nowego pomiaru ust, reszta jak v2);
    audio przesuwane w osi miksu, wideo bez zmian, os czasu bez zmian (dissolve nie skraca sceny: UJ8-05/06 ma 6 klatek wstepu przed in-point).
Uzycie: python3 -I media/E01_sc7/montaz/zloz_sc7_v3.py"""
import hashlib, json, os, subprocess, sys
import numpy as np
KAT = 'media/E01_sc7'; AU = 'media/audio_scen/E01/'
OS = AU + 'E01_SCENA07_os_v6.json'
MON = f'{KAT}/montaz/'
FPS, SR = 24, 48000
OUT_MIX = MON + 'E01_SCENA07_audio_v3_offsety.flac'
OUT_STEM = MON + 'E01_SCENA07_stem_mowa_v3_offsety.flac'
TAB = MON + 'offsety_kwestii_v3.json'
DISSOLVE = {'UJ8-04': 6}   # klatki przenikania na koncu klipu (z nastepnym ujeciem; os czasu bez zmian)
OUT_VID = MON + 'E01_SCENA07_v3_zastepcze_UJ8-09.mp4'
# offset audio kwestii [s] (+ = pozniej) z tabeli v3
OFFSETY = {t['id']: t['offset_s'] for t in json.load(open(TAB, encoding='utf-8'))['offsety']}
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
mix = mowa + st['tlo'] + st['efekty'] + st['muzyka']
def flac(x, p, ch):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-c:a', 'flac', p],
                   input=(np.repeat(x[:, None], 2, 1) if ch == 2 else x).astype('<f4').tobytes(), check=True)
flac(mowa, OUT_STEM, 1); flac(mix, OUT_MIX, 2)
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
nast_diss = {}   # indeks ujecia -> klatki przenikania z nastepnym
for n, u in enumerate(uj):
    wej += ['-i', klip(u['ujecie'])]
    pre = DISSOLVE.get(uj[n - 1]['ujecie'], 0) if n else 0   # wstep (klatki przed in-point) dla ujecia po dissolve
    if u['ujecie'] == 'UJ8-09':   # zastepcze: 28 klatek od 0
        filt += f"[{n}:v]fps={FPS},trim=start_frame=0:end_frame={u['out_klatka'] - u['in_klatka']},setpts=PTS-STARTPTS,scale=854:480,setsar=1,format=yuv420p[v{n}];"
    else:
        assert u['in_klatka'] >= pre, u['ujecie']
        filt += (f"[{n}:v]fps={FPS},trim=start_frame={u['in_klatka'] - pre}:end_frame={u['out_klatka']},setpts=PTS-STARTPTS,"
                 f"scale=854:480,setsar=1,format=yuv420p[v{n}];")
etyk, n = [], 0
while n < N:
    u = uj[n]
    if u['ujecie'] in DISSOLVE:
        d = DISSOLVE[u['ujecie']]; len_a = u['out_klatka'] - u['in_klatka']
        filt += f"[v{n}][v{n+1}]xfade=transition=fade:duration={d/FPS:.6f}:offset={(len_a - d)/FPS:.6f}[x{n}];"
        etyk.append(f'x{n}'); n += 2
    else:
        etyk.append(f'v{n}'); n += 1
filt += ''.join(f'[{e}]' for e in etyk) + f'concat=n={len(etyk)}:v=1:a=0[v]'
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
