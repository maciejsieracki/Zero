#!/usr/bin/env python3
"""Montaz roboczy sceny 7 BEZ UJ8-09 (Q25 otwarte), koszt 0 USD, bez API.
Jak zloz_sc7.sh (os v6, miks v6, mapowanie lokalne, napis czasu), ale UJ8-09 = czarna plansza o dlugosci z osi
(28 kl.), dzieki czemu audio (kwestia P2-006 Very) zostaje zsynchronizowane. Nie nadpisuje plikow: wyjscie _v1_bez_UJ8-09.
Uzycie: python3 -I media/E01_sc7/montaz/zloz_sc7_bez_UJ8-09.py [WYJSCIE_ROBOCZE.mp4]"""
import hashlib, json, os, subprocess, sys
KAT = 'media/E01_sc7'
OS = 'media/audio_scen/E01/E01_SCENA07_os_v6.json'
MIX = 'media/audio_scen/E01/E01_SCENA07_audio_v6.flac'
POMIJ = 'UJ8-09'
FPS = 24
fin = sys.argv[1] if len(sys.argv) > 1 else f'{KAT}/montaz/E01_SCENA07_v1_bez_UJ8-09.mp4'
if os.path.exists(fin):
    sys.exit(f'{fin} istnieje - nie nadpisuje (uzyj nowego _vN)')
mp = json.load(open(f'{KAT}/montaz/mapowanie_klipow_lokalnych.json', encoding='utf-8'))['mapowanie']
uj = json.load(open(OS, encoding='utf-8'))['ujecia']
def klip(cid):
    if cid in mp:
        p = f'{KAT}/wideo/{mp[cid]}'
        meta = json.load(open(p[:-4] + '.meta.json', encoding='utf-8'))
        assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == meta['wynik_sha256'], cid
        return p
    return f"{KAT}/wideo/{cid.replace('/', '-')}.mp4"
wej, filt, N = [], '', len(uj)
for n, u in enumerate(uj):
    k = u['out_klatka'] - u['in_klatka']
    if u['ujecie'] == POMIJ:
        wej += ['-f', 'lavfi', '-i', f'color=c=black:s=854x480:r={FPS}']
        filt += f'[{n}:v]trim=end_frame={k},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{n}];'
    else:
        p = klip(u['ujecie'])
        assert os.path.isfile(p), p
        wej += ['-i', p]
        filt += (f"[{n}:v]fps={FPS},trim=start_frame={u['in_klatka']}:end_frame={u['out_klatka']},setpts=PTS-STARTPTS,"
                 f"scale=854:480,setsar=1,format=yuv420p[v{n}];")
filt += ''.join(f'[v{n}]' for n in range(N)) + f'concat=n={N}:v=1:a=0[v]'
dur = sum(u['out_klatka'] - u['in_klatka'] for u in uj) / FPS
bez = fin.replace('.mp4', '_tmp_bez_napisu.mp4')
r = subprocess.run(['ffmpeg', '-v', 'error', '-y', *wej, '-i', MIX, '-filter_complex', filt, '-map', '[v]', '-map', f'{N}:a',
    '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
    '-t', f'{dur:.4f}', '-movflags', '+faststart', bez], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
r = subprocess.run(['bash', 'narzedzia/napis_czasu.sh', bez, fin, 'WARSAW. 29 YEARS AGO', '0.5', '4.5'], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
os.remove(bez)
print('OK', fin, f'{dur:.4f} s', f'{os.path.getsize(fin)/1048576:.1f} MB')
