#!/usr/bin/env bash
# يحرق ملف ترجمة SRT جوه الفيديو بخط عربي واضح.
# الاستخدام: bash burn_subtitles.sh input.mp4 subs.srt output.mp4 ["Cairo"] [24]
set -euo pipefail

IN=${1:?الاستخدام: burn_subtitles.sh input.mp4 subs.srt output.mp4 [font] [size]}
SRT=${2:?محتاج ملف الترجمة}
OUT=${3:?محتاج اسم ملف الناتج}
FONT=${4:-"Cairo"}
SIZE=${5:-24}

if [ ! -f "$IN" ]; then echo "مش لاقي الملف: $IN" >&2; exit 1; fi
if [ ! -f "$SRT" ]; then echo "مش لاقي الترجمة: $SRT" >&2; exit 1; fi

# خط عربي منصّب على الجهاز مطلوب، وإلا الحروف بتطلع مربعات
ffmpeg -y -i "$IN" \
  -vf "subtitles=${SRT}:force_style='FontName=${FONT},FontSize=${SIZE},PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=40,Alignment=2'" \
  -c:v libx264 -crf 20 -preset medium -c:a copy \
  "$OUT"

echo "تم. الفيديو بالترجمة: $OUT"
