# Amazon Zero-Capital Agent

> [آخرین وضعیت و راهنمای مدل بعدی](START_HERE.md) · AMZ-20 · پایلوت در مرحلهٔ بررسی است. هنوز پیامی ارسال نشده است.

یک ایجنت خط‌فرمانی (پایتون، فقط کتابخانهٔ استاندارد) که مسیر «کمیسیون آمازون بدون سرمایه» را از تحقیق تا تولید محتوا، ساخت سایت و گزارش درآمد خودکار می‌کند.

> **صادقانه:** این ابزار «پول‌چاپ‌کن» نیست. تحقیق و امتیازدهی نیچ، پیش‌نویس محتوا، لینک‌های افیلیت، ساخت سایت استاتیک و محاسبهٔ EPC را خودکار می‌کند؛ اما ساخت حساب آمازون، احراز هویت، مصاحبهٔ مالیاتی، انتشار سایت، جذب مخاطب واقعی و دریافت پول کار توست. بدون حساب واجد شرایط در کشور تحت پوشش آمازون (برای ساکنان ایران بدون اقامت/حساب قانونی ممکن نیست) این مسیر باز نمی‌شود. جزئیات در `docs/01-eligibility-and-reality-check.md`.

## اینجا چه چیزی ساخته شده؟

| بخش | مسیر |
|---|---|
| گزارش تحقیق (مقایسهٔ همهٔ مدل‌های بدون سرمایه + منابع) | `docs/02-research-zero-capital-models.md` · `research/sources.md` |
| بررسی شرایط و ریسک تحریم/مالیات | `docs/01-eligibility-and-reality-check.md` |
| مسیر پیشنهادی + اقتصاد واحد + نقشهٔ ۳۰ روزه | `docs/03-recommended-path.md` |
| راهنمای انتشار و درخواست Associates | `docs/04-publish-and-apply.md` |
| حلقهٔ خودکار (ایجنتیک): کلید LLM، توکن GitHub، زمان‌بندی روزانه | `docs/05-autonomous-loop.md` |
| نیچ خاص و راه رسیدن به ۸٬۰۰۰ دلار در هفته + تحقیق ردیت | `docs/06-high-ticket-niche-8k-week.md` · `GOAL.md` |
| دیتاست نیچ‌ها و ماتریس تصمیم (۲۰ نیچ) | `research/DATA_LOG.md` · `research/data/niche-matrix.md` · `research/data/reddit-evidence.jsonl` |
| تحلیل گلوگاه + مسیر واقع‌بینانه (بروکر محتوایی: دارایی + آژانس) | `docs/07-bottleneck-analysis-and-realistic-path.md` · `research/data/benchmarks-2026.json` |
| اسکن کامل ۱۶ مسیر و ۴۱ نیچ + جمع‌بندی | `docs/08-full-scan-routes-and-niches.md` · `research/data/routes-dataset.json` |
| اجرای مستقل پرامپت تحقیق (۳۰ دسامبر ۲۰۲۶): بازنگری کانال جذب، ۱۹ مسیر | `docs/09-independent-research-pass-2026-12-30.md` · `research/data/research-pass-2-2026-12-30.json` |
| جمع‌بندی دو تحقیق موازی (این ایجنت + Astra) و تصمیم پیشنهادی | `docs/10-synthesis-two-research-passes.md` · `research/analysis.md` · `START_HERE.md` |
| **پلن اجرای روش اول: پایلوت رایگان reactivation پارتنرهای خاموش (اول ارزش، بعد پول)** | `docs/11-reactivation-pilot-plan.md` · `plans/reactivation-pilot/` (scope، قالب پیام‌ها، tracker) |
| ایجنت (کد + تست) | `agent/` · `tests/` |
| راهنمای عملیاتی برای ایجنت‌های AI | `AGENTS.md` |

**مسیر انتخاب‌شده:** Amazon Associates + سایت محتوایی انگلیسی + حساب ویدیوی کوتاه (برای Influencer Program به‌عنوان مکمل).

## شروع سریع

پیش‌نیاز: Python 3.9+ (اینجا با 3.14 تست شده). هیچ وابستگی خارجی ندارد.

```bash
# ۱) پیکربندی اولیه (tag را بعد از درخواست Associates بگذار)
python3 -m agent init --tag mytag-20 --site-url https://your-site.example --site-name "Smart Picks"

# ۲) چک‌لیست شرایط
python3 -m agent eligibility

# ۳) رتبه‌بندی نیچ‌ها (دادهٔ نمونه — با دادهٔ واقعی خودت جایگزین کن)
python3 -m agent niches rank

# ۴) محصولات واقعی را با لینک آمازون اضافه کن
python3 -m agent products add "https://www.amazon.com/dp/B0XXXXXXXX" \
  --title "Chef's Knife 8 inch" --niche kitchen --price 45 --notes "full tang, high carbon"

# ۵) بریف + پیش‌نویس (بدون LLM = اسکلت قابل تکمیل؛ با LLM = متن کامل)
python3 -m agent content brief "best chef knife for home cooks" --niche kitchen
python3 -m agent content draft "best chef knife for home cooks" --niche kitchen
#   یا: python3 -m agent content draft "best chef knife for home cooks" --niche kitchen --llm

# ۶) ساخت سایت استاتیک در workspace/dist
python3 -m agent site build

# ۷) ثبت آمار و گزارش
python3 -m agent kpi add --clicks 40 --orders 2 --commission 4.10
python3 -m agent kpi report

# یا یک چرخهٔ کامل ایجنت در یک دستور:
python3 -m agent run            # رتبه‌بندی → بریف → پیش‌نویس نیچ اول → ساخت سایت
python3 -m agent status
```

فایل‌های کاری در `workspace/` ساخته می‌شوند (`config.json`، `products.json`، `briefs/`، `articles/`، `dist/`، `kpi.jsonl`). با متغیر `AMAZON_AGENT_HOME` می‌توان مسیر دیگری داد.

## دستورهای ایجنت

| دستور | کار |
|---|---|
| `init` | ساخت/به‌روزرسانی `workspace/config.json` (`--tag`، `--site-url`، `--llm-model`، `--llm-base-url`، `--llm-api-key-env`) |
| `eligibility [--confirm]` | چک‌لیست شرایط؛ `--confirm` فقط تأیید انسانی است |
| `niches rank [--file f.json] [--top N] [--ctr x] [--conversion y] [--json]` | امتیازدهی شفاف نیچ‌ها: کمیسیون هر فروش، فروش/کلیک لازم برای ۱۰۰ دلار، EPC تخمینی |
| `products add <url-or-asin> --title ... [--niche] [--price] [--notes]` | افزودن محصول واقعی (ASIN از لینک استخراج می‌شود) |
| `products list [--niche]` | فهرست محصولات |
| `content brief <keyword> [--niche] [--slug]` | بریف محتوا + چک‌لیست انطباق |
| `content draft <keyword> [--niche] [--slug] [--llm]` | اسکلت مقاله (بدون LLM) یا متن کامل (با LLM)؛ افشای Associates همیشه درج می‌شود |
| `site build` | ساخت `dist/`: خانه، مقاله‌ها، About، Privacy، `sitemap.xml`، `robots.txt`، CSS |
| `kpi add` / `kpi report [--month YYYY-MM]` | دفتر درآمد و محاسبهٔ EPC، نرخ تبدیل، میانگین کمیسیون |
| `keywords expand "<seed>" [--category] [--limit] [--offline]` | تحقیق کلمهٔ کلیدی رایگان از autocomplete گوگل/یوتیوب + امتیازدهی قصد خرید + ذخیره در `workspace/keywords.json` |
| `keywords list [--uncovered] [--top N]` | فهرست کلمات کلیدی و وضعیت استفاده |
| `content qa [slug]` | دروازهٔ کیفیت: افشا، لینک tagدار، حداقل طول، اسکلت ناتمام، ادعاهای پرخطر |
| `run [--niche] [--top N] [--keyword] [--llm]` | یک چرخهٔ کامل: رتبه‌بندی → بریف → پیش‌نویس → ساخت سایت |
| `auto [--seed ...] [--llm] [--max N] [--publish] [--offline]` | **چرخهٔ خودکار:** تحقیق کلمه → انتخاب کلمهٔ بعدی → بریف → متن LLM → QA → ساخت سایت → انتشار (اگر QA پاس شد) + ثبت در `runs.jsonl` |
| `publish [--repo owner/name] [--dry-run] [--force]` | ساخت سایت + انتشار خودکار در GitHub Pages با GitHub API (نیازمند `GITHUB_TOKEN`) |
| `status` | خلاصهٔ وضعیت workspace |

## اتصال مدل زبانی (اختیاری، بدون هزینه)

ایجنت با هر endpoint سازگار با OpenAI کار می‌کند:

```bash
# نمونه با سهمیهٔ رایگان Google AI Studio (endpoint سازگار OpenAI) — شرایط رایگان را خودت بررسی کن
export OPENAI_API_KEY="<your-key>"
python3 -m agent init --llm-base-url "https://generativelanguage.googleapis.com/v1beta/openai/" --llm-model "gemini-2.5-flash"

# یا مدل محلی با Ollama
python3 -m agent init --llm-base-url "http://localhost:11434/v1" --llm-model "llama3.1"
```

بدون LLM هم همه‌چیز کار می‌کند: `content draft` یک اسکلت ساخت‌یافته با جای خالی می‌سازد که باید خودت پرش کنی (برای انتشار عمومی کافی نیست).

**حالت تمام‌خودکار:** برای اینکه ایجنت خودش تحقیق کلمه، نوشتن، QA، ساخت سایت و انتشار در GitHub Pages را انجام دهد، دو اعتبارنامه لازم است (کلید LLM و توکن GitHub) — مراحل دقیق در `docs/05-autonomous-loop.md`:

```bash
# workspace/.env :  OPENAI_API_KEY=...  و  GITHUB_TOKEN=...
python3 -m agent init --github-repo "<USER>/<REPO>" --site-url "https://<USER>.github.io/<REPO>" --auto-publish
python3 -m agent auto --llm --max 1 --publish
```

## سیاست‌های ایمنی که در کد اعمال شده‌اند

- **افشای Associates** در هر مقاله (بالای متن + فوتر) به‌صورت خودکار درج می‌شود.
- **محصول placeholder هرگز لینک نمی‌شود** و در متن هم به‌جای توصیه، صریحاً «جایگزین شود» علامت می‌خورد.
- پرامپت LLM صریحاً **ساخت قیمت/امتیاز/مشخصات جعلی** را ممنوع می‌کند.
- لینک‌های خروجی با `rel="nofollow sponsored noopener"` رندر می‌شوند.
- صفحهٔ Privacy دربارهٔ کوکی‌های افیلیت توضیح می‌دهد.
- هیچ کدی برای ساخت حساب جعلی، دور زدن تحریم یا خرید فالوور وجود ندارد.

## آزمون‌ها

```bash
python3 -m unittest discover -s tests -v
```

۲۰ تست: استخراج ASIN، ساخت لینک، ریاضیات کمیسیون، رندر Markdown، فرانت‌متر، کلمات کلیدی، QA، مسیر کامل CLI، مسیر LLM با سرور ماک، انتشار GitHub با سرور ماک و چرخهٔ `auto`.

## گام بعدی

1. جواب سه سؤال انتهای پیام (کشور/شرایط حساب، مدل مورد نظر، زبان بازار) را بده تا مسیر قطعی و محتوای واقعی اولین نیچ را بسازیم.
2. اگر شرایط آمازون را نداری، بگو تا همین ایجنت را روی پلتفرم قابل دسترس (مثلاً همکاری در فروش داخلی) بازطراحی کنم.
