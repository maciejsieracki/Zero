#!/usr/bin/env python3
"""Audio wstawki T-10 (28 s): UJ6-01 0-4, UJ6-02 4-16, UJ6-03 16-23, UJ6-04 23-28. ECHO-145.
Glos: Melania PL z audiobooka (104, 'Wu Ha O'); tekst = scenariusz (sprawdzone STT).
Uruchamiac z katalogu repozytorium: python3 -I media/wstawkaT10/montaz/zloz_audio_T10.py"""
import subprocess
G='media/elevenlabs_historia/104_1796462217_PQw4j7YWyRPYDj4mf6uC.mp3'
TLO='media/elevenlabs_projekt/tla/S6_tlo_studio_TV_2026-12-05T09-01-58.mp3'
JING='media/elevenlabs_projekt/tla/S6_jingle_newsowy_2026-11-27T17-22-49.mp3'
PAP='media/elevenlabs_nowe/efekty/S2_teczka_papiery.mp3'
OUT='media/wstawkaT10/montaz/T10_audio'
T=28
# czesc 1 glosu: plik 0-11.2 s ("Swiatowa" od 0.12 s) -> start mowy 4.5 s (UJ6-02 + 0.5 s)
# czesc 2 glosu: plik 11.2-17.24 s ("Rzecznik" od 11.44 s) -> start mowy 16.5 s (UJ6-03 + 0.5 s)
P1=4.5-0.12; P2=16.5-11.44
fl=[f'[1]atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,volume=3.0,afade=t=in:d=0.5,afade=t=out:st={T-1}:d=1[tlo]',
    f'[2]aresample=48000,volume=0.45,afade=t=out:st=3.2:d=0.8[j]',
    f'[3]atrim=0:11.2,asetpts=PTS-STARTPTS,aresample=48000,volume=0.85,adelay={int(P1*1000)}|{int(P1*1000)}[g1]',
    f'[3]atrim=11.2:17.24,asetpts=PTS-STARTPTS,aresample=48000,volume=0.85,adelay={int((P2+11.2)*1000)}|{int((P2+11.2)*1000)}[g2]',
    f'[4]atrim=0.6:2.0,asetpts=PTS-STARTPTS,aresample=48000,volume=0.2,afade=t=out:st=1.0:d=0.4,adelay=23600|23600[p]',
    f'[0][tlo][j][g1][g2][p]amix=inputs=6:normalize=0:duration=first,alimiter=limit=0.9[a]']
subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-t',str(T),'-i','anullsrc=r=48000:cl=stereo',
    '-stream_loop','-1','-i',TLO,'-i',JING,'-i',G,'-i',PAP,'-filter_complex',';'.join(fl),'-map','[a]',
    '-c:a','libmp3lame','-b:a','192k',OUT+'.mp3'],check=True)
print('OK',OUT+'.mp3')
