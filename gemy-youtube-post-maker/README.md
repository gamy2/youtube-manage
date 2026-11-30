# Gemy YouTube Post Maker

مهارة لـ Codex لتحويل فكرة أو فيديو لبوست عربي على تبويب **Posts** في يوتيوب. بتجهّز من صورتين لخمس صور للمحتوى بمقاس 1080 × 1080، وصورة أخيرة فيها الصلاة على النبي ﷺ ودعوة للاشتراك، وكابشن جاهز للنسخ.

## التثبيت في Codex

1. نزّل المستودع من GitHub عبر **Code → Download ZIP** أو استنسخه باستخدام Git.
2. حط مجلد المستودع باسم `gemy-youtube-post-maker` داخل `~/.codex/skills/`، أو داخل `$CODEX_HOME/skills/` لو مخصص مجلد Codex. مكان ملف التعريف بعد النسخ يكون `~/.codex/skills/gemy-youtube-post-maker/SKILL.md` في الإعداد الافتراضي.
3. باستخدام Python 3.10 أو أحدث، ثبّت المتطلبات من داخل المجلد بالأمر `python -m pip install -r requirements.txt`. على ويندوز ممكن تستخدم `py` لو ده أمر تشغيل Python عندك.
4. في رسالة جديدة في Codex، اذكر `$gemy-youtube-post-maker` وادّيه عنوان الفيديو أو الفكرة، النقاط الأساسية، واسم القناة. ضيف رابط الفيديو لو متاح.

## مثال طلب

> استخدم $gemy-youtube-post-maker لعمل بوست لفيديو «تنظيم يوم الشغل». النقاط هي اختيار أولوية واحدة، تحديد أول خطوة، وتقليل المقاطعات. القناة اسمها «قناة المثال». عايز 3 صور للمحتوى وكابشن بالمصري الخفيف.

هتلاقي صور الرفع مرقّمة في `out/` والكابشن في `caption.txt`. ملف `out/_preview.png` للمعاينة. تقدر ترفع الصور بالترتيب من **Create → Create post** في يوتيوب. [دليل إنشاء بوست على يوتيوب](https://support.google.com/youtube/answer/7124474)

لقالب المقارنات، اطلب مثلاً أربع صور عن قاعدة الدقيقتين، كل صورة بمثال مختلف ومشهدين فوق بعض بعنوان «أول دقيقتين» و«وصلت». تقدر تخلي صورة الاشتراك من غير اسم القناة.

## تجربة السكربتات

بعد تثبيت المتطلبات، شغّل الأوامر دي من مجلد المستودع:

```text
python scripts/render_post.py assets/example-spec.json
python scripts/validate_post.py assets/out --expected-count 4
```

التجربة بتطلع الصور في `assets/out/`. عشان تبدأ بوست خاص بيك، انسخ ملف المثال لمجلد البوست وعدّل القناة والشرائح. شكل البيانات وأنواع الصور موثّقين في [دليل التصميم](references/design-system.md).

## الخطوط

خطوط Tajawal وAmiri موجودة في `assets/fonts/` مع تراخيص SIL Open Font License. يعرض السكربت المحتوى بخط Tajawal والصلاة على النبي بخط Amiri عند توفر RAQM في Pillow، ويستخدم Amiri لكل النصوص عند غيابه. [Tajawal](https://github.com/google/fonts/tree/main/ofl/tajawal) · [Amiri](https://github.com/google/fonts/tree/main/ofl/amiri) · [دعم RAQM في Pillow](https://pillow.readthedocs.io/en/stable/installation/building-from-source.html)
