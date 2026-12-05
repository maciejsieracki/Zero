#!/usr/bin/env bash
# Kontrola rozmiaru plikow przed commitem (ECHO-083): zaden plik w repozytorium > 90 MB.
# Uzycie:  narzedzia/kontrola_rozmiaru.sh            -> sprawdza pliki w indeksie (staged)
#          narzedzia/kontrola_rozmiaru.sh --podziel PLIK.mp4   -> dzieli wideo/audio na czesci <= 85 MB (bez ponownego kodowania)
LIMIT=$((90*1024*1024))
if [ "${1:-}" = "--podziel" ]; then
  f="$2"; sz=$(stat -c %s "$f"); dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  n=$(python3 -c "import math;print(max(1,math.ceil($sz/(85*1024*1024))))")
  seg=$(python3 -c "print(round($dur/$n+1,2))")
  base="${f%.*}"; ext="${f##*.}"
  ffmpeg -loglevel error -y -i "$f" -c copy -f segment -segment_time "$seg" -reset_timestamps 1 "${base}_cz%02d.${ext}"
  ls -la "${base}"_cz*."${ext}"; exit 0
fi
bad=0
while IFS= read -r f; do
  [ -f "$f" ] || continue
  s=$(stat -c %s "$f")
  if [ "$s" -gt "$LIMIT" ]; then echo "ZA DUZY ($((s/1024/1024)) MB > 90 MB): $f" >&2; bad=1; fi
done < <(git diff --cached --name-only --diff-filter=AM)
exit $bad
