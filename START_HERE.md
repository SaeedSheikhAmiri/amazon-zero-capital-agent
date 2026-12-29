# AMZ handoff · 29 December 2026

**Current experiment only.** The owner wants another model to review the work. Start with a critique of the economics and test design. No outreach has been sent. No client, payment, contract, verified dormant list or access to a brand account has been obtained. No final strategy change has been approved.

**خلاصه برای ادامه** — اولویت بررسی فعلی، فروش یک پایلوت ۳۰روزه به مبلغ ۱۰۰۰ دلار برای فعال‌سازی دوبارهٔ همکاران فروش برندهای آمریکایی است. تحقیق و پیش‌نویس‌ها آماده‌اند. هنوز هیچ تماسی گرفته نشده است. هدف قبلی تغییر نکرده و این مسیر هنوز اعتبارسنجی نشده است.

## What changed

The owner has 20 hours a week, one AI agent, a US Amazon account and no acquisition capital. The target is $8,000 per week for three consecutive months. The human handles calls, negotiation and signing. The [original goal](GOAL.md) focuses on Amazon income. A direct-to-consumer brand service earns fees outside Amazon. Track these separately and confirm whether the owner counts service fees toward the target.

The [bottleneck analysis](docs/07-bottleneck-analysis-and-realistic-path.md) and [original scan](docs/08-full-scan-routes-and-niches.md) favored an espresso site plus Creator Connections management. The [independent review](research/brokerage-review.md) recommends testing reactivation first. White-label delivery through an existing agency and newsletter sponsorship sales are alternatives.

- At $850 per order, 5% outbound CTR and 7% conversion, about 79k monthly views require full 10.3% bonus coverage on top of 4.5% base. Base alone requires about 259k. Neither product conversion nor bonus coverage has been observed. The new $700 espresso illustration uses a separate retail example.
- At 60 delivery hours per month and 7.5 hours per client, eight $2,000 clients yield $16,000 monthly gross. The $4,500 fee needed to exceed the target with eight clients is untested. The simulations are conditional, with no empirical success probability. $4k–$8k per month is a proposed interim milestone.
- The [original 41 niches](research/data/niche-matrix.md) and [original routes](research/data/routes-dataset.json) remain intact. The [new review JSON](research/data/brokerage-review.json) has 16 routes, 18 price proxies and 66 references. Do not combine scores across different rubrics. Run `python3 research/build.py` to regenerate the review from the template and inputs. HTML regeneration also needs Python Markdown.

## What exists and what to do next

See [GitHub issue 20](https://github.com/SaeedSheikhAmiri/amazon-zero-capital-agent/issues/20) and Jira AMZ-20. The [company shortlist](research/outreach/companies.csv) records 20 US-facing brand programs and five affiliate agencies. It establishes public program evidence only. Individual contacts, draft messages, follow-ups and the tracker are in the private handoff under research/outreach. They are intentionally absent from public GitHub. Verify roles, current program status and inbox suitability before any use.

1. Review the first five brands (Hestan, King Arthur, Caraway, Blueland, Vitamix) and two agencies (Asleson, Apogee). Check for agency overlap. The owner has authorized research and drafting only. Obtain explicit permission before sending anything. Keep personal contact data, raw replies and private exports out of GitHub.
2. Ask for the aggregate count of reachable publishers with past sales and zero orders in 90 days. Check contact rights, promotions, tracking migration, stock, margin and returns. Require at least 40 eligible partners. Reject cases where expected contribution cannot cover the fee.
3. Offer one $1,000 prepaid 30-day pilot. Randomly assign 20 to personalized outreach and 20 to business as usual within prior-sales bands. Compare change in contribution after variable costs, commission and returns, then deduct the fee once. Flag immature returns. A small sample may be inconclusive.
4. Track permission, delivery, positive replies, qualified calls, deposits, time, lift and renewals separately. A paid pilot tests willingness to pay. Two completed pilots without a renewal warrant a pause. A silent 25-prospect sample alone cannot disprove demand.

## Prompt for the next reviewer

Read this handoff and compare the two strategies against the owner's constraints. Challenge the 40-partner eligibility threshold, selection bias in using former sellers, the statistical power of 20 per group, the $1,000 price, and whether reactivation can renew. Identify the cheapest evidence that would reverse the recommendation. Report in Persian with English customer-facing drafts. Do not contact prospects or publish private files.
