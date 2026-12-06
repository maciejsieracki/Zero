#!/bin/bash
# zlacz_sceny.sh WYJSCIE PLIK1 PLIK2 ...  — laczy sceny bez rozjezdzania dzwieku.
# Kazdy plik: obraz i dzwiek od 0 s (setpts/asetpts), oba przyciete/dopelnione do DLUGOSCI OBRAZU,
# 854x480, 24 kl./s, 48 kHz stereo. Dzieki temu blad nie sumuje sie na kolejnych scenach.
out=$1; shift; ins=(); f=""; i=0
for p in "$@"; do
  d=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 "$p")
  ins+=(-i "$p")
  f+="[$i:v]fps=fps=24:start_time=0,scale=854:480,format=yuv420p,setsar=1,trim=duration=$d[v$i];"
  f+="[$i:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=duration=$d[a$i];"
  i=$((i+1))
done
c=""; for ((k=0;k<i;k++)); do c+="[v$k][a$k]"; done
ffmpeg -v error -y "${ins[@]}" -filter_complex "${f}${c}concat=n=$i:v=1:a=1[v][a]" -map "[v]" -map "[a]" \
  -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart "$out"
