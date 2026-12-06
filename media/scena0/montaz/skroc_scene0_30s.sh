#!/bin/bash
# Scena 0 skrocona do 30 s (polowa 62 s) (decyzja wlasciciela 2026-12-06: "skrocic o polowe […] z 30 sekund, bo 20 jest za szybko").
# Tniemy TYLKO zaakceptowany plik SCENA0_FINAL_wideo_audio.mp4 (obraz razem z jego dzwiekiem, bez zmian w srodku).
# Z kazdego ujecia zostaje fragment z jego zdarzeniem i nuta fortepianu; czern 50-56 s wypada.
# Uruchamiac z media/scena0. Wynik: SCENA0_FINAL_30s.mp4
set -e
S=SCENA0_FINAL_wideo_audio.mp4
# odcinki (od, do) w pliku 62 s:
SEG=( "0.0 4.0"     # tytul ZERO w calosci (wejscie, nuta 2,0 s, zanik)
      "4.0 7.5"     # S0-01 krzeslo i kubek, para gnie sie przy nucie 6,0 s
      "10.04 13.04" # S0-02 telefon z czarnym ekranem, odbicie przy nucie 11,0 s
      "16.08 19.08" # S0-03 pusty murek na Nowym Swiecie
      "22.13 25.13" # S0-04 zolty sweter, kurz przy nutach 22,5 i 23,7 s
      "29.67 32.67" # S0-05 zolta teczka, swiatlo przy nucie 31,0 s
      "34.21 37.21" # S0-06 mapa sieci energetycznej
      "41.25 44.75" # S0-07 pusta ulica, rozjasnienie nieba przy nucie 42,0 s
      "56.0 58.0"   # karta ADAM: wejscie
      "60.0 62.0" ) # karta ADAM: zanik
f=""; c=""; i=0
for s in "${SEG[@]}"; do set -- $s; d=$(python3 -c "print(round($2-$1,3))")
  f+="[0:v]trim=$1:$2,setpts=PTS-STARTPTS[v$i];[0:a]atrim=$1:$2,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($d-0.03,3))"):d=0.03[a$i];"
  c+="[v$i][a$i]"; i=$((i+1)); done
ffmpeg -v error -y -i $S -filter_complex "${f}${c}concat=n=$i:v=1:a=1[v][a]" -map "[v]" -map "[a]" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart SCENA0_FINAL_30s.mp4
