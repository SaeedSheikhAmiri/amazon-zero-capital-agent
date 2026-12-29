# Niche decision matrix — path to $8,000/week (calibrated)

Generated from the recorded datasets on 2026-12-29 (rerun: `python3 scripts/build_niche_matrix.py`).

- Target: **$8,000/week = $34,667/month**
- **Calibrated funnel (base case):** 5% of pageviews click an Amazon link; 7.0% of Amazon clicks become orders (0.35% of pageviews → order).
- **Optimistic funnel:** 15% CTR; 8.0% conversion (warm/optimized pages only).
- `base` = standard Associates link rate only; `with CC` = base + Creator Connections median bonus for that category (only campaign ASINs, budget-limited — upside, not guaranteed).
- `pv/mo CC` = pageviews/month needed at the calibrated funnel with the CC bonus; `pv/mo base` = without any CC bonus (floor); `pv/mo optimistic` = best-case funnel with CC.
- Scores are a weighted decision aid (weights in `niche-matrix.json`), not a prediction. Confidence flags uncertainty in category mapping / price.

| # | Niche | Base % | CC % | Eff % | $/sale CC | Sales/mo | Clicks/mo | pv/mo CC | pv/mo base | pv/mo opt. | Conf | Comp | Score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Home theater projectors | 4.0 | 12.0 | 16.0 | $192 | 181 | 2,579 | 51,587 | 206,349 | 15,046 | 0.65 | 0.75 | **68.1** |
| 2 | Roof boxes, racks & car cargo | 4.5 | 13.0 | 17.5 | $122 | 283 | 4,043 | 80,855 | 314,437 | 23,583 | 1.00 | 0.45 | **67.6** |
| 3 | Cold plunge tubs & home saunas | 4.0 | 15.0 | 19.0 | $475 | 73 | 1,043 | 20,852 | 99,048 | 6,082 | 0.65 | 0.55 | **67.0** |
| 4 | Golf launch monitors & home simulators | 3.0 | 15.0 | 18.0 | $162 | 214 | 3,057 | 61,141 | 366,843 | 17,833 | 0.80 | 0.65 | **65.2** |
| 5 | Super-automatic espresso machines | 4.5 | 10.3 | 14.8 | $222 | 156 | 2,231 | 44,616 | 146,737 | 13,013 | 0.80 | 0.65 | **64.7** |
| 6 | E-bikes & electric scooters | 3.0 | 15.0 | 18.0 | $252 | 138 | 1,965 | 39,305 | 235,828 | 11,464 | 0.65 | 0.80 | **64.1** |
| 7 | Home gym strength & cardio machines | 3.0 | 15.0 | 18.0 | $144 | 241 | 3,439 | 68,783 | 412,698 | 20,062 | 0.80 | 0.75 | **59.6** |
| 8 | Standing desks & ergonomic office chairs | 3.0 | 13.0 | 16.0 | $96 | 361 | 5,159 | 103,175 | 550,265 | 30,093 | 0.80 | 0.75 | **54.7** |
| 9 | Home espresso machines & gear | 4.5 | 10.3 | 14.8 | $126 | 276 | 3,937 | 78,734 | 258,948 | 22,964 | 1.00 | 0.85 | **54.6** |
| 10 | Pellet grills & smokers | 3.0 | 15.0 | 18.0 | $144 | 241 | 3,439 | 68,783 | 412,698 | 20,062 | 0.45 | 0.75 | **52.6** |
| 11 | LED face masks & at-home beauty devices | 3.0 | 20.0 | 23.0 | $92 | 377 | 5,383 | 107,660 | 825,397 | 31,401 | 0.80 | 0.80 | **51.1** |
| 12 | Outdoor pizza ovens | 4.5 | 10.3 | 14.8 | $96 | 360 | 5,148 | 102,960 | 338,624 | 30,030 | 0.80 | 0.70 | **50.7** |
| 13 | Mattresses & sleep | 3.0 | 10.3 | 13.3 | $120 | 290 | 4,137 | 82,747 | 366,843 | 24,134 | 0.80 | 0.90 | **49.9** |
| 14 | Portable power stations | 4.0 | 12.0 | 16.0 | $112 | 310 | 4,422 | 88,435 | 353,741 | 25,794 | 0.65 | 0.70 | **49.9** |
| 15 | 3D printers & maker gear | 4.0 | 12.0 | 16.0 | $80 | 433 | 6,190 | 123,810 | 495,238 | 36,111 | 0.65 | 0.65 | **49.0** |
| 16 | Cricut, heat press & craft machines | 4.0 | 20.0 | 24.0 | $84 | 413 | 5,896 | 117,914 | 707,483 | 34,392 | 0.65 | 0.65 | **48.1** |
| 17 | Robot vacuums & floor care | 3.0 | 10.3 | 13.3 | $93 | 372 | 5,319 | 106,388 | 471,655 | 31,030 | 0.80 | 0.85 | **47.8** |
| 18 | Baby strollers & car seats | 3.0 | 10.0 | 13.0 | $65 | 533 | 7,619 | 152,381 | 660,317 | 44,444 | 0.60 | 0.75 | **47.6** |
| 19 | Espresso grinders | 4.5 | 10.3 | 14.8 | $52 | 669 | 9,561 | 191,212 | 628,874 | 55,770 | 0.80 | 0.65 | **46.0** |
| 20 | Air purifiers | 3.0 | 10.3 | 13.3 | $40 | 869 | 12,412 | 248,240 | 1,100,529 | 72,403 | 0.80 | 0.75 | **38.9** |

## How to read this

- **The binding constraint is qualified traffic.** At the calibrated funnel, 1,000 pageviews produce ~0.35 orders.
- A niche is only attractive if `$/sale CC` is large enough that the required `pv/mo CC` is small (e.g., ≤50k pageviews/month is a serious, multi-year-scale media asset; ≥150k is not realistic for a single new site).
- **Real life sits between `pv/mo CC` and `pv/mo base`**: only campaign ASINs earn the bonus, campaigns have budgets and run out, and high-ticket buyers convert below the 11% Amazon average.
- Confidence = average of category-mapping and price confidence (high=1, medium=0.6, low=0.3). Low-confidence rows must be verified before deciding.
- Category rates: `agent/data/commission_rates_us.json` (US standard link, checked 16 Dec 2026). Creator Connections medians: `creator-connections-2026-11.json` (88,753 campaigns, Oct–Nov 2026). Funnel benchmarks: `benchmarks-2026.json`.

## Data still missing before a final decision

- Real monthly search volumes per keyword (autocomplete count is only a proxy).
- Live SERP competition (who ranks, domain strength).
- Which brands actually run Creator Connections campaigns in each niche right now (needs an approved Associates account + Creator Stars Bronze).
- Actual Amazon category of uncertain ASINs (projectors, e-bikes, power stations, 3D printers, grills, cold plunge, Cricut).
