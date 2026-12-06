#!/usr/bin/env python3
"""Nakłada głosy ElevenLabs (i tło oddziału) na klip sceny 4; dźwięk z generatora wyciszony.
Użycie: python3 naloz_glos.py  (z katalogu repozytorium) — przetwarza wszystkie klipy z listy KLIPY.
Czasy wstawienia kwestii = start ruchu ust zmierzony na klatkach co 0,25 s (KARTY_UJEC_scena4.md)."""
import subprocess, os
R = 'media/'
H = R + 'elevenlabs_historia/'
D = R + 'scena4/audio/dialogi/'
# kwestia: (plik, poczatek mowy w pliku [s])
Q = {'001': (H + '068_1795799784_w3CzYHQd8aJa0ramd5r3.mp3', 0.0), '002': (H + '067_1795799784_8eKq3DHhQyYtkQZcFyfd.mp3', 0.0),
     '003': (H + '066_1795799783_yas3gTw5ptBMT7qemrEr.mp3', 0.0), '004': (D + 'E01-S04-004_Ty_tez.wav', 0.06),
     '005': (H + '078_1795799813_esa3NF3b35qHQJfwfZLB.mp3', 0.0)}
TLO = R + 'scena4/audio/S4_tlo_oddzial_bez_buczenia.wav'
W = R + 'scena4/wideo/'
# klip: (glosnosc tla, [(kwestia, start mowy w klipie [s])], [(plik efektu, start [s], glosnosc)])
KLIPY = {}
def zrob(cid, tlo, kw, ef=()):
    src = W + cid + '.mp4'; out = W + 'z_glosem/' + cid + '_z_glosem.mp4'
    os.makedirs(W + 'z_glosem', exist_ok=True)
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
    ins = ['-i', src, '-stream_loop', '-1', '-i', TLO]; f = [f'[1:a]atrim=0:{dur},volume={tlo},aresample=48000[t]']; mix = ['[t]']
    n = 2
    for k, t in kw:
        p, od = Q[k]; ins += ['-i', p]
        d = max(0, t - od); f.append(f'[{n}:a]aresample=48000,adelay={int(d*1000)}:all=1[a{n}]'); mix.append(f'[a{n}]'); n += 1
    for p, t, g in ef:
        ins += ['-i', p]; f.append(f'[{n}:a]aresample=48000,volume={g},adelay={int(t*1000)}:all=1[a{n}]'); mix.append(f'[a{n}]'); n += 1
    f.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{dur}[m]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[m]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', str(dur), out], check=True)
    print(out)
if __name__ == '__main__':
    for cid, (tlo, kw, ef) in KLIPY.items():
        zrob(cid, tlo, kw, ef)
