#!/usr/bin/env python3
"""Podglad audio sceny 4 (oś montażu z KARTY_UJEC_scena4.md, zapas 1 s przed mowa wyciety).
Uzycie: python3 zloz_podglad_audio_scena4.py OUT.wav [--bez-tla]"""
import json, subprocess, sys
R = 'media/'
J = {k['id']: k for k in json.load(open('docs/produkcja/audio/E01_czasy_realne.json'))['kwestie']} \
    if isinstance(json.load(open('docs/produkcja/audio/E01_czasy_realne.json')), dict) else \
    {k['id']: k for k in json.load(open('docs/produkcja/audio/E01_czasy_realne.json'))}
# (ujecie, koniec uzytego fragmentu klipu [s], wyciete z poczatku, kwestia, okno ust od startu klipu)
# UJ5-05 konczy sie w montazu na 3,0 s klipu, UJ5-06 zaczyna od 1,2 s: przerwa Kochana jestes -> Wiem o tym ok. 0,75 s
# (uwaga wlasciciela 2026-12-06: przerwa byla za duza, ok. 3 s)
U = [('UJ5-01', 4, 0, None, 0), ('UJ5-02/03', 9, 0, '001', 3.5), ('UJ5-04', 6, 1, '002', 1.5),
     ('UJ5-05', 3.0, 1, '003', 1.5), ('UJ5-06', 6, 1.2, '004', 1.5), ('UJ5-06b', 6, 0, None, 0),
     ('UJ5-07', 7, 0, None, 0), ('UJ5-08', 4, 1, '005', 1.5), ('UJ5-09', 10, 1, '006', 1.5),
     ('UJ5-10', 5, 1, '007', 1.5), ('UJ5-11', 5, 1, '008', 1.5), ('UJ5-12a', 5, 0, None, 0),
     ('UJ5-12b', 4, 0, None, 0), ('UJ5-13', 8, 1, '009', 1.5), ('UJ5-14', 7, 1, '010', 1.5),
     ('UJ5-15', 9, 1, '011', 1.5)]
t = 0.0; ev = []; start = {}
for uid, d, cut, k, okno in U:
    start[uid] = t
    if k:
        q = dict(J['E01-S04-' + k])
        if k == '004':  # w oryginale kwestia powiedziana DWA razy (STT ElevenLabs) — uzyte jedno powtorzenie
            q.update(plik='media/scena4/audio/dialogi/E01-S04-004_Wiem_o_tym_jedno_powtorzenie.wav', mowa_od_s=0.18)
        ev.append((R + q['plik'].split('media/', 1)[1], t + okno - cut - q['mowa_od_s'], 1.0, ''))
    t += d - cut
T = t
E = R + 'elevenlabs_nowe/efekty/'
# drzwi: UJ5-06b klamka+otwarcie 0,9 s, domkniecie 5,0 s; UJ5-15 (po wycieciu 1 s) klamka 3,7, domkniecie 7,0
ev += [(E + 'S2_drzwi_otwarcie.mp3', start['UJ5-06b'] + 0.9, 0.7, ''),
       (E + 'S2_drzwi_zamkniecie.mp3', start['UJ5-06b'] + 4.9, 0.7, ''),
       (E + 'S2_drzwi_otwarcie.mp3', start['UJ5-15'] + 3.7, 0.7, ''),
       (E + 'S2_drzwi_zamkniecie.mp3', start['UJ5-15'] + 6.9, 0.7, '')]
# kroki studentow cicho w tle UJ5-02/03 (do dopasowania do tempa po wygenerowaniu wideo)
K = R + 'dzwieki_dodatkowe/S2_kroki_sala.mp3'
ev += [(K, start['UJ5-02/03'] + 0.5, 0.3, ''), (K, start['UJ5-02/03'] + 4.5, 0.3, '')]
# zakladanie rekawiczek w UJ5-07 (3,8-6,0 s klipu)
ev += [(
         R + 'scena4/audio/S4_rekawiczki_zakladanie.mp3', start['UJ5-07'] + 3.8, 0.6, '')]
inp = ['-f', 'lavfi', '-t', f'{T}', '-i', 'anullsrc=r=48000:cl=stereo']; fl = []; lab = ['[0]']
for i, (f, at, vol, _) in enumerate(ev, 1):
    inp += ['-i', f]; ms = int(round(max(at, 0) * 1000))
    fl.append(f'[{i}]aresample=48000,aformat=channel_layouts=stereo,volume={vol},adelay={ms}|{ms}[e{i}]'); lab.append(f'[e{i}]')
# sygnal monitora poza kadrem przez caly czas w sali (UJ5-07 .. koniec UJ5-15)
nm = len(ev) + 1; Mo = 'media/scena4/audio/S4_monitor_sygnal_72_min.wav'; m0 = start['UJ5-07']
inp += ['-stream_loop', '-1', '-i', Mo]
fl.append(f'[{nm}]atrim=0:{T - m0},asetpts=PTS-STARTPTS,aresample=48000,adelay={int(m0*1000)}|{int(m0*1000)}[mon]')
lab.append('[mon]')
if '--bez-tla' not in sys.argv:
    n = len(ev) + 2; B = 'media/scena4/audio/S4_tlo_oddzial_bez_buczenia.wav'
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
