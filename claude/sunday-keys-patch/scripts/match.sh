# match.sh OUTDIR take1.wav take2.wav ... : MP3s at equal loudness (louder ones turned down), because the louder of two mixes always seems better
out="$1"; shift; mkdir -p "$out"; lufs() { ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1 | grep -oE "\-[0-9.]+"; }
low=$(for f in "$@"; do lufs "$f"; done | sort -n | head -1)
for f in "$@"; do g=$(awk "BEGIN{print $low - ($(lufs "$f"))}"); o="$out/$(basename "${f%.wav}").mp3"; ffmpeg -v error -y -i "$f" -af "volume=${g}dB" -q:a 2 "$o" && echo "$o (${g} dB, now $low LUFS)"; done
