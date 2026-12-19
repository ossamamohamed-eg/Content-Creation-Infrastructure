# قوالب التشغيل

كل قالب هنا بيشتغل بأمر واحد. الغرض إنك متعيدش كتابة نفس الأوامر كل مشروع.

| القالب | الاستخدام | محتاج إيه |
|---|---|---|
| `script_writer.py` | فكرة + سكريبت فيديو كامل | Ollama |
| `transcribe_to_srt.py` | تفريغ صوت/فيديو لملف ترجمة | faster-whisper |
| `clean_audio.sh` | تنقية الصوت وتسوية المستوى | FFmpeg |
| `burn_subtitles.sh` | حرق الترجمة في الفيديو بخط عربي | FFmpeg + خط عربي |
| `auto_cut_silence.sh` | شيل الصمت والوقفات | auto-editor |
| `vertical_9x16.sh` | تحويل لأي فيديو لمقاس ريلز | FFmpeg |
| `images_to_video.sh` | فيديو كامل من صور + صوت | FFmpeg |
| `remove_background.py` | إزالة خلفية صورة أو مجلد صور | rembg |
| `new_project.sh` | إنشاء مجلد مشروع منظم | - |

## خط سير كامل من الصفر

```bash
# ١. مشروع جديد
bash new_project.sh "فيديو عن الصبر"
cd "فيديو عن الصبر"

# ٢. السكريبت
python ../../Templates/script_writer.py "الصبر وأثره على القرارات" --minutes 2 --out work/script.md

# ٣. التعليق الصوتي (بعد ما تسجّل أو تولّد الصوت في input/voice.wav)

# ٤. تنقية الصوت
bash ../../Templates/clean_audio.sh input/voice.wav work/voice_clean.wav

# ٥. الترجمة
python ../../Templates/transcribe_to_srt.py work/voice_clean.wav work/subs.srt --lang ar

# ٦. الفيديو من الصور
bash ../../Templates/images_to_video.sh input/images work/voice_clean.wav work/rough.mp4

# ٧. الترجمة المدمجة
bash ../../Templates/burn_subtitles.sh work/rough.mp4 work/subs.srt output/final.mp4 "Cairo" 28

# ٨. نسخة ريلز
bash ../../Templates/vertical_9x16.sh output/final.mp4 output/final_reel.mp4
```

## ملاحظات على القوالب

- القوالب بتفترض إن `ffmpeg` متاح في الـ PATH.
- `burn_subtitles.sh` محتاج خط عربي منصّب. الافتراضي `Cairo`، وتقدر تغيّره: `bash burn_subtitles.sh in.mp4 s.srt out.mp4 "Noto Naskh Arabic" 28`.
- `images_to_video.sh` بيحسب مدة كل صورة تلقائياً من طول الصوت، فالصور بتتوزع على الكلام كله.
- كل القوالب بتوقف لو الملف مش موجود وبتقول السبب، مش بتفشل بصمت.

## قوالب البرومبت

في مجلد `prompts/`:

- `idea.md` — ١٠ أفكار مرتبة
- `script.md` — سكريبت بمدة محددة
- `hook.md` — أول ٣ ثواني
- `research.md` — تحويل مرجع لزوايا محتوى
