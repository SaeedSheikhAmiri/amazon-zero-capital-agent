# Niche decision matrix — path to $8,000/week

Generated from the recorded datasets on 2026-12-29 (rerun: `python3 scripts/build_niche_matrix.py`).

- Target: **$8,000/week = $34,667/month**
- Assumptions: 25% of pageviews click an Amazon link; 3.5% of clicks become orders.
- `base` = standard Associates link rate only; `with CC` = base + Creator Connections median bonus for that category (not guaranteed on every sale).
- Scores are a weighted decision aid (weights in `niche-matrix.json`), not a prediction. Confidence flags uncertainty in category mapping / price.

| # | Niche | Base % | CC % | Eff % | $/sale base | $/sale CC | Sales/mo CC | Clicks/mo CC | Pageviews/mo CC | Pageviews/mo base | Conf | Comp | Score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Home theater projectors | 4.0 | 12.0 | 16.0 | $48.00 | $192.00 | 181 | 5,159 | 20,635 | 82,540 | 0.65 | 0.75 | **68.1** |
| 2 | Roof boxes, racks & car cargo | 4.5 | 13.0 | 17.5 | $31.50 | $122.50 | 283 | 8,086 | 32,342 | 125,775 | 1.00 | 0.45 | **67.6** |
| 3 | Cold plunge tubs & home saunas | 4.0 | 15.0 | 19.0 | $100.00 | $475.00 | 73 | 2,085 | 8,341 | 39,619 | 0.65 | 0.55 | **67.0** |
| 4 | Golf launch monitors & home simulators | 3.0 | 15.0 | 18.0 | $27.00 | $162.00 | 214 | 6,114 | 24,456 | 146,737 | 0.80 | 0.65 | **65.2** |
| 5 | Super-automatic espresso machines | 4.5 | 10.3 | 14.8 | $67.50 | $222.00 | 156 | 4,462 | 17,846 | 58,695 | 0.80 | 0.65 | **64.7** |
| 6 | E-bikes & electric scooters | 3.0 | 15.0 | 18.0 | $42.00 | $252.00 | 138 | 3,930 | 15,722 | 94,331 | 0.65 | 0.80 | **64.1** |
| 7 | Home gym strength & cardio machines | 3.0 | 15.0 | 18.0 | $24.00 | $144.00 | 241 | 6,878 | 27,513 | 165,079 | 0.80 | 0.75 | **59.6** |
| 8 | Standing desks & ergonomic office chairs | 3.0 | 13.0 | 16.0 | $18.00 | $96.00 | 361 | 10,317 | 41,270 | 220,106 | 0.80 | 0.75 | **54.7** |
| 9 | Home espresso machines & gear | 4.5 | 10.3 | 14.8 | $38.25 | $125.80 | 276 | 7,873 | 31,494 | 103,579 | 1.00 | 0.85 | **54.6** |
| 10 | Pellet grills & smokers | 3.0 | 15.0 | 18.0 | $24.00 | $144.00 | 241 | 6,878 | 27,513 | 165,079 | 0.45 | 0.75 | **52.6** |
| 11 | LED face masks & at-home beauty devices | 3.0 | 20.0 | 23.0 | $12.00 | $92.00 | 377 | 10,766 | 43,064 | 330,159 | 0.80 | 0.80 | **51.1** |
| 12 | Outdoor pizza ovens | 4.5 | 10.3 | 14.8 | $29.25 | $96.20 | 360 | 10,296 | 41,184 | 135,450 | 0.80 | 0.70 | **50.7** |
| 13 | Mattresses & sleep | 3.0 | 10.3 | 13.3 | $27.00 | $119.70 | 290 | 8,275 | 33,099 | 146,737 | 0.80 | 0.90 | **49.9** |
| 14 | Portable power stations | 4.0 | 12.0 | 16.0 | $28.00 | $112.00 | 310 | 8,844 | 35,374 | 141,497 | 0.65 | 0.70 | **49.9** |
| 15 | 3D printers & maker gear | 4.0 | 12.0 | 16.0 | $20.00 | $80.00 | 433 | 12,381 | 49,524 | 198,095 | 0.65 | 0.65 | **49.0** |
| 16 | Cricut, heat press & craft machines | 4.0 | 20.0 | 24.0 | $14.00 | $84.00 | 413 | 11,791 | 47,166 | 282,993 | 0.65 | 0.65 | **48.1** |
| 17 | Robot vacuums & floor care | 3.0 | 10.3 | 13.3 | $21.00 | $93.10 | 372 | 10,639 | 42,555 | 188,662 | 0.80 | 0.85 | **47.8** |
| 18 | Baby strollers & car seats | 3.0 | 10.0 | 13.0 | $15.00 | $65.00 | 533 | 15,238 | 60,952 | 264,127 | 0.60 | 0.75 | **47.6** |
| 19 | Espresso grinders | 4.5 | 10.3 | 14.8 | $15.75 | $51.80 | 669 | 19,121 | 76,485 | 251,550 | 0.80 | 0.65 | **46.0** |
| 20 | Air purifiers | 3.0 | 10.3 | 13.3 | $9.00 | $39.90 | 869 | 24,824 | 99,296 | 440,212 | 0.80 | 0.75 | **38.9** |

## How to read this

- **Pageviews/mo CC** is the traffic needed at the target if every sale earned the median Creator Connections bonus. That is the optimistic case.
- **Pageviews/mo base** is the traffic needed with standard Associates rates only. That is the floor scenario.
- **Real life sits between the two** (only campaign ASINs earn the bonus; campaigns have budgets and run out).
- **Confidence** = average of category-mapping confidence and price confidence (high=1, medium=0.6, low=0.3). Verify low/medium rows before deciding.
- Category rates are from `agent/data/commission_rates_us.json` (US standard link, checked 16 Dec 2026). Creator Connections medians are from `creator-connections-2026-11.json` (88,753 campaigns, Oct–Nov 2026).

## Data still missing before a final decision

- Real monthly search volumes per keyword (needs a keyword tool or paid API; autocomplete count is only a proxy).
- Live SERP competition (who ranks, how strong their domains are).
- Which brands actually run Creator Connections campaigns in each niche right now (needs an approved Associates account + Creator Stars Bronze).
- Actual Amazon category of uncertain ASINs (projectors, e-bikes, power stations, 3D printers, grills, cold plunge, Cricut).
