#!/usr/bin/env python3
"""تفريغ صوت/فيديو إلى ملف ترجمة SRT باستخدام faster-whisper (مجاني ومحلي).

التنصيب:  pip install faster-whisper
الاستخدام:
    python transcribe_to_srt.py voice.wav subs.srt
    python transcribe_to_srt.py interview.mp3 subs.srt --lang ar --model small
    python transcribe_to_srt.py lecture.mp4 lecture.txt --format txt
"""

import argparse
import sys


def format_timestamp(seconds: float) -> str:
    milliseconds = int(round(seconds * 1000))
    hours, milliseconds = divmod(milliseconds, 3_600_000)
    minutes, milliseconds = divmod(milliseconds, 60_000)
    secs, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{milliseconds:03d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="تفريغ صوت إلى نص أو SRT")
    parser.add_argument("media", help="ملف الصوت أو الفيديو")
    parser.add_argument("out", help="ملف الناتج (.srt أو .txt)")
    parser.add_argument("--lang", default=None, help="كود اللغة مثل ar أو en (تلقائي لو سايبها فاضية)")
    parser.add_argument("--model", default="small", help="حجم الموديل: tiny, base, small, medium, large-v3")
    parser.add_argument("--format", choices=["srt", "txt"], default="srt", help="صيغة الناتج")
    parser.add_argument("--device", default="auto", help="cpu أو cuda أو auto")
    args = parser.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("نصّب المكتبة الأول: pip install faster-whisper")

    print(f"بيحمّل الموديل {args.model} ...")
    model = WhisperModel(args.model, device=args.device, compute_type="auto")

    print("بيفرّغ ... (الملفات الطويلة بتاخد وقت)")
    segments, info = model.transcribe(
        args.media,
        language=args.lang,
        vad_filter=True,
        beam_size=5,
    )
    print(f"اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.0%})")

    lines = []
    for index, segment in enumerate(segments, start=1):
        text = segment.text.strip()
        if not text:
            continue
        if args.format == "srt":
            lines.append(
                f"{index}\n"
                f"{format_timestamp(segment.start)} --> {format_timestamp(segment.end)}\n"
                f"{text}\n"
            )
        else:
            lines.append(text)

    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")

    print(f"تم. الناتج في: {args.out}")


if __name__ == "__main__":
    main()
