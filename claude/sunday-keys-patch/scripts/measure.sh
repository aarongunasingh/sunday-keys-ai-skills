# measure.sh file.wav ... : loudness, true peak, loudest 0.4 s and level per tone band (dB, mean) for each file. A pluck or piano fades: compare it with held sounds by its loudest moment as well as by the average
for f in "$@"; do
  echo "== $f"
  r=$(ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -f null - 2>&1); echo "$r" | grep -E "^ +(I|Peak):" | tr -s ' ' | tr '\n' ' '
  printf 'Loudest: %s LUFS ' "$(echo "$r" | grep -oE ' M: *-[0-9.]+' | grep -oE '[0-9.]+' | sort -n | head -1 | sed 's/^/-/')"
  for b in "sub 20 60" "low 60 200" "mud 200 500" "mid 500 2000" "presence 2000 5000" "air 5000 14000"; do set -- $b
    printf "| %s %s " "$1" "$(ffmpeg -hide_banner -nostats -i "$f" -af "highpass=f=$2:p=2,highpass=f=$2:p=2,lowpass=f=$3:p=2,lowpass=f=$3:p=2,volumedetect" -f null - 2>&1 | grep -oE 'mean_volume: \S+' | cut -d' ' -f2)"; done; echo
done
