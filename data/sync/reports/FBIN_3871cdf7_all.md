# FBIN — Full research pack

> Not investment advice. Local research draft only.

**Templates:** memo, valuation, deep, income, fast
**Generated:** 2026-08-14T18:26:16.247914+00:00



---

# Template: Institutional deep dive (memo) (`memo`)

# FBIN — Planned Research Report

> Not investment advice. Local research draft only.

**Goal:** Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers
**Mode:** deep
**Template:** memo
**Planner:** template

## Plan executed

- **(1) Snapshot, KPIs & capital structure** (`fundamentals`): get_fundamentals
  - Multi-year KPI table, leverage, EV/EBITDA snapshot. Focus: Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers
- **(2) EV/EBITDA priced-in scenarios** (`multiples`): run_ev_ebitda
  - Bear/base/bull EBITDA × multiple → implied equity value
- **(3) DCF cross-check** (`valuation`): run_dcf
  - FCF DCF as second valuation lens vs multiples
- **(4) Peer & factor comps** (`peers`): get_peer_comps
  - Heuristic sector peers: returns, EV/EBITDA, leverage, volatility
- **(5) Earnings & surprise history** (`earnings`): get_earnings
  - EPS estimate vs actual vs 1-day move when available
- **(6a) Street / narrative web** (`web_analysts`): search_web
  - Analyst targets, thesis debates, guidance headlines
- **(6b) Drivers & proxies** (`web_drivers`): search_web
  - Operating KPIs, contracts, refinancing, sector drivers
- **(7a) SEC 10-K intake** (`sec_fetch`): fetch_10k
  - Latest 10-K for business, risks, and MD&A
- **(7b) Recent 10-Q / 8-K headlines** (`recent_filings`): fetch_recent_filings
  - Catalyst calendar inputs — meta only, not full parse
- **(7c) Business overview (Item 1)** (`business`): summarize_item_1
  - Company setup & business model from 10-K Item 1
- **(7d) Risk factors (Item 1A)** (`risks`): summarize_item_1a
  - Falsification inputs from filing risks
- **(7e) MD&A (Item 7)** (`mda`): summarize_item_7
  - Guidance cues and operating commentary
- **(7f) Headwind / tailwind price ranges** (`scenario_ranges`): build_scenario_ranges
  - Medium-term (18–36m) bear/base/bull price bands from catalysts & risks — complements DCF, not a substitute
- **(7g) Altman Z — medium-term bankruptcy risk** (`altman`): run_altman_z
  - Altman Z / Z'' distress screen from balance sheet + market equity; medium-term insolvency risk alongside scenario ranges
- **(8) Quarterly driver correlations** (`drivers`): analyze_drivers
  - Suggestive FCF/revenue/debt vs return correlations (small-n caveats)
- **(9) Thesis memo sections** (`memo`): draft_memo_sections
  - Wall Street forensic memo: exec/thesis, quality of earnings, financial health, valuation assumptions, variant perception, catalysts, falsifiers, limitations

## Fundamentals [S1]
- Company: Fortune Brands Innovations, Inc
- Sector / industry: Industrials / Building Products & Equipment
- Price: 47.865
- 52-week range: $32.34 – $64.84
- Market cap: $5.71B
- Enterprise value: $8.37B
- Shares outstanding: 119.29M
- Beta: 1.389
- Book equity: $2.39B
- Revenue (latest): $4.46B
- EBITDA (latest): $714.60M
- Free cash flow (latest): $366.80M
- Operating income: $621.40M
- Operating margin: 13.9%
- EV / EBITDA: 11.7x
- ROIC: 10.6%
- FCF yield: 6.4%
- Debt / Equity: 1.1675039772251528
- FCF / share: $3.07
- Revenue / share: $37.41

### Capital structure
- Cash: $264.00M
- Short-term debt: —
- Long-term debt: $2.54B
- Total debt (reported, may include leases): $2.79B
- Funded financial debt (bonds/bank): $2.54B
- Lease liabilities (ASC 842 / capital leases): $243.80M
- Net debt (total − cash): $2.52B
- Funded net debt (funded − cash): $2.28B
- Net debt / EBITDA (reported): 3.5x
- Funded net debt / EBITDA: 3.2x
- Working capital: $902.60M
- Total assets: $6.52B
- Total liabilities: $4.13B
- Retained earnings: $3.13B
- Current ratio: 1.8x

### Growth
- Revenue CAGR: -1.9%
- FCF CAGR: 4.6%
- Latest revenue YoY: -3.2%
- Latest FCF YoY: -22.7%

### Market expectations (yfinance, sparse)
- Mean target: $57.15
- Target range: $48.00 – $70.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $4.46B | $478.60M | $111.80M | $366.80M | $714.60M | $2.54B | $264.00M | $2.28B | $298.80M |
| 2024 | $4.61B | $667.80M | $193.30M | $474.50M | $919.60M | $2.17B | $381.10M | $1.79B | $471.90M |
| 2023 | $4.63B | $1.06B | $256.50M | $799.30M | $803.20M | $2.67B | $366.40M | $2.30B | $404.50M |
| 2022 | $4.72B | $566.30M | $246.10M | $320.20M | $977.90M | $2.07B | $642.50M | $1.43B | $686.70M |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/FBIN_memo_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/FBIN_memo_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/FBIN_memo_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/FBIN_memo_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/FBIN_memo_scenario_ranges.png)

### Normalized price vs peers
![Normalized price vs peers](/charts/FBIN_memo_peers_normalized.png)

## DCF valuation (base / bull / bear) [S3]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $47.87
- Base revenue: $4.46B
- Shares: 119.29M
- Net debt (Debt−Cash): $2.52B

- Lease liabilities (not in funded DCF bridge): $243.80M
- Reported net debt (incl. leases): $2.52B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">6.2%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$312.39M</td><td class="num">$-2.62</td><td class="num">-105.5%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">8.2%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$3.28B</td><td class="num">$27.53</td><td class="num">-42.5%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">11.2%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$11.66B</td><td class="num">$97.74</td><td class="num">104.2%</td></tr></tbody></table></div>

**Lease-Adjusted / Enterprise Multiplier Note:** Model equity appears negative despite positive operating cash generation (latest FCF $366.80M) when enterprise value is still burdened by lease capitalization and/or a large debt stack. Treat negative equity DCF as a leverage stress illustration — consider enterprise value and lease-adjusted multiples alongside per-share outputs.

**Valuation Model Anomaly Warning (bear):** model equity value is negative after net debt (-312,387,825) — likely net-debt overhang vs unadjusted FCF path; showing $-2.62/sh as a stress illustration.

**Valuation Model Anomaly Warning (bear):** implied downside -105% is extreme versus spot.

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$10.45</td><td class="num">-78%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$23.99</td><td class="num">-50%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$37.54</td><td class="num">-22%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$12.92</td><td class="num">-73%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$27.53</td><td class="num">-42%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$42.14</td><td class="num">-12%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$15.56</td><td class="num">-67%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$31.30</td><td class="num">-35%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$47.03</td><td class="num">-2%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $388.81M (PV $353.46M)
- Year 2: revenue $5.01B, FCF $412.14M (PV $340.61M)
- Year 3: revenue $5.32B, FCF $436.86M (PV $328.22M)
- Year 4: revenue $5.63B, FCF $463.08M (PV $316.29M)
- Year 5: revenue $5.97B, FCF $490.86M (PV $304.79M)
- Terminal value $6.71B (PV $4.17B)

## Valuation — EV/EBITDA scenarios [S2]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $47.87
- Net debt used: $2.52B
- Operating metric: EBITDA

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$500.22M</td><td class="num">8.8x</td><td class="num">$4.39B</td><td class="num">$1.87B</td><td class="num">$15.68</td></tr>
<tr><td>base</td><td class="num">$714.60M</td><td class="num">11.7x</td><td class="num">$8.37B</td><td class="num">$5.85B</td><td class="num">$49.01</td></tr>
<tr><td>bull</td><td class="num">$857.52M</td><td class="num">14.6x</td><td class="num">$12.56B</td><td class="num">$10.03B</td><td class="num">$84.10</td></tr>
</tbody></table></div>

### Assumption notes
- Base EBITDA seeded from latest reported/TTM figure (714,600,000).
- Base multiple seeded from current EV/EBITDA (11.7x).

## Scenario price ranges (headwinds & tailwinds) [S40]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $47.87
- Sparse Street mean target: $57.15
- Anchor multiple: 11.7x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $714.60M
- Probability-weighted midpoint: **$52.67** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793731 target=57.15385  _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Competitive / pricing pressure** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Margin / cost headwind** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Operational / cyber risk** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Macro / demand slowdown** — Fortune Brands Innovations (NYSE:FBIN) Stock Forecast & Analyst Predictions - Simply Wall St 1 month ago - Summary I downgrade Fortune Brands Innovations stock from buy to hold due _(source: web)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $366.80M (yield 6.4%) _(source: fundamentals)_
- **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Margin expansion / cost takeout** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Capital returns / FCF inflection** — FBIN Stock Price | Analyst Target 48.56 & Hold Consensus Fortune Brands Innovations Inc FBIN.The current market capitalization of FBIN is $6.16B with an average volume in the last  _(source: web)_
- **Multiple re-rating / Street upgrades** — Truist upgrades Fortune Brands to Buy, lifts price target Shares of Fortune Brands Innovations (FBIN) rose about 2% in the premarket trading on Tuesday after Truist Securities upgr _(source: web)_
- **Contract / backlog wins** — FBIN|Fortune Brands Innovations Inc|Price:51.090|Chg%:-0.390 2 weeks ago - Fortune Brands Innovations Inc's fundamentals are relatively stable, and its growth potential is high.Its _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.24 | 0.72x | 7.5x | $7.94 | $11.17 | $14.41 | -77% |
| base | 0.46 | 1.02x | 11.7x | $45.40 | $50.41 | $55.42 | +5% |
| bull | 0.3 | 1.23x | 15.0x | $78.27 | $89.32 | $100.37 | +87% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $7.94 – $14.41 (mid $11.17) · EBITDA $514.51M · multiple 7.5x
- Driver: **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Competitive / pricing pressure** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e
- Driver: **Margin / cost headwind** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e
- Driver: **Operational / cyber risk** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $45.40 – $55.42 (mid $50.41) · EBITDA $728.89M · multiple 11.7x
- Driver: **Positive free cash flow** — FCF $366.80M (yield 6.4%)
- Driver: **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $78.27 – $100.37 (mid $89.32) · EBITDA $878.96M · multiple 15.0x
- Driver: **Positive free cash flow** — FCF $366.80M (yield 6.4%)
- Driver: **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Margin expansion / cost takeout** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e
- Driver: **Capital returns / FCF inflection** — FBIN Stock Price | Analyst Target 48.56 & Hold Consensus Fortune Brands Innovations Inc FBIN.The current market capitalization of FBIN is $6.16B with an average

### Method notes

- Item 1A risks weighted toward headwinds.
- Peer EV/EBITDA band 10.0x–10.0x (median 10.0x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S41]

**Ticker:** FBIN
**Primary model:** `classic`
**Z-score:** **2.62** — Grey zone

### Medium-term read (18–36 months)

Elevated distress risk over a medium-term window — neither clearly safe nor clearly bankrupt. Stress cash, refinancing, and earnings durability.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 2.62 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 3.62 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $6.52B |
| Total liabilities | $4.13B |
| Working capital | $902.6M |
| Current assets | $1.97B |
| Current liabilities | $1.07B |
| Retained earnings | $3.13B |
| EBIT / operating income | $520.2M |
| Sales / revenue | $4.46B |
| Market value of equity | $5.71B |
| Book equity | $2.39B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.138 |
| X2 | Retained earnings / Total assets | 0.481 |
| X3 | EBIT / Total assets | 0.080 |
| X4 | Market equity / Total liabilities | 1.382 |
| X4b | Book equity / Total liabilities (Z'') | 0.578 |
| X5 | Sales / Total assets | 0.684 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Primary screen uses classic public Altman Z (manufacturing-oriented sample)._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Peer & factor comps

- Sector / industry: Industrials / Building Products & Equipment
- Peers: —

| Ticker | Mkt cap | EV/EBITDA | ND/EBITDA | Beta | 1y | 5y | Vol |
|---|---:|---:|---:|---:|---:|---:|---:|
| FBIN | $5.7B | 10.0x | 3.1x | 1.39 | -17.0% | -41.4% | 38.0% |

- No industry peer map match; comps limited to the subject ticker.

_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._

## Earnings, guidance & revision catalysts

- Next earnings (calendar): 2026-08-04

| Date | EPS est | EPS actual | Surprise | 1-day move |
|---|---:|---:|---:|---:|
| 2026-11-12 | 0.74 | — | — | — |
| 2026-08-04 | 0.82 | 1.35 | 0.53 | -0.8% |
| 2026-05-07 | 0.53 | 0.53 | 0.00 | -2.8% |
| 2026-02-12 | 1.00 | 0.86 | -0.14 | -17.6% |
| 2025-10-30 | 1.11 | 1.09 | -0.02 | 4.1% |
| 2025-07-31 | 0.97 | 1.00 | 0.03 | 2.4% |
| 2025-05-06 | 0.66 | 0.66 | 0.00 | -8.8% |
| 2025-02-06 | 1.05 | 0.98 | -0.07 | -1.4% |
| 2024-11-06 | 1.14 | 1.16 | 0.02 | -6.1% |
| 2024-07-25 | 1.12 | 1.16 | 0.04 | 9.1% |
| 2024-04-30 | 0.75 | 0.83 | 0.08 | -2.7% |
| 2024-01-30 | 0.93 | 0.95 | 0.02 | -4.0% |

_EPS surprise vs 1-day move Pearson r=0.278 (n=11, p≈0.385); treat as suggestive only._

_Guidance vs Street and adjusted EBITDA are often missing from free feeds; use web/SEC sections for narrative guidance._

## Recent SEC filings (10-Q / 8-K)

| Date | Form | Description |
|---|---|---|
| 2026-08-05 | 10-Q | [10-Q](https://www.sec.gov/Archives/edgar/data/1519751/000119312526335205/fbin-20260627.htm) |
| 2026-08-04 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526332793/fbin-20260804.htm) |
| 2026-07-30 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526326086/fbin-20260724.htm) |
| 2026-06-29 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526286962/fbin-20260628.htm) |
| 2026-05-07 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526212065/fbin-20260505.htm) |
| 2026-05-07 | 10-Q | [10-Q](https://www.sec.gov/Archives/edgar/data/1519751/000119312526211916/fbin-20260328.htm) |
| 2026-05-07 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526211899/fbin-20260507.htm) |
| 2026-03-16 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526108647/d96678d8k.htm) |
| 2026-03-16 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526108635/d64013d8k.htm) |
| 2026-02-23 | 10-K | [10-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526063960/fbin-20251227.htm) |
| 2026-02-12 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526048775/fbin-20260211.htm) |
| 2026-01-20 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1519751/000119312526016048/fbin-20260116.htm) |

_Headlines/meta only — documents not fully parsed in this pass._

## Key driver analysis (quarterly)

Pearson / Spearman correlations of quarterly stock returns with fundamentals.

| Driver | Pearson r | p | n | Spearman ρ | p |
|---|---:|---:|---:|---:|---:|
| Revenue growth (YoY) | — | — | 1 | — | — |
| Free cash flow | 0.582 | 0.215 | 5 | 0.700 | 0.090 |
| FCF margin | 0.570 | 0.230 | 5 | 0.700 | 0.090 |
| Operating cash flow | 0.570 | 0.230 | 5 | 0.600 | 0.194 |
| Long-term debt level | -0.650 | 0.139 | 5 | -0.600 | 0.194 |
| EBITDA | -0.668 | 0.120 | 5 | -0.300 | 0.586 |
| Capex (abs) | -0.087 | 0.879 | 5 | 0.100 | 0.862 |

### Regime check (FCF)

- later: r=0.582 (n=5, p≈0.215)

- Correlations describe association, not causation.
- Small samples (especially regime splits) are directional only.
- Regime split at 2023-12-31 (sample midpoint); directional only.

## Executive Summary & Investment Thesis

Fortune Brands Innovations, Inc (FBIN) trades near $47.87 with market cap $5.71B and EV $8.37B. Reported net debt is $2.52B (ND/EBITDA 3.53x); funded net debt is $2.28B (funded ND/EBITDA 3.19x). Latest revenue $4.46B, EBITDA $714.60M, FCF $366.80M; operating margin 13.9%.

**Goal focus:** Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers.

- **Bull:** cash generation and strategic optionality re-rate equity as funded leverage falls and mix improves.
- **Bear:** lease and funded debt overhang + execution risk dominate; FCF fails to fund reinvestment and refinancing.
- **12–18m focus:** funded vs lease leverage trajectory, FCF durability, and whether sparse street targets already price execution risk.

EV/EBITDA implied prices — bear $15.68 / base $49.01 / bull $84.10.

## Financial Health & Quality of Earnings

- Revenue $4.46B; Rev YoY -3.2%; Rev CAGR -1.9%.
- Margins: operating 13.9%; FCF $366.80M (FCF YoY -22.7%); FCF yield 6.4%; ROIC 10.6%.
- Net income vs FCF (newest first):
  - 2025-12-31: NI $298.80M vs FCF $366.80M
  - 2024-12-31: NI $471.90M vs FCF $474.50M
  - 2023-12-31: NI $404.50M vs FCF $799.30M
  - 2022-12-31: NI $686.70M vs FCF $320.20M
- Capital structure: total debt $2.79B, funded debt $2.54B, lease liabilities $243.80M, cash $264.00M, reported net debt $2.52B (ND/EBITDA 3.53x), funded net debt $2.28B (funded ND/EBITDA 3.19x), D/E 1.1675039772251528, book equity $2.39B.
- Liquidity / WC: working capital $902.60M, current ratio 1.8422918999626727.
- Interest coverage (EBIT / interest): interest expense not systematically in free pack — mark unavailable.
- Altman Z: 2.6160845302443407 (grey; model=classic). Elevated distress risk over a medium-term window — neither clearly safe nor clearly bankrupt. Stress cash, refinancing, and earnings durability.

## Valuation Analysis (DCF & EV/EBITDA Sensitivity)

- DCF framing: spot $47.87, base revenue $4.46B, shares 119293417.0, net debt $2.52B (basis=reported).
- **Lease-Adjusted / Enterprise Multiplier Note:** Model equity appears negative despite positive operating cash generation (latest FCF $366.80M) when enterprise value is still burdened by lease capitalization and/or a large debt stack. Treat negative equity DCF as a leverage stress illustration — consider enterprise value and lease-adjusted multiples alongside per-share outputs.
- DCF bear: revenue growth -3.2%, FCF margin 6.2%, WACC 12.0%, terminal g 1.5% → share $-2.62.
- DCF base: revenue growth 6.0%, FCF margin 8.2%, WACC 10.0%, terminal g 2.5% → share $27.53.
- DCF bull: revenue growth 15.0%, FCF margin 11.2%, WACC 9.0%, terminal g 3.0% → share $97.74.
- EV/EBITDA bear: EBITDA $500.22M × 8.78606293870697 → equity $1.87B, share $15.68.
- EV/EBITDA base: EBITDA $714.60M × 11.714750584942625 → equity $5.85B, share $49.01.
- EV/EBITDA bull: EBITDA $857.52M × 14.64343823117828 → equity $10.03B, share $84.10.
- Peer multiples (heuristic set n/a): FBIN EV/EBITDA=10.018382920057444.

## SEC Qualitative Analysis (Items 1, 1A, & 7)

### Item 1 — Business

- Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our business, operations, financial performance or  financial condition, in addition to statements regarding our expectations for the markets in which we operate, general business strategies, expected impacts from recently-announced organizational and leadership changes, the market potential of our brands, trends in the housing market, the potential impact of costs, including material and labor costs, the potential impact of inflation, expected capital spending, expected pension contributions, the expected effects of acquisitions, dispositions  and other strategic transactions including the expected benefits and costs of the spin-off of MasterBrand, Inc.
- Although we believe that these statements are based on reasonable assumptions, they are subject to numerous factors, risks and uncertainties that could cause actual outcomes and results to be materially different from those indicated in such statements, including but not limited to: (i) our reliance on the North American and Chinese home improvement, repair and remodel and new home construction activity levels, (ii) the housing market,  downward changes in the general economy, unfavorable interest rates or other business conditions, (iii) the competitive nature of consumer and trade brand businesses, (iv) our ability to execute on our strategic plans and the effectiveness of our strategies in the face of business competition, (v) our reliance on key customers and suppliers, including wholesale distributors and dealers and retailers, (vi) risks relating to rapidly evolving technological change, (vii) risks associated with our  ability to improve organizational productivity and global supply chain efficiency and flexibility, (viii) risks associated with global commodity and energy availability and price volatility, as well as the possibility of sustained inflation, (ix) delays or outages in our information technology systems or computer networks or breaches of our information technology systems or other cybersecurity incidents, (x) risks associated with doing business globally, including changes in trade-related  tariffs (including recent U.S.
- tariffs announced or imposed on China, Canada, Mexico and other countries and any reciprocal actions taken by such countries) and risks with uncertain trade environments, (xi) risks associated with the disruption of operations, including as a result of severe weather events, (xii) our inability to obtain raw materials and finished goods in a timely and cost-effective manner, (xiii) risks associated with strategic acquisitions, divestitures and joint ventures,  including difficulties integrating acquired companies and the inability to achieve the expected financial results and benefits of transactions, (xiv) impairments in the carrying value of goodwill or other acquired intangible assets, (xv) risks of increases in our defined benefit-related costs and funding requirements, (xvi) our ability to attract and retain qualified personnel and other labor constraints, (xvii) the effect of climate change and the impact of related changes in government  regulations and consumer preferences, (xviii) risks associated with environmental, social and governance matters, (xix) potential liabilities and costs from claims and litigation, (xx) changes in government and industry regulatory standards, (xxi) future tax law changes or the interpretation of existing tax laws, and (xxii) our ability to secure and protect our intellectual property rights, as well as those listed in the section below entitled “Risk Factors.” We undertake no obligation to, and  expressly disclaim any such obligation to, update, amend, clarify or revise any forward-looking statements to reflect changed assumptions, the occurrence of anticipated or unanticipated events, new information or changes to future results over time or otherwise, except as required by law.

### Item 1A — Risk Factors

- Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the applicable laws and regulations currently in effect, is not expected to have, a material effect on our capital expenditures, results of operations or competitive position.
- However, laws and regulations may be changed, accelerated or adopted in a manner that could impose significant operational restrictions and compliance requirements upon us and  that could negatively impact our operating results and financial condition.
- There are inherent risks and uncertainties associated with our business that could adversely affect our business, financial condition or operating results.

### Item 7 — MD&A

- and Analysis of Financial Condition and Results of Operations.
- Introduction  This Management’s Discussion and Analysis of Financial Condition and Results of Operations (“MD&A”) is a supplement to the accompanying consolidated financial statements and provides additional information on our business, recent developments, financial condition, liquidity and capital resources, cash flows and results of operations.
- • Overview: This section provides a general description of our business and a discussion of management’s general outlook regarding market demand, our competitive position and product innovation, as well as additional recent developments we believe are important to understanding our results of operations and financial condition or in understanding anticipated future trends.

## Catalyst Calendar & Falsification Framework

- Next earnings window (calendar): 2026-08-04
- Peer tape to watch: n/a
- Monitor: FCF vs funded net debt, lease liabilities, reported ND/EBITDA, refinancing headlines, material 8-K strategy updates, and margin / WC trends next print.
- Recent filing: 10-Q on 2026-08-05 — 10-Q
- Recent filing: 8-K on 2026-08-04 — 8-K
- Recent filing: 8-K on 2026-07-30 — 8-K
- Recent filing: 8-K on 2026-06-29 — 8-K
- Recent filing: 8-K on 2026-05-07 — 8-K

### Falsification triggers

- Funded leverage re-rises without offsetting EBITDA / FCF growth.
- Underlying FCF trends below levels needed to service funded debt and required capex.
- Strategic thesis KPIs (from filings/web) stall for consecutive reporting periods.
- Distressed refinancing, covenant stress, or major customer/contract loss headlines.

### Source quality & limitations

- Quantitative data from yfinance; qualitative from SEC + public web.
- Lease vs funded split depends on statement line availability; treat missing lease lines as incomplete.
- Peer sets are heuristic. This is a local research draft only — not investment advice.

## Early proxy tracker

| Proxy | Why it matters | Current signal | Source |
| --- | --- | --- | --- |
| Guidance / outlook | Forward cash/earnings path | FBIN Stock Price Target / Fortune Brands Innovations Analyst... Sign Up. Fortune Brands Innovations - FBIN Stock Price Target and Predictions.Consensus Price Target: $54.62. Foreca | FBIN Stock Price Target / Fortune Brands Innovations Analyst... |
| Leverage / leases / refinancing | Balance-sheet repair | Fortune Brands Innovations, Inc. (FBIN) Q1 2026 Earnings Call Transcript Greetings, and welcome to the Fortune Brands Innovations First Quarter 2026 Earnings Conference Call. [Oper | Fortune Brands Innovations, Inc. (FBIN) Q1 2026 Earnings Call Transcript |
| Margin / EBITDA | Mix and operating leverage | Fortune Brands Delivers First Quarter Sales and Margin Results Reflecting Strong Execution; Reaffirms Full Year Guidance / Fortune Brands Innovations, Inc. Company reaffirms initia | Fortune Brands Delivers First Quarter Sales and Margin Results Reflecting Strong Execution; Reaffirms Full Year Guidance / Fortune Brands Innovations, Inc. |

_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._

## Catalyst calendar

| Window | Catalyst | Notes |
|---|---|---|
| 2026-08-04 | Earnings | Next report date from yfinance calendar |
| 2026-08-05 | 10-Q | 10-Q |
| 2026-08-04 | 8-K | 8-K |
| 2026-07-30 | 8-K | 8-K |
| 2026-06-29 | 8-K | 8-K |
| 2026-05-07 | 8-K | 8-K |
| 2026-05-07 | 10-Q | 10-Q |
| 2026-05-07 | 8-K | 8-K |
| 2026-03-16 | 8-K | 8-K |
| 2026-03-16 | 8-K | 8-K |
| 2026-02-23 | 10-K | 10-K |
| 2026-02-12 | 8-K | 8-K |
| 2026-01-20 | 8-K | 8-K |
| Jul 31, 2026 | Web event | Fortune Brands Innovations: Market Conditions Worsen, Use More Caution (Downgrade) | Seeking Alpha |
| May 15, 2026 | Web event | Why Fortune Brands Innovations Stock Is Sliding Now - TipRanks.com |
| July 6, 2026 | Web event | Fortune Brands Innovations, Inc. (FBIN) Analyst Ratings, Estimates & Forecasts - Yahoo Finance |
| July 4, 2026 | Web event | Fortune Brands Innovations (FBIN) | Trefis | Trefis |
| September 7, 2021 | Web event | Investor Presentation - Fortune Brands Innovations |
| June 12, 2026 | Web event | Fortune Brands Innovations (FBIN) Stock Price & Overview |
| June 18, 2026 | Web event | Fortune Brands Innovations, Inc. (FBIN) Stock Analysis & Valuation | Delvantic |
| May 7, 2026 | Web event | FBIN - Fortune Brands Innovations Inc Stock Price and Quote |

## Web research — web_analysts

- Queries: Fortune Brands Innovations, Inc (FBIN) stock analyst price target OR consensus, Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street, Fortune Brands Innovations, Inc (FBIN) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers analyst view, Fortune Brands Innovations, Inc (FBIN) guidance OR investor day OR catalyst
- Unique hits: 20
- Pages fetched: 3/3

### Web synthesis — web_analysts
- [HIT] FBIN Stock Price | Analyst Target 48.56 & Hold Consensus | www.etoro.com | https://www.etoro.com/markets/fbin Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro.
- Get insights into market trends and stock performance.
- [HIT] FBIN Stock Price Target | Fortune Brands Innovations Analyst...

### Sources found
- [FBIN Stock Price | Analyst Target 48.56 & Hold Consensus](https://www.etoro.com/markets/fbin)
  - Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro. Get insights into market trends and stock performance.
- [FBIN Stock Price Target | Fortune Brands Innovations Analyst...](https://www.pricetargets.com/NYSE/FBIN/)
  - Sign Up. Fortune Brands Innovations - FBIN Stock Price Target and Predictions.Consensus Price Target: $54.62. Forecasted Upside: 10.66%. Number of Analysts: 16.
- [FBIN Stock Forecast: Analyst Ratings, Predictions & Price Target 2026](https://public.com/stocks/fbin/forecast-price-target)
  - FBIN • Forecast. Stocks. Fortune Brands Innovations Inc.Get the latest FBIN stock forecast, including analyst ratings and price predictions, with real-time A…
- [Fortune Brands Innovations, Inc.: Target Price Consensus and...](https://www.marketscreener.com/quote/stock/FORTUNE-BRANDS-INNOVATION-9016938/consensus/)
  - Consensus Fortune Brands Innovations, Inc. Stocks. FBIN. US34964C1062.Evolution of the Target Price: Fortune Brands Innovations, Inc.
- [Analysts Offer Insights on Industrial Goods Companies: Now (DNOW) and Fortune Brands Innovations (FBIN)](https://www.theglobeandmail.com/investing/markets/stocks/DNOW/pressreleases/3778519/analysts-offer-insights-on-industrial-goods-companies-now-dnow-and-fortune-brands-innovations-fbin/)
  - According to TipRanks.com, Dankert is a 5-star analyst with an average return of 16.4% and a 74.1% success rate. Dankert covers the Industrial Goods sector, …
- [Analysts' Opinions Are Mixed on These Industrial Goods Stocks: Delta Air Lines (DAL), Fortune Brands Innovations (FBIN) and Eaton (ETN)](https://www.theglobeandmail.com/investing/markets/stocks/ETN-N/pressreleases/3275014/analysts-opinions-are-mixed-on-these-industrial-goods-stocks-delta-air-lines-dal-fortune-brands-innovations-fbin-and-eaton-etn/)
  - Analysts have been eager to weigh in on the Industrial Goods sector with new ratings on Delta Air Lines , Fortune Brands Innovations and Eaton . TipRanks Wel…
- [Fortune Brands Innovations (FBIN) Q1 earnings: Taking a look at key metrics versus estimates](https://www.msn.com/en-us/money/topstocks/fortune-brands-innovations-fbin-q1-earnings-taking-a-look-at-key-metrics-versus-estimates/ar-AA22Eqco)
  - For the quarter ended March 2026, Fortune Brands Innovations (FBIN) reported revenue of $1.01 billion, down 2.1% over the same period last year. EPS came in …
- [Truist upgrades Fortune Brands to Buy, lifts price target](https://seekingalpha.com/news/4608425-truist-upgrades-fortune-brands-to-buy-lifts-price-target)
  - Shares of Fortune Brands Innovations (FBIN) rose about 2% in the premarket trading on Tuesday after Truist Securities upgraded the stock to Buy from Hold and…
- [Fortune Brands Innovations: Market Conditions Worsen, Use More Caution (Downgrade) | Seeking Alpha](https://seekingalpha.com/article/4928906-fortune-brands-innovations-as-market-conditions-worsen-more-caution-is-warranted-downgrade)
  - 2 weeks ago - Jul 31, 2026, 4:17 PM ETFortune Brands Innovations, Inc. (FBIN) Stock1 Comment ... Fortune Brands Innovations is downgraded from 'buy' to 'hold…
- [Fortune Brands Innovations (FBIN) Analyst Ratings](https://stockanalysis.com/stocks/fbin/ratings/)
  - Current and historical analyst ratings for FBIN (FBIN) stock. See upgrades, downgrades, price targets and more from professional stock analysts.
- [Why Fortune Brands Innovations Stock Is Sliding Now - TipRanks.com](https://www.tipranks.com/news/catalyst/why-fortune-brands-innovations-stock-is-sliding-now-2)
  - May 15, 2026 - Adding to the negative sentiment, JPMorgan cut its price target on Fortune Brands to $39 while maintaining a Neutral rating. This downgrade, a…
- [Fortune Brands Innovations (NYSE:FBIN) Stock Forecast & Analyst Predictions - Simply Wall St](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/future)
  - 1 month ago - Summary I downgrade Fortune Brands Innovations stock from buy to hold due to poor 4Q24 performance and uncertain US macro outlook impacting nea…

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) guidance OR investor day OR catalyst: No results found.

## Web research — web_drivers

- Queries: Fortune Brands Innovations, Inc (FBIN) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers, Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers, Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position, Fortune Brands Innovations, Inc (FBIN) backlog OR contract OR refinancing OR leverage
- Unique hits: 16
- Pages fetched: 3/3

### Web synthesis — web_drivers
- [HIT] FBIN|Fortune Brands Innovations Inc|Price:51.090|Chg%:-0.390 | www.tradingkey.com | https://www.tradingkey.com/markets/stocks/fbin/stock-analysis 2 weeks ago - Fortune Brands Innovations Inc's fundamentals are relatively stable, and its growth potential is high.Its valuation is considered fairly valued, ranking 39 out of 54 in the Homebuilding & Construction Supplies industry.Institutional ownership is very high.Over the past month, multiple analysts have rated it as Hold, with the highest price target at 53.33.In the medium term, the stock price is expected to trend up.The company has shown weak stock market performance over the past month, in line with its weak fundamentals and technicals.The stock price is trading sideways between the support and resistance levels, making it suitable for range-bound swing trading.
- With a 1.45 beta and direct exposure to housing and DIY via Moen, Master Lock, and Therma-Tru, this name absorbs more of any risk-off impulse than the market-neutral score suggests, and higher-for-longer rates directly pressure the housing turnover thesis that underwrites the brands.
- (FBIN) Analyst Ratings, Estimates & Forecasts - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/FBIN/analysis/ July 6, 2026 - See Fortune Brands Innovations, Inc.

### Sources found
- [FBIN|Fortune Brands Innovations Inc|Price:51.090|Chg%:-0.390](https://www.tradingkey.com/markets/stocks/fbin/stock-analysis)
  - 2 weeks ago - Fortune Brands Innovations Inc's fundamentals are relatively stable, and its growth potential is high.Its valuation is considered fairly valued…
- [Fortune Brands Innovations, Inc. (FBIN) Stock Analysis & Valuation | Delvantic](https://delvantic.com/stocks/companies/?t=FBIN)
  - June 18, 2026 - FBIN sits in an awkward sentiment pocket. The macro tape is technically neutral but tilting defensive: VIX elevated, 10y at 4.49%, and the S&…
- [Fortune Brands Innovations, Inc. (FBIN) Analyst Ratings, Estimates & Forecasts - Yahoo Finance](https://finance.yahoo.com/quote/FBIN/analysis/)
  - July 6, 2026 - See Fortune Brands Innovations, Inc. (FBIN) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- [FBIN - Fortune Brands Innovations Inc Stock Price and Quote](https://finviz.com/stock?t=FBIN)
  - May 7, 2026 - FBIN - Fortune Brands Innovations Inc - Stock screener for investors and traders, financial visualizations.
- [Fortune Brands Innovations, Inc. (FBIN) Q1 2026 Earnings Call Transcript](https://seekingalpha.com/article/4901072-fortune-brands-innovations-inc-fbin-q1-2026-earnings-call-transcript)
  - Greetings, and welcome to the Fortune Brands Innovations First Quarter 2026 Earnings Conference Call. [Operator Instructions] Please note that this conferenc…
- [Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript](https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript)
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Confer…
- [Fortune Brands Innovations (FBIN) | Trefis | Trefis](https://www.trefis.com/data/companies/fbin)
  - July 4, 2026 - Supply Chain and Cost Pressures: The company faces ongoing risks related to its global supply chain, including potential disruptions, increase…
- [Fortune Brands Innovations (FBIN) Q2 2026 Earnings Call Transcript | The Motley Fool](https://www.fool.com/earnings/call-transcripts/2026/08/11/fortune-brands-innovations-fbin-q2-2026-earnings-call-transcript/)
  - 3 days ago - Commodity Inflation -- $90 million estimated for the full year 2026, a $10 million increase from prior estimates driven by oil, derivatives, and…
- [FBIN Stock Forecast 2026 - Fortune Brands Price Targets & Predictions](https://tickernerd.com/stock/fbin-forecast/)
  - Fortune Brands Innovations' Hold rating reflects mixed signals: growth potential in digital and Water Innovations countered by demand and margin challenges, …
- [Fortune Brands Innovations, Inc. Q2 2026 Earnings Call Summary](https://finance.yahoo.com/markets/stocks/articles/fortune-brands-innovations-inc-q2-123000008.html)
  - 1 week ago - Input cost inflation is accelerating in oil derivatives and freight, with management increasing the full-year commodity headwind estimate to $90…
- [Fortune Brands Innovations: Business Model, SWOT... - PitchGrade](https://pitchgrade.com/companies/fortune-brands-innovations)
  - Fortune Brands Innovations, Inc. competes against Honeywell (HON), Caterpillar (CAT), 3M (MMM), Boeing (BA), General Electric (GE) and others in the Building…
- [Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance](https://finance.yahoo.com/quote/FBIN/)
  - Fortune Brands Innovations, Inc. provides home, security, and digital products for residential home repair, remodeling, new construction, and security applic…

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S28]
- Filing: 10-K dated 2026-02-23 for —
- Accession: 0001193125-26-063960
- Local extraction: succeeded (Item 1: 72,065 chars; Item 1A: 47,867 chars; Item 7: 50,000 chars)

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** FBIN fundamentals (yfinance)
  - Fortune Brands Innovations, Inc: price=47.865, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.064238…
- **[S2]** FBIN EV/EBITDA valuation (multiples)
  - Base implied price=49.01075780233539, multiple=11.714750584942625
- **[S3]** FBIN DCF valuation (dcf)
  - Base share price=27.529413012213194, bull=97.74179960396606, bear=-2.6186509944146104
- **[S4]** FBIN peer comps (peers)
  - Peers: ; rows=1
- **[S5]** FBIN earnings history (earnings)
  - rows=12; next=2026-08-04
- **[S6]** FBIN Stock Price | Analyst Target 48.56 & Hold Consensus (web) — https://www.etoro.com/markets/fbin
  - Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro. Get insights into market trends and stock performance.
- **[S7]** FBIN Stock Price Target | Fortune Brands Innovations Analyst... (web) — https://www.pricetargets.com/NYSE/FBIN/
  - Sign Up. Fortune Brands Innovations - FBIN Stock Price Target and Predictions.Consensus Price Target: $54.62. Forecasted Upside: 10.66%. Number of Analysts: 16.
- **[S8]** FBIN Stock Forecast: Analyst Ratings, Predictions & Price Target 2026 (web) — https://public.com/stocks/fbin/forecast-price-target
  - FBIN • Forecast. Stocks. Fortune Brands Innovations Inc.Get the latest FBIN stock forecast, including analyst ratings and price predictions, with real-time AI-powered fundamenta…
- **[S9]** Fortune Brands Innovations, Inc.: Target Price Consensus and... (web) — https://www.marketscreener.com/quote/stock/FORTUNE-BRANDS-INNOVATION-9016938/consensus/
  - Consensus Fortune Brands Innovations, Inc. Stocks. FBIN. US34964C1062.Evolution of the Target Price: Fortune Brands Innovations, Inc.
- **[S10]** Analysts Offer Insights on Industrial Goods Companies: Now (DNOW) and Fortune Brands Innovations (FBIN) (web) — https://www.theglobeandmail.com/investing/markets/stocks/DNOW/pressreleases/3778519/analysts-offer-insights-on-industrial-goods-companies-now-dnow-and-fortune-brands-innovations-fbin/
  - According to TipRanks.com, Dankert is a 5-star analyst with an average return of 16.4% and a 74.1% success rate. Dankert covers the Industrial Goods sector, focusing on stocks s…
- **[S11]** Analysts' Opinions Are Mixed on These Industrial Goods Stocks: Delta Air Lines (DAL), Fortune Brands Innovations (FBIN) and Eaton (ETN) (web) — https://www.theglobeandmail.com/investing/markets/stocks/ETN-N/pressreleases/3275014/analysts-opinions-are-mixed-on-these-industrial-goods-stocks-delta-air-lines-dal-fortune-brands-innovations-fbin-and-eaton-etn/
  - Analysts have been eager to weigh in on the Industrial Goods sector with new ratings on Delta Air Lines , Fortune Brands Innovations and Eaton . TipRanks Welcomes a New ETF - NY
- **[S12]** Fortune Brands Innovations (FBIN) Q1 earnings: Taking a look at key metrics versus estimates (web) — https://www.msn.com/en-us/money/topstocks/fortune-brands-innovations-fbin-q1-earnings-taking-a-look-at-key-metrics-versus-estimates/ar-AA22Eqco
  - For the quarter ended March 2026, Fortune Brands Innovations (FBIN) reported revenue of $1.01 billion, down 2.1% over the same period last year. EPS came in at $0.53, compared t…
- **[S13]** Truist upgrades Fortune Brands to Buy, lifts price target (web) — https://seekingalpha.com/news/4608425-truist-upgrades-fortune-brands-to-buy-lifts-price-target
  - Shares of Fortune Brands Innovations (FBIN) rose about 2% in the premarket trading on Tuesday after Truist Securities upgraded the stock to Buy from Hold and raised its price ta…
- **[S14]** FBIN Stock Price | Analyst Target 53.14 & Hold Consensus (web_page) — https://www.etoro.com/markets/fbin
  - FBIN Stock Price | Analyst Target 53.14 & Hold Consensus Fortune Brands Innovations Inc FBIN ‎$‎47.76 -0.67 (-1.38%) (1D) • Delayed prices by NASDAQ • in USD Analyst Forecast Co…
- **[S15]** FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings (web_page) — https://www.pricetargets.com/NYSE/FBIN/
  - FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings Skip to main content Fortune Brands Innovations - FBIN Stock Price Target and Predictions Target and Analyst…
- **[S16]** FBIN Stock Forecast: Analyst Ratings, Predictions & Price Target 2026 (web_page) — https://public.com/stocks/fbin/forecast-price-target
  - FBIN Stock Forecast: Analyst Ratings, Predictions & Price Target 2026 Skip to main About FBIN Options chain Market cap P/E ratio Forecast Earnings News Pre-market After-hours FB…
- **[S17]** FBIN|Fortune Brands Innovations Inc|Price:51.090|Chg%:-0.390 (web) — https://www.tradingkey.com/markets/stocks/fbin/stock-analysis
  - 2 weeks ago - Fortune Brands Innovations Inc's fundamentals are relatively stable, and its growth potential is high.Its valuation is considered fairly valued, ranking 39 out of …
- **[S18]** Fortune Brands Innovations, Inc. (FBIN) Stock Analysis & Valuation | Delvantic (web) — https://delvantic.com/stocks/companies/?t=FBIN
  - June 18, 2026 - FBIN sits in an awkward sentiment pocket. The macro tape is technically neutral but tilting defensive: VIX elevated, 10y at 4.49%, and the S&P backing off highs.…
- **[S19]** Fortune Brands Innovations, Inc. (FBIN) Analyst Ratings, Estimates & Forecasts - Yahoo Finance (web) — https://finance.yahoo.com/quote/FBIN/analysis/
  - July 6, 2026 - See Fortune Brands Innovations, Inc. (FBIN) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- **[S20]** FBIN - Fortune Brands Innovations Inc Stock Price and Quote (web) — https://finviz.com/stock?t=FBIN
  - May 7, 2026 - FBIN - Fortune Brands Innovations Inc - Stock screener for investors and traders, financial visualizations.
- **[S21]** Fortune Brands Innovations, Inc. (FBIN) Q1 2026 Earnings Call Transcript (web) — https://seekingalpha.com/article/4901072-fortune-brands-innovations-inc-fbin-q1-2026-earnings-call-transcript
  - Greetings, and welcome to the Fortune Brands Innovations First Quarter 2026 Earnings Conference Call. [Operator Instructions] Please note that this conference is being recorded.…
- **[S22]** Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript (web) — https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Conference Call. [Operator…
- **[S23]** Fortune Brands Innovations (FBIN) | Trefis | Trefis (web) — https://www.trefis.com/data/companies/fbin
  - July 4, 2026 - Supply Chain and Cost Pressures: The company faces ongoing risks related to its global supply chain, including potential disruptions, increased manufacturing cost…
- **[S24]** Fortune Brands Innovations (FBIN) Q2 2026 Earnings Call Transcript | The Motley Fool (web) — https://www.fool.com/earnings/call-transcripts/2026/08/11/fortune-brands-innovations-fbin-q2-2026-earnings-call-transcript/
  - 3 days ago - Commodity Inflation -- $90 million estimated for the full year 2026, a $10 million increase from prior estimates driven by oil, derivatives, and freight costs. Repa…
- **[S25]** Stock Score & Comprehensive Stock Analysis  of Fortune Brands Innovations Inc (FBIN) - Tradingkey (web_page) — https://www.tradingkey.com/markets/stocks/fbin/stock-analysis
  - Stock Score & Comprehensive Stock Analysis  of Fortune Brands Innovations Inc (FBIN) - Tradingkey Markets / Stocks / Cyclical Consumer Products / Homebuilding & Construction Sup…
- **[S26]** Fortune Brands Innovations, Inc. (FBIN) Stock Analysis & Valuation | Delvantic (web_page) — https://delvantic.com/stocks/companies/?t=FBIN
  - Fortune Brands Innovations, Inc. (FBIN) Stock Analysis & Valuation | Delvantic Skip to main content Homepage Run Report Full 18-step deep-dive · ~20–30 min · a member feature. R…
- **[S27]** Fortune Brands Innovations, Inc. (FBIN) Analyst Ratings, Estimates & Forecasts - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/FBIN/analysis/
  - Fortune Brands Innovations, Inc. (FBIN) Analyst Ratings, Estimates & Forecasts - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right c…
- **[S28]** FBIN 10-K (sec)
  - Item 1 chars=72065, Item 1A chars=47867, Item 7 chars=50000, ok=True, source=edgartools
- **[S29]** FBIN 10-Q 2026-08-05 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526335205/fbin-20260627.htm
  - 10-Q
- **[S30]** FBIN 8-K 2026-08-04 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526332793/fbin-20260804.htm
  - 8-K
- **[S31]** FBIN 8-K 2026-07-30 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526326086/fbin-20260724.htm
  - 8-K
- **[S32]** FBIN 8-K 2026-06-29 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526286962/fbin-20260628.htm
  - 8-K
- **[S33]** FBIN 8-K 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526212065/fbin-20260505.htm
  - 8-K
- **[S34]** FBIN 10-Q 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526211916/fbin-20260328.htm
  - 10-Q
- **[S35]** FBIN 8-K 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526211899/fbin-20260507.htm
  - 8-K
- **[S36]** FBIN 8-K 2026-03-16 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526108647/d96678d8k.htm
  - 8-K
- **[S37]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for o…
- **[S38]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and th…
- **[S39]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - and Analysis of Financial Condition and Results of Operations. - Introduction  This Management’s Discussion and Analysis of Financial Condition and Results o…
- **[S40]** FBIN scenario price ranges (scenarios)
  - ok=True; base mid=50.41424861993851; headwinds=6; tailwinds=7
- **[S41]** FBIN Altman Z-score (altman)
  - ok=True; model=classic; Z=2.6160845302443407; zone=grey
- **[S42]** FBIN driver analysis (drivers)
  - ok=True; drivers=7
- **[S43]** FBIN memo sections (memo)
  - mode=rules; proxies=3

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- No major structural issues flagged by heuristics.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Valuation (DCF + Street + drivers) (`valuation`)

# FBIN — Planned Research Report

> Not investment advice. Local research draft only.

**Goal:** Estimate intrinsic value under base / bull / bear scenarios
**Mode:** deep
**Template:** valuation
**Planner:** template

## Plan executed

- **(1) Financial statements & key metrics** (`fundamentals`): get_fundamentals
  - Revenue, free cash flow, shares outstanding, historical growth rates, margins and leverage. Focus: Estimate intrinsic value under base / bull / bear scenarios
- **(2) DCF assumptions & intrinsic value** (`valuation`): run_dcf
  - Establish growth, operating/FCF margins, and WACC; run base / bull / bear share-price scenarios from the assumption pack
- **(2b) EV/EBITDA priced-in scenarios** (`multiples`): run_ev_ebitda
  - Cross-check DCF with EBITDA × multiple scenarios
- **(3) Analyst reports & Street targets** (`web_analysts`): search_web
  - Consensus targets, ratings, and investment theses from public web sources
- **(4) Market & commodity drivers** (`web_drivers`): search_web
  - Sector/commodity drivers that inform bull/bear assumptions (prices, demand, expansion)
- **(5a) SEC 10-K intake** (`sec_fetch`): fetch_10k
  - Latest 10-K for business, risk, and MD&A context behind the valuation
- **(5b) Business overview (Item 1)** (`business`): summarize_item_1
  - What the company does — products, segments, customers, competitive position
- **(5c) Risk factors (Item 1A)** (`risks`): summarize_item_1a
  - Key risks that should stress the bear case
- **(5d) MD&A (Item 7)** (`mda`): summarize_item_7
  - Management tone, guidance, and operational cues for scenarios
- **(6) Headwind / tailwind price ranges** (`scenario_ranges`): build_scenario_ranges
  - Gemini/Perplexity-style medium-term bear/base/bull ranges: map catalysts & risks → EBITDA/multiple paths → price bands
- **(7) Altman Z — medium-term bankruptcy risk** (`altman`): run_altman_z
  - Classic Altman Z + Z'' screen for 18–36m distress risk; complements scenario ranges, not a credit rating

## Fundamentals [S1]
- Company: Fortune Brands Innovations, Inc
- Sector / industry: Industrials / Building Products & Equipment
- Price: 47.875
- 52-week range: $32.34 – $64.84
- Market cap: $5.71B
- Enterprise value: $8.37B
- Shares outstanding: 119.29M
- Beta: 1.389
- Book equity: $2.39B
- Revenue (latest): $4.46B
- EBITDA (latest): $714.60M
- Free cash flow (latest): $366.80M
- Operating income: $621.40M
- Operating margin: 13.9%
- EV / EBITDA: 11.7x
- ROIC: 10.6%
- FCF yield: 6.4%
- Debt / Equity: 1.1675039772251528
- FCF / share: $3.07
- Revenue / share: $37.41

### Capital structure
- Cash: $264.00M
- Short-term debt: —
- Long-term debt: $2.54B
- Total debt (reported, may include leases): $2.79B
- Funded financial debt (bonds/bank): $2.54B
- Lease liabilities (ASC 842 / capital leases): $243.80M
- Net debt (total − cash): $2.52B
- Funded net debt (funded − cash): $2.28B
- Net debt / EBITDA (reported): 3.5x
- Funded net debt / EBITDA: 3.2x
- Working capital: $902.60M
- Total assets: $6.52B
- Total liabilities: $4.13B
- Retained earnings: $3.13B
- Current ratio: 1.8x

### Growth
- Revenue CAGR: -1.9%
- FCF CAGR: 4.6%
- Latest revenue YoY: -3.2%
- Latest FCF YoY: -22.7%

### Market expectations (yfinance, sparse)
- Mean target: $57.15
- Target range: $48.00 – $70.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $4.46B | $478.60M | $111.80M | $366.80M | $714.60M | $2.54B | $264.00M | $2.28B | $298.80M |
| 2024 | $4.61B | $667.80M | $193.30M | $474.50M | $919.60M | $2.17B | $381.10M | $1.79B | $471.90M |
| 2023 | $4.63B | $1.06B | $256.50M | $799.30M | $803.20M | $2.67B | $366.40M | $2.30B | $404.50M |
| 2022 | $4.72B | $566.30M | $246.10M | $320.20M | $977.90M | $2.07B | $642.50M | $1.43B | $686.70M |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/FBIN_valuation_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/FBIN_valuation_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/FBIN_valuation_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/FBIN_valuation_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/FBIN_valuation_scenario_ranges.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $47.88
- Base revenue: $4.46B
- Shares: 119.29M
- Net debt (Debt−Cash): $2.52B

- Lease liabilities (not in funded DCF bridge): $243.80M
- Reported net debt (incl. leases): $2.52B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">6.2%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$312.39M</td><td class="num">$-2.62</td><td class="num">-105.5%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">8.2%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$3.28B</td><td class="num">$27.53</td><td class="num">-42.5%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">11.2%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$11.66B</td><td class="num">$97.74</td><td class="num">104.2%</td></tr></tbody></table></div>

**Lease-Adjusted / Enterprise Multiplier Note:** Model equity appears negative despite positive operating cash generation (latest FCF $366.80M) when enterprise value is still burdened by lease capitalization and/or a large debt stack. Treat negative equity DCF as a leverage stress illustration — consider enterprise value and lease-adjusted multiples alongside per-share outputs.

**Valuation Model Anomaly Warning (bear):** model equity value is negative after net debt (-312,387,825) — likely net-debt overhang vs unadjusted FCF path; showing $-2.62/sh as a stress illustration.

**Valuation Model Anomaly Warning (bear):** implied downside -105% is extreme versus spot.

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$10.45</td><td class="num">-78%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$23.99</td><td class="num">-50%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$37.54</td><td class="num">-22%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$12.92</td><td class="num">-73%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$27.53</td><td class="num">-42%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$42.14</td><td class="num">-12%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$15.56</td><td class="num">-68%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$31.30</td><td class="num">-35%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$47.03</td><td class="num">-2%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $388.81M (PV $353.46M)
- Year 2: revenue $5.01B, FCF $412.14M (PV $340.61M)
- Year 3: revenue $5.32B, FCF $436.86M (PV $328.22M)
- Year 4: revenue $5.63B, FCF $463.08M (PV $316.29M)
- Year 5: revenue $5.97B, FCF $490.86M (PV $304.79M)
- Terminal value $6.71B (PV $4.17B)

## Valuation — EV/EBITDA scenarios [S3]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $47.88
- Net debt used: $2.52B
- Operating metric: EBITDA

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$500.22M</td><td class="num">8.8x</td><td class="num">$4.39B</td><td class="num">$1.87B</td><td class="num">$15.68</td></tr>
<tr><td>base</td><td class="num">$714.60M</td><td class="num">11.7x</td><td class="num">$8.37B</td><td class="num">$5.85B</td><td class="num">$49.01</td></tr>
<tr><td>bull</td><td class="num">$857.52M</td><td class="num">14.6x</td><td class="num">$12.56B</td><td class="num">$10.03B</td><td class="num">$84.10</td></tr>
</tbody></table></div>

### Assumption notes
- Base EBITDA seeded from latest reported/TTM figure (714,600,000).
- Base multiple seeded from current EV/EBITDA (11.7x).

## Scenario price ranges (headwinds & tailwinds) [S29]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $47.88
- Sparse Street mean target: $57.15
- Anchor multiple: 11.7x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $714.60M
- Probability-weighted midpoint: **$56.44** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793731 target=57.15385  _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Competitive / pricing pressure** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Margin / cost headwind** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Operational / cyber risk** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $366.80M (yield 6.4%) _(source: fundamentals)_
- **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Margin expansion / cost takeout** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Capital returns / FCF inflection** — Fortune Brands Innovations (FBIN) Stock Forecast and Price ...Fortune Brands Innovations (FBIN) Stock Forecast & Price TargetsFortune Brands Innovations (FBIN) Stock Forecast & Pri _(source: web)_
- **Contract / backlog wins** — How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing... In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal review of strategic... _(source: web)_
- **Multiple re-rating / Street upgrades** — Fortune Brands Innovations (FBIN) Analyst Ratings Current and historical analyst ratings for FBIN (FBIN) stock. See upgrades, downgrades, price targets and more from professional s _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.21 | 0.74x | 7.7x | $9.68 | $13.11 | $16.54 | -73% |
| base | 0.45 | 1.04x | 11.7x | $46.71 | $51.82 | $56.93 | +8% |
| bull | 0.34 | 1.23x | 15.0x | $78.27 | $89.32 | $100.37 | +87% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $9.68 – $16.54 (mid $13.11) · EBITDA $528.80M · multiple 7.7x
- Driver: **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Competitive / pricing pressure** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e
- Driver: **Margin / cost headwind** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e
- Driver: **Operational / cyber risk** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $46.71 – $56.93 (mid $51.82) · EBITDA $743.18M · multiple 11.7x
- Driver: **Positive free cash flow** — FCF $366.80M (yield 6.4%)
- Driver: **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $78.27 – $100.37 (mid $89.32) · EBITDA $878.96M · multiple 15.0x
- Driver: **Positive free cash flow** — FCF $366.80M (yield 6.4%)
- Driver: **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Margin expansion / cost takeout** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e
- Driver: **Capital returns / FCF inflection** — Fortune Brands Innovations (FBIN) Stock Forecast and Price ...Fortune Brands Innovations (FBIN) Stock Forecast & Price TargetsFortune Brands Innovations (FBIN) 

### Method notes

- Item 1A risks weighted toward headwinds.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S30]

**Ticker:** FBIN
**Primary model:** `classic`
**Z-score:** **2.62** — Grey zone

### Medium-term read (18–36 months)

Elevated distress risk over a medium-term window — neither clearly safe nor clearly bankrupt. Stress cash, refinancing, and earnings durability.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 2.62 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 3.62 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $6.52B |
| Total liabilities | $4.13B |
| Working capital | $902.6M |
| Current assets | $1.97B |
| Current liabilities | $1.07B |
| Retained earnings | $3.13B |
| EBIT / operating income | $520.2M |
| Sales / revenue | $4.46B |
| Market value of equity | $5.71B |
| Book equity | $2.39B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.138 |
| X2 | Retained earnings / Total assets | 0.481 |
| X3 | EBIT / Total assets | 0.080 |
| X4 | Market equity / Total liabilities | 1.382 |
| X4b | Book equity / Total liabilities (Z'') | 0.578 |
| X5 | Sales / Total assets | 0.684 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Primary screen uses classic public Altman Z (manufacturing-oriented sample)._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Web research — web_analysts

- Queries: Fortune Brands Innovations, Inc (FBIN) stock analyst price target OR consensus, Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street, Fortune Brands Innovations, Inc (FBIN) Estimate intrinsic value under base / bull / bear scenarios analyst view
- Unique hits: 17
- Pages fetched: 2/3

### Web synthesis — web_analysts
- [HIT] Fortune Brands Innovations (FBIN) Stock Forecast and Price ...Fortune Brands Innovations (FBIN) Stock Forecast & Price TargetsFortune Brands Innovations (FBIN) Stock Forecast & Price TargetFortune Brands Innovations (FBIN) Stock Price & OverviewFortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc.: Target Price Consensus and ...Fortune Brands Innovations, Inc.
- | www.marketbeat.com | https://www.marketbeat.com/stocks/NYSE/FBIN/forecast/ 2 days ago · FBIN's current price target is $55.33.
- Learn why top analysts are making this stock forecast for Fortune Brands Innovations at MarketBeat.

### Sources found
- [Fortune Brands Innovations (FBIN) Stock Forecast and Price ...Fortune Brands Innovations (FBIN) Stock Forecast & Price TargetsFortune Brands Innovations (FBIN) Stock Forecast & Price TargetFortune Brands Innovations (FBIN) Stock Price & OverviewFortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc.: Target Price Consensus and ...Fortune Brands Innovations, Inc. - FBIN - Stock Price Today ...](https://www.marketbeat.com/stocks/NYSE/FBIN/forecast/)
  - 2 days ago · FBIN's current price target is $55.33. Learn why top analysts are making this stock forecast for Fortune Brands Innovations at MarketBeat. 2 hou…
- [Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets](https://stockanalysis.com/stocks/fbin/forecast/)
  - 2 hours ago · Stock forecasts and analyst price target predictions for Fortune Brands Innovations, Inc. (FBIN) stock, with detailed revenue and earnings esti…
- [Fortune Brands Innovations (FBIN) Stock Forecast & Price Target](https://www.tipranks.com/stocks/fbin/forecast)
  - Fortune Brands Innovations, Inc. (FBIN) Stock forecast & analyst price target predictions based on 10 analysts offering 12-months price targets for FBIN in t…
- [Fortune Brands Innovations (FBIN) Stock Price & OverviewFortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc.: Target Price Consensus and ...Fortune Brands Innovations, Inc. - FBIN - Stock Price Today ...](https://stockanalysis.com/stocks/fbin/)
  - 2 hours ago · A detailed overview of Fortune Brands Innovations, Inc. (FBIN) stock, including real-time price, chart, key statistics, news, and more. 18 hour…
- [Is Fortune Brands Innovations, Inc. (NYSE:FBIN) Trading At A 40% Discount?](https://finance.yahoo.com/news/fortune-brands-innovations-inc-nyse-103714111.html)
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Fortune Brands Innovations fair value...
- [Earnings Miss: Fortune Brands Innovations, Inc. Missed EPS By 47% And Analysts...](https://finance.yahoo.com/news/earnings-miss-fortune-brands-innovations-143236041.html)
  - It's shaping up to be a tough period for Fortune Brands Innovations, Inc. (NYSE:FBIN), which a week...
- [How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing...](https://finance.yahoo.com/markets/stocks/articles/investors-reacting-fortune-brands-innovations-120645876.html)
  - In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal review of strategic...
- [Fortune Brands Innovations: Market Conditions Worsen, Use More Caution (Downgrade) | Seeking Alpha](https://seekingalpha.com/article/4928906-fortune-brands-innovations-as-market-conditions-worsen-more-caution-is-warranted-downgrade)
  - 2 weeks ago - Fortune Brands Innovations was downgraded to hold as revenue/EPS guidance falls amid housing weakness, inflation & tariffs. Read my analysis fo…
- [Fortune Brands Innovations (FBIN) Analyst Ratings](https://stockanalysis.com/stocks/fbin/ratings/)
  - Current and historical analyst ratings for FBIN (FBIN) stock. See upgrades, downgrades, price targets and more from professional stock analysts.
- [Why Fortune Brands Innovations Stock Is Sliding Now - TipRanks.com](https://www.tipranks.com/news/catalyst/why-fortune-brands-innovations-stock-is-sliding-now-2)
  - May 15, 2026 - Fortune Brands Innovations ( ($FBIN) ) is experiencing volatility. Read on for a possible explanation for the stock’s unusual movement. Fortun…
- [Fortune Brands Innovations (NYSE:FBIN) Stock Forecast & Analyst Predictions - Simply Wall St](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/future)
  - 1 month ago - Discover Fortune Brands Innovations' earnings and revenue growth rates, forecasts, and the latest analyst predictions while comparing them to i…
- [FBIN Intrinsic Valuation and Fundamental Analysis - Fortune ...](https://www.alphaspread.com/security/NYSE/FBIN/summary)
  - Alpha Spread calculates intrinsic value for each stock based on historical data, allowing you to see how undervalued or overvalued a stock has been on averag…

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street: No results found.

## Web research — web_drivers

- Queries: Fortune Brands Innovations, Inc (FBIN) Estimate intrinsic value under base / bull / bear scenarios, Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers, Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position
- Unique hits: 15
- Pages fetched: 3/3

### Web synthesis — web_drivers
- [HIT] Is It Time To Reassess Fortune Brands Innovations (FBIN) After Recent Share Price Rebound?
- - Simply Wall St News | simplywall.st | https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/is-it-time-to-reassess-fortune-brands-innovations-fbin-after June 11, 2026 - Aggregating and discounting these projected cash flows results in an estimated intrinsic value of about $62.74 per share, compared with a current share price of around $40.43.
- [HIT] Fortune Brands (FBIN) Stock May Be 23% Undervalued On Cash Flow - Simply Wall St News | simplywall.st | https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/fortune-brands-fbin-stock-may-be-23-undervalued-on-cash-flow 2 weeks ago - On the latest twelve month numbers, ...

### Sources found
- [Is It Time To Reassess Fortune Brands Innovations (FBIN) After Recent Share Price Rebound? - Simply Wall St News](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/is-it-time-to-reassess-fortune-brands-innovations-fbin-after)
  - June 11, 2026 - Aggregating and discounting these projected cash flows results in an estimated intrinsic value of about $62.74 per share, compared with a cur…
- [Fortune Brands (FBIN) Stock May Be 23% Undervalued On Cash Flow - Simply Wall St News](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/fortune-brands-fbin-stock-may-be-23-undervalued-on-cash-flow)
  - 2 weeks ago - On the latest twelve month numbers, ... step change. On these inputs, the DCF points to an estimated intrinsic value of about $66 per share....
- [Fortune Brands Innovations Stock Jumps on Truist Upgrade Following New CEO Appointment | TIKR.com](https://www.tikr.com/blog/fortune-brands-innovations-nyse-stock-jumps-on-truist-upgrade-following-new-ceo-appointment)
  - July 4, 2026 - From there, TIKR calculates the potential share price and total returns under Bull, Base, and Bear scenarios so you can quickly see whether a …
- [Fortune Brands (FBIN) Stock Sees Fair Value Lift As Analysts Weigh New CEO Change](https://finance.yahoo.com/markets/stocks/articles/fortune-brands-fbin-stock-sees-011811744.html)
  - July 5, 2026 - The latest update on Fortune Brands Innovations centers on a revised fair value estimate, which moved to US$49.92 from US$46.64, giving invest…
- [Blackbaud and Fortune Brands Innovations have been highlighted as Zacks Bull and Bear of the Day](https://www.nasdaq.com/articles/blackbaud-and-fortune-brands-innovations-have-been-highlighted-zacks-bull-and-bear-day)
  - Amid the immense correction in software stocks, investors scoping out buy-the-dip targets may want to consider Blackbaud, which currently lands a Zacks Rank …
- [Bear of the day: Fortune Brands Innovation Inc. (FBIN)](https://www.msn.com/en-us/money/topstocks/bear-of-the-day-fortune-brands-innovation-inc-fbin/ar-AA20k6NF?ocid=BingNewsVerp)
  - Fortune Brands Innovation Inc. (FBIN) has endured a difficult stretch over the past several years, with shares down nearly 30% year to date and more than 50%…
- [Market Favored Fortune Brands Innovations (FBIN) Despite Soft Earnings](https://www.insidermonkey.com/blog/market-favored-fortune-brands-innovations-fbin-despite-soft-earnings-1800589/)
  - Longleaf Partners, managed by Southeastern Asset Management, released its second-quarter 2026 investor letter for its “Partners Fund”. A copy of the letter c…
- [Investors - Fortune Brands Innovations](https://www.fbin.com/investors/)
  - Jul 9, 2026 · With our focus on brand, innovation, and channel and recent multi-year transformation, Fortune Brands has opportunities to advance digital and …
- [Fortune Brands Innovations (FBIN) Investor Relations ...](https://quartr.com/companies/fortune-brands-innovations-inc_5909)
  - 3 days ago · Access Fortune Brands Innovations (FBIN) IR material: earnings summary, earnings date, guidance, transcripts, filings & reports, and live & reco…
- [Home - Fortune Brands Innovations](https://www.fbin.com/)
  - Aug 4, 2026 · Fortune Brands Innovations (NYSE: FBIN) is an industry-leading home, security and digital products company behind leading brands such as Moen, …
- [Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets](https://stockanalysis.com/stocks/fbin/forecast/)
  - 1 day ago · Stock forecasts and analyst price target predictions for Fortune Brands Innovations, Inc. (FBIN) stock, with detailed revenue and earnings estima…
- [Fortune Brands Innovations: Business Model, SWOT... - PitchGrade](https://pitchgrade.com/companies/fortune-brands-innovations)
  - Fortune Brands Innovations, Inc. competes against Honeywell (HON), Caterpillar (CAT), 3M (MMM), Boeing (BA), General Electric (GE) and others in the Building…

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position: No results found.

## SEC filing [S25]
- Filing: 10-K dated — for —
- Accession: —
- Local extraction: succeeded (Item 1: 72,065 chars; Item 1A: 47,867 chars; Item 7: 50,000 chars)

## Company setup & business model

- Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our business, operations, financial performance or  financial condition, in addition to statements regarding our expectations for the markets in which we operate, general business strategies, expected impacts from recently-announced organizational and leadership changes, the market potential of our brands, trends in the housing market, the potential impact of costs, including material and labor costs, the potential impact of inflation, expected capital spending, expected pension contributions, the expected effects of acquisitions, dispositions  and other strategic transactions including the expected benefits and costs of the spin-off of MasterBrand, Inc.
- Although we believe that these statements are based on reasonable assumptions, they are subject to numerous factors, risks and uncertainties that could cause actual outcomes and results to be materially different from those indicated in such statements, including but not limited to: (i) our reliance on the North American and Chinese home improvement, repair and remodel and new home construction activity levels, (ii) the housing market,  downward changes in the general economy, unfavorable interest rates or other business conditions, (iii) the competitive nature of consumer and trade brand businesses, (iv) our ability to execute on our strategic plans and the effectiveness of our strategies in the face of business competition, (v) our reliance on key customers and suppliers, including wholesale distributors and dealers and retailers, (vi) risks relating to rapidly evolving technological change, (vii) risks associated with our  ability to improve organizational productivity and global supply chain efficiency and flexibility, (viii) risks associated with global commodity and energy availability and price volatility, as well as the possibility of sustained inflation, (ix) delays or outages in our information technology systems or computer networks or breaches of our information technology systems or other cybersecurity incidents, (x) risks associated with doing business globally, including changes in trade-related  tariffs (including recent U.S.
- tariffs announced or imposed on China, Canada, Mexico and other countries and any reciprocal actions taken by such countries) and risks with uncertain trade environments, (xi) risks associated with the disruption of operations, including as a result of severe weather events, (xii) our inability to obtain raw materials and finished goods in a timely and cost-effective manner, (xiii) risks associated with strategic acquisitions, divestitures and joint ventures,  including difficulties integrating acquired companies and the inability to achieve the expected financial results and benefits of transactions, (xiv) impairments in the carrying value of goodwill or other acquired intangible assets, (xv) risks of increases in our defined benefit-related costs and funding requirements, (xvi) our ability to attract and retain qualified personnel and other labor constraints, (xvii) the effect of climate change and the impact of related changes in government  regulations and consumer preferences, (xviii) risks associated with environmental, social and governance matters, (xix) potential liabilities and costs from claims and litigation, (xx) changes in government and industry regulatory standards, (xxi) future tax law changes or the interpretation of existing tax laws, and (xxii) our ability to secure and protect our intellectual property rights, as well as those listed in the section below entitled “Risk Factors.” We undertake no obligation to, and  expressly disclaim any such obligation to, update, amend, clarify or revise any forward-looking statements to reflect changed assumptions, the occurrence of anticipated or unanticipated events, new information or changes to future results over time or otherwise, except as required by law.

_Source: latest 10-K Item 1 (Business), summarized locally._

## SEC Qualitative Analysis (Items 1, 1A, & 7)

### Item 1 — Business
- Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our business, operations, financial performance or  financial condition, in addition to statements regarding our expectations for the markets in which we operate, general business strategies, expected impacts from recently-announced organizational and leadership changes, the market potential of our brands, trends in the housing market, the potential impact of costs, including material and labor costs, the potential impact of inflation, expected capital spending, expected pension contributions, the expected effects of acquisitions, dispositions  and other strategic transactions including the expected benefits and costs of the spin-off of MasterBrand, Inc.
- Although we believe that these statements are based on reasonable assumptions, they are subject to numerous factors, risks and uncertainties that could cause actual outcomes and results to be materially different from those indicated in such statements, including but not limited to: (i) our reliance on the North American and Chinese home improvement, repair and remodel and new home construction activity levels, (ii) the housing market,  downward changes in the general economy, unfavorable interest rates or other business conditions, (iii) the competitive nature of consumer and trade brand businesses, (iv) our ability to execute on our strategic plans and the effectiveness of our strategies in the face of business competition, (v) our reliance on key customers and suppliers, including wholesale distributors and dealers and retailers, (vi) risks relating to rapidly evolving technological change, (vii) risks associated with our  ability to improve organizational productivity and global supply chain efficiency and flexibility, (viii) risks associated with global commodity and energy availability and price volatility, as well as the possibility of sustained inflation, (ix) delays or outages in our information technology systems or computer networks or breaches of our information technology systems or other cybersecurity incidents, (x) risks associated with doing business globally, including changes in trade-related  tariffs (including recent U.S.
- tariffs announced or imposed on China, Canada, Mexico and other countries and any reciprocal actions taken by such countries) and risks with uncertain trade environments, (xi) risks associated with the disruption of operations, including as a result of severe weather events, (xii) our inability to obtain raw materials and finished goods in a timely and cost-effective manner, (xiii) risks associated with strategic acquisitions, divestitures and joint ventures,  including difficulties integrating acquired companies and the inability to achieve the expected financial results and benefits of transactions, (xiv) impairments in the carrying value of goodwill or other acquired intangible assets, (xv) risks of increases in our defined benefit-related costs and funding requirements, (xvi) our ability to attract and retain qualified personnel and other labor constraints, (xvii) the effect of climate change and the impact of related changes in government  regulations and consumer preferences, (xviii) risks associated with environmental, social and governance matters, (xix) potential liabilities and costs from claims and litigation, (xx) changes in government and industry regulatory standards, (xxi) future tax law changes or the interpretation of existing tax laws, and (xxii) our ability to secure and protect our intellectual property rights, as well as those listed in the section below entitled “Risk Factors.” We undertake no obligation to, and  expressly disclaim any such obligation to, update, amend, clarify or revise any forward-looking statements to reflect changed assumptions, the occurrence of anticipated or unanticipated events, new information or changes to future results over time or otherwise, except as required by law.

### Item 1A — Risk Factors
- Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the applicable laws and regulations currently in effect, is not expected to have, a material effect on our capital expenditures, results of operations or competitive position.
- However, laws and regulations may be changed, accelerated or adopted in a manner that could impose significant operational restrictions and compliance requirements upon us and  that could negatively impact our operating results and financial condition.
- There are inherent risks and uncertainties associated with our business that could adversely affect our business, financial condition or operating results.

### Item 7 — MD&A
- and Analysis of Financial Condition and Results of Operations.
- Introduction  This Management’s Discussion and Analysis of Financial Condition and Results of Operations (“MD&A”) is a supplement to the accompanying consolidated financial statements and provides additional information on our business, recent developments, financial condition, liquidity and capital resources, cash flows and results of operations.
- • Overview: This section provides a general description of our business and a discussion of management’s general outlook regarding market demand, our competitive position and product innovation, as well as additional recent developments we believe are important to understanding our results of operations and financial condition or in understanding anticipated future trends.

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** FBIN fundamentals (yfinance)
  - Fortune Brands Innovations, Inc: price=47.875, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.064224…
- **[S2]** FBIN DCF valuation (dcf)
  - Base share price=27.529413012213194, bull=97.74179960396606, bear=-2.6186509944146104
- **[S3]** FBIN EV/EBITDA valuation (multiples)
  - Base implied price=49.01075780233539, multiple=11.714750584942625
- **[S4]** Fortune Brands Innovations (FBIN) Stock Forecast and Price ...Fortune Brands Innovations (FBIN) Stock Forecast & Price TargetsFortune Brands Innovations (FBIN) Stock Forecast & Price TargetFortune Brands Innovations (FBIN) Stock Price & OverviewFortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc.: Target Price Consensus and ...Fortune Brands Innovations, Inc. - FBIN - Stock Price Today ... (web) — https://www.marketbeat.com/stocks/NYSE/FBIN/forecast/
  - 2 days ago · FBIN's current price target is $55.33. Learn why top analysts are making this stock forecast for Fortune Brands Innovations at MarketBeat. 2 hours ago · Stock forec…
- **[S5]** Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets (web) — https://stockanalysis.com/stocks/fbin/forecast/
  - 2 hours ago · Stock forecasts and analyst price target predictions for Fortune Brands Innovations, Inc. (FBIN) stock, with detailed revenue and earnings estimates.
- **[S6]** Fortune Brands Innovations (FBIN) Stock Forecast & Price Target (web) — https://www.tipranks.com/stocks/fbin/forecast
  - Fortune Brands Innovations, Inc. (FBIN) Stock forecast & analyst price target predictions based on 10 analysts offering 12-months price targets for FBIN in the last 3 months.
- **[S7]** Fortune Brands Innovations (FBIN) Stock Price & OverviewFortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc.: Target Price Consensus and ...Fortune Brands Innovations, Inc. - FBIN - Stock Price Today ... (web) — https://stockanalysis.com/stocks/fbin/
  - 2 hours ago · A detailed overview of Fortune Brands Innovations, Inc. (FBIN) stock, including real-time price, chart, key statistics, news, and more. 18 hours ago · Should You B…
- **[S8]** Is Fortune Brands Innovations, Inc. (NYSE:FBIN) Trading At A 40% Discount? (web) — https://finance.yahoo.com/news/fortune-brands-innovations-inc-nyse-103714111.html
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Fortune Brands Innovations fair value...
- **[S9]** Earnings Miss: Fortune Brands Innovations, Inc. Missed EPS By 47% And Analysts... (web) — https://finance.yahoo.com/news/earnings-miss-fortune-brands-innovations-143236041.html
  - It's shaping up to be a tough period for Fortune Brands Innovations, Inc. (NYSE:FBIN), which a week...
- **[S10]** How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing... (web) — https://finance.yahoo.com/markets/stocks/articles/investors-reacting-fortune-brands-innovations-120645876.html
  - In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal review of strategic...
- **[S11]** Fortune Brands Innovations: Market Conditions Worsen, Use More Caution (Downgrade) | Seeking Alpha (web) — https://seekingalpha.com/article/4928906-fortune-brands-innovations-as-market-conditions-worsen-more-caution-is-warranted-downgrade
  - 2 weeks ago - Fortune Brands Innovations was downgraded to hold as revenue/EPS guidance falls amid housing weakness, inflation & tariffs. Read my analysis for more.
- **[S12]** Fortune Brands Innovations (FBIN) Stock Forecast and Price Target 2026 (web_page) — https://www.marketbeat.com/stocks/NYSE/FBIN/forecast/
  - Fortune Brands Innovations (FBIN) Stock Forecast and Price Target 2026 Skip to main content → Your $29.97 book is free today (From Profits Run) (Ad) Free FBIN Stock Alerts Fortu…
- **[S13]** Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets (web_page) — https://stockanalysis.com/stocks/fbin/forecast/
  - Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets Collapse Fortune Brands Innovations, Inc. (FBIN) NYSE: FBIN · Real-Time Price · USD Full Chart Watchlist Alerts …
- **[S14]** Is It Time To Reassess Fortune Brands Innovations (FBIN) After Recent Share Price Rebound? - Simply Wall St News (web) — https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/is-it-time-to-reassess-fortune-brands-innovations-fbin-after
  - June 11, 2026 - Aggregating and discounting these projected cash flows results in an estimated intrinsic value of about $62.74 per share, compared with a current share price of …
- **[S15]** Fortune Brands (FBIN) Stock May Be 23% Undervalued On Cash Flow - Simply Wall St News (web) — https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/fortune-brands-fbin-stock-may-be-23-undervalued-on-cash-flow
  - 2 weeks ago - On the latest twelve month numbers, ... step change. On these inputs, the DCF points to an estimated intrinsic value of about $66 per share....
- **[S16]** Fortune Brands Innovations Stock Jumps on Truist Upgrade Following New CEO Appointment | TIKR.com (web) — https://www.tikr.com/blog/fortune-brands-innovations-nyse-stock-jumps-on-truist-upgrade-following-new-ceo-appointment
  - July 4, 2026 - From there, TIKR calculates the potential share price and total returns under Bull, Base, and Bear scenarios so you can quickly see whether a stock looks underval…
- **[S17]** Fortune Brands (FBIN) Stock Sees Fair Value Lift As Analysts Weigh New CEO Change (web) — https://finance.yahoo.com/markets/stocks/articles/fortune-brands-fbin-stock-sees-011811744.html
  - July 5, 2026 - The latest update on Fortune Brands Innovations centers on a revised fair value estimate, which moved to US$49.92 from US$46.64, giving investors a fresh referenc…
- **[S18]** Blackbaud and Fortune Brands Innovations have been highlighted as Zacks Bull and Bear of the Day (web) — https://www.nasdaq.com/articles/blackbaud-and-fortune-brands-innovations-have-been-highlighted-zacks-bull-and-bear-day
  - Amid the immense correction in software stocks, investors scoping out buy-the-dip targets may want to consider Blackbaud, which currently lands a Zacks Rank #1 (Strong Buy) and …
- **[S19]** Bear of the day: Fortune Brands Innovation Inc. (FBIN) (web) — https://www.msn.com/en-us/money/topstocks/bear-of-the-day-fortune-brands-innovation-inc-fbin/ar-AA20k6NF?ocid=BingNewsVerp
  - Fortune Brands Innovation Inc. (FBIN) has endured a difficult stretch over the past several years, with shares down nearly 30% year to date and more than 50% from their 2021 hig…
- **[S20]** Market Favored Fortune Brands Innovations (FBIN) Despite Soft Earnings (web) — https://www.insidermonkey.com/blog/market-favored-fortune-brands-innovations-fbin-despite-soft-earnings-1800589/
  - Longleaf Partners, managed by Southeastern Asset Management, released its second-quarter 2026 investor letter for its “Partners Fund”. A copy of the letter can be downloaded her…
- **[S21]** Investors - Fortune Brands Innovations (web) — https://www.fbin.com/investors/
  - Jul 9, 2026 · With our focus on brand, innovation, and channel and recent multi-year transformation, Fortune Brands has opportunities to advance digital and connected products t…
- **[S22]** Is It Time To Reassess Fortune Brands Innovations (FBIN) After Recent Share Price Rebound? - Simply Wall St News (web_page) — https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/is-it-time-to-reassess-fortune-brands-innovations-fbin-after
  - Is It Time To Reassess Fortune Brands Innovations (FBIN) After Recent Share Price Rebound? - Simply Wall St News Advertisement If you are wondering whether Fortune Brands Innova…
- **[S23]** Fortune Brands (FBIN) Stock May Be 23% Undervalued On Cash Flow - Simply Wall St News (web_page) — https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/fortune-brands-fbin-stock-may-be-23-undervalued-on-cash-flow
  - Fortune Brands (FBIN) Stock May Be 23% Undervalued On Cash Flow - Simply Wall St News Advertisement Fortune Brands Innovations stock has delivered a decline of 35.4% over the pa…
- **[S24]** Fortune Brands Innovations Stock Jumps on Truist Upgrade Following New CEO Appointment | TIKR.com (web_page) — https://www.tikr.com/blog/fortune-brands-innovations-nyse-stock-jumps-on-truist-upgrade-following-new-ceo-appointment
  - Fortune Brands Innovations Stock Jumps on Truist Upgrade Following New CEO Appointment | TIKR.com 0 days 0 hours 0 min. 0 sec. 💥 💥 Build Your Research Hub Your Way. New users ar…
- **[S25]** FBIN 10-K (sec)
  - Item 1 chars=72065, Item 1A chars=47867, Item 7 chars=50000, ok=True, source=cache
- **[S26]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for o…
- **[S27]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and th…
- **[S28]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - and Analysis of Financial Condition and Results of Operations. - Introduction  This Management’s Discussion and Analysis of Financial Condition and Results o…
- **[S29]** FBIN scenario price ranges (scenarios)
  - ok=True; base mid=51.81773943754163; headwinds=5; tailwinds=7
- **[S30]** FBIN Altman Z-score (altman)
  - ok=True; model=classic; Z=2.6162576833905167; zone=grey

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Draft uses strong recommendation language; this local agent should stay descriptive, not advisory.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Full diligence (`deep`)

# FBIN — Planned Research Report

> Not investment advice. Local research draft only.

**Goal:** Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A
**Mode:** deep
**Template:** deep
**Planner:** template

## Plan executed

- **Fundamentals & ratios** (`fundamentals`): get_fundamentals
  - Revenue, FCF, shares, growth rates, ROIC, FCF yield, debt/equity. Focus: Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A
- **DCF valuation (base / bull / bear)** (`valuation`): run_dcf
  - Intrinsic value from growth, FCF margin, and WACC assumptions. Focus: Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A
- **Put income screen** (`options`): screen_puts
  - ~30–60 DTE OTM puts targeting ~10–15% annualized premium
- **News, analysts & market drivers** (`web_research`): search_web
  - Street targets, recent news, sector/commodity drivers via web search + page fetch. Focus: Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A
- **SEC 10-K intake** (`sec_fetch`): fetch_10k
  - Latest 10-K; extract Item 1 (Business), Item 1A, and Item 7
- **Business overview (Item 1)** (`business`): summarize_item_1
  - Company setup from 10-K Item 1 Business
- **Risk factors (Item 1A)** (`risks`): summarize_item_1a
  - Qualitative risks from the filing
- **MD&A (Item 7)** (`mda`): summarize_item_7
  - Management discussion, tone, guidance cues
- **Altman Z — medium-term bankruptcy risk** (`altman`): run_altman_z
  - Distress screen (classic Z / Z'') for medium-term solvency risk

## Fundamentals [S1]
- Company: Fortune Brands Innovations, Inc
- Sector / industry: Industrials / Building Products & Equipment
- Price: 47.85
- 52-week range: $32.34 – $64.84
- Market cap: $5.71B
- Enterprise value: $8.37B
- Shares outstanding: 119.29M
- Beta: 1.389
- Book equity: $2.39B
- Revenue (latest): $4.46B
- EBITDA (latest): $714.60M
- Free cash flow (latest): $366.80M
- Operating income: $621.40M
- Operating margin: 13.9%
- EV / EBITDA: 11.7x
- ROIC: 10.6%
- FCF yield: 6.4%
- Debt / Equity: 1.1675039772251528
- FCF / share: $3.07
- Revenue / share: $37.41

### Capital structure
- Cash: $264.00M
- Short-term debt: —
- Long-term debt: $2.54B
- Total debt (reported, may include leases): $2.79B
- Funded financial debt (bonds/bank): $2.54B
- Lease liabilities (ASC 842 / capital leases): $243.80M
- Net debt (total − cash): $2.52B
- Funded net debt (funded − cash): $2.28B
- Net debt / EBITDA (reported): 3.5x
- Funded net debt / EBITDA: 3.2x
- Working capital: $902.60M
- Total assets: $6.52B
- Total liabilities: $4.13B
- Retained earnings: $3.13B
- Current ratio: 1.8x

### Growth
- Revenue CAGR: -1.9%
- FCF CAGR: 4.6%
- Latest revenue YoY: -3.2%
- Latest FCF YoY: -22.7%

### Market expectations (yfinance, sparse)
- Mean target: $57.15
- Target range: $48.00 – $70.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $4.46B | $478.60M | $111.80M | $366.80M | $714.60M | $2.54B | $264.00M | $2.28B | $298.80M |
| 2024 | $4.61B | $667.80M | $193.30M | $474.50M | $919.60M | $2.17B | $381.10M | $1.79B | $471.90M |
| 2023 | $4.63B | $1.06B | $256.50M | $799.30M | $803.20M | $2.67B | $366.40M | $2.30B | $404.50M |
| 2022 | $4.72B | $566.30M | $246.10M | $320.20M | $977.90M | $2.07B | $642.50M | $1.43B | $686.70M |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/FBIN_deep_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/FBIN_deep_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/FBIN_deep_base_fcf_path.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $47.85
- Base revenue: $4.46B
- Shares: 119.29M
- Net debt (Debt−Cash): $2.52B

- Lease liabilities (not in funded DCF bridge): $243.80M
- Reported net debt (incl. leases): $2.52B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">6.2%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$312.39M</td><td class="num">$-2.62</td><td class="num">-105.5%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">8.2%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$3.28B</td><td class="num">$27.53</td><td class="num">-42.5%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">11.2%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$11.66B</td><td class="num">$97.74</td><td class="num">104.3%</td></tr></tbody></table></div>

**Lease-Adjusted / Enterprise Multiplier Note:** Model equity appears negative despite positive operating cash generation (latest FCF $366.80M) when enterprise value is still burdened by lease capitalization and/or a large debt stack. Treat negative equity DCF as a leverage stress illustration — consider enterprise value and lease-adjusted multiples alongside per-share outputs.

**Valuation Model Anomaly Warning (bear):** model equity value is negative after net debt (-312,387,825) — likely net-debt overhang vs unadjusted FCF path; showing $-2.62/sh as a stress illustration.

**Valuation Model Anomaly Warning (bear):** implied downside -105% is extreme versus spot.

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$10.45</td><td class="num">-78%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$23.99</td><td class="num">-50%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$37.54</td><td class="num">-22%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$12.92</td><td class="num">-73%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$27.53</td><td class="num">-42%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$42.14</td><td class="num">-12%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$15.56</td><td class="num">-67%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$31.30</td><td class="num">-35%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$47.03</td><td class="num">-2%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $388.81M (PV $353.46M)
- Year 2: revenue $5.01B, FCF $412.14M (PV $340.61M)
- Year 3: revenue $5.32B, FCF $436.86M (PV $328.22M)
- Year 4: revenue $5.63B, FCF $463.08M (PV $316.29M)
- Year 5: revenue $5.97B, FCF $490.86M (PV $304.79M)
- Terminal value $6.71B (PV $4.17B)

## Altman Z-score (medium-term bankruptcy risk) [S14]

**Ticker:** FBIN
**Primary model:** `classic`
**Z-score:** **2.62** — Grey zone

### Medium-term read (18–36 months)

Elevated distress risk over a medium-term window — neither clearly safe nor clearly bankrupt. Stress cash, refinancing, and earnings durability.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 2.62 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 3.62 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $6.52B |
| Total liabilities | $4.13B |
| Working capital | $902.6M |
| Current assets | $1.97B |
| Current liabilities | $1.07B |
| Retained earnings | $3.13B |
| EBIT / operating income | $520.2M |
| Sales / revenue | $4.46B |
| Market value of equity | $5.71B |
| Book equity | $2.39B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.138 |
| X2 | Retained earnings / Total assets | 0.481 |
| X3 | EBIT / Total assets | 0.080 |
| X4 | Market equity / Total liabilities | 1.381 |
| X4b | Book equity / Total liabilities (Z'') | 0.578 |
| X5 | Sales / Total assets | 0.684 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Primary screen uses classic public Altman Z (manufacturing-oriented sample)._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Web research — web_research

- Queries: Fortune Brands Innovations, Inc (FBIN) Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A
- Unique hits: 5
- Pages fetched: 1/3

### Web synthesis — web_research
- - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/FBIN/ Find the latest Fortune Brands Innovations, Inc.
- [HIT] Decoding Fortune Brands Innovations Inc (FBIN): A Strategic SWOT | www.gurufocus.com | https://www.gurufocus.com/news/2721234/decoding-fortune-brands-innovations-inc-fbin-a-strategic-swot-insight Market Leadership and Brand Equity: Fortune Brands Innovations Inc FBIN stands out in the market with its strong brand portfolio, including Moen, Therma-Tru, and Master Lock.
- | Seeking Alpha | seekingalpha.com | https://seekingalpha.com/symbol/FBIN FBIN Fortune Brands Innovations, Inc.

### Sources found
- [Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance](https://finance.yahoo.com/quote/FBIN/)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [Decoding Fortune Brands Innovations Inc (FBIN): A Strategic SWOT](https://www.gurufocus.com/news/2721234/decoding-fortune-brands-innovations-inc-fbin-a-strategic-swot-insight)
  - Market Leadership and Brand Equity: Fortune Brands Innovations Inc FBIN stands out in the market with its strong brand portfolio, including Moen, Therma-Tru,…
- [Fortune Brands Innovations, Inc. (FBIN) Stock Price... | Seeking Alpha](https://seekingalpha.com/symbol/FBIN)
  - FBIN Fortune Brands Innovations, Inc. Stock Price & Overview.FBIN Cash Flow Statement. FBIN Long Term Solvency. Fortune Brands Innovations, Inc. (FBIN) Frequ…
- [FBIN Prix de l'action et Graphique - NYSE:FBIN — TradingView](https://fr.tradingview.com/symbols/NYSE-FBIN/)
  - Fortune Brands Innovations, Inc. FBIN New York Stock Exchange.Le rendement des dividendes de Fortune Brands Innovations, Inc. était de 1,95% en 2025, et le r…
- [Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript](https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript)
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Confer…

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-18 (DTE 35)
- Candidates: 1
- ATM IV (est.): 49.1%
- IV rank: — (1 local samples)
- HV rank (20d realized): 30.5%

- Strike 40.0: premium 0.475, ann. return 0.12383928571428572, IV 0.514653291015625

_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## SEC filing [S10]
- Filing: 10-K dated — for —
- Accession: —
- Local extraction: succeeded (Item 1: 72,065 chars; Item 1A: 47,867 chars; Item 7: 50,000 chars)

## Company setup & business model

- Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our business, operations, financial performance or  financial condition, in addition to statements regarding our expectations for the markets in which we operate, general business strategies, expected impacts from recently-announced organizational and leadership changes, the market potential of our brands, trends in the housing market, the potential impact of costs, including material and labor costs, the potential impact of inflation, expected capital spending, expected pension contributions, the expected effects of acquisitions, dispositions  and other strategic transactions including the expected benefits and costs of the spin-off of MasterBrand, Inc.
- Although we believe that these statements are based on reasonable assumptions, they are subject to numerous factors, risks and uncertainties that could cause actual outcomes and results to be materially different from those indicated in such statements, including but not limited to: (i) our reliance on the North American and Chinese home improvement, repair and remodel and new home construction activity levels, (ii) the housing market,  downward changes in the general economy, unfavorable interest rates or other business conditions, (iii) the competitive nature of consumer and trade brand businesses, (iv) our ability to execute on our strategic plans and the effectiveness of our strategies in the face of business competition, (v) our reliance on key customers and suppliers, including wholesale distributors and dealers and retailers, (vi) risks relating to rapidly evolving technological change, (vii) risks associated with our  ability to improve organizational productivity and global supply chain efficiency and flexibility, (viii) risks associated with global commodity and energy availability and price volatility, as well as the possibility of sustained inflation, (ix) delays or outages in our information technology systems or computer networks or breaches of our information technology systems or other cybersecurity incidents, (x) risks associated with doing business globally, including changes in trade-related  tariffs (including recent U.S.
- tariffs announced or imposed on China, Canada, Mexico and other countries and any reciprocal actions taken by such countries) and risks with uncertain trade environments, (xi) risks associated with the disruption of operations, including as a result of severe weather events, (xii) our inability to obtain raw materials and finished goods in a timely and cost-effective manner, (xiii) risks associated with strategic acquisitions, divestitures and joint ventures,  including difficulties integrating acquired companies and the inability to achieve the expected financial results and benefits of transactions, (xiv) impairments in the carrying value of goodwill or other acquired intangible assets, (xv) risks of increases in our defined benefit-related costs and funding requirements, (xvi) our ability to attract and retain qualified personnel and other labor constraints, (xvii) the effect of climate change and the impact of related changes in government  regulations and consumer preferences, (xviii) risks associated with environmental, social and governance matters, (xix) potential liabilities and costs from claims and litigation, (xx) changes in government and industry regulatory standards, (xxi) future tax law changes or the interpretation of existing tax laws, and (xxii) our ability to secure and protect our intellectual property rights, as well as those listed in the section below entitled “Risk Factors.” We undertake no obligation to, and  expressly disclaim any such obligation to, update, amend, clarify or revise any forward-looking statements to reflect changed assumptions, the occurrence of anticipated or unanticipated events, new information or changes to future results over time or otherwise, except as required by law.

_Source: latest 10-K Item 1 (Business), summarized locally._

## SEC Qualitative Analysis (Items 1, 1A, & 7)

### Item 1 — Business
- Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our business, operations, financial performance or  financial condition, in addition to statements regarding our expectations for the markets in which we operate, general business strategies, expected impacts from recently-announced organizational and leadership changes, the market potential of our brands, trends in the housing market, the potential impact of costs, including material and labor costs, the potential impact of inflation, expected capital spending, expected pension contributions, the expected effects of acquisitions, dispositions  and other strategic transactions including the expected benefits and costs of the spin-off of MasterBrand, Inc.
- Although we believe that these statements are based on reasonable assumptions, they are subject to numerous factors, risks and uncertainties that could cause actual outcomes and results to be materially different from those indicated in such statements, including but not limited to: (i) our reliance on the North American and Chinese home improvement, repair and remodel and new home construction activity levels, (ii) the housing market,  downward changes in the general economy, unfavorable interest rates or other business conditions, (iii) the competitive nature of consumer and trade brand businesses, (iv) our ability to execute on our strategic plans and the effectiveness of our strategies in the face of business competition, (v) our reliance on key customers and suppliers, including wholesale distributors and dealers and retailers, (vi) risks relating to rapidly evolving technological change, (vii) risks associated with our  ability to improve organizational productivity and global supply chain efficiency and flexibility, (viii) risks associated with global commodity and energy availability and price volatility, as well as the possibility of sustained inflation, (ix) delays or outages in our information technology systems or computer networks or breaches of our information technology systems or other cybersecurity incidents, (x) risks associated with doing business globally, including changes in trade-related  tariffs (including recent U.S.
- tariffs announced or imposed on China, Canada, Mexico and other countries and any reciprocal actions taken by such countries) and risks with uncertain trade environments, (xi) risks associated with the disruption of operations, including as a result of severe weather events, (xii) our inability to obtain raw materials and finished goods in a timely and cost-effective manner, (xiii) risks associated with strategic acquisitions, divestitures and joint ventures,  including difficulties integrating acquired companies and the inability to achieve the expected financial results and benefits of transactions, (xiv) impairments in the carrying value of goodwill or other acquired intangible assets, (xv) risks of increases in our defined benefit-related costs and funding requirements, (xvi) our ability to attract and retain qualified personnel and other labor constraints, (xvii) the effect of climate change and the impact of related changes in government  regulations and consumer preferences, (xviii) risks associated with environmental, social and governance matters, (xix) potential liabilities and costs from claims and litigation, (xx) changes in government and industry regulatory standards, (xxi) future tax law changes or the interpretation of existing tax laws, and (xxii) our ability to secure and protect our intellectual property rights, as well as those listed in the section below entitled “Risk Factors.” We undertake no obligation to, and  expressly disclaim any such obligation to, update, amend, clarify or revise any forward-looking statements to reflect changed assumptions, the occurrence of anticipated or unanticipated events, new information or changes to future results over time or otherwise, except as required by law.

### Item 1A — Risk Factors
- Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the applicable laws and regulations currently in effect, is not expected to have, a material effect on our capital expenditures, results of operations or competitive position.
- However, laws and regulations may be changed, accelerated or adopted in a manner that could impose significant operational restrictions and compliance requirements upon us and  that could negatively impact our operating results and financial condition.
- There are inherent risks and uncertainties associated with our business that could adversely affect our business, financial condition or operating results.

### Item 7 — MD&A
- and Analysis of Financial Condition and Results of Operations.
- Introduction  This Management’s Discussion and Analysis of Financial Condition and Results of Operations (“MD&A”) is a supplement to the accompanying consolidated financial statements and provides additional information on our business, recent developments, financial condition, liquidity and capital resources, cash flows and results of operations.
- • Overview: This section provides a general description of our business and a discussion of management’s general outlook regarding market demand, our competitive position and product innovation, as well as additional recent developments we believe are important to understanding our results of operations and financial condition or in understanding anticipated future trends.

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** FBIN fundamentals (yfinance)
  - Fortune Brands Innovations, Inc: price=47.85, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642585…
- **[S2]** FBIN DCF valuation (dcf)
  - Base share price=27.529413012213194, bull=97.74179960396606, bear=-2.6186509944146104
- **[S3]** FBIN put screen (yfinance_options)
  - Expiration 2026-09-18 (DTE 35): 1 candidates; IV=0.4907277490234375, IV rank=None, HV rank=0.30489351671479864. Delta band approximated via % OTM when greeks are unavailable; IV…
- **[S4]** Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance (web) — https://finance.yahoo.com/quote/FBIN/
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S5]** Decoding Fortune Brands Innovations Inc (FBIN): A Strategic SWOT (web) — https://www.gurufocus.com/news/2721234/decoding-fortune-brands-innovations-inc-fbin-a-strategic-swot-insight
  - Market Leadership and Brand Equity: Fortune Brands Innovations Inc FBIN stands out in the market with its strong brand portfolio, including Moen, Therma-Tru, and Master Lock.
- **[S6]** Fortune Brands Innovations, Inc. (FBIN) Stock Price... | Seeking Alpha (web) — https://seekingalpha.com/symbol/FBIN
  - FBIN Fortune Brands Innovations, Inc. Stock Price & Overview.FBIN Cash Flow Statement. FBIN Long Term Solvency. Fortune Brands Innovations, Inc. (FBIN) Frequently Asked Questions.
- **[S7]** FBIN Prix de l'action et Graphique - NYSE:FBIN — TradingView (web) — https://fr.tradingview.com/symbols/NYSE-FBIN/
  - Fortune Brands Innovations, Inc. FBIN New York Stock Exchange.Le rendement des dividendes de Fortune Brands Innovations, Inc. était de 1,95% en 2025, et le ratio de distribution…
- **[S8]** Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript (web) — https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Conference Call. [Operator…
- **[S9]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/FBIN/
  - Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right colum…
- **[S10]** FBIN 10-K (sec)
  - Item 1 chars=72065, Item 1A chars=47867, Item 7 chars=50000, ok=True, source=cache
- **[S11]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for o…
- **[S12]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and th…
- **[S13]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - and Analysis of Financial Condition and Results of Operations. - Introduction  This Management’s Discussion and Analysis of Financial Condition and Results o…
- **[S14]** FBIN Altman Z-score (altman)
  - ok=True; model=classic; Z=2.615824614658668; zone=grey

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- No major structural issues flagged by heuristics.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Options income (`income`)

# FBIN — Planned Research Report

> Not investment advice. Local research draft only.

**Goal:** Screen put/call income opportunities with catalyst awareness
**Mode:** deep
**Template:** income
**Planner:** template

## Plan executed

- **Fundamentals check** (`fundamentals`): get_fundamentals
  - Liquidity, leverage, and volatility context for income overlays. Focus: Screen put/call income opportunities with catalyst awareness
- **Put income screen** (`options`): screen_puts
  - ~30–60 DTE OTM puts targeting ~10–15% annualized premium
- **Recent news & catalysts** (`web_research`): search_web
  - Near-term events that could spoil a short-premium thesis

## Fundamentals [S1]
- Company: Fortune Brands Innovations, Inc
- Sector / industry: Industrials / Building Products & Equipment
- Price: 47.85
- 52-week range: $32.34 – $64.84
- Market cap: $5.71B
- Enterprise value: $8.37B
- Shares outstanding: 119.29M
- Beta: 1.389
- Book equity: $2.39B
- Revenue (latest): $4.46B
- EBITDA (latest): $714.60M
- Free cash flow (latest): $366.80M
- Operating income: $621.40M
- Operating margin: 13.9%
- EV / EBITDA: 11.7x
- ROIC: 10.6%
- FCF yield: 6.4%
- Debt / Equity: 1.1675039772251528
- FCF / share: $3.07
- Revenue / share: $37.41

### Capital structure
- Cash: $264.00M
- Short-term debt: —
- Long-term debt: $2.54B
- Total debt (reported, may include leases): $2.79B
- Funded financial debt (bonds/bank): $2.54B
- Lease liabilities (ASC 842 / capital leases): $243.80M
- Net debt (total − cash): $2.52B
- Funded net debt (funded − cash): $2.28B
- Net debt / EBITDA (reported): 3.5x
- Funded net debt / EBITDA: 3.2x
- Working capital: $902.60M
- Total assets: $6.52B
- Total liabilities: $4.13B
- Retained earnings: $3.13B
- Current ratio: 1.8x

### Growth
- Revenue CAGR: -1.9%
- FCF CAGR: 4.6%
- Latest revenue YoY: -3.2%
- Latest FCF YoY: -22.7%

### Market expectations (yfinance, sparse)
- Mean target: $57.15
- Target range: $48.00 – $70.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $4.46B | $478.60M | $111.80M | $366.80M | $714.60M | $2.54B | $264.00M | $2.28B | $298.80M |
| 2024 | $4.61B | $667.80M | $193.30M | $474.50M | $919.60M | $2.17B | $381.10M | $1.79B | $471.90M |
| 2023 | $4.63B | $1.06B | $256.50M | $799.30M | $803.20M | $2.67B | $366.40M | $2.30B | $404.50M |
| 2022 | $4.72B | $566.30M | $246.10M | $320.20M | $977.90M | $2.07B | $642.50M | $1.43B | $686.70M |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/FBIN_income_revenue_fcf.png)

## Web research — web_research

- Queries: Fortune Brands Innovations, Inc (FBIN) stock news OR headline risk, Fortune Brands Innovations, Inc (FBIN) earnings OR catalyst OR guidance
- Unique hits: 8
- Pages fetched: 3/3

### Web synthesis — web_research
- [HIT] Fortune Brands Innovations (FBIN) News Today - MarketBeat | www.marketbeat.com | https://www.marketbeat.com/stocks/NYSE/FBIN/news/ 1 day ago · What's going on at Fortune Brands Innovations (NYSE:FBIN)?
- Read today's FBIN news from trusted media outlets at MarketBeat.
- [HIT] Fortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc.

### Sources found
- [Fortune Brands Innovations (FBIN) News Today - MarketBeat](https://www.marketbeat.com/stocks/NYSE/FBIN/news/)
  - 1 day ago · What's going on at Fortune Brands Innovations (NYSE:FBIN)? Read today's FBIN news from trusted media outlets at MarketBeat.
- [Fortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc. (FBIN) Stock Price, News ...FBIN | Fortune Brands Innovations Inc. Stock Price & News - WSJFBIN : FORTUNE BRANDS INNOVATIONS, INC. - MSN MoneyFortune Brands Innovations (FBIN) Stock Price & OverviewFortune Brands Innovations - FBIN - Stock Price & News | The ...](https://www.marketbeat.com/stocks/NYSE/FBIN/)
  - 18 hours ago · Should You Buy or Sell Fortune Brands Innovations Stock? Get The Latest FBIN Stock Analysis, Price Target, Dividend Info, Headlines, and Short…
- [Fortune Brands Innovations, Inc. (FBIN) Stock Price, News ...](https://finance.yahoo.com/quote/FBIN/?fr=sycsrp_catchall)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [FBIN | Fortune Brands Innovations Inc. Stock Price & News - WSJ](https://www.wsj.com/market-data/quotes/US/XNYS/FBIN)
  - View the latest Fortune Brands Innovations Inc. (FBIN) stock price, news, historical charts, analyst ratings and financial information from WSJ.
- [FBIN - Fortune Brands Innovations Inc Earnings](https://finviz.com/quote.ashx?t=FBIN&ta=1&p=d&ty=ea)
  - Fortune Brands Innovations, Inc. (FBIN) Q1 2025 Earnings Call Transcript.Fortune Brands Innovations, Inc. operates as a channel leader focused on supercharge…
- [Fortune Brands Innovations (FBIN) Earnings Date and Reports 2025](https://www.marketbeat.com/stocks/NYSE/FBIN/earnings/)
  - FBIN Upcoming Earnings. Fortune Brands Innovations' next earnings date is estimated for Thursday, July 24, 2025, based on past reporting schedules.
- [Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance](https://finance.yahoo.com/quote/FBIN/)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [FBIN Stock Price and Chart — NYSE:FBIN — TradingView](https://www.tradingview.com/symbols/NYSE-FBIN/)
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action. Find market predictions, FBIN financials and market news.

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) stock news OR headline risk: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) earnings OR catalyst OR guidance: No results found.

## Put opportunities (heuristic) [S2]
- Expiration: 2026-09-18 (DTE 35)
- Candidates: 1
- ATM IV (est.): 49.1%
- IV rank: — (1 local samples)
- HV rank (20d realized): 30.5%

- Strike 40.0: premium 0.475, ann. return 0.12383928571428572, IV 0.514653291015625

_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** FBIN fundamentals (yfinance)
  - Fortune Brands Innovations, Inc: price=47.85, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642585…
- **[S2]** FBIN put screen (yfinance_options)
  - Expiration 2026-09-18 (DTE 35): 1 candidates; IV=0.4907277490234375, IV rank=None, HV rank=0.3048935167147984. Delta band approximated via % OTM when greeks are unavailable; IV …
- **[S3]** Fortune Brands Innovations (FBIN) News Today - MarketBeat (web) — https://www.marketbeat.com/stocks/NYSE/FBIN/news/
  - 1 day ago · What's going on at Fortune Brands Innovations (NYSE:FBIN)? Read today's FBIN news from trusted media outlets at MarketBeat.
- **[S4]** Fortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc. (FBIN) Stock Price, News ...FBIN | Fortune Brands Innovations Inc. Stock Price & News - WSJFBIN : FORTUNE BRANDS INNOVATIONS, INC. - MSN MoneyFortune Brands Innovations (FBIN) Stock Price & OverviewFortune Brands Innovations - FBIN - Stock Price & News | The ... (web) — https://www.marketbeat.com/stocks/NYSE/FBIN/
  - 18 hours ago · Should You Buy or Sell Fortune Brands Innovations Stock? Get The Latest FBIN Stock Analysis, Price Target, Dividend Info, Headlines, and Short Interest at MarketB…
- **[S5]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, News ... (web) — https://finance.yahoo.com/quote/FBIN/?fr=sycsrp_catchall
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S6]** FBIN | Fortune Brands Innovations Inc. Stock Price & News - WSJ (web) — https://www.wsj.com/market-data/quotes/US/XNYS/FBIN
  - View the latest Fortune Brands Innovations Inc. (FBIN) stock price, news, historical charts, analyst ratings and financial information from WSJ.
- **[S7]** FBIN - Fortune Brands Innovations Inc Earnings (web) — https://finviz.com/quote.ashx?t=FBIN&ta=1&p=d&ty=ea
  - Fortune Brands Innovations, Inc. (FBIN) Q1 2025 Earnings Call Transcript.Fortune Brands Innovations, Inc. operates as a channel leader focused on supercharged categories in the …
- **[S8]** Fortune Brands Innovations (FBIN) Earnings Date and Reports 2025 (web) — https://www.marketbeat.com/stocks/NYSE/FBIN/earnings/
  - FBIN Upcoming Earnings. Fortune Brands Innovations' next earnings date is estimated for Thursday, July 24, 2025, based on past reporting schedules.
- **[S9]** Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance (web) — https://finance.yahoo.com/quote/FBIN/
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S10]** FBIN Stock Price and Chart — NYSE:FBIN — TradingView (web) — https://www.tradingview.com/symbols/NYSE-FBIN/
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action. Find market predictions, FBIN financials and market news.
- **[S11]** FBIN News Today | Why did Fortune Brands Innovations stock go down today? (web_page) — https://www.marketbeat.com/stocks/NYSE/FBIN/news/
  - FBIN News Today | Why did Fortune Brands Innovations stock go down today? Skip to main content → Your book is inside (From Profits Run) (Ad) Free FBIN Stock Alerts Fortune Brand…
- **[S12]** Fortune Brands Innovations (FBIN) Stock Price, News & Analysis (web_page) — https://www.marketbeat.com/stocks/NYSE/FBIN/
  - Fortune Brands Innovations (FBIN) Stock Price, News & Analysis Skip to main content → The $15 Gold Fund That Pays Up to $1,152/Month (From Investors Alley) (Ad) Free FBIN Stock …
- **[S13]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/FBIN/?fr=sycsrp_catchall
  - Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right colum…

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- No major structural issues flagged by heuristics.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Fast quant (`fast`)

# FBIN — Planned Research Report

> Not investment advice. Local research draft only.

**Goal:** Quick fundamentals + DCF + put screen
**Mode:** fast
**Template:** fast
**Planner:** template

## Plan executed

- **Fundamentals & ratios** (`fundamentals`): get_fundamentals
  - Revenue, FCF, shares, growth rates, ROIC, FCF yield, debt/equity. Focus: Quick fundamentals + DCF + put screen
- **DCF valuation (base / bull / bear)** (`valuation`): run_dcf
  - Intrinsic value from growth, FCF margin, and WACC assumptions
- **Put income screen** (`options`): screen_puts
  - ~30–60 DTE OTM puts targeting ~10–15% annualized premium

## Fundamentals [S1]
- Company: Fortune Brands Innovations, Inc
- Sector / industry: Industrials / Building Products & Equipment
- Price: 47.85
- 52-week range: $32.34 – $64.84
- Market cap: $5.71B
- Enterprise value: $8.37B
- Shares outstanding: 119.29M
- Beta: 1.389
- Book equity: $2.39B
- Revenue (latest): $4.46B
- EBITDA (latest): $714.60M
- Free cash flow (latest): $366.80M
- Operating income: $621.40M
- Operating margin: 13.9%
- EV / EBITDA: 11.7x
- ROIC: 10.6%
- FCF yield: 6.4%
- Debt / Equity: 1.1675039772251528
- FCF / share: $3.07
- Revenue / share: $37.41

### Capital structure
- Cash: $264.00M
- Short-term debt: —
- Long-term debt: $2.54B
- Total debt (reported, may include leases): $2.79B
- Funded financial debt (bonds/bank): $2.54B
- Lease liabilities (ASC 842 / capital leases): $243.80M
- Net debt (total − cash): $2.52B
- Funded net debt (funded − cash): $2.28B
- Net debt / EBITDA (reported): 3.5x
- Funded net debt / EBITDA: 3.2x
- Working capital: $902.60M
- Total assets: $6.52B
- Total liabilities: $4.13B
- Retained earnings: $3.13B
- Current ratio: 1.8x

### Growth
- Revenue CAGR: -1.9%
- FCF CAGR: 4.6%
- Latest revenue YoY: -3.2%
- Latest FCF YoY: -22.7%

### Market expectations (yfinance, sparse)
- Mean target: $57.15
- Target range: $48.00 – $70.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $4.46B | $478.60M | $111.80M | $366.80M | $714.60M | $2.54B | $264.00M | $2.28B | $298.80M |
| 2024 | $4.61B | $667.80M | $193.30M | $474.50M | $919.60M | $2.17B | $381.10M | $1.79B | $471.90M |
| 2023 | $4.63B | $1.06B | $256.50M | $799.30M | $803.20M | $2.67B | $366.40M | $2.30B | $404.50M |
| 2022 | $4.72B | $566.30M | $246.10M | $320.20M | $977.90M | $2.07B | $642.50M | $1.43B | $686.70M |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/FBIN_fast_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/FBIN_fast_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/FBIN_fast_base_fcf_path.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $47.85
- Base revenue: $4.46B
- Shares: 119.29M
- Net debt (Debt−Cash): $2.52B

- Lease liabilities (not in funded DCF bridge): $243.80M
- Reported net debt (incl. leases): $2.52B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">6.2%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$312.39M</td><td class="num">$-2.62</td><td class="num">-105.5%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">8.2%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$3.28B</td><td class="num">$27.53</td><td class="num">-42.5%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">11.2%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$11.66B</td><td class="num">$97.74</td><td class="num">104.3%</td></tr></tbody></table></div>

**Lease-Adjusted / Enterprise Multiplier Note:** Model equity appears negative despite positive operating cash generation (latest FCF $366.80M) when enterprise value is still burdened by lease capitalization and/or a large debt stack. Treat negative equity DCF as a leverage stress illustration — consider enterprise value and lease-adjusted multiples alongside per-share outputs.

**Valuation Model Anomaly Warning (bear):** model equity value is negative after net debt (-312,387,825) — likely net-debt overhang vs unadjusted FCF path; showing $-2.62/sh as a stress illustration.

**Valuation Model Anomaly Warning (bear):** implied downside -105% is extreme versus spot.

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$10.45</td><td class="num">-78%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$23.99</td><td class="num">-50%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$37.54</td><td class="num">-22%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$12.92</td><td class="num">-73%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$27.53</td><td class="num">-42%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$42.14</td><td class="num">-12%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$15.56</td><td class="num">-67%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$31.30</td><td class="num">-35%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$47.03</td><td class="num">-2%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $388.81M (PV $353.46M)
- Year 2: revenue $5.01B, FCF $412.14M (PV $340.61M)
- Year 3: revenue $5.32B, FCF $436.86M (PV $328.22M)
- Year 4: revenue $5.63B, FCF $463.08M (PV $316.29M)
- Year 5: revenue $5.97B, FCF $490.86M (PV $304.79M)
- Terminal value $6.71B (PV $4.17B)

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-18 (DTE 35)
- Candidates: 1
- ATM IV (est.): 49.1%
- IV rank: — (1 local samples)
- HV rank (20d realized): 30.5%

- Strike 40.0: premium 0.475, ann. return 0.12383928571428572, IV 0.514653291015625

_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** FBIN fundamentals (yfinance)
  - Fortune Brands Innovations, Inc: price=47.85, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642585…
- **[S2]** FBIN DCF valuation (dcf)
  - Base share price=27.529413012213194, bull=97.74179960396606, bear=-2.6186509944146104
- **[S3]** FBIN put screen (yfinance_options)
  - Expiration 2026-09-18 (DTE 35): 1 candidates; IV=0.4907277490234375, IV rank=None, HV rank=0.30489351671479814. Delta band approximated via % OTM when greeks are unavailable; IV…

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- No major structural issues flagged by heuristics.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.
