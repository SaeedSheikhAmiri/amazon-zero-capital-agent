# ۹) اجرای مستقل پرامپت تحقیق (Astra-style) — ۳۰ دسامبر ۲۰۲۶

> خروجی اجرای کامل پرامپت `research/astra-codex-prompt.md`: راستی‌آزمایی داده‌ها، جستجوی مسیرهای جدید، بازنگری فرضیه و به‌روزرسانی امتیازها.
> داده‌های به‌روزشده: `research/data/routes-dataset.json` (۱۹ مسیر) · `research/data/benchmarks-2026.json` · `research/data/reddit-evidence.jsonl` (۳۴ شاهد) · `research/data/research-pass-2-2026-12-30.json`.

## ۱) پاسخ اجرایی

**گزینهٔ اول — «بروکر Creator Connections 2.0»**: آژانس واسطه‌گری برای برندهای کوچک/متوسط قهوه و آشپزخانه در آمازون آمریکا، با دارایی محتوایی اسپرسو/سوپر اتوماتیک به‌عنوان اثبات و درآمد دوم. **امتیاز ۳.۷۵ از ۵.**

سه تغییر مهم نسبت به فرضیهٔ قبلی که این تحقیق تحمیل کرد:

1. **ایمیل سرد نمی‌تواند موتور اصلی جذب مشتری باشد.** داده‌های ۲۰۲۶: پاسخ انسانی ۰.۶۹–۰.۷۰٪ در هر گیرنده، پاسخ «علاقه‌مند» فقط **۰.۲۰–۰.۲۴٪** (~۴۲۵ تا ۷۰۰ ایمیل برای یک پاسخ علاقه‌مند؛ Sales.co روی ۱.۲ میلیون ایمیل). لینکدین ~۳ برابر ایمیل (۰.۸۴٪ علاقه‌مند به‌ازای هر ارسال؛ devlo). صاحب یک آژانس ایمیل سرد هم می‌گوید با ۲۰–۳۰ ایمیل در روز اولین ۵ مشتری از این کانال به‌دست نمی‌آید. **موتور اصلی: پارتنری/وایت‌لیبل + ورودی از دارایی محتوایی + لینکدین؛ ایمیل سرد فقط مکمل.**
2. **بازار سمت کریتور اشباع شده، سمت برند نه — و درد برند «کیفیت» است.** جای خالی کریتور در کمپین‌های CC از ~۱۴٪ (نوامبر ۲۰۲۵) به ~۸۸–۹۳٪ (سپتامبر ۲۰۲۶) رسیده. برندها گزارش می‌دهند ۳۷۰ تا ۸۰۰ کریتور پذیرفته‌اند ولی فقط ۱ تا ۴ نفر محتوا ساخته‌اند. پس پیشنهاد ما نباید «راه‌اندازی کمپین» باشد؛ باید **«جذب کریتور تأییدشده که واقعاً پست می‌کند + گزارش فروش»** باشد.
3. **قیمت‌گذاری بازار روشن است:** Levanta برای آمازون ۷۵۰$/ماه + ۳.۵٪ فروش منتسب؛ Wayward ۵٪ فروش بدون آبونمان؛ Stack Influence ~۳۰$ هر پست؛ آژانس‌های اینفلوئنسر ۲–۵ هزار$/ماه + ۱۵–۲۵٪ مارک‌آپ؛ CommerceKind وایت‌لیبل + ۱۰٪ ارجاع. قیمت ۱٬۵۰۰–۲٬۵۰۰$/ماه ما جا دارد و «جایگزین ارزان‌تر Levanta برای برندهای کوچک» پیام فروش روشنی است.

**بازنگری صادقانهٔ زمان و احتمال:** اولین پایلوت ۲–۴ ماه (با کانال‌های گرم/پارتنر)؛ ۵–۸ مشتری تا ماه ۱۲؛ ۱۵–۲۰ مشتری تا ماه ۱۸–۳۰؛ به‌همراه دارایی محتوایی (۳۰–۴۰ هزار بازدید تا ماه ۱۲–۱۸). احتمال رسیدن به ۸k$/هفته تا ۲۴ ماه: **~۱۰–۱۵٪**؛ تا ۳۰ ماه: **~۲۰٪**. فرضیهٔ قبلی «۱۲–۱۸ ماه» خوش‌بینانه بود.

**گزینهٔ دوم (هم‌امتیاز ۳.۷۵) — افیلیت گران‌قیمت بیرون آمازون روی همان دارایی** (برنامه‌های مستقیم برندهای قهوه/آشپزخانه ۵–۱۵٪؛ SaaS/فایننس ۱۰۰–۲٬۰۰۰$ هر فروش). همان گلوگاه ترافیک را دارد؛ به‌عنوان **لایهٔ درآمدی فاز ۳** می‌نشیند، نه موتور اول.

**گزینهٔ سوم (۳.۵) — سایت محتوایی خالص / پینترست.** کند و وابسته به گوگل (۶۸٪ جستجوهای بدون کلیک، افت ~۴۰٪ ارجاع).

**گزینه‌های جدید بررسی‌شده:** مدیریت استعداد سازندگان (۱۵–۲۰٪ هر قرارداد؛ ۳.۲۵ — موتور دوم بالقوه روی همان بازار)، فروش اسپانسرشیپ برای سازندگان/خبرنامه‌ها (۳.۲۵)، بروکر خرید و فروش کسب‌وکار آمازون (۸–۱۵٪ حق موفقیت؛ ۳.۰ — به‌ازای معامله بزرگ ولی چرخهٔ طولانی و نیازمند اعتبار).

**ترکیب پیشنهادی برای ۸k$/هفته:** ۱۰ مشتری آژانس × ۲٬۰۰۰$ (۲۰k$) + دارایی محتوایی ۴۰ هزار بازدید/ماه (~۱۷.۶k$ با CC) = ~۳۷.۶k$/ماه. یا ۱۸ مشتری × ۲٬۰۰۰$. یا ۱۰ برند × ۲k + ۱۰ سازنده تحت مدیریت × ~۱.۵k = ۳۵k$.

## ۲) جدول مقایسهٔ ۱۹ مسیر (به‌روزشده ۳۰ دسامبر ۲۰۲۶)

| حکم | مسیر | سرمایه (۵=صفر) | خودکارسازی | اولین درآمد | رسیدن به هدف | امتیاز | گلوگاه |
|---|---|---|---|---|---|---|---|
| 🟢 | آژانس/واسطهٔ Creator Connections و جذب کریتور برای برندها | 5 | medium-high | 2–4 ماه | 12–18 ماه | 3.75 | جذب مشتری (ایمیل سرد ۰.۲–۰.۴٪ پاسخ علاقه‌مند؛ ۴۲۵–۷۰۰ ایمیل برای هر پاسخ) + تحویل نتیجهٔ و |
| 🟢 | افیلیت گران‌قیمت بیرون آمازون (SaaS، فایننس، آموزش، B2B) | 5 | medium | 3–6 ماه | 12–24 ماه | 3.75 | اعتماد و ترافیک با قصد بالا؛ کمیسیون بالا اما رقابت حرفه‌ای‌ها |
| 🟢 | سایت محتوایی Associates (سئو/GEO) | 5 | high | 2–6 ماه | 18–30 ماه | 3.5 | ترافیک واجد شرایط: ۶۸٪ جستجوهای گوگل بدون کلیک، AI Overviews در ۲۵.۸٪ جستجوها، افت ~۴۰٪ ار |
| 🟡 | پینترست و کانال‌های تخفیف/دیل + افیلیت | 5 | high | 2–5 ماه | 18–30 ماه | 3.5 | الگوریتم پینترست/کانال + ارزش هر کلیک پایین‌تر؛ نیاز به حجم بالا |
| 🟢 | ویدیوی کوتاه/بلند + لینک افیلیت (یوتیوب، شورتس، ریلز) | 5 | high | 3–6 ماه | 18–30 ماه | 3.25 | تولید مستمر + تبدیل بازدید به کلیک (معمولاً ~۱٪) + ریسک کپی‌رایت/تشخیص محتوای AI |
| 🟡 | واسطهٔ تأمین (سورسینگ) برای فروشندگان آمازون | 5 | medium | 2–4 ماه | 18–30 ماه | 3.25 | شبکهٔ تأمین‌کننده و اعتماد/بازرسی کیفیت؛ برای ۳۵k$/ماه با ۵٪ به ~۷۰۰ هزار دلار سفارش در ما |
| 🟡 | خدمات VA/PPC/لیستینگ آمازون | 5 | low-medium | 1–2 ماه | 18–30 ماه | 3.25 | نیروی انسانی و کیفیت تحویل؛ برای ۳۵k$/ماه به تیم ۵–۱۰ نفره یا ~۱۴–۲۳ مشتری مدیریت‌شده نیاز |
| 🟡 | تولید محتوای UGC و ویدیوی لیستینگ برای برندها | 4 | medium | 1–2 ماه | 18–30 ماه | 3.25 | حجم: برای ۳۵k$/ماه ~۱۵۰–۲۳۰ ویدیو در ماه (استودیو/شبکهٔ سازندگان) + جذب مشتری |
| ❌ | انتشار کتاب با KDP | 5 | high | 1–3 ماه | — | 3.25 | کشف در بازار اشباع؛ برای ۳۵k$/ماه با ۳–۵$ رویالتی هر کتاب به ~۸٬۰۰۰ فروش در ماه نیاز است |
| 🏁 | ساخت و فروش سایت محتوایی (Exit) | 5 | high | 12–18 ماه | 30–48 ماه | 3.25 | زمان ساخت سود + اعتماد خریدار؛ درآمد یک‌جا و غیرتکرارشونده؛ برای ۳۵k$/ماه به ~۹ فروش ۴۸ هز |
| 🟡 | قرار ملاقات‌سازی B2B (پورسانت به‌ازای هر قرار) | 5 | medium | 1–3 ماه | 18–30 ماه | 3.25 | تحویل و کیفیت قرارها + deliverability ایمیل؛ برای ۳۵k$/ماه به ۶۰–۳۵۰ قرار در ماه نیاز است  |
| 🟡 | مدیریت استعداد سازندگان آمازون (سمت کریتور) | 5 | medium | 2–4 ماه | 18–30 ماه | 3.25 | جذب سازندگان + جریان معاملات برند (همان مشکل فروش/اوت‌ریچ)؛ برای ۳۵k$/ماه با ۲۰٪ باید ~۱۷۳ |
| 🟡 | فروش اسپانسرشیپ برای سازندگان و خبرنامه‌ها (پورسانت) | 5 | medium | 2–5 ماه | 18–30 ماه | 3.25 | دسترسی به سازندگان با مخاطب واقعی + فروش به برندها (اوت‌ریچ)؛ برای ۳۵k$/ماه با ۲۰٪ باید ~۱ |
| 🟡 | تولید لید محلی (Rank & Rent) | 5 | medium | 4–8 ماه | 24–36 ماه | 3.0 | سئوی محلی + فروش به پیمانکار؛ برای ۳۵k$/ماه به ~۱۵–۴۰ سایت اجاره‌ای نیاز است |
| 🟡 | خبرنامهٔ نیچ + اسپانسرشیپ و افیلیت | 5 | high | 6–12 ماه | 24–36 ماه | 3.0 | رشد لیست: CPM مصرفی ۱۵–۳۵$ و B2B/فایننس ۴۰–۱۲۰$؛ با ۱۰ هزار سابسکرایبر ~۲۵۰–۵۰۰$ در هر ارس |
| 🟡 | واسطهٔ خرید و فروش کسب‌وکارهای آمازون (FBA M&A) | 5 | medium | 6–12 ماه | 18–36 ماه | 3.0 | جریان معامله (فروشنده/خریدار) و اعتماد؛ برای ۳۵k$/ماه با ۱۰٪ باید ~۳۵۰ هزار دلار فروش کسب‌ |
| ❌ | Merch on Demand / چاپ طرح | 5 | medium | 1–3 ماه | — | 2.5 | دعوت‌نامه + طراحی + حجم: برای ۳۵k$/ماه به ~۱۰ هزار فروش در ماه نیاز است |
| ❌ | ویدیوی روی صفحهٔ محصول آمازون (Influencer Program) | 5 | low | 1–3 ماه | — | 2.25 | نرخ‌های Onsite بسیار کمتر (آشپزخانه ۱.۲۵٪ در برابر ۴.۵٪ لینک) و تغییرات ۲۰۲۶ |
| ❌ | FBA / عمده‌فروشی / دراپ‌شیپینگ | 1 | low | 1–3 ماه | 12–24 ماه | 2.0 | سرمایهٔ اولیه ۵۰۰ تا ۵٬۰۰۰+ دلار؛ ریسک موجودی؛ قوانین دراپ‌شیپینگ آمازون |

## ۳) نیچ‌ها — ۱۵ نیچ اول (ماتریس ۴۱ نیچ؛ فانل کالیبره CTR ۵٪ × تبدیل ۷٪)

| # | نیچ | پایه | CC | $/فروش با CC | بازدید/ماه با CC | بازدید/ماه بدون CC | اطمینان |
|---|---|---|---|---|---|---|---|
| 1 | پروژکتورهای سینمای خانگی | 4.0٪ | 12.0٪ | $192 | 51,587 | 206,349 | 0.65 |
| 2 | باکس سقف و باربند خودرو | 4.5٪ | 13.0٪ | $122 | 80,855 | 314,437 | 1.00 |
| 3 | وان سرد و سونای خانگی | 4.0٪ | 15.0٪ | $475 | 20,852 | 99,048 | 0.65 |
| 4 | جکوزی و استخر بادی | 3.0٪ | 15.0٪ | $450 | 22,011 | 132,063 | 0.45 |
| 5 | ماشین چمن‌زنی سواری | 3.0٪ | 15.0٪ | $630 | 15,722 | 94,331 | 0.60 |
| 6 | لانچ مانیتور و شبیه‌ساز گلف خانگی | 3.0٪ | 15.0٪ | $162 | 61,141 | 366,843 | 0.80 |
| 7 | ماشین‌های اسپرسوی کاملاً خودکار (سوپر اتوماتیک) | 4.5٪ | 10.3٪ | $222 | 44,616 | 146,737 | 0.80 |
| 8 | حکاکی لیزری و دستگاه‌های میکر | 3.0٪ | 12.0٪ | $180 | 55,026 | 275,132 | 0.45 |
| 9 | دوچرخه و اسکوتر برقی | 3.0٪ | 15.0٪ | $252 | 39,305 | 235,828 | 0.65 |
| 10 | دوربین و لنز | 4.0٪ | 12.0٪ | $192 | 51,587 | 206,349 | 0.60 |
| 11 | جارو رباتیک استخر | 3.0٪ | 15.0٪ | $162 | 61,141 | 366,843 | 0.60 |
| 12 | تجهیزات باشگاه خانگی (قدرتی و هوازی) | 3.0٪ | 15.0٪ | $144 | 68,783 | 412,698 | 0.80 |
| 13 | ژنراتور و برق اضطراری خانگی | 3.0٪ | 12.0٪ | $150 | 66,032 | 330,159 | 0.45 |
| 14 | پهپاد و دوربین هوایی | 4.0٪ | 12.0٪ | $128 | 77,381 | 309,524 | 0.60 |
| 15 | تلسکوپ و عکاسی نجومی | 4.0٪ | 12.0٪ | $112 | 88,435 | 353,741 | 0.45 |

> در این دور داده‌ای که انتخاب نیچ را عوض کند پیدا نشد: نیچ‌های گران با اطمینان پایین (ماشین چمن‌زنی، جکوزی، وان سرد، پروژکتور) تأییدنشده‌اند؛ نیچ‌های با اطمینان بالا (سوپر اتوماتیک اسپرسو ۴۵k، لانچ مانیتور گلف ۶۱k، اسپرسو خانگی ۷۹k، باکس سقف ۸۱k) قابل اتکاترند. برای آژانس، عمودی «قهوه و آشپزخانه» هم‌راستا با مشتریان هدف است.

## ۴) کالبدشکافی گزینهٔ پیشنهادی: «بروکر Creator Connections 2.0»

### چه می‌فروشیم، به کی، با چه قیمتی
- **مشتری:** برند آمریکاییِ Brand-Registered در دستهٔ قهوه/آشپزخانه، فروش سالانهٔ آمازون ~۵۰ هزار تا ۵ میلیون دلار، ۵ تا ۲۰۰ ASIN، فعال در Creator Connections یا خواهان شروع آن.
- **وعده:** «۲۰ تا ۴۰ کریتور مرتبط و تأییدشده را به کمپین Creator Connections شما می‌آوریم، بهینه می‌کنیم و فروش منتسب را گزارش می‌دهیم — بدون آبونمان سنگین ابزار.»
- **قیمت:** پایلوت ۳۰ روزه ۷۵۰–۱٬۰۰۰$ (۱–۲ ASIN، ۱۰ کریتور) · هسته ۱٬۵۰۰$/ماه (۳–۵ ASIN، ۲۰ کریتور) · رشد ۲٬۵۰۰$/ماه (۱۰ ASIN، ۴۰ کریتور + گزارش Attribution) + اختیاری ۳–۵٪ فروش منتسب.
- **تمایز:** (۱) خودمان سازندهٔ محتوای اسپرسو هستیم و می‌دانیم چه قلاب/محصولی می‌فروشد؛ (۲) کریتورها را دستی تأیید می‌کنیم (نه پذیرش انبوه ۸۰۰ نفره که ۱–۴ پست می‌دهند)؛ (۳) گزارش فروش، نه گزارش تعداد کریتور.

### اقتصاد واحد
- هزینهٔ نقدی مستقیم: نزدیک صفر (ابزار ایمیل/دامنه در مقیاس: ~۵۰–۱۰۰$/ماه). کمیسیون کریتور را خود برند از طریق آمازون می‌پردازد.
- زمان تحویل هر مشتری: راه‌اندازی ۴–۶ ساعت، سپس ۲–۴ ساعت در هفته.
- ۱۵ مشتری × ۲٬۰۰۰$ = ۳۰ هزار$/ماه؛ ۱۸ × ۲٬۰۰۰$ = ۳۶ هزار$/ماه (= ۸٬۳۰۸$/هفته).

### نقش ایجنت در برابر انسان
| ایجنت (خودکار) | انسان |
|---|---|
| ساخت لیست برندها (جستجوی آمازون، بست‌سلرها، نشانه‌های استخدام/لانچ)، غنی‌سازی و تحقیق هر برند | تماس، مذاکره، قرارداد |
| پیش‌نویس ایمیل/لینکدین/پیام انجمن شخصی‌سازی‌شده + پیگیری | تأیید نهایی پیام‌ها و ارسال یا نظارت بر ارسال |
| ساخت لیست کریتورها (استورفرانت آمازون، یوتیوب، اینستاگرام) و پیام‌های دعوت | ارزیابی نمونه‌کار کریتور و انتخاب |
| تولید گزارش ماهانه (کلیک، فروش، EPC)، داشبورد، تولید محتوای دارایی اسپرسو | ارائه به مشتری، تصمیم‌های استراتژیک |

### کانال‌های جذب مشتری (به ترتیب اولویت و شواهد)
1. **پارتنری/وایت‌لیبل با آژانس‌های آمازون و آژانس‌های اینفلوئنسر:** یک پارتنر = ده‌ها برند. مدل CommerceKind (وایت‌لیبل با حاشیهٔ خودت / ۱۰٪ ارجاع) نشان می‌دهد این کانال جا افتاده است. ۲۰ گفت‌وگوی پارتنری در ماه.
2. **ورودی از دارایی محتوایی:** برندهایی که محصولشان را ریویو می‌کنیم خودشان می‌بینند؛ ایمیل به آن‌ها با «شما را در سایت داریم + دادهٔ ترافیک + پیشنهاد کریتور» گرم‌ترین Outreach ممکن.
3. **لینکدین:** ۳ برابر ایمیل (۰.۸۴٪ علاقه‌مند به‌ازای هر ارسال؛ devlo)؛ ۲۰–۳۰ پیام شخصی‌سازی‌شده در روز.
4. **انجمن‌های فروشندگان آمازون و ردیت** (r/FulfillmentByAmazon, r/AmazonFBA, Seller Forums): اول کمک واقعی، بعد معرفی.
5. **ایمیل سرد:** فقط با لیست دقیق و «آدیت رایگان ۵ دقیقه‌ای یک لیستینگ»؛ ۲۰–۳۰ در روز؛ انتظار ۰.۲–۰.۴٪ علاقه‌مندی.

### نقشهٔ ۹۰ روزه
| هفته | کارها | هدف |
|---|---|---|
| ۱–۲ | نهایی‌کردن پیشنهاد و صفحهٔ معرفی؛ ۱۰–۱۵ مقاله + ۱۵ شورت دارایی اسپرسو؛ لیست ۳۰۰ برند | پیشنهاد آماده + پیش‌نویس اول ۱۰ مقاله |
| ۳–۴ | ۲۰ گفت‌وگوی پارتنری (آژانس‌های آمازون/اینفلوئنسر)؛ ۱۰۰ پیام لینکدین؛ ۲ آدیت رایگان | ۵–۱۰ گفت‌وگوی جدی |
| ۵–۸ | ۲–۴ پایلوت ۷۵۰–۱٬۰۰۰$؛ تحویل بی‌نقص (کریتور + گزارش)؛ بازخورد | ۲ پایلوت پرداختی + ۱ نتیجهٔ قابل ارائه |
| ۹–۱۲ | کیس‌استادی با عدد؛ افزایش قیمت به ۱٬۵۰۰–۲٬۰۰۰$؛ ۱۰ گفت‌وگوی پارتنری در هفته + ۳۰ لینکدین در روز | ۲ مشتری پرداختی تا روز ۹۰ |

### ۱۰ قدم اول
1. انتخاب ۳۰ برند اول از میان برندهایی که محصولشان را ریویو می‌کنیم یا در آمازون پرفروش‌اند.
2. ساخت یک صفحهٔ معرفی ساده (offer + قیمت + نتایج).
3. آماده‌سازی «آدیت رایگان ۵ دقیقه‌ای»: بررسی ASIN، نرخ بونوس CC فعلی، تعداد کریتور، شکاف.
4. ساخت لیست ۳۰۰ برند + ایمیل/لینکدین تصمیم‌گیرنده با ایجنت.
5. آماده‌سازی فهرست ۵۰ کریتور قهوه/آشپزخانه (استورفرانت آمازون + یوتیوب).
6. شروع ۲۰ گفت‌وگوی پارتنری با آژانس‌های آمازون/اینفلوئنسر.
7. انتشار ۱۰ مقاله + ۱۵ شورت در دارایی اسپرسو (نمونه‌کار زنده).
8. ارسال ۳۰ آدیت رایگان به گرم‌ترین برندها.
9. بستن ۲ پایلوت ۷۵۰–۱٬۰۰۰$ و تحویل با گزارش فروش.
10. ساخت کیس‌استادی و افزایش قیمت؛ تکرار.

### معیارهای توقف/چرخش
- بعد از ۱۵۰ تماس واجد شرایط (لینکدین + ایمیل + پارتنر) صفر تماس رزروشده → مشکل پیشنهاد/ICP.
- ۵ تماس، صفر پایلوت → مشکل قیمت یا ریسک‌گریزی؛ پایلوت ارزان‌تر یا تخصص باریک‌تر.
- ۲ پایلوت بدون نتیجهٔ قابل اندازه‌گیری → مشکل تحویل/انتخاب کریتور.
- ریزش ماهانه > ۱۰٪ → تمرکز روی نتیجه و قرارداد ۳ ماهه.

## ۵) منابع کلیدی این دور

| منبع | تاریخ | ادعا |
|---|---|---|
| https://sales.co/research/cold-email-response-rates | ۲۰۲۶ | ۱.۲ میلیون ایمیل: پاسخ انسانی ۰.۷٪، علاقه‌مند ۰.۲۴٪؛ ~۴۲۵–۶۹۲ ایمیل برای یک پاسخ علاقه‌مند |
| https://devlo.ch/en/insights/b2b-outbound-benchmark-2026 | دسامبر ۲۰۲۶ | ایمیل: علاقه‌مندی ۰.۳۰٪؛ لینکدین ۰.۸۴٪ (۳ برابر) |
| https://www.tomorrowlab.digital/blog-posts/b2b-cold-email-benchmark-2026 | نوامبر ۲۰۲۶ | ۴ پاسخ علاقه‌مند در هر ۱۰۰۰ ایمیل؛ میانگین کمپین ۱.۷٪ |
| https://www.smartlead.ai/blog/cold-email-stats | ۲۰۲۶ | میانهٔ پاسخ ۰.۷۴٪؛ توالی ۳ ایمیلی ۲۵ پاسخ در ۱۰۰۰ مخاطب |
| https://www.reddit.com/r/EntrepreneurRideAlong/comments/1rinfnt/i_build_cold_email_systems_for_a_living_and_id | مارس ۲۰۲۶ | صاحب آژانس ایمیل سرد: برای ۵ مشتری اول از ایمیل سرد استفاده نمی‌کنم؛ ۵۰۰+/روز لازم است |
| https://www.reddit.com/r/SocialMediaMarketing/comments/1uw4pq5/how_do_you_land_your_first_client_with_zero | ژوئیه ۲۰۲۶ | ۱۸۰۰ تماس سرد → ۱۰ علاقه‌مند → ۰ مشتری در ۳ ماه |
| https://www.hivehq.ai/blog/amazon-creator-connections | اکتبر ۲۰۲۶ | کمپین‌ها از ۹۰ هزار به صدها هزار؛ جای خالی کریتور از ۸۶٪ خالی (نوامبر ۲۰۲۵) به ۹۳٪ پر (سپتامبر ۲۰۲۶) |
| https://oinkforinfluencers.com/creator-connections-cap-room-88-percent-full | سپتامبر ۲۰۲۶ | نرخ پر شدن کمپین‌ها از ۱۴٪ به ۸۸٪ در ۹ ماه |
| https://next2market.com/guides/amazon-creator-connections-is-it-worth-it-for-brands | دسامبر ۲۰۲۶ | ۳۷۰–۸۰۰ کریتور پذیرفته‌شده → فقط ۱–۴ پست؛ ~۳۰٪ درآمد CC «واقعاً اضافه» (ادعای ردیت) |
| https://levanta.io/pricing · https://amztoolset.com/levanta-review | ۲۰۲۶ | Levanta: ۷۵۰$/ماه + ۳.۵٪؛ Wayward: ۵٪ بدون آبونمان؛ Stack Influence ~۳۰$/پست |
| https://www.commercekind.com/white-label-amazon-influencer-marketing | ۲۰۲۶ | وایت‌لیبل/ارجاع ۱۰٪ برای آژانس‌ها — مدل پارتنری جا افتاده |
| https://www.mediapost.com/publications/article/412917 | فوریه ۲۰۲۶ | آژانس‌ها به‌طور میانگین ۳۰٪ هزینهٔ اینفلوئنسر برندها را می‌گیرند |
| https://www.makeinfluence.com/en/academy/how-talent-managers-and-agents-take-a-cut-of-an-influencers-brand-deals | ۲۰۲۶ | مدیر ۱۵–۲۰٪، ایجنت/آژانس ۱۰–۲۰٪ از قرارداد سازنده |
| https://fbastores.com/page/best-amazon-fba-business-brokers · https://sellingfromthebeach.com/where-to-sell-amazon-fba-business | ۲۰۲۶ | حق موفقیت بروکر FBA: ۸–۱۵٪ (۱۰–۱۵٪ در معاملات کوچک‌تر) |
| https://eva.guru/services/amazon-creator-connections-management | ۲۰۲۶ | مدیریت Creator Connections از ۷۵۰$/ماه |
| https://collabios.com/en/agencies/amazon-us | ۲۰۲۶ | آژانس کوچک: ۲–۵ هزار$/ماه + ۱۵–۲۵٪ مارک‌آپ |
| https://funn.to/blog/amazon-affiliate-conversion-rate-benchmarks-2026 | ۲۰۲۶ | CTR صفحات خریدمحور ۳–۸٪؛ تبدیل ۳–۱۱٪ (۱۱.۱٪ Geniuslink) |
| https://www.thegrowthsyndicate.com/benchmark/ai-search-statistics | ۲۰۲۶ | ۶۸٪ جستجوهای گوگل بدون کلیک؛ AI Overviews ۲۵.۸٪ |
| https://affiliatemarketingforsuccess.com/affiliate-marketing/how-long-it-takes-for-affiliate-marketing-to-work | ۲۰۲۶ | ۱۸–۲۴ ماه میانگین؛ ۱–۶٪ به ۱۰k$/ماه |

**تأییدنشده:** نرخ واقعی پاسخ پارتنرها/برندها در نیچ قهوه (باید تست شود)؛ کیفیت تبدیل کریتورهای قهوه؛ اینکه چند برند حاضرند ۱٬۵۰۰$+ بدهند؛ ادعای «۳۰٪ درآمد اضافی CC».

## ۶) عدم‌قطعیت‌ها و داده‌ای که باید در ۲–۴ هفته جمع شود

- **آزمون کانال پارتنری:** ۲۰ گفت‌وگو با آژانس‌های آمازون/اینفلوئنسر → چند نفر حاضر به همکاری/ارجاع می‌شوند؟
- **آزمون پیشنهاد:** ۳۰ آدیت رایگان برای ۳۰ برند گرم → چند تماس، چند پایلوت؟
- **آزمون قیمت:** ۷۵۰$ در برابر ۱٬۵۰۰$ برای پایلوت.
- **تأیید دستهٔ آمازون** برای نیچ‌های کم‌اطمینان (ماشین چمن‌زنی، جکوزی، وان سرد، پروژکتور، حکاکی لیزری) پس از داشتن حساب.
- **حجم جستجوی واقعی و SERP** برای ۶ نیچ صدر.

**چه چیزی توصیه را عوض می‌کند:** اگر ۳۰ آدیت گرم + ۲۰ گفت‌وگوی پارتنری در ۴ هفته به صفر پایلوت برسد → مسیر آژانس مشکل تقاضا دارد و باید به سمت دارایی محتوایی + لایهٔ افیلیت گران‌قیمت یا بروکر FBA چرخید.

## ۷) JSON ماشین‌خوان

```json
{
  "recommended": {
    "route_id": "creator_connections_broker_agency",
    "name": "Content Broker 2.0 — Creator Connections + creator recruitment agency for US coffee/kitchen Amazon brands, with espresso content asset as proof",
    "why": "Only route that is zero-capital, Google-independent, brokerage-shaped, and reaches $34.7k/month with 15–18 clients x $2k. Recalibrated GTM: partnerships/white-label with Amazon & influencer agencies + inbound from own content asset + LinkedIn; cold email is secondary (0.2–0.4% interested). Offer must be vetted-creator recruitment with sales reporting, not campaign setup.",
    "time_to_8k_week_months": [
      18,
      30
    ],
    "probability_pct": [
      10,
      20
    ]
  },
  "routes": [
    {
      "id": "creator_connections_broker_agency",
      "name": "آژانس/واسطهٔ Creator Connections و جذب کریتور برای برندها",
      "how_it_earns": "برندها کمپین Creator Connections (بودجهٔ ≥۵٬۰۰۰$، بونوس ۱۰–۵۰٪) می‌خواهند؛ ما کریتور/افیلیت مرتبط جذب و کمپین را مدیریت می‌کنیم؛ حق مدیریت ماهانه ۱٬۵۰۰–۲٬۵۰۰$ (+ پاداش عملکرد)",
      "capital_usd": 0,
      "first_income_months": [
        2,
        4
      ],
      "time_to_8k_week_months": [
        12,
        18
      ],
      "automation": "medium-high",
      "bottleneck": "جذب مشتری (ایمیل سرد ۰.۲–۰.۴٪ پاسخ علاقه‌مند؛ ۴۲۵–۷۰۰ ایمیل برای هر پاسخ) + تحویل نتیجهٔ واقعی (کریتورهای باکیفیت که واقعاً پست کنند)؛ کانال‌های گرم/پارتنری/محتوای خودی باید موتور اصلی باشند",
      "evidence": "قیمت بازار: مدیریت CC از ۷۵۰$/ماه؛ آژانس‌های اینفلوئنسر ۲٬۰۰۰–۵٬۰۰۰$/ماه + ۱۵–۲۵٪ مارک‌آپ؛ خدمات اینفلوئنسر ۵۰۰–۱۵٬۰۰۰$/ماه؛ Brand Referral Bonus ~۱۰٪ (۶.۵–۱۱.۲٪) برای برند؛ کمپین CC حداقل ۵٬۰۰۰$ و بونوس ۱۰–۵۰٪؛ پست میکرو‑اینفلوئنسر ~۳۰$؛ UGC ~۱۵۰$/ویدیو · cold email 2026: human reply 0.69–0.70%, interested 0.20–0.24% per recipient (~425–700 emails per interested reply; Sales.co 1.2M emails) · LinkedIn interest 0.84% per send (3x email; devlo) · CC creator slots ~88–93% full by Sep 2026; brands report 370–800 creators accepted but only 1–4 posting (seller forums) → demand for vetted, performance-based creator recruitment · tools: Levanta $750/mo + 3.5%, Wayward 5% of sales · Levanta/white-label competitors exist (CommerceKind 10% referral)",
      "sources": [
        "research/data/benchmarks-2026.json",
        "https://eva.guru/services/amazon-creator-connections-management",
        "https://collabios.com/en/agencies/amazon-us",
        "https://sellercentral.amazon.com/help/hub/reference/external/GL9HPJ34VBFP76HX",
        "research/data/benchmarks-2026.json#cold_email_2026",
        "research/data/benchmarks-2026.json#creator_connections_supply_2026",
        "https://www.hivehq.ai/blog/amazon-creator-connections",
        "https://next2market.com/guides/amazon-creator-connections-is-it-worth-it-for-brands",
        "https://levanta.io/pricing"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.75,
      "verdict": "shortlist"
    },
    {
      "id": "high_ticket_affiliate_non_amazon",
      "name": "افیلیت گران‌قیمت بیرون آمازون (SaaS، فایننس، آموزش، B2B)",
      "how_it_earns": "کمیسیون ۱۰۰–۲٬۰۰۰$ به‌ازای فروش یا ۵۰–۱۵۰$ هر لید؛ محصولات نرم‌افزاری/مالی/آموزشی با بازگشت تکرارشونده",
      "capital_usd": 0,
      "first_income_months": [
        3,
        6
      ],
      "time_to_8k_week_months": [
        12,
        24
      ],
      "automation": "medium",
      "bottleneck": "اعتماد و ترافیک با قصد بالا؛ کمیسیون بالا اما رقابت حرفه‌ای‌ها",
      "evidence": "برنامه‌های گران‌قیمت ۲۵۰–۲٬۰۰۰$+ هر فروش؛ ۴۵٪ از پردرآمدها روی کمیسیون ۵۰۰$+ تمرکز دارند؛ ۷۰٪ مدل ترکیبی (سئو + ایمیل/ترافیک پولی) دارند؛ مثال‌های لید ۵۰–۱۵۰$ برای بیمه/فایننس/آموزش",
      "sources": [
        "https://earnifyhub.com/blog/affiliate/is-affiliate-marketing-still-worth-it-2026",
        "https://bizopps.blog/niche-site-ideas",
        "https://affiliatecorner.co/blog/best-high-ticket-affiliate-programs-2026"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.75,
      "verdict": "shortlist"
    },
    {
      "id": "associates_content_site",
      "name": "سایت محتوایی Associates (سئو/GEO)",
      "how_it_earns": "محتوای خریدمحور (ریویو، مقایسه، ست‌آپ بودجه‌ای) → لینک افیلیت آمازون؛ کمیسیون ۳–۴.۵٪ پایه + بونوس Creator Connections",
      "capital_usd": 0,
      "first_income_months": [
        2,
        6
      ],
      "time_to_8k_week_months": [
        18,
        30
      ],
      "automation": "high",
      "bottleneck": "ترافیک واجد شرایط: ۶۸٪ جستجوهای گوگل بدون کلیک، AI Overviews در ۲۵.۸٪ جستجوها، افت ~۴۰٪ ارجاع گوگل",
      "evidence": "CTR صفحات خریدمحور ۳–۸٪؛ تبدیل کلیک آمازون ۳–۱۱٪؛ اسپرسو با CC برای ۸k$/هفته ~۷۹ هزار بازدید/ماه (بازه ۳۵–۱۸۴ هزار)؛ ۱–۶٪ افیلیت‌ها به ۱۰k$/ماه؛ ۴۱٪ زیر ۱k$/ماه؛ ۱۸–۲۴ ماه میانگین",
      "sources": [
        "research/data/benchmarks-2026.json",
        "research/data/niche-matrix.md",
        "docs/07-bottleneck-analysis-and-realistic-path.md"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.5,
      "verdict": "shortlist"
    },
    {
      "id": "associates_pinterest_deals",
      "name": "پینترست و کانال‌های تخفیف/دیل + افیلیت",
      "how_it_earns": "پین‌های تصویری یا پست تخفیف روزانه → لینک افیلیت؛ ترافیک ارزان و سریع‌تر از سئو در نیچ‌های تصویری",
      "capital_usd": 0,
      "first_income_months": [
        2,
        5
      ],
      "time_to_8k_week_months": [
        18,
        30
      ],
      "automation": "high",
      "bottleneck": "الگوریتم پینترست/کانال + ارزش هر کلیک پایین‌تر؛ نیاز به حجم بالا",
      "evidence": "«ترافیک پینترست در یک ماه از ۸ ماه ترافیک سئو جلو زد»؛ «شورت‌فرم ۳–۵ بار در هفته»؛ کانال‌های دیل نیازمند به‌روزرسانی روزانه",
      "sources": [
        "research/data/reddit-evidence.jsonl#rd-21",
        "research/data/reddit-evidence.jsonl#rd-22"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.5,
      "verdict": "backup"
    },
    {
      "id": "associates_video",
      "name": "ویدیوی کوتاه/بلند + لینک افیلیت (یوتیوب، شورتس، ریلز)",
      "how_it_earns": "ریویو و مقایسهٔ ویدیویی → لینک افیلیت در توضیحات/بایو و محصولات؛ ترافیک حجمی با قصد خرید متوسط",
      "capital_usd": 0,
      "first_income_months": [
        3,
        6
      ],
      "time_to_8k_week_months": [
        18,
        30
      ],
      "automation": "high",
      "bottleneck": "تولید مستمر + تبدیل بازدید به کلیک (معمولاً ~۱٪) + ریسک کپی‌رایت/تشخیص محتوای AI",
      "evidence": "کانال فیس‌لس: ۳٬۲۰۰$/ماه در ۶ ماه (خودگزارشی استثنایی)؛ ۲۴ ویدیو/۴۱ هزار بازدید → ۳۶.۶۸$ در ماه ۳؛ ~۳k$/ماه فقط از افیلیت در ۲ سال؛ شورت‌فرم ۳–۵ بار در هفته یک پلی‌بوک رایج ۲۰۲۶",
      "sources": [
        "research/data/reddit-evidence.jsonl#rd-18",
        "research/data/reddit-evidence.jsonl#rd-19",
        "research/data/reddit-evidence.jsonl#rd-20",
        "research/data/reddit-evidence.jsonl#rd-22"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.25,
      "verdict": "shortlist"
    },
    {
      "id": "sourcing_agent",
      "name": "واسطهٔ تأمین (سورسینگ) برای فروشندگان آمازون",
      "how_it_earns": "اتصال فروشندهٔ آمازون به کارخانه/تأمین‌کننده (چین)؛ کمیسیون ۵–۱۰٪ ارزش سفارش یا حق‌الزحمهٔ ثابت",
      "capital_usd": 0,
      "first_income_months": [
        2,
        4
      ],
      "time_to_8k_week_months": [
        18,
        30
      ],
      "automation": "medium",
      "bottleneck": "شبکهٔ تأمین‌کننده و اعتماد/بازرسی کیفیت؛ برای ۳۵k$/ماه با ۵٪ به ~۷۰۰ هزار دلار سفارش در ماه نیاز است",
      "evidence": "کمیسیون ۳–۱۰٪ ارزش سفارش (معمول ۵–۷٪)؛ پله‌ای: ۸–۱۰٪ زیر ۱۰ هزار دلار، ۵.۵–۷٪ بالای ۱۰ هزار دلار؛ یا ۳۰۰–۲٬۵۰۰$ ثابت per project",
      "sources": [
        "https://topchinasourcing.com/china-sourcing-agent-vs-alibaba-2026-real-cost-numbers",
        "https://amztoolhub.com/services/sourcing-agents"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.25,
      "verdict": "backup"
    },
    {
      "id": "amazon_va_ppc_service",
      "name": "خدمات VA/PPC/لیستینگ آمازون",
      "how_it_earns": "خدمات محصول‌سازی‌شده به فروشندگان: مدیریت PPC، لیستینگ، پشتیبانی؛ ساعتی یا ماهانه",
      "capital_usd": 0,
      "first_income_months": [
        1,
        2
      ],
      "time_to_8k_week_months": [
        18,
        30
      ],
      "automation": "low-medium",
      "bottleneck": "نیروی انسانی و کیفیت تحویل؛ برای ۳۵k$/ماه به تیم ۵–۱۰ نفره یا ~۱۴–۲۳ مشتری مدیریت‌شده نیاز است",
      "evidence": "VA: ۶.۵–۱۰$/ساعت آفشور، ۲۵–۵۰$/ساعت آمریکا؛ PPC: ۲۰–۴۵$/ساعت؛ PPC مدیریت‌شده ~۲٬۵۰۰$/ماه؛ آژانس‌ها ۱٬۵۰۰–۲۵٬۰۰۰$/ماه",
      "sources": [
        "https://vamasters.com/how-much-does-an-amazon-virtual-assistant-cost/",
        "https://rosetalentsolutions.io/blog/amazon-ppc-virtual-assistant-service",
        "https://www.sellerforge.ai/blog/amazon-agency-pricing-models"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.25,
      "verdict": "backup"
    },
    {
      "id": "ugc_content_service",
      "name": "تولید محتوای UGC و ویدیوی لیستینگ برای برندها",
      "how_it_earns": "ویدیوی کوتاه/عکس برای برندها و ویدیوی صفحهٔ محصول آمازون؛ ۵۰–۵۰۰$/ویدیو",
      "capital_usd": null,
      "first_income_months": [
        1,
        2
      ],
      "time_to_8k_week_months": [
        18,
        30
      ],
      "automation": "medium",
      "bottleneck": "حجم: برای ۳۵k$/ماه ~۱۵۰–۲۳۰ ویدیو در ماه (استودیو/شبکهٔ سازندگان) + جذب مشتری",
      "evidence": "نرخ UGC ۲۰۲۶: ۵۰–۵۰۰$/ویدیو؛ میانگین پرداختی ~۱۵۴$؛ ویدیوی لیستینگ آمازون ۵۰–۱۲۰$؛ تیک‌تاک ~۱۸۶$؛ آژانس‌ها ۷۵–۲۵۰$ به سازنده می‌دهند و مارک‌آپ می‌گیرند",
      "sources": [
        "https://agencyugc.com/blog/ugc-creator-rates-2026",
        "https://getplugpro.com/guides/ugc-rates-for-amazon-creators",
        "https://ugcbuilder.com/blog/ugc-rates"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.25,
      "verdict": "backup"
    },
    {
      "id": "kdp_publishing",
      "name": "انتشار کتاب با KDP",
      "how_it_earns": "کتاب الکترونیک/چاپی با رویالتی ۶۰٪ (بازهٔ ۲.۹۹–۹.۹۹$) یا ۳۵٪؛ افشای AI الزامی؛ سقف ۳ عنوان جدید در روز",
      "capital_usd": 0,
      "first_income_months": [
        1,
        3
      ],
      "time_to_8k_week_months": null,
      "automation": "high",
      "bottleneck": "کشف در بازار اشباع؛ برای ۳۵k$/ماه با ۳–۵$ رویالتی هر کتاب به ~۸٬۰۰۰ فروش در ماه نیاز است",
      "evidence": "رویالتی ebook 60% در بازهٔ ۲.۹۹–۹.۹۹$؛ افشای محتوای AI-generated الزامی؛ سقف ۳ عنوان در روز؛ بازار اشباع با ریسک حذف محتوای کم‌کیفیت",
      "sources": [
        "docs/02-research-zero-capital-models.md",
        "https://kdp.amazon.com/en_US/help/topic/G200672390"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.25,
      "verdict": "reject"
    },
    {
      "id": "site_flipping",
      "name": "ساخت و فروش سایت محتوایی (Exit)",
      "how_it_earns": "ساخت سایت تا ≥۲٬۰۰۰$ سود خالص ماهانه و فروش آن در بازارهایی مثل Empire Flippers با ضریب ~۲۴ برابر سود ماهانه",
      "capital_usd": 0,
      "first_income_months": [
        12,
        18
      ],
      "time_to_8k_week_months": [
        30,
        48
      ],
      "automation": "high",
      "bottleneck": "زمان ساخت سود + اعتماد خریدار؛ درآمد یک‌جا و غیرتکرارشونده؛ برای ۳۵k$/ماه به ~۹ فروش ۴۸ هزار دلاری در سال نیاز است",
      "evidence": "Empire Flippers میانگین ۲۳.۹۳× سود ماهانه (۲۰۲۵، از ۲۶.۶× در ۲۰۲۴)؛ حداقل پذیرش ~۲٬۰۰۰$/ماه سود و ۱۲ ماه سابقه؛ کمیسیون EF: ۱۵٪ تا ۷۰۰ هزار دلار؛ Flippa: ۲۹$ لیست + ~۱۰٪ موفقیت",
      "sources": [
        "https://empireflippers.com/commission-calculator/",
        "https://theexitreport.com/guides/flippa-vs-empire-flippers",
        "https://capitalistlabs.com/2026/12/16/buy-an-online-business-or-start-one"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.25,
      "verdict": "exit"
    },
    {
      "id": "b2b_appointment_setting",
      "name": "قرار ملاقات‌سازی B2B (پورسانت به‌ازای هر قرار)",
      "how_it_earns": "یافتن مشتری بالقوه برای آژانس‌ها/شرکت‌های B2B و رزرو جلسه؛ ۵۰–۳۰۰$ هر قرار SMB و ۳۰۰–۱٬۰۰۰+$ هر قرار کیفی/سازمانی",
      "capital_usd": 0,
      "first_income_months": [
        1,
        3
      ],
      "time_to_8k_week_months": [
        18,
        30
      ],
      "automation": "medium",
      "bottleneck": "تحویل و کیفیت قرارها + deliverability ایمیل؛ برای ۳۵k$/ماه به ۶۰–۳۵۰ قرار در ماه نیاز است (تیم)",
      "evidence": "CPL در B2B: ۲۰–۵۰۰$؛ pay-per-appointment: ۵۰–۳۰۰$ SMB و ۶۰۰–۱٬۵۰۰$ سازمانی؛ هزینهٔ لید B2B ۶۷–۶۸۲$؛ ریتینر آژانس‌ها ۲٬۰۰۰–۲۵٬۰۰۰$/ماه",
      "sources": [
        "https://growthflare.io/blog/b2b-lead-generation-pricing/",
        "https://red27creative.com/the-complete-guide-to-b2b-lead-generation-services-pricing-and-models",
        "https://revexa.io/en/blog/what-does-lead-generation-cost"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.25,
      "verdict": "backup"
    },
    {
      "id": "creator_talent_management",
      "name": "مدیریت استعداد سازندگان آمازون (سمت کریتور)",
      "how_it_earns": "نمایندگی سازندگان/اینفلوئنسرهای آمازون در معاملات برند؛ کمیسیون ۱۵–۲۰٪ از هر قرارداد (مدیر ۱۵–۲۰٪، ایجنت/آژانس ۱۰–۲۰٪؛ گاهی ۲۰–۳۰٪)",
      "capital_usd": 0,
      "first_income_months": [
        2,
        4
      ],
      "time_to_8k_week_months": [
        18,
        30
      ],
      "automation": "medium",
      "bottleneck": "جذب سازندگان + جریان معاملات برند (همان مشکل فروش/اوت‌ریچ)؛ برای ۳۵k$/ماه با ۲۰٪ باید ~۱۷۳ هزار دلار قرارداد سازنده در ماه بسته شود (~۲۰ سازنده × ۸.۶k$ یا ۳۰ × ۵.۸k$)",
      "evidence": "مدیر ۱۵–۲۰٪ ارزش قرارداد؛ ایجنت/آژانس ۱۰–۲۰٪؛ ۲۰٪ استاندارد رایج؛ ANA: به‌طور میانگین ۳۰٪ بودجهٔ اینفلوئنسر مارکتینگ برندها به آژانس‌ها می‌رسد",
      "sources": [
        "https://www.makeinfluence.com/en/academy/how-talent-managers-and-agents-take-a-cut-of-an-influencers-brand-deals",
        "https://www.mediapost.com/publications/article/412917",
        "https://www.johannavoss.com/how-do-influencer-agencies-make-money"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.25,
      "verdict": "backup"
    },
    {
      "id": "sponsorship_sales_for_creators",
      "name": "فروش اسپانسرشیپ برای سازندگان و خبرنامه‌ها (پورسانت)",
      "how_it_earns": "فروش جایگاه اسپانسر برای سازندگان/خبرنامه‌های نیچ و گرفتن ۱۵–۲۰٪ کمیسیون",
      "capital_usd": 0,
      "first_income_months": [
        2,
        5
      ],
      "time_to_8k_week_months": [
        18,
        30
      ],
      "automation": "medium",
      "bottleneck": "دسترسی به سازندگان با مخاطب واقعی + فروش به برندها (اوت‌ریچ)؛ برای ۳۵k$/ماه با ۲۰٪ باید ~۱۷۳ هزار دلار اسپانسرشیپ در ماه فروخته شود",
      "evidence": "کمیسیون مدیریت استعداد ۱۵–۲۰٪؛ CPM خبرنامه ۱۵–۳۵$ لایف‌استایل و ۴۰–۱۲۰$ B2B؛ میانگین سهم آژانس‌ها ۳۰٪ از هزینهٔ اینفلوئنسر برندها",
      "sources": [
        "https://www.makeinfluence.com/en/academy/how-talent-managers-and-agents-take-a-cut-of-an-influencers-brand-deals",
        "https://sponsorships.ai/blog/newsletter-sponsorship-rates",
        "https://www.mediapost.com/publications/article/412917"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.25,
      "verdict": "backup"
    },
    {
      "id": "local_lead_gen_rank_rent",
      "name": "تولید لید محلی (Rank & Rent)",
      "how_it_earns": "ساخت سایت محلی برای خدمات پرسود (سقف‌کاری، لوله‌کشی، HVAC، حقوقی) و اجاره به پیمانکار: ۵۰۰–۳٬۰۰۰$/ماه یا ۲۵–۱۲۰$ هر لید",
      "capital_usd": 0,
      "first_income_months": [
        4,
        8
      ],
      "time_to_8k_week_months": [
        24,
        36
      ],
      "automation": "medium",
      "bottleneck": "سئوی محلی + فروش به پیمانکار؛ برای ۳۵k$/ماه به ~۱۵–۴۰ سایت اجاره‌ای نیاز است",
      "evidence": "اجارهٔ ماهانهٔ معمول ۵۰۰–۳٬۰۰۰$؛ هزینهٔ لید خانگی ~۳۰–۹۰$ (سقف‌کاری ~۲۲۸$)؛ مدل به‌ازای لید ۲۵–۱۲۰$؛ راه‌اندازی ۱٬۵۰۰–۵٬۰۰۰$ (یا DIY صفر)",
      "sources": [
        "https://locuspilot.com/blog/local-lead-generation-business-model",
        "https://hustlebrowser.com/hustle/local-lead-gen",
        "https://blendlocalsearchmarketing.com/blog/rank-and-rent-websites"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.0,
      "verdict": "backup"
    },
    {
      "id": "newsletter_sponsorship",
      "name": "خبرنامهٔ نیچ + اسپانسرشیپ و افیلیت",
      "how_it_earns": "ساخت خبرنامهٔ نیچ و فروش جایگاه اسپانسر (CPM) + لینک افیلیت",
      "capital_usd": 0,
      "first_income_months": [
        6,
        12
      ],
      "time_to_8k_week_months": [
        24,
        36
      ],
      "automation": "high",
      "bottleneck": "رشد لیست: CPM مصرفی ۱۵–۳۵$ و B2B/فایننس ۴۰–۱۲۰$؛ با ۱۰ هزار سابسکرایبر ~۲۵۰–۵۰۰$ در هر ارسال؛ برای ۳۵k$/ماه به ~۱۰۰ هزار+ سابسکرایبر نیاز است",
      "evidence": "CPM: ۱۵–۳۵$ لایف‌استایل، ۴۰–۱۲۰$ B2B/فایننس؛ ۲.۵–۵٪ تعداد سابسکرایبرها به‌ازای هر اسپانسر؛ ۵ هزار سابسکرایبر ~۱۲۵–۲۵۰$، ۱۰ هزار ~۲۵۰–۵۰۰$ در هر شماره؛ میانه ۴۰۰$/شماره در نیچ مارکتینگ",
      "sources": [
        "https://sponsorships.ai/blog/newsletter-sponsorship-rates",
        "https://artha.link/blog/newsletter-sponsorship-rates",
        "https://trypartners.app/blog/newsletter-sponsorship-rates",
        "https://bookasponsor.com/marketing-newsletter-sponsorship-rates"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.0,
      "verdict": "backup"
    },
    {
      "id": "fba_business_broker",
      "name": "واسطهٔ خرید و فروش کسب‌وکارهای آمازون (FBA M&A)",
      "how_it_earns": "واسطه‌گری فروش برندهای آمازون؛ حق موفقیت ۸–۱۵٪ ارزش معامله (معمول ۱۰–۱۵٪ برای معاملات کوچک‌تر، پله‌ای نزولی برای بزرگ‌ترها)",
      "capital_usd": 0,
      "first_income_months": [
        6,
        12
      ],
      "time_to_8k_week_months": [
        18,
        36
      ],
      "automation": "medium",
      "bottleneck": "جریان معامله (فروشنده/خریدار) و اعتماد؛ برای ۳۵k$/ماه با ۱۰٪ باید ~۳۵۰ هزار دلار فروش کسب‌وکار در ماه بسته شود (~۳ معاملهٔ ۱۲۰ هزار دلاری در ماه) — solo تازه‌کار سخت است",
      "evidence": "حق موفقیت ۸–۱۵٪؛ Quiet Light ~۱۰٪ پله‌ای؛ Empire Flippers ۱۵٪ تا ۷۰۰k و حداقل سود ۲۴k$/سال و ۱۲ ماه سابقه؛ بیشتر بروکرها فقط موفقیت‌محور",
      "sources": [
        "https://fbastores.com/page/best-amazon-fba-business-brokers",
        "https://sellingfromthebeach.com/where-to-sell-amazon-fba-business",
        "https://empireflippers.com/commission-calculator/"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 3.0,
      "verdict": "backup"
    },
    {
      "id": "merch_on_demand",
      "name": "Merch on Demand / چاپ طرح",
      "how_it_earns": "آپلود طرح روی تی‌شرت/هودی؛ رویالتی ~۲–۴$ هر فروش؛ دعوتی (Invite-only)",
      "capital_usd": 0,
      "first_income_months": [
        1,
        3
      ],
      "time_to_8k_week_months": null,
      "automation": "medium",
      "bottleneck": "دعوت‌نامه + طراحی + حجم: برای ۳۵k$/ماه به ~۱۰ هزار فروش در ماه نیاز است",
      "evidence": "رویالتی ~۲–۴$ برای تی‌شرت؛ بدون هزینهٔ اولیه؛ دعوتی؛ طرح باید اصیل باشد",
      "sources": [
        "docs/02-research-zero-capital-models.md",
        "https://merch.amazon.com/landing"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 2.5,
      "verdict": "reject"
    },
    {
      "id": "influencer_onsite_videos",
      "name": "ویدیوی روی صفحهٔ محصول آمازون (Influencer Program)",
      "how_it_earns": "ویدیو روی صفحهٔ محصول؛ کمیسیون Onsite (جدول جدا و پایین‌تر)",
      "capital_usd": 0,
      "first_income_months": [
        1,
        3
      ],
      "time_to_8k_week_months": null,
      "automation": "low",
      "bottleneck": "نرخ‌های Onsite بسیار کمتر (آشپزخانه ۱.۲۵٪ در برابر ۴.۵٪ لینک) و تغییرات ۲۰۲۶",
      "evidence": "سقوط ~۹۰٪ درآمد سازندگان: «۲۰–۳۰ هزار دلار در ماه → ۱٬۹۰۰ دلار»؛ «۶۰۰ ویدیو → سنت به‌جای دلار»؛ نرخ آشپزخانه در جدول رسمی: Onsite 1.25% / Creator Ads 2.25% در برابر 4.5% لینک",
      "sources": [
        "research/data/reddit-evidence.jsonl#rd-08",
        "research/data/reddit-evidence.jsonl#rd-09",
        "agent/data/commission_rates_us.json"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 2.25,
      "verdict": "reject"
    },
    {
      "id": "fba_wholesale_dropship",
      "name": "FBA / عمده‌فروشی / دراپ‌شیپینگ",
      "how_it_earns": "خرید موجودی و فروش روی آمازون یا واسطه‌گری کالا",
      "capital_usd": null,
      "first_income_months": [
        1,
        3
      ],
      "time_to_8k_week_months": [
        12,
        24
      ],
      "automation": "low",
      "bottleneck": "سرمایهٔ اولیه ۵۰۰ تا ۵٬۰۰۰+ دلار؛ ریسک موجودی؛ قوانین دراپ‌شیپینگ آمازون",
      "evidence": "نیازمند سرمایه و تأمین‌کننده؛ دراپ‌شیپینگ از آمازون به مشتری ممنوع؛ برای «بدون سرمایه» منتفی",
      "sources": [
        "docs/02-research-zero-capital-models.md"
      ],
      "confidence": "analyst_estimate",
      "score_1_to_5": 2.0,
      "verdict": "reject"
    }
  ],
  "niches": [
    {
      "id": "projectors",
      "name": "پروژکتورهای سینمای خانگی",
      "amazon_category": "other",
      "base_rate_pct": 4.0,
      "cc_bonus_median_pct": 12.0,
      "avg_order_usd": 1200.0,
      "commission_per_sale_cc_usd": 192.0,
      "pageviews_needed_8k_week_cc": 51587,
      "confidence": 0.65,
      "score_1_to_5": 3.4
    },
    {
      "id": "roof_boxes",
      "name": "باکس سقف و باربند خودرو",
      "amazon_category": "automotive",
      "base_rate_pct": 4.5,
      "cc_bonus_median_pct": 13.0,
      "avg_order_usd": 700.0,
      "commission_per_sale_cc_usd": 122.5,
      "pageviews_needed_8k_week_cc": 80855,
      "confidence": 1.0,
      "score_1_to_5": 3.38
    },
    {
      "id": "cold_plunge",
      "name": "وان سرد و سونای خانگی",
      "amazon_category": "other",
      "base_rate_pct": 4.0,
      "cc_bonus_median_pct": 15.0,
      "avg_order_usd": 2500.0,
      "commission_per_sale_cc_usd": 475.0,
      "pageviews_needed_8k_week_cc": 20852,
      "confidence": 0.65,
      "score_1_to_5": 3.35
    },
    {
      "id": "hot_tubs",
      "name": "جکوزی و استخر بادی",
      "amazon_category": "lawn_garden",
      "base_rate_pct": 3.0,
      "cc_bonus_median_pct": 15.0,
      "avg_order_usd": 2500.0,
      "commission_per_sale_cc_usd": 450.0,
      "pageviews_needed_8k_week_cc": 22011,
      "confidence": 0.45,
      "score_1_to_5": 3.33
    },
    {
      "id": "zero_turn_mowers",
      "name": "ماشین چمن‌زنی سواری",
      "amazon_category": "lawn_garden",
      "base_rate_pct": 3.0,
      "cc_bonus_median_pct": 15.0,
      "avg_order_usd": 3500.0,
      "commission_per_sale_cc_usd": 630.0,
      "pageviews_needed_8k_week_cc": 15722,
      "confidence": 0.6,
      "score_1_to_5": 3.29
    },
    {
      "id": "golf_launch_monitors",
      "name": "لانچ مانیتور و شبیه‌ساز گلف خانگی",
      "amazon_category": "sports",
      "base_rate_pct": 3.0,
      "cc_bonus_median_pct": 15.0,
      "avg_order_usd": 900.0,
      "commission_per_sale_cc_usd": 162.0,
      "pageviews_needed_8k_week_cc": 61141,
      "confidence": 0.8,
      "score_1_to_5": 3.26
    },
    {
      "id": "super_auto_espresso",
      "name": "ماشین‌های اسپرسوی کاملاً خودکار (سوپر اتوماتیک)",
      "amazon_category": "kitchen",
      "base_rate_pct": 4.5,
      "cc_bonus_median_pct": 10.3,
      "avg_order_usd": 1500.0,
      "commission_per_sale_cc_usd": 222.0,
      "pageviews_needed_8k_week_cc": 44616,
      "confidence": 0.8,
      "score_1_to_5": 3.24
    },
    {
      "id": "laser_engravers",
      "name": "حکاکی لیزری و دستگاه‌های میکر",
      "amazon_category": "tools",
      "base_rate_pct": 3.0,
      "cc_bonus_median_pct": 12.0,
      "avg_order_usd": 1200.0,
      "commission_per_sale_cc_usd": 180.0,
      "pageviews_needed_8k_week_cc": 55026,
      "confidence": 0.45,
      "score_1_to_5": 3.21
    },
    {
      "id": "ebikes",
      "name": "دوچرخه و اسکوتر برقی",
      "amazon_category": "sports",
      "base_rate_pct": 3.0,
      "cc_bonus_median_pct": 15.0,
      "avg_order_usd": 1400.0,
      "commission_per_sale_cc_usd": 252.0,
      "pageviews_needed_8k_week_cc": 39305,
      "confidence": 0.65,
      "score_1_to_5": 3.2
    },
    {
      "id": "cameras_lenses",
      "name": "دوربین و لنز",
      "amazon_category": "other",
      "base_rate_pct": 4.0,
      "cc_bonus_median_pct": 12.0,
      "avg_order_usd": 1200.0,
      "commission_per_sale_cc_usd": 192.0,
      "pageviews_needed_8k_week_cc": 51587,
      "confidence": 0.6,
      "score_1_to_5": 3.2
    },
    {
      "id": "pool_robots",
      "name": "جارو رباتیک استخر",
      "amazon_category": "lawn_garden",
      "base_rate_pct": 3.0,
      "cc_bonus_median_pct": 15.0,
      "avg_order_usd": 900.0,
      "commission_per_sale_cc_usd": 162.0,
      "pageviews_needed_8k_week_cc": 61141,
      "confidence": 0.6,
      "score_1_to_5": 3.01
    },
    {
      "id": "home_gym",
      "name": "تجهیزات باشگاه خانگی (قدرتی و هوازی)",
      "amazon_category": "sports",
      "base_rate_pct": 3.0,
      "cc_bonus_median_pct": 15.0,
      "avg_order_usd": 800.0,
      "commission_per_sale_cc_usd": 144.0,
      "pageviews_needed_8k_week_cc": 68783,
      "confidence": 0.8,
      "score_1_to_5": 2.98
    },
    {
      "id": "generators",
      "name": "ژنراتور و برق اضطراری خانگی",
      "amazon_category": "tools",
      "base_rate_pct": 3.0,
      "cc_bonus_median_pct": 12.0,
      "avg_order_usd": 1000.0,
      "commission_per_sale_cc_usd": 150.0,
      "pageviews_needed_8k_week_cc": 66032,
      "confidence": 0.45,
      "score_1_to_5": 2.94
    },
    {
      "id": "drones",
      "name": "پهپاد و دوربین هوایی",
      "amazon_category": "other",
      "base_rate_pct": 4.0,
      "cc_bonus_median_pct": 12.0,
      "avg_order_usd": 800.0,
      "commission_per_sale_cc_usd": 128.0,
      "pageviews_needed_8k_week_cc": 77381,
      "confidence": 0.6,
      "score_1_to_5": 2.88
    },
    {
      "id": "telescopes",
      "name": "تلسکوپ و عکاسی نجومی",
      "amazon_category": "other",
      "base_rate_pct": 4.0,
      "cc_bonus_median_pct": 12.0,
      "avg_order_usd": 700.0,
      "commission_per_sale_cc_usd": 112.0,
      "pageviews_needed_8k_week_cc": 88435,
      "confidence": 0.45,
      "score_1_to_5": 2.86
    }
  ],
  "uncertainties": [
    "Partner/white-label channel response rate (must test: 20 partner conversations within 4 weeks)",
    "Willingness of coffee/kitchen brands to pay $1,500–$2,500/month (test with 30 warm audits)",
    "Vetted-creator recruitment conversion for client ASINs",
    "Amazon category mapping for low-confidence high-ticket niches",
    "Google traffic trajectory for the content asset (AI Overviews / zero-click)"
  ],
  "sources": [
    {
      "url": "https://sales.co/research/cold-email-response-rates",
      "date": "2026",
      "claim": "1.2M emails: 0.70% human replies, 0.24% interested per recipient"
    },
    {
      "url": "https://devlo.ch/en/insights/b2b-outbound-benchmark-2026",
      "date": "2026-12",
      "claim": "Email interest 0.30% per send; LinkedIn 0.84% (3x)"
    },
    {
      "url": "https://www.hivehq.ai/blog/amazon-creator-connections",
      "date": "2026-10",
      "claim": "CC creator slots: 86% empty Nov 2025 -> 93% filled Sep 2026"
    },
    {
      "url": "https://oinkforinfluencers.com/creator-connections-cap-room-88-percent-full",
      "date": "2026-09",
      "claim": "Campaign fill rate 14% -> 88% in 9 months"
    },
    {
      "url": "https://next2market.com/guides/amazon-creator-connections-is-it-worth-it-for-brands",
      "date": "2026-12",
      "claim": "Brands accept 370-800 creators but get 1-4 posts; CC incremental revenue questioned"
    },
    {
      "url": "https://levanta.io/pricing",
      "date": "2026",
      "claim": "Levanta Amazon: $750/mo + 3.5% of affiliate-driven sales"
    },
    {
      "url": "https://amztoolset.com/best-amazon-influencer-marketing-tools",
      "date": "2026-11",
      "claim": "Wayward 5% of sales; Stack Influence ~$30/post; Creator Connections $0 platform fee"
    },
    {
      "url": "https://www.commercekind.com/white-label-amazon-influencer-marketing",
      "date": "2026",
      "claim": "White-label CC management for agencies; 10% recurring referral"
    },
    {
      "url": "https://www.mediapost.com/publications/article/412917",
      "date": "2026-02",
      "claim": "Agencies receive ~30% of brand influencer spend (ANA)"
    },
    {
      "url": "https://www.makeinfluence.com/en/academy/how-talent-managers-and-agents-take-a-cut-of-an-influencers-brand-deals",
      "date": "2026",
      "claim": "Manager 15-20%, agent/agency 10-20% of creator brand deals"
    },
    {
      "url": "https://fbastores.com/page/best-amazon-fba-business-brokers",
      "date": "2026",
      "claim": "FBA broker success fees 8-15%"
    },
    {
      "url": "https://sellingfromthebeach.com/where-to-sell-amazon-fba-business",
      "date": "2026-11",
      "claim": "10-15% typical broker commission; EF 15% first $700k"
    }
  ]
}
```
