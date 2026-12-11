#!/usr/bin/env python3
"""Lokalne klipy do montazu sceny 7 v7 (0 USD, ffmpeg, bez API; nie nadpisuje istniejacych plikow). Tworzy w ../wideo/:
(1) UJ8-18_lokalny_v3.mp4 (120 kl., ECHO-343): Vera idzie do drzwi i chwyta klamke (UJ8-18 kl. 0-30, kl. 28-30 dlon na klamce, cala sylwetka widoczna) |
    Dabrowski sam, plan zblizony (UJ8-10 kl. 0-25, nieuzywane w v6; usta zamkniete) | Dabrowski sam (UJ8-13 kl. 0-25, nieuzywane w v6; usta zamkniete) |
    plan ogolny, drzwi zamkniete, Vera poza kadrem (UJ8-18 kl. 111-120 zwolnione x2,7 + przytrzymanie ostatniej klatki). Drzwi nie sa pokazane w ruchu.
    31 + 26 + 26 + 37 = 120.
(2) UJ8-21_lokalny_v1.mp4 (118 kl., ECHO-344): Marek mowi (UJ8-21 kl. 24-82, od ostatniej klatki z zamknietymi ustami przed rozpoczeciem mowy; usta zamykaja sie ok. kl. 79) |
    wstawka reakcji Very (UJ8-22 kl. 0-34, usta zamkniete, ISTNIEJACE klatki) | Marek (UJ8-21 kl. 83-106, usta zamkniete). 59 + 35 + 24 = 118.
Uzycie: python3 -I media/E01_sc7/montaz/lokalne_poprawki_sc7_montaz_v7.py"""
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
NOTE = 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'


def seg(i, a, b, label, slow=1.0, hold=0):
    f = f'[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,scale=854:480,setsar=1,fps=24'
    if slow != 1.0:
        f += f',setpts={slow}*PTS,minterpolate=fps=24:mi_mode=blend'
    if hold:
        f += f',tpad=stop_mode=clone:stop_duration={hold / 24:.6f}'
    return f + f',format=yuv420p[{label}];'


def build(out, src, plan, nframes, meta):
    if os.path.exists(out):
        sys.exit(f'{out} istnieje - nie nadpisuje')
    f = ''.join(seg(i, a, b, f's{n}', slow, hold) for n, (i, a, b, slow, hold) in enumerate(plan))
    f += ''.join(f'[s{n}]' for n in range(len(plan))) + f'concat=n={len(plan)}:v=1:a=0[v]'
    cmd = ['ffmpeg', '-v', 'error', '-y'] + sum((['-i', f'{W}/{s}'] for s in src), []) + ['-filter_complex', f, '-map', '[v]',
           '-frames:v', str(nframes), '-r', '24', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p',
           '-movflags', '+faststart', out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    nf = int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames',
                             '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
    assert nf == nframes, nf
    meta.update({'zrodla': {k: sha(os.path.join(W, k)) for k in src}, 'wynik': os.path.basename(out), 'wynik_sha256': sha(out),
                 'klatek_wyniku': nframes, 'audio': False, 'koszt_USD': 0, 'uwaga': NOTE})
    json.dump(meta, open(out[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('OK', out)


# (zrodlo, od kl., do kl. wyl., spowolnienie, przytrzymanie)
build(f'{W}/UJ8-18_lokalny_v3.mp4', ['UJ8-18.mp4', 'UJ8-10.mp4', 'UJ8-13.mp4'],
      [(0, 0, 31, 1.0, 0), (1, 0, 26, 1.0, 0), (2, 0, 26, 1.0, 0), (0, 111, 121, 2.7, 10)], 120,
      {'id': 'UJ8-18', 'typ': 'lokalny montaz v3 (0 USD, ECHO-343): wyjscie Very bez teleportu i bez pokazywania drzwi w ruchu',
       'podzial': {'A_kl_0_30': '31 kl. Vera chwyta klamke (os 86,917-88,208 s); ostatni czytelny kadr: kl. 30 = 88,167 s, dlon na klamce',
                   'B_UJ8-10_kl_0_25': '26 kl. Dabrowski sam, zblizenie, usta zamkniete (os 88,208-89,292 s)',
                   'C_UJ8-13_kl_0_25': '26 kl. Dabrowski sam, usta zamkniete (os 89,292-90,375 s)',
                   'D_UJ8-18_kl_111_120': '10 kl. zwolnione x2,7 = 27 kl. + 10 kl. przytrzymania ostatniej klatki (os 90,375-91,917 s); drzwi zamkniete, Vera poza kadrem'}})
build(f'{W}/UJ8-21_lokalny_v1.mp4', ['UJ8-21.mp4', 'UJ8-22.mp4'],
      [(0, 24, 83, 1.0, 0), (1, 0, 35, 1.0, 0), (0, 83, 107, 1.0, 0)], 118,
      {'id': 'UJ8-21', 'typ': 'lokalny montaz v1 (0 USD, ECHO-344): bez otwartych ust Marka przed mowa, wstawka reakcji Very na reszte kwestii',
       'podzial': {'A_UJ8-21_kl_24_82': '59 kl. Marek (os 99,917-102,375 s); pierwsze otwarcie ust przy mowie = kl. 43 klipu = kl. 19 wyniku = 100,708 s',
                   'B_UJ8-22_kl_0_34': '35 kl. Vera slucha, usta zamkniete (os 102,375-103,833 s)',
                   'C_UJ8-21_kl_83_106': '24 kl. Marek, usta zamkniete (os 103,833-104,833 s)'}})
