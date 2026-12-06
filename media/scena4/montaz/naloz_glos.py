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
     '005': (H + '078_1795799813_esa3NF3b35qHQJfwfZLB.mp3', 0.0),
     '006': (H + '072_1795799798_A8cODRyvp7oSukyLVM7G.mp3', 0.0),
     '007': (H + '074_1795799807_F38ejXwvpt311fFKJkg1.mp3', 0.0),
     '008': (H + '071_1795799794_SxFLBAt7TKDcQxSntgOv.mp3', 0.0),
     '009': (H + '073_1795799801_bRxC2HOJyKNTA93fDD5B.mp3', 0.0),
     '010a': (D + 'E01-S04-010a_Juz_zlecilam.wav', 0.0),
     '010b': (D + 'E01-S04-010b_Pani_doktor.wav', 0.0),
     '011': (H + '076_1795799808_YUblRv8sNgSODdEgEIR6.mp3', 0.0)}
TLO = R + 'scena4/audio/S4_tlo_oddzial_bez_buczenia.wav'
W = R + 'scena4/wideo/'
# klip: (glosnosc tla, [(kwestia, start mowy w klipie [s])], [(plik efektu, start [s], glosnosc)])
KLIPY = {
 # rozmowa: usta Pawla ok. 2,5-4,5 s, Agi ok. 6,3-7,3 s; w montazu ciecie na 8,4 s (przeskok kadru przy 8,5 s)
 'UJ5-02_rozmowa': (0.8, [('001', 2.5), ('002', 6.3)], [(R + 'dzwieki_dodatkowe/S2_kroki_sala.mp3', 0.0, 0.3)]),
 # pocalunek w czolo ok. 2,5-3,5 s; usta Pawla od 0,75 s, Agi ok. 4,2 s
 'UJ5-04_pocalunek_v2': (0.8, [('003', 0.75), ('004', 4.2)], []),  # v2 zaakceptowane (ECHO-119); v1 zostaje w wideo/
 'UJ5-05_rozejscie': (0.8, [], []),
 'UJ5-01': (0.8, [], []),
 # drzwi otwieraja sie na korytarz: klamka/otwarcie ok. 2,6 s, domkniecie ok. 5,3 s
 'UJ5-06b': (0.8, [], [(R + 'elevenlabs_nowe/efekty/S2_drzwi_otwarcie.mp3', 2.6, 0.7), (R + 'elevenlabs_nowe/efekty/S2_drzwi_zamkniecie.mp3', 5.2, 0.7)]),
 'UJ5-07': (0.25, [], [(R + 'scena4/audio/S4_rekawiczki_zakladanie.mp3', 4.7, 0.6), (R + 'scena4/audio/S4_monitor_sygnal_72_min.wav', 0.0, 0.35)]),
 # sala: tlo ciche, sygnal monitora; usta Agi od ok. 0,8 s
 'UJ5-08': (0.25, [('005', 0.8)], [(R + 'scena4/audio/S4_monitor_sygnal_72_min.wav', 0.0, 0.35)]),
 'UJ5-09': (0.25, [('006', 0.6)], [(R + 'scena4/audio/S4_monitor_sygnal_72_min.wav', 0.0, 0.35)]),
 'UJ5-14': (0.25, [('010a', 0.5), ('010b', 2.75)], [(R + 'scena4/audio/S4_monitor_sygnal_72_min.wav', 0.0, 0.35)]),
 'UJ5-10_11': (0.25, [('007', 1.9), ('008', 3.35)], [(R + 'scena4/audio/S4_monitor_sygnal_72_min.wav', 0.0, 0.35)]),
 'UJ5-15': (0.25, [('011', 0.4)], [(R + 'scena4/audio/S4_monitor_sygnal_72_min.wav', 0.0, 0.35), (R + 'elevenlabs_nowe/efekty/S2_drzwi_otwarcie.mp3', 3.6, 0.7), (R + 'elevenlabs_nowe/efekty/S2_drzwi_zamkniecie.mp3', 7.25, 0.7)]),
 'UJ5-15a': (0.25, [('011', 0.32)], [(R + 'scena4/audio/S4_monitor_sygnal_72_min.wav', 0.0, 0.35), (R + 'elevenlabs_nowe/efekty/S2_drzwi_otwarcie.mp3', 3.4, 0.7)]),
 'UJ5-16': (0.25, [], [(R + 'scena4/audio/S4_monitor_sygnal_72_min.wav', 0.0, 0.35), (R + 'elevenlabs_nowe/efekty/S2_drzwi_otwarcie.mp3', 0.45, 0.7), (R + 'elevenlabs_nowe/efekty/S2_drzwi_zamkniecie.mp3', 4.55, 0.7)]),
 # UJ5-06c: klamka przy 0,7 s, skrzydlo rusza ok. 1,1 s; domkniete ok. 5,55 s (klatki co 0,2 s)
 'UJ5-06c': (0.8, [], [(R + 'elevenlabs_nowe/efekty/S2_drzwi_otwarcie.mp3', 0.95, 0.7), (R + 'elevenlabs_nowe/efekty/S2_drzwi_zamkniecie.mp3', 5.45, 0.7)]),
 'UJ5-13': (0.25, [('009', 0.35)], [(R + 'scena4/audio/S4_monitor_sygnal_72_min.wav', 0.0, 0.35)]),
}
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
