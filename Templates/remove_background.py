#!/usr/bin/env python3
"""إزالة خلفية صورة باستخدام rembg (مجاني ومحلي).

التنصيب: pip install rembg pillow
الاستخدام:
    python remove_background.py photo.jpg photo_cut.png
    python remove_background.py ./folder ./folder_cut
"""

import argparse
import sys
from pathlib import Path

IMAGE_TYPES = {".jpg", ".jpeg", ".png", ".webp"}


def main() -> None:
    parser = argparse.ArgumentParser(description="إزالة خلفية صورة أو مجلد صور")
    parser.add_argument("source", help="ملف صورة أو مجلد")
    parser.add_argument("target", help="ملف الناتج أو مجلد الناتج")
    args = parser.parse_args()

    try:
        from rembg import remove
    except ImportError:
        sys.exit("نصّب rembg الأول: pip install rembg")

    source = Path(args.source)
    if source.is_file():
        files = [source]
        target_dir = Path(args.target).parent
        target_dir.mkdir(parents=True, exist_ok=True)
        out_path = Path(args.target)
        out_path.write_bytes(remove(source.read_bytes()))
        print(f"تم: {out_path}")
        return

    if not source.is_dir():
        sys.exit(f"مش لاقي المسار: {source}")

    target_dir = Path(args.target)
    target_dir.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in source.iterdir() if p.suffix.lower() in IMAGE_TYPES)
    if not files:
        sys.exit(f"مفيش صور في المجلد: {source}")

    for index, path in enumerate(files, start=1):
        out_path = target_dir / (path.stem + ".png")
        out_path.write_bytes(remove(path.read_bytes()))
        print(f"[{index}/{len(files)}] {out_path}")

    print(f"تم. الناتج في: {target_dir}")


if __name__ == "__main__":
    main()
