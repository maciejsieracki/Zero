#!/usr/bin/env python3
"""Montaz sceny 8 jako JEDEN film z dzwiekiem (0 USD, lokalny ffmpeg, bez API): klipy Seedance (UJ9-05 -> klip lokalny) wg osi v4
(media/audio_scen/E01/E01_SCENA08_os_v4.json) + miks v4 (zloz_dzwiek_sc8_v4.py). Polski, bez napisow dialogowych; tylko napis czasu
"T−9" (karta A0.1/A0.2), jak w zloz_sc8.sh. Nie nadpisuje plikow: wyjscie _v1_z_dzwiekiem (+ _podglad).
Uzycie: python3 -I media/E01_sc8/montaz/zloz_sc8_v1_dzwiek.py [--dry-run]"""
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
os.chdir(ROOT)
KAT = 'media/E01_sc8'
OS = 'media/audio_scen/E01/E01_SCENA08_os_v4.json'
MIX = 'media/audio_scen/E01/E01_SCENA08_audio_v4.flac'
MAP = {'UJ9-05': 'UJ9-05_lokalny_v1.mp4'}
FPS = 24
DRY = '--dry-run' in sys.argv
FIN = f'{KAT}/montaz/E01_SCENA08_v1_z_dzwiekiem.mp4'
PODGLAD = f'{KAT}/montaz/E01_SCENA08_v1_z_dzwiekiem_podglad.mp4'
run = lambda c: subprocess.run(c, capture_output=True, text=True)
dur = lambda p: float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).stdout)
os_ = json.load(open(OS, encoding='utf-8')); uj = os_['ujecia']
bl = []
def klip(cid):
    if cid in MAP:
        p = f'{KAT}/wideo/{MAP[cid]}'
        meta = json.load(open(p[:-4] + '.meta.json', encoding='utf-8'))
        if hashlib.sha256(open(p, 'rb').read()).hexdigest() != meta['wynik_sha256']:
            bl.append(f'{cid}: SHA klipu lokalnego != meta')
        return p
    return f"{KAT}/wideo/{cid.replace('/', '-')}.mp4"
wej, filt, N = [], '', len(uj)
for n, u in enumerate(uj):
    p = klip(u['ujecie'])
    if not os.path.isfile(p):
        bl.append(f'brak {p}'); continue
    nk = round(dur(p) * FPS)
    if u['out_klatka'] > nk + 1:
        bl.append(f"{u['ujecie']}: out {u['out_klatka']} > klatek klipu {nk}")
    wej += ['-i', p]
    filt += (f"[{n}:v]fps={FPS},trim=start_frame={u['in_klatka']}:end_frame={u['out_klatka']},setpts=PTS-STARTPTS,"
             f"scale=854:480,setsar=1,format=yuv420p[v{n}];")
filt += ''.join(f'[v{n}]' for n in range(N)) + f'concat=n={N}:v=1:a=0[v]'
k = sum(u['out_klatka'] - u['in_klatka'] for u in uj); d_obraz = k / FPS; d_audio = dur(MIX)
print(f'[os] ujec {N}, klatek {k} = {d_obraz:.4f} s; audio {d_audio:.4f} s')
if abs(d_obraz - d_audio) > 1 / FPS:
    bl.append('obraz != audio (> 1 klatka)')
if bl:
    sys.exit('BLEDY: ' + '; '.join(bl))
if DRY:
    print('DRY-RUN OK'); sys.exit(0)
for p in (FIN, PODGLAD):
    if os.path.exists(p): sys.exit(f'{p} istnieje - nie nadpisuje (nowy numer _vN)')
bez = FIN.replace('.mp4', '_tmp.mp4')
r = run(['ffmpeg', '-v', 'error', '-y', *wej, '-i', MIX, '-filter_complex', filt, '-map', '[v]', '-map', f'{N}:a',
         '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
         '-t', f'{d_audio:.4f}', '-movflags', '+faststart', bez])
if r.returncode: sys.exit(r.stderr)
r = run(['bash', 'narzedzia/napis_czasu.sh', bez, FIN, 'T−9', '0.5', '4.5'])
if r.returncode: sys.exit(r.stderr)
os.remove(bez)
r = run(['ffmpeg', '-v', 'error', '-y', '-i', FIN, '-c:v', 'libx264', '-crf', '24', '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k',
         '-movflags', '+faststart', PODGLAD])
if r.returncode: sys.exit(r.stderr)
for p in (FIN, PODGLAD):
    print('OK', p, f'{os.path.getsize(p)/1048576:.1f} MB', f'{dur(p):.3f} s')
