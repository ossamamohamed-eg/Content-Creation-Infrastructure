# التنصيب من الصفر

الهدف من الملف ده إنك توصل لمرحلة إنك تعمل فيديو كامل (صوت + صورة + ترجمة) بأوامر بسيطة.
مش محتاج تفهم كل خطوة، نفّذها بالترتيب وخلاص.

## قبل ما تبدأ

- نظام التشغيل: ويندوز ١٠/١١، أو لينكس، أو ماك.
- مساحة فاضية: ١٥ جيجا على الأقل (الموديلات بتاخد مساحة).
- كارت شاشة: مش شرط. كل حاجة هنا بتشتغل على المعالج، بس بكارت NVIDIA بتفرق كتير في السرعة.

## الخطوة ١: بايثون

نصّب Python 3.10 أو أحدث من python.org.
في ويندوز علّم على "Add Python to PATH" وأنت بتنصّب.

اتأكد إنه اتسطّب:

```
python --version
pip --version
```

## الخطوة ٢: FFmpeg

FFmpeg هو اللي بيقص ويدمج ويكتب الترجمة. لازم يكون متاح في الـ PATH.

- ويندوز: نزّل النسخة من gyan.dev أو من ffmpeg.org، فك الضغط، وحط مجلد bin في الـ PATH.
- لينكس: `sudo apt install ffmpeg`
- ماك: `brew install ffmpeg`

اتأكد:

```
ffmpeg -version
```

## الخطوة ٣: أولّاما (النماذج اللغوية)

```
# لينكس / ماك
curl -fsSL https://ollama.com/install.sh | sh

# ويندوز: نزّل المثبّت من ollama.com
```

بعد التنصيب نزّل موديل مناسب للعربي:

```
ollama pull qwen2.5:7b
```

لو جهازك ضعيف استخدم `ollama pull qwen2.5:3b`.

اتأكد إنه شغال:

```
ollama run qwen2.5:7b "اكتبلي فكرة فيديو عن الصبر في ٣ سطور"
```

## الخطوة ٤: أدوات بايثون

```
pip install faster-whisper
pip install rembg
pip install moviepy
pip install pydub
pip install argostranslate
```

أدوات اختيارية بتوفر وقت كبير:

```
pip install auto-editor      # قص الصمت تلقائياً
pip install yt-dlp           # تنزيل فيديوهات
```

## الخطوة ٥: صوت عربي (Piper)

Piper بيدي تعليق صوتي محلي سريع من غير إنترنت.

```
pip install piper-tts
```

نزّل صوت عربي من صفحة الأصوات في مستودع Piper، وبعدها:

```
python -m piper --model ar_JO-kareem-medium.onnx --output_file out.wav < script.txt
```

## الخطوة ٦: الخطوط العربية

نصّب خط عربي واحد على الأقل (Cairo أو Noto Naskh Arabic) عشان الترجمة تظهر صح في الفيديو.
من غير خط عربي، FFmpeg هيطلع مربعات مكان الحروف.

## اختبار سريع إن كل حاجة شغالة

من مجلد `Templates`:

```
bash clean_audio.sh test.wav test_clean.wav
python transcribe_to_srt.py test.wav test.srt
bash burn_subtitles.sh video.mp4 test.srt video_subtitled.mp4
```

لو التلاتة اشتغلوا، البنية التحتية جاهزة.

## مشاكل شائعة

| المشكلة | الحل |
|---|---|
| `ffmpeg: command not found` | FFmpeg مش في الـ PATH. أعد التنصيب وعلّم على خيار الـ PATH |
| الترجمة العربية بتطلع مربعات | نزّل خط عربي وحدد مساره في القالب |
| التفريغ بطيء جداً | جرّب موديل `small` أو `base` بدل `large` |
| `CUDA out of memory` | قلل حجم الموديل أو شغّل على المعالج |
| أولّاما مش بيرد | اتأكد إنه شغال: `ollama list` |
