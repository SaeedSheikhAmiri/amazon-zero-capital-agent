# AGENTS.md — راهنمای عملیاتی برای ایجنت‌های AI

> [آخرین وضعیت و راهنمای مدل بعدی](START_HERE.md) · AMZ-20 · پایلوت در مرحلهٔ بررسی است. هنوز پیامی ارسال نشده است.

این مخزن یک ایجنت خط‌فرمانی برای مسیر «Amazon Associates بدون سرمایه» است. هر ایجنت AI که در این مخزن کار می‌کند باید قواعد زیر را رعایت کند.

## قواعد سخت (نقض نکن)

1. **هرگز** برای کاربر حساب آمازون نساز، هویت جعل نکن، یا راه دور زدن تحریم/محدودیت کشور پیشنهاد نده. اگر کاربر ساکن ایران است و اقامت/حساب قانونی در کشور تحت پوشش ندارد، صریح بگو مسیر رسمی آمازون بسته است و گزینه‌ها را توضیح بده (`docs/01`).
2. **هرگز** قیمت، امتیاز ستاره‌ای، تعداد ریویو، مشخصات یا نتیجهٔ تست را از خودت نساز. فقط از محصولاتی که کاربر با ASIN واقعی داده استفاده کن. اگر داده‌ای نیست، بنویس «قیمت/مشخصات را در صفحهٔ محصول بررسی کن».
3. **هرگز** ASIN حدسی یا محصول ساختگی به `products.json` اضافه نکن. محصول placeholder را لینک نکن.
4. هر مقاله باید افشای `As an Amazon Associate I earn from qualifying purchases.` را داشته باشد (ایجنت خودکار درج می‌کند؛ حذفش نکن).
5. هیچ وعدهٔ درآمد تضمینی یا عدد قطعی نده. اعداد تحقیق «تخمین با فرض‌های اعلام‌شده» هستند.
6. `workspace/products.json` و `workspace/config.json` را بدون خواندن اول تغییر نده. دادهٔ کاربر را پاک نکن.
7. محتوای انبوه بی‌کیفیت تولید نکن: هدف ۲ تا ۳ مقالهٔ مفید در هفته با بازبینی انسانی است.

## چرخهٔ روزانهٔ پیشنهادی

```bash
python3 -m agent status
python3 -m agent auto --llm --max 1 --publish     # تحقیق کلمه → متن → QA → ساخت سایت → انتشار (اگر اعتبارنامه‌ها در workspace/.env باشد)
python3 -m agent content qa                        # اگر خطا بود، همان مقاله را اصلاح کن
python3 -m agent niches rank
python3 -m agent kpi add --clicks <c> --orders <o> --commission <$>
python3 -m agent kpi report
```

برای کار دستی: `products add` → `content brief` → `content draft [--llm]` → `content qa` → `site build` → `publish`.
`auto` و `publish` هرگز مقاله‌ای را که خطای QA دارد منتشر نمی‌کنند (مگر با `--force` که توصیه نمی‌شود).

## قواعد تصمیم (بعد از ۶۰–۹۰ روز)

- اگر نیچی بعد از ۱۰۰ کلیک EPC کمتر از ۰.۰۵ دلار داشت و فروشی نداشت → کنار بگذار و نیچ بعدی را تست کن.
- اگر کلیک کم است → سئو/انتشار ویدیو؛ اگر کلیک هست و فروش نیست → قصد خرید محتوا و انتخاب محصول را عوض کن.
- اگر در ۱۸۰ روز به ۳ فروش واجد شرایط نرسیدی، درخواست Associates بسته می‌شود؛ سایت باید از قبل ۱۰+ مقالهٔ واقعی داشته باشد.

## نقشهٔ کد

- `agent/cli.py` — همهٔ دستورها (`init`, `eligibility`, `niches`, `keywords`, `products`, `content`, `site`, `kpi`, `run`, `auto`, `publish`, `status`)
- `agent/niches.py` — امتیازدهی نیچ با ریاضیات شفاف
- `agent/keywords.py` — تحقیق کلمهٔ کلیدی رایگان (autocomplete گوگل/یوتیوب) + امتیازدهی قصد + انتخاب کلمهٔ بعدی
- `agent/products.py` — ASIN، لینک افیلیت، کاتالوگ
- `agent/content.py` + `agent/prompts/` — بریف، اسکلت، فراخوانی LLM سازگار با OpenAI، QA پیش از انتشار
- `agent/site.py` — Markdown→HTML و ساخت سایت استاتیک
- `agent/publisher.py` — انتشار خودکار در GitHub Pages با GitHub API
- `agent/kpi.py` — دفتر درآمد و EPC
- `tests/` — `python3 -m unittest discover -s tests -v` (۲۰ تست، همه آفلاین با سرورهای ماک)

اعتبارنامه‌ها (در `workspace/.env` یا محیط): `OPENAI_API_KEY` برای LLM و `GITHUB_TOKEN` برای انتشار. هرگز مقدارشان را در چت یا لاگ چاپ نکن.

## مستندات

- `docs/01-eligibility-and-reality-check.md` — پیش‌شرط‌ها، مسئلهٔ ایران/تحریم، انتظار واقع‌بینانه
- `docs/02-research-zero-capital-models.md` — مقایسهٔ مدل‌ها + منابع
- `docs/03-recommended-path.md` — مسیر انتخاب‌شده، اقتصاد واحد، نقشهٔ ۳۰ روزه
- `docs/04-publish-and-apply.md` — انتشار و درخواست Associates
- `docs/05-autonomous-loop.md` — حلقهٔ خودکار، کلید LLM، توکن GitHub، cron
- `docs/06-high-ticket-niche-8k-week.md` — نیچ انتخابی (اسپرسوی خانگی)، ریاضیات ۸٬۰۰۰ دلار در هفته، شواهد ردیت، نقشهٔ P0 تا P4
- `docs/07-bottleneck-analysis-and-realistic-path.md` — تحلیل گلوگاه با بنچمارک‌های ۲۰۲۶، مسیرهای A تا D، مسیر پیشنهادی «بروکر محتوایی» و نقشهٔ ۱۲–۱۸ ماهه
- `research/data/benchmarks-2026.json` — بنچمارک‌های قیف، zero-click، توزیع درآمد افیلیت، قیمت‌گذاری آژانس
- `docs/08-full-scan-routes-and-niches.md` — اسکن کامل ۱۶ مسیر و ۴۱ نیچ، حکم هر مسیر و جمع‌بندی (توصیه: عمودی قهوه/آشپزخانه + آژانس CC؛ تصمیم با کاربر)
- `research/data/routes-dataset.json` — ارزیابی ساخت‌یافتهٔ ۱۶ مسیر (زمان، خودکارسازی، گلوگاه، شواهد، امتیاز)
- `docs/09-independent-research-pass-2026-12-30.md` — اجرای مستقل پرامپت تحقیق: ایمیل سرد ۲۰۲۶، اشباع سمت کریتور CC، قیمت ابزارها؛ بازنگری امتیاز آژانس CC به ۳.۷۵ و مسیرهای جدید (مدیریت استعداد سازندگان، بروکر FBA، اسپانسرشیپ)
- `research/data/research-pass-2-2026-12-30.json` — خروجی JSON ماشین‌خوان این دور
- `docs/11-reactivation-pilot-plan.md` + `plans/reactivation-pilot/` — پلن اجرای روش اول (پایلوت ۳۰ روزهٔ ۱٬۰۰۰$ فعال‌سازی دوبارهٔ پارتنرهای خاموش؛ scope، قالب پیام‌ها، tracker؛ هیچ پیامی بدون اجازهٔ مالک ارسال نمی‌شود)
- `docs/10-synthesis-two-research-passes.md` — جمع‌بندی دو تحقیق موازی (docs/09 و research/analysis.md مدل Astra): توافق‌ها، اختلاف‌ها، و تصمیم پیشنهادی: پایلوت reactivation پارتنرهای خاموش اول، CC/کریتور آفر دوم، بدون سایت موازی در شروع
- `GOAL.md` — هدف ثبت‌شده و تعریف انجام‌شدن
- `research/sources.md` — منابع
