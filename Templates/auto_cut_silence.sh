#!/usr/bin/env bash
# يشيل الصمت والوقفات من التسجيل تلقائياً باستخدام auto-editor.
# التنصيب: pip install auto-editor
# الاستخدام: bash auto_cut_silence.sh talk.mp4 short.mp4 [0.5]
set -euo pipefail

IN=${1:?الاستخدام: auto_cut_silence.sh talk.mp4 short.mp4 [silence_seconds]}
OUT=${2:?محتاج اسم ملف الناتج}
SILENCE=${3:-0.5}

if [ ! -f "$IN" ]; then echo "مش لاقي الملف: $IN" >&2; exit 1; fi
if ! command -v auto-editor >/dev/null 2>&1; then
  echo "نصّب auto-editor الأول: pip install auto-editor" >&2
  exit 1
fi

auto-editor "$IN" --output "$OUT" --silence-threshold 0.04 --min-silence "$SILENCE"sec

echo "تم. الفيديو المختصر: $OUT"
