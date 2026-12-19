#!/usr/bin/env python3
"""يكتب فكرة وسكريبت فيديو باستخدام Ollama المحلي (مجاني، بدون إنترنت).

الاستخدام:
    python script_writer.py "فكرة الفيديو" --minutes 3 --out script.md
    python script_writer.py "فكرة" --model qwen2.5:3b --tone "ودي وبسيط"

محتاج Ollama شغال على الجهاز: https://ollama.com
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/generate"

PROMPT = """أنت كاتب محتوى عربي محترف. اكتب سكريبت فيديو عن الفكرة التالية.

الفكرة: {idea}
المدة المطلوبة: {minutes} دقيقة تقريباً (حوالي {words} كلمة)
النبرة: {tone}

المطلوب في السكريبت:
1. عنوان مقترح للفيديو.
2. هوك في أول 15 ثانية يوقف المشاهد عن السكرول.
3. المقاطع بالترتيب، وكل مقطع فيه: التوقيت التقريبي، النص اللي يتقال، وإشارة للصورة أو المشهد المناسب.
4. خاتمة فيها دعوة واضحة لفعل واحد (اشترك، اكتب رأيك، جرب الحاجة دي).
5. في الآخر: 5 عناوين بديلة و5 كلمات مفتاحية.

اكتب بعربية بسيطة وطبيعية، جمل قصيرة، بدون حشو وبدون مبالغات.
"""


def generate(idea: str, minutes: float, tone: str, model: str) -> str:
    words = int(minutes * 140)
    prompt = PROMPT.format(idea=idea, minutes=minutes, words=words, tone=tone)
    payload = json.dumps(
        {"model": model, "prompt": prompt, "stream": False}
    ).encode("utf-8")
    request = urllib.request.Request(
        OLLAMA_URL, data=payload, headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(request, timeout=600) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as error:
        sys.exit(
            "مش قادر أوصل لأولّاما على localhost:11434.\n"
            "شغّل الأمر ده الأول: ollama serve\n"
            f"التفاصيل: {error}"
        )
    return data.get("response", "").strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="توليد سكريبت فيديو بموديل محلي")
    parser.add_argument("idea", help="فكرة الفيديو")
    parser.add_argument("--minutes", type=float, default=3.0, help="مدة الفيديو بالدقايق")
    parser.add_argument("--tone", default="بسيط وودي", help="نبرة الكلام")
    parser.add_argument("--model", default="qwen2.5:7b", help="اسم الموديل في Ollama")
    parser.add_argument("--out", default="script.md", help="ملف الناتج")
    args = parser.parse_args()

    script = generate(args.idea, args.minutes, args.tone, args.model)

    header = (
        f"# {args.idea}\n\n"
        f"- المدة المستهدفة: {args.minutes} دقيقة\n"
        f"- النبرة: {args.tone}\n"
        f"- الموديل: {args.model}\n\n---\n\n"
    )
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(header + script + "\n")

    print(f"تم. السكريبت في: {args.out}")
    print(f"عدد الكلمات: {len(script.split())}")


if __name__ == "__main__":
    main()
