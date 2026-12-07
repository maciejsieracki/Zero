#!/bin/bash
# napis_czasu.sh WEJSCIE WYJSCIE "TEKST" [START=0.5] [KONIEC=4.5]
# Dyskretny napis czasu i miejsca w lewym dolnym rogu (A02: kroj bezszeryfowy, #F2F2F2,
# delikatny cien, wys. liter ok. 4,5% kadru, margines ok. 5%), wejscie/wyjscie fade 0,4 s. Dzwiek kopiowany.
in=$1; out=$2; txt=$3; a=${4:-0.5}; b=${5:-4.5}
al="if(lt(t,$a),0,if(lt(t,$a+0.4),(t-$a)/0.4,if(lt(t,$b-0.4),1,if(lt(t,$b),($b-t)/0.4,0))))"
ffmpeg -v error -y -i "$in" -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='$txt':fontsize=22:fontcolor=0xF2F2F2:shadowcolor=black@0.6:shadowx=1:shadowy=1:x=0.05*w:y=h-0.06*h-th:alpha='$al'" \
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart "$out"
