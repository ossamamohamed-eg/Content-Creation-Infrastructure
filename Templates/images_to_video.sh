#!/usr/bin/env bash
# يبني فيديو كامل من مجلد صور + ملف صوت، بمقاس ريلز أو يوتيوب.
# مدة كل صورة بتتحسب تلقائياً على طول الصوت.
# الاستخدام: bash images_to_video.sh ./images voice.wav output.mp4 [1080x1920|1920x1080]
set -euo pipefail

DIR=${1:?الاستخدام: images_to_video.sh ./images voice.wav output.mp4 [size]}
AUDIO=${2:?محتاج ملف الصوت}
OUT=${3:?محتاج اسم ملف الناتج}
SIZE=${4:-1080x1920}
W=${SIZE%x*}
H=${SIZE#*x}

if [ ! -d "$DIR" ]; then echo "مش لاقي المجلد: $DIR" >&2; exit 1; fi
if [ ! -f "$AUDIO" ]; then echo "مش لاقي الصوت: $AUDIO" >&2; exit 1; fi

WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

AUDIO_LEN=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$AUDIO")
COUNT=$(find "$DIR" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' \) | wc -l | tr -d ' ')
if [ "$COUNT" -eq 0 ]; then echo "مفيش صور في المجلد: $DIR" >&2; exit 1; fi

PER=$(awk -v len="$AUDIO_LEN" -v n="$COUNT" 'BEGIN { printf "%.3f", len / n }')
echo "الصوت: ${AUDIO_LEN}ث | الصور: $COUNT | مدة كل صورة: ${PER}ث"

: > "$WORK/list.txt"
find "$DIR" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' \) | sort | while read -r img; do
  printf "file '%s'\nduration %s\n" "$(realpath "$img")" "$PER" >> "$WORK/list.txt"
done
LAST=$(find "$DIR" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' \) | sort | tail -1)
printf "file '%s'\n" "$(realpath "$LAST")" >> "$WORK/list.txt"

ffmpeg -y -f concat -safe 0 -i "$WORK/list.txt" -i "$AUDIO" \
  -vf "scale=${W}:${H}:force_original_aspect_ratio=decrease,pad=${W}:${H}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1,fps=30,format=yuv420p" \
  -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 160k -shortest \
  "$OUT"

echo "تم. الفيديو: $OUT"
