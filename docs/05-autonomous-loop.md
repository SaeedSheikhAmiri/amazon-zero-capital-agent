# ۶) حلقهٔ خودکار (ایجنتیک): از تحقیق کلمه تا انتشار

هدف: بعد از یک‌بار تنظیم اعتبارنامه‌ها، ایجنت هر روز/هفته خودش چرخهٔ زیر را کامل کند و تو فقط یک بازبینی کوتاه داشته باشی.

```
تحقیق کلمهٔ کلیدی (رایگان) ─▶ انتخاب کلمهٔ بعدی ─▶ بریف ─▶ متن با LLM ─▶ QA خودکار ─▶ ساخت سایت ─▶ انتشار در GitHub Pages ─▶ ثبت در runs.jsonl
```

## چه‌چیز خودکار است و چه‌چیز نه

| خودکار ✅ | هنوز انسانی ⚠️ |
|---|---|
| تحقیق کلمات کلیدی از autocomplete گوگل و یوتیوب (بدون کلید، رایگان) | ساخت حساب آمازون و درخواست Associates |
| امتیازدهی و انتخاب کلمهٔ بعدی (تجاری، بدون پوشش، اولویت نیچ دارای محصول واقعی) | افزودن ASIN واقعی محصولات (ایجنت هرگز ASIN نمی‌سازد) |
| بریف، پیش‌نویس کامل با LLM، درج افشا | بازبینی انسانی متن قبل از اتکا (توصیهٔ اکید؛ مسئولیت محتوا با توست) |
| QA: افشا، لینک tag، حداقل طول، اسکلت ناتمام، جای‌نگهدار، ادعاهای پرخطر | آمار فروش Associates (از داشبورد بخوان و `kpi add` کن — API عمومی ندارد) |
| ساخت سایت و انتشار در GitHub Pages + فعال‌سازی Pages | شبکه‌های اجتماعی/ویدیو (فاز بعد) |

## پیش‌نیاز: دو اعتبارنامه (هر دو رایگان)

### ۱) کلید مدل زبانی

فایل `workspace/.env` را بساز (کنار `config.json`؛ در `.gitignore` هست و کامیت نمی‌شود):

```bash
# workspace/.env
OPENAI_API_KEY=کلید-تو
GITHUB_TOKEN=توکن-گیت‌هاب-تو
```

سپس مدل را تنظیم کن (نمونه‌ها؛ سهمیهٔ رایگان را خودت در سایت سرویس‌دهنده بررسی کن):

```bash
# Google AI Studio (endpoint سازگار OpenAI)
python3 -m agent init --llm-base-url "https://generativelanguage.googleapis.com/v1beta/openai/" --llm-model "gemini-2.5-flash"

# یا Groq
python3 -m agent init --llm-base-url "https://api.groq.com/openai/v1" --llm-model "llama-3.3-70b-versatile"

# یا Ollama محلی (بدون کلید، رایگان)
python3 -m agent init --llm-base-url "http://localhost:11434/v1" --llm-model "llama3.1"
```

اگر نام متغیر کلید با `OPENAI_API_KEY` فرق دارد، با `--llm-api-key-env NAME` عوضش کن. `load_dotenv` فایل `workspace/.env` را خودکار می‌خواند، پس برای cron هم نیازی به export دستی نیست.

### ۲) توکن GitHub برای انتشار خودکار

1. در GitHub یک مخزن **عمومی و خالی** بساز، مثلاً `picks` (این مخزن فقط برای سایت است؛ ایجنت کل درخت شاخه را با `dist` جایگزین می‌کند).
2. یک **Fine-grained personal access token** بساز (Settings → Developer settings → Personal access tokens → Fine-grained tokens) با دسترسی فقط به همان مخزن:
   - `Contents: Read and write`
   - `Pages: Read and write`
   - `Metadata: Read` (خودکار)
3. توکن را در `workspace/.env` بعد از `GITHUB_TOKEN=` بگذار.
4. پیکربندی:

```bash
python3 -m agent init \
  --github-repo "<USERNAME>/<REPO>" \
  --github-branch main \
  --auto-publish \
  --site-url "https://<USERNAME>.github.io/<REPO>"
```

اگر فعال‌سازی خودکار Pages خطا داد، یک‌بار در Settings → Pages گزینهٔ Deploy from a branch → `main` / root را دستی فعال کن؛ دفعه‌های بعد خودکار به‌روز می‌شود.

## اجرای چرخه

```bash
# یک چرخهٔ کامل: تحقیق کلمه → انتخاب → بریف → متن LLM → QA → ساخت سایت → انتشار (اگر QA پاس شد)
python3 -m agent auto --llm --max 1 --publish

# با seed مشخص و دستهٔ مشخص
python3 -m agent auto --seed "chef knife" --category kitchen --llm --max 1 --publish

# اگر فایل credentials نداری، همه‌چیز بدون شبکه هم کار می‌کند (فقط اسکلت می‌سازد و publish انجام نمی‌شود)
python3 -m agent auto --offline
```

**دروازهٔ QA:** `auto --publish` و دستور `publish` تا وقتی حتی یک مقاله خطای QA داشته باشد (بدون افشا، لینک بدون tag، اسکلت ناتمام، متن کوتاه، جای‌نگهدار) انتشار را متوقف می‌کنند. برای همین اول ASIN واقعی اضافه کن و با `--llm` بنویس تا مقاله‌ها از دروازه رد شوند.

## زمان‌بندی روزانه

با cron (macOS/Linux) — مسیر پایتون را با `which python3` عوض کن اگر لازم بود:

```cron
0 9 * * * cd "/Users/maya/Documents/Default Project/Amazon" && /opt/homebrew/bin/python3 -m agent auto --llm --max 1 --publish >> workspace/cron.log 2>&1
```

یا در OpenCode بگو «زمان‌بندی روزانه را فعال کن» تا یک Automation روزانه بسازیم (به محض اینکه کلیدها را گذاشتی).

هر اجرا در `workspace/runs.jsonl` ثبت می‌شود؛ `workspace/keywords.json` و `workspace/articles/` هم تجمعی هستند.

## چه‌وقت یک مقاله را دستی اصلاح کنم؟

- `content qa` را بزن؛ هر `error` باید صفر شود (warnها را بخوان و تصمیم بگیر).
- هفته‌ای یک‌بار چند مقالهٔ تازه را بخوان: واقعیت‌ها، لحن، ادعاهای بی‌منبع، قیمت‌های گفته‌شده.
- اگر مقاله‌ای ضعیف است، با `content draft ... --llm` بازتولید یا دستی بازنویسی کن؛ سپس `site build` و `publish --dry-run` و `publish`.

## امنیت

- توکن‌ها فقط در `workspace/.env` یا متغیر محیطی؛ هرگز در چت نفرست و کامیت نکن.
- توکن GitHub را فقط به همان یک مخزن محدود کن؛ هر وقت لازم شد Revoke کن.
- هیچ‌کدام از دستورها حساب آمازون نمی‌سازد، هویت جعل نمی‌کند، فالوور نمی‌خرد و ترافیک رباتی نمی‌آورد.

## محدودیت‌های صادقانه

- انتشار خودکار ≠ ترافیک خودکار. ایندکس شدن در گوگل هفته‌ها طول می‌کشد و رقابت واقعی است.
- LLM ممکن است اشتباه کند؛ QA فقط خطاهای ساختاری را می‌گیرد، نه بی‌دقتی‌های ظریف.
- ایندکس شدن سریع‌تر: بعد از هر انتشار، در Google Search Console آدرس سایت را ثبت کن (رایگان).
- «۳ فروش در ۱۸۰ روز» همچنان قانون آمازون است؛ تا آن زمان حساب موقت است.
