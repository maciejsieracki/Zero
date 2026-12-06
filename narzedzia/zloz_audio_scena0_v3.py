#!/usr/bin/env python3
"""Scena 0, audio v3 (2026-12-06): nuty fortepianu przesuniete na faktyczne ciecia/zdarzenia w SCENA0_FINAL.
Klipy maja 6,0417 s zamiast 6 s, wiec ciecia sa w 4,0 / 10,042 / 16,083 / 22,125 / 28,167 / 34,208 / 41,25 s,
a zdarzenia z polecen (S0-02 odbicie 1,0 s; S0-04 kurz 0,5 i 1,7 s; S0-05 swiatlo 3,0 s; S0-07 niebo 1,0 s)
wypadaly do 0,25 s po nucie. v2 = media/scena0/SCENA0_audio_pelne_v2.mp3 (narzedzia/zloz_audio_scen.py)."""
import sys; sys.path.insert(0,'narzedzia')
from zloz_audio_scen import build, fx
C=[4.0,10.0417,16.0833,22.125,28.1667,34.2083,41.25]   # poczatki S0-01..S0-07
build('media/scena0/SCENA0_audio_v3.mp3',62,'media/scena0/tlo/tlo_scena0_A_C_62s.mp3',0,[],[
  fx('S0_pianino_A4',2.0,target=-14,kind='muzyka'),fx('S0_pianino_A4',C[0]+2.0,target=-14,kind='muzyka'),
  fx('S0_pianino_Bb4',C[1]+1.0,target=-14,kind='muzyka'),
  fx('S0_pianino_A4',C[3]+0.5,target=-16,kind='muzyka'),fx('S0_pianino_A4',C[3]+1.7,target=-16,kind='muzyka'),
  fx('S0_pianino_A4',C[4]+3.0,target=-18,kind='muzyka'),fx('S0_pianino_A4',C[6]+1.0,target=-12,kind='muzyka'),
  fx('S0_pad_Amoll',29.5,target=-30,fade_in=4,fade_out=3,kind='muzyka')])
