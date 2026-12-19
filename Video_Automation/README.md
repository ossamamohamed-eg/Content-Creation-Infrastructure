# Video_Automation — المونتاج الآلي والترجمة وإنتاج الفيديو

## الأدوات

| الأداة | بتعمل إيه | امتى تستخدمها |
|---|---|---|
| **FFmpeg** | القص والدمج والضغط وكتابة الترجمة | كل حاجة. هو العمود الفقري |
| **MoviePy** | مونتاج ببايثون | تجميع مقاطع وصور ونصوص في فيديو |
| **Auto-Editor** | قص الصمت تلقائياً | تسجيل طويل عايز تقصره في دقيقة |
| **pyvideotrans** | ترجمة ودبلجة | تحويل فيديو عربي لإنجليزي أو العكس |
| **Subtitle Edit** | تحرير الترجمة | تصحيح توقيت الترجمة يدوياً |
| **auto-subtitle** | ترجمة تلقائية مدمجة | فيديو سريع بترجمة |
| **WhisperX** | تفريغ بتوقيت دقيق | ترجمة بكلمة بكلمة |
| **yt-dlp** | تنزيل مراجع | مادة خام للعمل عليها |
| **Shotcut / Kdenlive** | مونتاج رسومي | لما تحتاج تحكم يدوي |

## القوالب الجاهزة

| القالب | بيعمل إيه |
|---|---|
| `burn_subtitles.sh` | يحرق الترجمة في الفيديو بخط عربي واضح |
| `auto_cut_silence.sh` | يشيل الصمت والوقفات تلقائياً |
| `vertical_9x16.sh` | يحوّل أي فيديو لمقاس ريلز مع خلفية مموّهة |
| `images_to_video.sh` | يحوّل صور + تعليق صوتي لفيديو كامل |
| `new_project.sh` | ينشئ مجلد مشروع منظم |

## التشغيل السريع

```bash
# فيديو كامل من صور وصوت
bash ../Templates/images_to_video.sh ./images voice.wav output.mp4

# ترجمة مدمجة
bash ../Templates/burn_subtitles.sh raw.mp4 subs.srt final.mp4

# قص الصمت
bash ../Templates/auto_cut_silence.sh talk.mp4 short.mp4

# ريلز
bash ../Templates/vertical_9x16.sh final.mp4 reel.mp4
```

## أوامر FFmpeg بتعمل ٨٠٪ من الشغل

```bash
# ضغط فيديو من غير ما تخسر جودة
ffmpeg -i in.mp4 -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 128k out.mp4

# قص من الدقيقة ١ للدقيقة ٣
ffmpeg -ss 00:01:00 -to 00:03:00 -i in.mp4 -c copy out.mp4

# دمج صوت مع فيديو
ffmpeg -i video.mp4 -i voice.wav -c:v copy -c:a aac -shortest out.mp4

# تسوية مستوى الصوت
ffmpeg -i voice.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 out.wav
```
