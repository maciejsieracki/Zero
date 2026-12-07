#!/bin/bash
# PODGLAD sceny 5 (dawny P1): klipy przyciete do dlugosci z zloz_audio_S5_podglad.py + audio S5_audio_podglad.wav
# Uruchamiac z katalogu repozytorium. Najpierw: python3 -I media/blokP1/montaz/zloz_audio_S5_podglad.py
set -e
W=media/blokP1/wideo; O=media/blokP1/montaz
L="UJ3-01_v2:96 UJ3-02_v3:216 UJ3-03:144 UJ3-04_v2:168 UJ3-05_v2:120 UJ3-06-07_v3:240 UJ3-08_v2:288 UJ3-09_v2:168 UJ3-10:144 UJ3-11:192 UJ3-12:120 UJ3-13_v2:288 UJ3-14:144 UJ3-15_v2:168 UJ3-16_v3:216 UJ3-17_v3:96 UJ3-18_v2:144 UJ3-19_v2:144 UJ3-20_v2:120"
ins=(); f=""; n=0
for x in $L; do ins+=(-i $W/${x%:*}.mp4); f+="[$n:v]trim=end_frame=${x#*:},setpts=PTS-STARTPTS,fps=24,format=yuv420p[v$n];"; n=$((n+1)); done
c=""; for i in $(seq 0 $((n-1))); do c+="[v$i]"; done
ffmpeg -v error -y "${ins[@]}" -i $O/S5_audio_podglad.wav -filter_complex "${f}${c}concat=n=$n:v=1:a=0[v]" -map "[v]" -map $n:a -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 192k -shortest $O/SCENA5_podglad_wideo_audio.mp4
