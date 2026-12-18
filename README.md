# استوديو Cron ببايثون | Python Cron Studio

**المبرمج مرتضى / Programmer Mortada** — برمجة بايثون · جدولة مهام / Python Programming · Job Scheduling

🔗 **المعاينة الحية / Live preview:** https://murtaza-omr.github.io/python-cron-studio/

![Python Cron Studio](assets/banner.svg)

## العربية

محلّل تعابير Cron حقيقي بالكامل في المتصفح، من نوع أدوات الجدولة المنتشرة في أمريكا وأوروبا (مثل crontab.guru) والنادر بالعربية:

- **تحليل حقيقي كامل:** مديات وخطوات وقوائم وأسماء JAN–DEC وSUN–SAT واختصارات @daily، مع قاعدة Cron القياسية OR بين يوم الشهر ويوم الأسبوع، وأخطاء دقيقة لكل حقل (L وW و# وحقل الثواني تُرفض بوضوح بدل تخمينها).
- **مواعيد قادمة فعلية** حتى 100 تشغيل من أي تاريخ تختاره، مع الفواصل بينها، ووصف بشري بالعربي والإنجليزي، وتفكيك كل حقل لقيمه.
- **لوحة تحكم بارزة:** 8 مؤشرات حقيقية (التشغيل القادم، المعدل اليومي، تشغيلات 7/30/365 يوماً محسوبة فعلياً، متوسط الفاصل) + رسم تشغيلات 14 يوماً + خريطة حرارة يوم×ساعة لأربعة أسابيع + سجل أحداث.
- **كشف تعارض جدولين:** كل دقيقة يلتقي فيها جدولان خلال 7/30/90 يوماً — قبل أن تصطدم مهامك ببعضها.
- **كود بايثون مولّد من تعبيرك:** APScheduler وcroniter وسطر crontab، نسخ أو تنزيل .py، وتصدير المواعيد CSV/JSON.
- **CLI حقيقي** `cron_studio.py` بالمكتبة القياسية فقط: `--next` و`--stats` و`--check` لرمز خروج CI و`--overlap` — نفس حسابات الويب بالضبط.
- **صابونة AI** 🔴 مساعد داخل المشروع يجيب عن جدولك الحالي من بياناتك الفعلية، وأسئلة عامة عبر خدمة صابونة — دون أي مفتاح API منك.
- ثنائي اللغة عربي RTL / إنجليزي LTR، تصميم زجاجي حديث بأنيميشن وأيقونات متحركة، يعمل على الهاتف. المواعيد بتوقيت جهازك المحلي.

### طريقة الاستخدام
1. اكتب تعبير Cron (مثل `30 2 * * 1-5`) أو اختر مثالاً جاهزاً.
2. اقرأ الوصف البشري ولوحة التحكم والمواعيد القادمة فوراً أثناء الكتابة.
3. افحص تعارضه مع جدول ثانٍ قبل النشر.
4. انسخ كود APScheduler أو نزّل السكربت، أو شغّل `python3 cron_studio.py "30 2 * * 1-5" --next 10` محلياً.

## English

A fully real in-browser cron expression analyzer, of the scheduling-tool kind common in the US and Europe (like crontab.guru), rare in Arabic:

- **Complete real parsing:** ranges, steps, lists, JAN–DEC / SUN–SAT names and @daily aliases, with the standard cron OR rule between day-of-month and day-of-week, and precise per-field errors (L, W, # and a seconds field are rejected clearly instead of guessed).
- **Actual upcoming runs** up to 100 from any start date you pick, with gaps between them, a human description in Arabic and English, and a per-field value breakdown.
- **Prominent dashboard:** 8 real indicators (next run, daily average, truly computed 7/30/365-day run counts, average gap) + a 14-day runs chart + a weekday×hour heatmap over four weeks + event log.
- **Two-schedule collision check:** every shared minute between two schedules over 7/30/90 days — before your jobs collide.
- **Python code generated from your expression:** APScheduler, croniter and a crontab line, copy or download .py, plus CSV/JSON export of runs.
- **Real CLI** `cron_studio.py`, standard library only: `--next`, `--stats`, `--check` for a CI exit code, `--overlap` — exactly the same math as the web UI.
- **Sabouna AI** 🔴 in-project assistant answering about your current schedule from your actual data, plus general questions via the Sabouna service — no API key from you.
- Bilingual Arabic RTL / English LTR, modern glass design with animation and animated icons, phone-friendly. Times are in your device's local timezone.

### How to use
1. Type a cron expression (e.g. `30 2 * * 1-5`) or pick a preset.
2. Read the human description, dashboard and upcoming runs instantly as you type.
3. Check it against a second schedule before deploying.
4. Copy the APScheduler code or download the script, or run `python3 cron_studio.py "30 2 * * 1-5" --next 10` locally.

---

**المبرمج مرتضى / Programmer Mortada** · برمجة بايثون — أدوات حقيقية تعمل فعلياً / Python programming — real working tools.
