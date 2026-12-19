#!/usr/bin/env bash
# يحوّل أي فيديو لمقاس ريلز 1080x1920 بخلفية مموّهة، من غير ما يقص الصورة الأساسية.
# الاستخدام: bash vertical_9x16.sh input.mp4 reel.mp4
set -euo pipefail

IN=${1:?الاستخدام: vertical_9x16.sh input.mp4 reel.mp4}
OUT=${2:?محتاج اسم ملف الناتج}

if [ ! -f "$IN" ]; then echo "مش لاقي الملف: $IN" >&2; exit 1; fi

ffmpeg -y -i "$IN" -filter_complex \
"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:4[bg];\
 [0:v]scale=1080:1920:force_original_aspect_ratio=decrease[fg];\
 [bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" \
  -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 160k \
  "$OUT"

echo "تم. نسخة الريلز: $OUT"
