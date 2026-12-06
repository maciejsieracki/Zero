#!/bin/bash
# Montaz sceny 3 (49,5 s). Uruchamiac z media/scena3. Wynik: /tmp/s3/E01_SCENA03_ADAM_Oslo_BSL4_T_minus_14.mp4
# Klipy: 01 0-4 | 02 0-3 | 03 0-8 | 04 0-3 (+"Adam") | 05 0-9 | 06 0-3 | 07 1-4 | 08 1-4 | 09 0-5 | 10 0-6 + stopklatka 2,5 s
# Dzwiek: cisza (bez tla), szept x1,5 od 33,5 s, szelest karteczki 22,5 i 23,25 s. Napisy: szept 33,5-35,3; "T−14" na POCZATKU sceny 0,3-3,3 s (decyzja wlasciciela 2026-12-06: na koncu zlewal sie z "T−9" sceny 4).
set -e; O=/tmp/s3; mkdir -p $O; W=wideo; F=/usr/share/fonts/truetype/dejavu
ffmpeg -v error -y -i $W/UJ3-01.mp4 -i $W/UJ3-02.mp4 -i $W/UJ3-03.mp4 -i $W/UJ3-04.mp4 -i $W/UJ3-05.mp4 \
 -i $W/UJ3-06.mp4 -i $W/UJ3-07.mp4 -i $W/UJ3-08.mp4 -i $W/UJ3-09.mp4 -i $W/UJ3-10.mp4 -filter_complex "\
[0:v]trim=0:4,setpts=PTS-STARTPTS[v0];[1:v]trim=0:3,setpts=PTS-STARTPTS[v1];[2:v]trim=0:8,setpts=PTS-STARTPTS[v2];\
[3:v]trim=0:3,setpts=PTS-STARTPTS,drawtext=fontfile=$F/DejaVuSerif.ttf:text='Adam':x=395:y=300:fontsize=22:fontcolor=0x3a4a9a@0.85[v3];\
[4:v]trim=0:9,setpts=PTS-STARTPTS[v4];[5:v]trim=0:3,setpts=PTS-STARTPTS[v5];[6:v]trim=1:4,setpts=PTS-STARTPTS[v6];\
[7:v]trim=1:4,setpts=PTS-STARTPTS[v7];[8:v]trim=0:5,setpts=PTS-STARTPTS[v8];\
[9:v]trim=0:6,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2.5[v9];\
[v0][v1][v2][v3][v4][v5][v6][v7][v8][v9]concat=n=10:v=1:a=0,fps=24,format=yuv420p,\
drawtext=fontfile=$F/DejaVuSans.ttf:text='Już po wszystkim.':x=(w-tw)/2:y=h-50:fontsize=22:fontcolor=white:borderw=2:bordercolor=black:enable='between(t,33.5,35.3)',\
drawtext=fontfile=$F/DejaVuSans-Bold.ttf:text='T−14':x=(w-tw)/2:y=(h-th)/2:fontsize=40:fontcolor=white:borderw=2:bordercolor=black@0.6:alpha='if(lt(t,0.8),(t-0.3)/0.5,if(lt(t,2.8),1,(3.3-t)/0.5))':enable='between(t,0.3,3.3)'[v]" \
 -map "[v]" -c:v libx264 -crf 18 $O/v.mp4
ffmpeg -v error -y -f lavfi -t 49.5 -i anullsrc=r=48000:cl=stereo -i ../elevenlabs_historia/064_1795783536_yYbe00yNBZks231aknVN.mp3 \
 -i ../elevenlabs_nowe/efekty/S2_raport_podanie.mp3 -i ../elevenlabs_nowe/efekty/S2_raport_podanie.mp3 -filter_complex "\
[1]volume=1.5,aresample=48000,adelay=33500|33500[w];\
[2]atrim=0:0.6,asetpts=PTS-STARTPTS,highpass=f=120,volume=0.4,aresample=48000,adelay=22500|22500[r1];\
[3]atrim=0.4:1.04,asetpts=PTS-STARTPTS,highpass=f=120,volume=0.4,aresample=48000,adelay=23250|23250[r2];\
[0][w][r1][r2]amix=inputs=4:normalize=0:duration=first[a]" -map "[a]" -c:a pcm_s16le $O/a.wav
ffmpeg -v error -y -i $O/v.mp4 -i $O/a.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $O/E01_SCENA03_ADAM_Oslo_BSL4_T_minus_14.mp4
