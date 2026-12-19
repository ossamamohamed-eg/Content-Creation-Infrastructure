#!/usr/bin/env bash
# تنقية الصوت: قطع الترددات الواطية، تقليل الضوضاء، وتسوية المستوى.
# الاستخدام: bash clean_audio.sh raw.wav clean.wav [mono|stereo]
set -euo pipefail

IN=${1:?الاستخدام: clean_audio.sh raw.wav clean.wav [mono|stereo]}
OUT=${2:?محتاج اسم ملف الناتج}
CHANNELS=${3:-mono}

if [ ! -f "$IN" ]; then echo "مش لاقي الملف: $IN" >&2; exit 1; fi

if [ "$CHANNELS" = "mono" ]; then
  AC=1
else
  AC=2
fi

ffmpeg -y -i "$IN" \
  -af "highpass=f=80,afftdn=nr=12:nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 48000 -ac "$AC" \
  "$OUT"

echo "تم. الصوت النضيف: $OUT"
