#!/usr/bin/env python3
"""Podglad audio sceny 4 (oś montażu z KARTY_UJEC_scena4.md, zapas 1 s przed mowa wyciety).
Uzycie: python3 zloz_podglad_audio_scena4.py OUT.wav [--bez-tla]"""
import json, subprocess, sys
R = 'media/'
J = {k['id']: k for k in json.load(open('docs/produkcja/audio/E01_czasy_realne.json'))['kwestie']} \
    if isinstance(json.load(open('docs/produkcja/audio/E01_czasy_realne.json')), dict) else \
    {k['id']: k for k in json.load(open('docs/produkcja/audio/E01_czasy_realne.json'))}
# (ujecie, dlugosc klipu, wyciete z poczatku, kwestia, okno ust od startu klipu)
U = [('UJ5-01', 4, 0, None, 0), ('UJ5-02/03', 9, 0, '001', 3.5), ('UJ5-04', 6, 1, '002', 1.5),
     ('UJ5-05', 5, 1, '003', 1.5), ('UJ5-06', 6, 1, '004', 1.5), ('UJ5-06b', 6, 0, None, 0),
     ('UJ5-07', 7, 0, None, 0), ('UJ5-08', 4, 1, '005', 1.5), ('UJ5-09', 10, 1, '006', 1.5),
     ('UJ5-10', 5, 1, '007', 1.5), ('UJ5-11', 5, 1, '008', 1.5), ('UJ5-12a', 5, 0, None, 0),
     ('UJ5-12b', 4, 0, None, 0), ('UJ5-13', 8, 1, '009', 1.5), ('UJ5-14', 7, 1, '010', 1.5),
     ('UJ5-15', 9, 1, '011', 1.5)]
t = 0.0; ev = []; start = {}
for uid, d, cut, k, okno in U:
    start[uid] = t
    if k:
        q = J['E01-S04-' + k]
        ev.append((R + q['plik'].split('media/', 1)[1], t + okno - cut - q['mowa_od_s'], 1.0, ''))
    t += d - cut
T = t
E = R + 'elevenlabs_nowe/efekty/'
# drzwi: UJ5-06b klamka+otwarcie 0,9 s, domkniecie 5,0 s; UJ5-15 (po wycieciu 1 s) klamka 3,7, domkniecie 7,0
ev += [(E + 'S2_drzwi_otwarcie.mp3', start['UJ5-06b'] + 0.9, 0.7, ''),
       (E + 'S2_drzwi_zamkniecie.mp3', start['UJ5-06b'] + 4.9, 0.7, ''),
       (E + 'S2_drzwi_otwarcie.mp3', start['UJ5-15'] + 3.7, 0.7, ''),
       (E + 'S2_drzwi_zamkniecie.mp3', start['UJ5-15'] + 6.9, 0.7, '')]
inp = ['-f', 'lavfi', '-t', f'{T}', '-i', 'anullsrc=r=48000:cl=stereo']; fl = []; lab = ['[0]']
for i, (f, at, vol, _) in enumerate(ev, 1):
    inp += ['-i', f]; ms = int(round(max(at, 0) * 1000))
    fl.append(f'[{i}]aresample=48000,aformat=channel_layouts=stereo,volume={vol},adelay={ms}|{ms}[e{i}]'); lab.append(f'[e{i}]')
if '--bez-tla' not in sys.argv:
    n = len(ev) + 1; B = 'media/scena4/audio/S4_tlo_oddzial_bez_buczenia.wav'
    s_in = start['UJ5-07']; s_out = start['UJ5-15'] + 4.0; s_cl = start['UJ5-15'] + 7.0
    inp += ['-stream_loop', '-1', '-i', B]
    # korytarz glosno (x0,8), w sali przytlumiony zza drzwi (x0,25); w UJ5-15 drzwi otwarte 4,0-7,0
    vexpr = (f"if(lt(t,{s_in}),0.8,if(lt(t,{s_out}),0.25,if(lt(t,{s_cl}),0.8,0.25)))")
    fl.append(f'[{n}]atrim=0:{T},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,'
              f'volume=\'{vexpr}\':eval=frame[b]'); lab.append('[b]')
fl.append(''.join(lab) + f'amix=inputs={len(lab)}:normalize=0:duration=first[a]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fl), '-map', '[a]',
                '-c:a', 'pcm_s16le', sys.argv[1]], check=True)
print(f'{T:.2f} s'); [print(f'{u:9s} {s:6.2f}') for u, s in start.items()]
