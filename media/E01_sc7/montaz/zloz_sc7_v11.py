#!/usr/bin/env python3
"""Montaz sceny 7, WERSJA v11 (0 USD, bez API, v1-v9 nietkniete). Zmiana wzgledem v10: TYLKO obraz - lokalne poprawki S7-01/02/03/09/12 wg EVAL_MONTAZ_SC7_V10.md (Do zrobic lokalnie)
(ECHO-358/359; klipy z retusz_S7-*.py, mapowanie_klipow_lokalnych_v11.json). Dzwiek: ten sam plik audio co v9 (E01_SCENA07_audio_v8_offsety.flac, bit w bit), napis zastepczy
UJ8-09, synchron kuchni, wyjscie Very bez zmian. Uzycie: python3 -I media/E01_sc7/montaz/zloz_sc7_v11.py"""
import hashlib, json, os, subprocess, sys
KAT = 'media/E01_sc7'; AU = 'media/audio_scen/E01/'
OS = AU + 'E01_SCENA07_os_v6.json'
MON = f'{KAT}/montaz/'
FPS = 24
OUT_MIX = MON + 'E01_SCENA07_audio_v8_offsety.flac'     # audio v8 bez zmian
OUT_VID = MON + 'E01_SCENA07_v11_zastepcze_UJ8-09.mp4'
DISSOLVE = {'UJ8-04': 6}
for p in (OUT_VID,):
    if os.path.exists(p): sys.exit(f'{p} istnieje - nie nadpisuje')
assert os.path.exists(OUT_MIX)
o = json.load(open(OS, encoding='utf-8'))
# --- wideo ---
mp = json.load(open(f'{MON}mapowanie_klipow_lokalnych_v11.json', encoding='utf-8'))['mapowanie']
uj = o['ujecia']
OVR = {'UJ8-22': (31, 120)}   # ECHO-344: start ust Very (kl. 43) = 105,333 s osi => in_klatka 31
for u in uj:
    if u['ujecie'] in OVR: u['in_klatka'], u['out_klatka'] = OVR[u['ujecie']]
def klip(cid):
    if cid in mp:
        p = f'{KAT}/wideo/{mp[cid]}'
        assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == json.load(open(p[:-4] + '.meta.json', encoding='utf-8'))['wynik_sha256'], cid
        return p
    return f"{KAT}/wideo/{cid.replace('/', '-')}.mp4"
wej, filt, N = [], '', len(uj)
for n, u in enumerate(uj):
    wej += ['-i', klip(u['ujecie'])]
    pre = DISSOLVE.get(uj[n - 1]['ujecie'], 0) if n else 0
    if u['ujecie'] == 'UJ8-09':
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
