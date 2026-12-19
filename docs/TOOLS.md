# جدول الأدوات الكامل

كل الأدوات هنا مجانية ومفتوحة المصدر. الأرقام والتراخيص متحقق منها من GitHub في ديسمبر ٢٠٢٦.
عمود **الحالة**: شغال = بيتحدّث باستمرار، متوقف = المستودع Archived (بيسيب شغال بس مش بيتطور)، بديل = فيه أداة أحدث بتعمل نفس الشغل.

## ١. الأفكار والبحث وكتابة السكريبت

| الأداة | بتعمل إيه | الترخيص | الحالة | المستودع |
|---|---|---|---|---|
| Ollama | تشغيل نماذج لغوية على جهازك بأمر واحد، بدون إنترنت وبدون فلوس | MIT | شغال | https://github.com/ollama/ollama |
| llama.cpp | تشغيل النماذج اللغوية بكفاءة على أي جهاز، حتى من غير كارت شاشة | MIT | شغال | https://github.com/ggml-org/llama.cpp |
| Open WebUI | واجهة محادثة كاملة زي ChatGPT على النموذج المحلي بتاعك | Open WebUI License (مبني على BSD-3، فيه شرط عن العلامة التجارية) | شغال | https://github.com/open-webui/open-webui |
| LangChain | ربط النموذج بأدوات وملفات وذاكرة في سكربت واحد | MIT | شغال | https://github.com/langchain-ai/langchain |
| CrewAI | فريق وكلاء بيدوروا على موضوع ويكتبوا مسودة | MIT | شغال | https://github.com/crewAIInc/crewAI |
| Crawl4AI | سحب نص أي صفحة ويب نظيف وجاهز للتحليل | Apache-2.0 | شغال | https://github.com/unclecode/crawl4ai |
| MarkItDown | تحويل PDF وWord وPowerPoint لنص/Markdown للبحث | MIT | شغال | https://github.com/microsoft/markitdown |
| STORM | بحث كامل من مصادر متعددة وكتابة تقرير منظم | MIT | شغال | https://github.com/stanford-oval/storm |
| Browser Use | تشغيل المتصفح آلياً للبحث وجمع المعلومات | MIT | شغال | https://github.com/browser-use/browser-use |
| Argos Translate | ترجمة بدون إنترنت بين عشرات اللغات | MIT | شغال | https://github.com/argosopentech/argos-translate |

## ٢. الصوت: تعليق صوتي وتفريغ وتحسين

| الأداة | بتعمل إيه | الترخيص | الحالة | المستودع |
|---|---|---|---|---|
| faster-whisper | تفريغ الصوت لنص أسرع ٤ مرات من Whisper العادي بنفس الدقة | MIT | شغال | https://github.com/SYSTRAN/faster-whisper |
| Whisper | التفريغ الأصلي من OpenAI، أدق في اللغات الصعبة | MIT | شغال | https://github.com/openai/whisper |
| whisper.cpp | نفس Whisper بس بلغة C++، بيشتغل على أي جهاز | MIT | شغال | https://github.com/ggml-org/whisper.cpp |
| WhisperX | تفريغ مع تحديد مين بيتكلم وإمتى (مفيد للمقابلات) | BSD-2 | شغال | https://github.com/m-bain/whisperX |
| Piper | تعليق صوتي محلي سريع جداً، فيه أصوات عربية | GPL-3.0 | شغال | https://github.com/OHF-Voice/piper1-gpl |
| Coqui TTS | تعليق صوتي متعدد اللغات ونسخ صوتك (XTTS) | MPL-2.0 | شغال (تحديثات قليلة) | https://github.com/coqui-ai/TTS |
| OpenVoice | استنساخ الصوت وتغيير النبرة | MIT | شغال | https://github.com/myshell-ai/OpenVoice |
| espeak-ng | صوت احتياطي خفيف جداً لكل اللغات | GPL-3.0 | شغال | https://github.com/espeak-ng/espeak-ng |
| DeepFilterNet | إزالة ضوضاء وصدى من التسجيل | MIT / Apache-2.0 | شغال | https://github.com/Rikorose/DeepFilterNet |
| Demucs | فصل الصوت البشري عن الموسيقى | MIT | بديل: adefossez/demucs | https://github.com/facebookresearch/demucs |
| Audio Separator | واجهة سهلة حول Demucs وغيره لفصل المسارات | MIT | شغال | https://github.com/nomadkaraoke/python-audio-separator |
| Ultimate Vocal Remover | برنامج رسومي لفصل الصوت عن الموسيقى | MIT | شغال | https://github.com/Anjok07/ultimatevocalremovergui |
| pyannote-audio | تحديد المتحدثين وتقسيم الصوت | MIT | شغال | https://github.com/pyannote/pyannote-audio |
| pydub | قص ودمج وتغيير مستوى الصوت ببايثون | MIT | شغال | https://github.com/jiaaro/pydub |

## ٣. الصور والمرئيات

| الأداة | بتعمل إيه | الترخيص | الحالة | المستودع |
|---|---|---|---|---|
| ComfyUI | توليد صور بنماذج مفتوحة بسير عمل مرئي، الأدق في التحكم | GPL-3.0 | شغال | https://github.com/comfyanonymous/ComfyUI |
| Diffusers | مكتبة توليد وتعديل الصور برمجياً | Apache-2.0 | شغال | https://github.com/huggingface/diffusers |
| InvokeAI | استوديو توليد صور كامل بواجهة سهلة | Apache-2.0 | شغال | https://github.com/invoke-ai/InvokeAI |
| Stable Diffusion WebUI | الواجهة الأشهر لتوليد الصور | AGPL-3.0 | شغال (تحديثات بطيئة) | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| FLUX | نماذج توليد صور بجودة عالية | Apache-2.0 (الكود) | شغال | https://github.com/black-forest-labs/flux |
| rembg | إزالة خلفية الصور بأمر واحد | MIT | شغال | https://github.com/danielgatis/rembg |
| backgroundremover | إزالة خلفية صور وفيديو | MIT | شغال | https://github.com/nadermx/backgroundremover |
| Real-ESRGAN | تكبير الصور ٤ أضعاف مع تحسين التفاصيل | BSD-3 | شغال | https://github.com/xinntao/Real-ESRGAN |
| ImageMagick | معالجة صور بالأوامر: قص، تحويل، ضغط، دمج | ImageMagick License | شغال | https://github.com/ImageMagick/ImageMagick |
| Pillow | تعديل الصور ببايثون | MIT-CMU | شغال | https://github.com/python-pillow/Pillow |
| OpenCV | معالجة فيديو وصور برمجياً | Apache-2.0 | شغال | https://github.com/opencv/opencv |
| Penpot | تصميم واجهات ورسومات مجاني في المتصفح | MPL-2.0 | شغال | https://github.com/penpot/penpot |
| Excalidraw | رسم توضيحي وشرح بصري بسرعة | MIT | شغال | https://github.com/excalidraw/excalidraw |
| Blender | ثري دي وأنيميشن وموشن جرافيك | GPL-3.0 | شغال | https://github.com/blender/blender |
| Manim | رسوم متحركة رياضية وعلمية بالكود | MIT | شغال | https://github.com/ManimCommunity/manim |

ملاحظة مهمة: نماذج FLUX وFish Speech بعض أوزانها مرخّصة للاستخدام غير التجاري فقط. الكود مفتوح، لكن الأوزان ليها شروط. راجع صفحة النموذج قبل الاستخدام التجاري.

## ٤. الفيديو والمونتاج والترجمة

| الأداة | بتعمل إيه | الترخيص | الحالة | المستودع |
|---|---|---|---|---|
| FFmpeg | الأداة الأم: قص، دمج، ضغط، ترجمة مدمجة، تحويل أي صيغة | LGPL-2.1+ / GPL | شغال | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مونتاج برمجي ببايثون: تجميع مقاطع، نصوص، موسيقى | MIT | شغال | https://github.com/Zulko/moviepy |
| ffmpeg-python | كتابة أوامر FFmpeg بشكل مقروء داخل بايثون | Apache-2.0 | شغال | https://github.com/kkroening/ffmpeg-python |
| Auto-Editor | قص الصمت والوقفات تلقائياً، بيوفر نص وقت المونتاج | Unlicense | شغال | https://github.com/WyattBlue/auto-editor |
| pyvideotrans | ترجمة الفيديو ودبلجته آلياً بلغات كتير | GPL-3.0 | شغال | https://github.com/jianchang512/pyvideotrans |
| Subtitle Edit | تحرير وضبط الترجمة بدقة | MIT | شغال | https://github.com/SubtitleEdit/subtitleedit |
| auto-subtitle | توليد ترجمة تلقائية ودمجها في الفيديو | MIT | شغال (تحديثات قليلة) | https://github.com/m1guelpf/auto-subtitle |
| stable-ts | ضبط توقيت الترجمة بدقة مع Whisper | MIT | بديل: WhisperX | https://github.com/jianfch/stable-ts |
| yt-dlp | تنزيل فيديوهات ومراجع للعمل عليها | Unlicense | شغال | https://github.com/yt-dlp/yt-dlp |
| Shotcut | برنامج مونتاج رسومي مجاني | GPL-3.0 | شغال | https://github.com/mltframework/shotcut |
| Kdenlive | برنامج مونتاج احترافي مفتوح المصدر | GPL-3.0 | شغال | https://github.com/KDE/kdenlive |
| mozjpeg | ضغط صور بأقل حجم ممكن | BSD / IJG | شغال | https://github.com/mozilla/mozjpeg |

## ٥. الخطوط العربية

الخطوط دي كلها بترخيص OFL ومجانية للاستخدام التجاري:

- Noto Naskh Arabic و Noto Kufi Arabic
- Cairo و Amiri و Tajawal

بتنزّل من Google Fonts أو من مستودع notofonts على GitHub. لازم تكون منصّبة على الجهاز عشان FFmpeg يقدر يكتب الترجمة العربية صح.
