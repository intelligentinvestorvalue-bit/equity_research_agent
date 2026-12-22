# FBIN — Full research pack

> Not investment advice. Local research draft only.

**Templates:** memo, valuation, deep, income, fast
**Generated:** 2026-08-14T20:35:43.557912+00:00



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
- **(7e2) Associate forensics — segments, ops, credit, guidance** (`associate`): analyze_associate
  - Strip boilerplate; extract quantified segment mix, price/volume, debt schedule, guidance
- **(7f) Headwind / tailwind price ranges** (`scenario_ranges`): build_scenario_ranges
  - Medium-term (18–36m) bear/base/bull price bands from catalysts & risks — complements DCF, not a substitute
- **(7g) Altman Z — medium-term bankruptcy risk** (`altman`): run_altman_z
  - Altman Z / Z'' distress screen from balance sheet + market equity; medium-term insolvency risk alongside scenario ranges
- **(8) Quarterly driver correlations** (`drivers`): analyze_drivers
  - Suggestive FCF/revenue/debt vs return correlations (small-n caveats)
- **(9) Thesis memo sections** (`memo`): draft_memo_sections
  - Lead-analyst memo: rating + blended PT, variant perception, segment forensics, credit/leases, UFCF DCF + comps, catalysts & falsifiers

## Fundamentals [S1]
- Company: Fortune Brands Innovations, Inc
- Sector / industry: Industrials / Building Products & Equipment
- Price: 47.84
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

> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). EV → equity bridge is explicit. Impaired equity uses a $0 option floor. Not investment advice; assumptions are editable heuristics.

- Spot price: $47.84
- Base revenue: $4.46B
- Shares: 119.29M
- Net debt (Debt−Cash): $2.52B

- Lease liabilities (not in funded DCF bridge): $243.80M
- Reported net debt (incl. leases): $2.52B


### EV → equity bridge (base)

- PV of explicit UFCF: $2.21B
- PV of terminal value: $5.60B
- **Enterprise value:** $7.82B
- Less net debt (Net debt (Debt−Cash)): $2.52B
- Equity value (raw): $5.29B
- Equity value (published): $5.29B
- Diluted shares: 119.29M

- **Share price:** $44.36

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">9.1%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">$3.22B</td><td class="num">$698.03M</td><td class="num">$5.85</td><td class="num">-87.8%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">11.1%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$7.82B</td><td class="num">$5.29B</td><td class="num">$44.36</td><td class="num">-7.3%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">14.1%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$17.78B</td><td class="num">$15.25B</td><td class="num">$127.84</td><td class="num">167.2%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $410.96M, D&A $194.40M, implied UFCF $493.56M.
- Reported FCF (OCF − |capex|) is $366.80M; DCF projects unlevered FCF, not levered FCF.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$21.37</td><td class="num">-55%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$39.60</td><td class="num">-17%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$57.83</td><td class="num">21%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$24.70</td><td class="num">-48%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$44.36</td><td class="num">-7%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$64.01</td><td class="num">34%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$28.25</td><td class="num">-41%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$49.43</td><td class="num">3%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$70.60</td><td class="num">48%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $523.17M (PV $475.61M)
- Year 2: revenue $5.01B, FCF $554.56M (PV $458.32M)
- Year 3: revenue $5.32B, FCF $587.84M (PV $441.65M)
- Year 4: revenue $5.63B, FCF $623.11M (PV $425.59M)
- Year 5: revenue $5.97B, FCF $660.49M (PV $410.11M)
- Terminal value $9.03B (PV $5.60B)

## Valuation — EV/EBITDA scenarios [S2]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $47.84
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

## Scenario price ranges (headwinds & tailwinds) [S38]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $47.84
- Sparse Street mean target: $57.15
- Anchor multiple: 11.7x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $714.60M
- Probability-weighted midpoint: **$48.25** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793731 target=57.15385  _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Competitive / pricing pressure** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Margin / cost headwind** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Operational / cyber risk** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Macro / demand slowdown** — Fortune Brands Innovations, Inc. (FBIN) Stock Analysis & Valuation | Delvantic June 18, 2026 - Net: modest but persistent headwind, driven by rate-sensitive sector positioning, a d _(source: web)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $366.80M (yield 6.4%) _(source: fundamentals)_
- **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Margin expansion / cost takeout** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for our  _(source: item_1)_
- **Contract / backlog wins** — How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing... In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal review of strategic... _(source: web)_
- **Multiple re-rating / Street upgrades** — Fortune Brands Innovations (FBIN) Analyst Ratings Current and historical analyst ratings for FBIN (FBIN) stock. See upgrades, downgrades, price targets and more from professional s _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.26 | 0.72x | 7.5x | $7.94 | $11.17 | $14.41 | -77% |
| base | 0.47 | 1.00x | 11.7x | $44.10 | $49.01 | $53.92 | +2% |
| bull | 0.26 | 1.21x | 14.8x | $75.13 | $85.82 | $96.52 | +79% |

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

- **Range:** $44.10 – $53.92 (mid $49.01) · EBITDA $714.60M · multiple 11.7x
- Driver: **Positive free cash flow** — FCF $366.80M (yield 6.4%)
- Driver: **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $75.13 – $96.52 (mid $85.82) · EBITDA $864.67M · multiple 14.8x
- Driver: **Positive free cash flow** — FCF $366.80M (yield 6.4%)
- Driver: **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Margin expansion / cost takeout** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e
- Driver: **Contract / backlog wins** — How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing... In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal revie

### Method notes

- Item 1A risks weighted toward headwinds.
- Peer EV/EBITDA band 10.0x–10.0x (median 10.0x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S39]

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

## Peer & factor comps

- Sector / industry: Industrials / Building Products & Equipment
- Peers: —

| Ticker | Mkt cap | EV/EBITDA | P/E | FCF yield | ND/EBITDA | Beta | 1y | Vol |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FBIN | $5.7B | 10.0x | 38.6x | 6.3% | 3.1x | 1.39 | -17.0% | 38.0% |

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

## Associate forensics (segments, ops, credit, guidance)

## Segment breakdown & revenue mix

- While our business segments are responsible for their own performance, we believe our aligned structure and business model, driven by the Fortune Brands Advantage, allows for us to operate with greater efficiency and agility.
- Business Segments We have three business segments: Water Innovations (herein referred to as "Water"), Outdoors and Security.
- Our segments compete on the basis of innovation, fashion, quality, price, service and responsiveness to distributor, retailer and installer needs, as well as end-user consumer preferences.
- Approximately 16% of 2025 net sales were to international markets, and sales to two of the Company’s customers, Lowe’s Companies, Inc.

## Recent operational dynamics

- (“The Home Depot”), each accounted for 11% of our net sales in 2025.
- home centers in the aggregate were approximately 26% of net sales in 2025.
- In 2025, sales to our top te --- e centers in the aggregate were approximately 26% of net sales in 2025.
- In 2025, sales to our top ten customers represented approximately 52% of total sales.

## Balance sheet forensics & refinancing

- Our Water segment manufactures or assembles and sells faucets, accessories, luxury hardware, kitchen sinks and waste disposals, predominantly under the Moen, ROHL, Riobel, Victoria+Albert, Perrin & Rowe, Aqualisa, Shaws, Emtek, Schaub and SpringWell brands.
- Although this segment sells products principally in the U.S., China and Canada, this segment also sells in Europe, Mexico, Southeast Asia and South America.
- Approximately 22% of 2025 net sales were to international markets.
- This segment sells directly through its own sales force and indirectly through independent manufacturer's representatives, primarily to wholesalers, home centers and mass merchandisers.

## Guidance evolution & sentiment

- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.

## 1. Executive Summary & Investment Recommendation

**Rating: NEUTRAL** — local research draft, not a solicitation.
Fortune Brands Innovations, Inc (FBIN) spot $47.84; 12-month blended PT $46.57 (-2.7% vs spot).

- **Triangulation:** DCF base $44.36 (50%) · multiples base $49.01 (35%) · scenario/SOTP mid $48.25 (15% when present).
- **Pillar 1 — cash generation:** revenue $4.46B, FCF $366.80M, FCF yield 6.4%, ROIC 10.6%.
- **Pillar 2 — leverage mix:** funded ND $2.28B (3.19x EBITDA) vs reported ND $2.52B (3.53x) with leases $243.80M.
- **Pillar 3 — operating trajectory:** Rev YoY -3.2%, op. margin 13.9%; 12–18m debate is whether FCF funds reinvestment and funded-debt service.

## 2. Variant Perception & The Core Consensus Debate

- **Street (sparse):** rec=hold, mean target=$57.15.
- **Consensus logic:** price discounts visible leverage and execution; sparse targets should not be treated as a full Street model.
- **Variant edge:** funded-vs-lease split and UFCF bridge can re-rate equity if the market capitalizes ASC 842 as if it were funded debt.
- **Inflections:** funded ND/EBITDA path, FCF vs capex, and whether guidance (if disclosed) diverges from reported margins.

## 3. Segment Performance & Operating Margin Forensics

## Segment breakdown & revenue mix

- While our business segments are responsible for their own performance, we believe our aligned structure and business model, driven by the Fortune Brands Advantage, allows for us to operate with greater efficiency and agility.
- Business Segments We have three business segments: Water Innovations (herein referred to as "Water"), Outdoors and Security.
- Our segments compete on the basis of innovation, fashion, quality, price, service and responsiveness to distributor, retailer and installer needs, as well as end-user consumer preferences.
- Approximately 16% of 2025 net sales were to international markets, and sales to two of the Company’s customers, Lowe’s Companies, Inc.

## Recent operational dynamics

- (“The Home Depot”), each accounted for 11% of our net sales in 2025.
- home centers in the aggregate were approximately 26% of net sales in 2025.
- In 2025, sales to our top te --- e centers in the aggregate were approximately 26% of net sales in 2025.
- In 2025, sales to our top ten customers represented approximately 52% of total sales.

## Balance sheet forensics & refinancing

- Our Water segment manufactures or assembles and sells faucets, accessories, luxury hardware, kitchen sinks and waste disposals, predominantly under the Moen, ROHL, Riobel, Victoria+Albert, Perrin & Rowe, Aqualisa, Shaws, Emtek, Schaub and SpringWell brands.
- Although this segment sells products principally in the U.S., China and Canada, this segment also sells in Europe, Mexico, Southeast Asia and South America.
- Approximately 22% of 2025 net sales were to international markets.
- This segment sells directly through its own sales force and indirectly through independent manufacturer's representatives, primarily to wholesalers, home centers and mass merchandisers.

## Guidance evolution & sentiment

- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.

- Company-level: op. margin 13.9%, ROIC 10.6%.

## 4. Balance Sheet, Credit & Capital Allocation

- Total debt $2.79B · funded debt $2.54B · ASC 842 / capital leases $243.80M · cash $264.00M.
- Reported ND/EBITDA 3.53x; funded ND/EBITDA 3.19x; D/E 1.1675039772251528.
- Liquidity: WC $902.60M, current ratio 1.8422918999626727.
- Interest coverage: interest expense not in free pack — unavailable.
- Covenants / maturity ladder: not disclosed in structured feed — see associate forensics if extracted.
- Capital deployment (buybacks / M&A / organic): not quantified unless filings/web state it.
- Altman Z: 2.615651461512492 (grey; classic). Elevated distress risk over a medium-term window — neither clearly safe nor clearly bankrupt. Stress cash, refinancing, and earnings durability.

## 5. Valuation, Comps & Scenario Sensitivity

- **EV → equity (base):** PV UFCF $2.21B + PV TV $5.60B = EV $7.82B; less reported ND $2.52B → raw equity $5.29B → published $5.29B / $44.36.
- DCF bear/base/bull: $5.85 / $44.36 / $127.84.
- Multiples bear/base/bull: $15.68 / $49.01 / $84.10.
- **Comps vs n/a:** FBIN EV/EBITDA=10.018382920057444 P/E=38.580647 FCF yld=0.06310674429117931 ND/EBITDA=3.0998084059358546.

**3×3 sensitivity (top-line growth × UFCF / operating-margin proxy):**

| Growth case | Margin case | Share price | Upside vs spot |
|---|---|---:|---:|
| growth−30% | margin−30% | $21.37 | -55% |
| growth−30% | base margin | $39.60 | -17% |
| growth−30% | margin+30% | $57.83 | 21% |
| base growth | margin−30% | $24.70 | -48% |
| base growth | base margin | $44.36 | -7% |
| base growth | margin+30% | $64.01 | 34% |
| growth+30% | margin−30% | $28.25 | -41% |
| growth+30% | base margin | $49.43 | 3% |
| growth+30% | margin+30% | $70.60 | 48% |

## 6. Catalyst Roadmap & Falsification Framework

| Window | Catalyst | Notes |
|---|---|---|
| 2026-08-04 | Earnings | Next print from calendar |
| 2026-08-05 | 10-Q | 10-Q |
| 2026-08-04 | 8-K | 8-K |
| 2026-07-30 | 8-K | 8-K |
| 2026-06-29 | 8-K | 8-K |
| 2026-05-07 | 8-K | 8-K |

- Peer tape: n/a.

### Core thesis falsifiers

- Funded ND/EBITDA sustained above 3.19x without EBITDA growth (or >4.0x if funded print was lower).
- FCF negative for two consecutive reported years without a disclosed one-time explanation.
- Blended PT math relies on an option-floor $0 base case remaining the dominant scenario.
- Material covenant / refinancing stress disclosed in 8-K that is not in this extract.

_Source limits: yfinance + SEC extracts + public web. Heuristic peers. Local draft — not investment advice._

## Early proxy tracker

| Proxy | Why it matters | Current signal | Source |
| --- | --- | --- | --- |
| Guidance / outlook | Forward cash/earnings path | Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets Fortune Brands Innovations, Inc. (FBIN) ... The 11 analysts that cover FBIN stock have a consensus rating of "Buy" | Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets |
| Leverage / leases / refinancing | Balance-sheet repair | Fortune Brands Innovations, Inc. (FBIN) Q1 2026 Earnings Call Transcript Greetings, and welcome to the Fortune Brands Innovations First Quarter 2026 Earnings Conference Call. [Oper | Fortune Brands Innovations, Inc. (FBIN) Q1 2026 Earnings Call Transcript |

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
| July 6, 2026 | Web event | FBIN Stock Price Prediction 2025-2026 | Fortune Brands Innovations Inc. Forecast | 24/7 Wall St. |
| Jul 31, 2026 | Web event | Fortune Brands Innovations: Market Conditions Worsen, Use More Caution (Downgrade) | Seeking Alpha |
| May 15, 2026 | Web event | Why Fortune Brands Innovations Stock Is Sliding Now - TipRanks.com |
| July 6, 2026 | Web event | Fortune Brands Innovations, Inc. (FBIN) Analyst Ratings, Estimates & Forecasts - Yahoo Finance |
| July 4, 2026 | Web event | Fortune Brands Innovations (FBIN) | Trefis | Trefis |
| June 18, 2026 | Web event | Fortune Brands Innovations, Inc. (FBIN) Stock Analysis & Valuation | Delvantic |
| Jul 9, 2026 | Web event | Investors - Fortune Brands Innovations |
| Feb 12, 2026 | Web event | Fortune Brands Innovations Announces Fourth Quarter and Full ... |
| January 30 2024 | Web event | Fortune Brands Innovations Inc 's (FBIN) Outlook - CSIMarket |
| Aug 5, 2026 | Web event | Fortune Brands Innovations, Inc.: Industry and Sector Chart ... |
| Aug 5, 2026 | Web event | Fortune Brands Innovations, Inc. (FBIN) Q2 2026 Earnings Call ... |

## Web research — web_analysts

- Queries: Fortune Brands Innovations, Inc (FBIN) stock analyst price target OR consensus, Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street, Fortune Brands Innovations, Inc (FBIN) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers analyst view, Fortune Brands Innovations, Inc (FBIN) guidance OR investor day OR catalyst
- Unique hits: 22
- Pages fetched: 1/3

### Web synthesis — web_analysts
- [HIT] Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets | stockanalysis.com | https://stockanalysis.com/stocks/fbin/forecast/ Fortune Brands Innovations, Inc.
- [HIT] Fortune Brands Innovations (FBIN) Stock Forecast, Price Targets and Analysts Predictions - TipRanks.com | www.tipranks.com | https://www.tipranks.com/stocks/fbin/forecast What is Fortune Brands Innovations’s price target?
- The average price target for Fortune Brands Innovations is 60.71.

### Sources found
- [Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets](https://stockanalysis.com/stocks/fbin/forecast/)
  - Fortune Brands Innovations, Inc. (FBIN) ... The 11 analysts that cover FBIN stock have a consensus rating of "Buy" and an average price target of $75.45, whi…
- [Fortune Brands Innovations (FBIN) Stock Forecast, Price Targets and Analysts Predictions - TipRanks.com](https://www.tipranks.com/stocks/fbin/forecast)
  - What is Fortune Brands Innovations’s price target? The average price target for Fortune Brands Innovations is 60.71. This is based on 9 Wall Streets Analysts…
- [Fortune Brands Innovations (NYSE:FBIN) Stock Forecast & Analyst Predictions - Simply Wall St](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/future)
  - 1 month ago - Net income forecast to grow 40% next year vs 11% growth forecast for Building industry in the US. Consensus price target down from US$63.00 to …
- [FBIN Stock Price Prediction 2025-2026 | Fortune Brands Innovations Inc. Forecast | 24/7 Wall St.](https://247wallst.com/companies/FBIN/price-prediction/)
  - July 6, 2026 - In an optimistic scenario, FBIN could reach as high as $54.39, while our conservative scenario places the floor at $41.91. Wall Street analyst…
- [Is Fortune Brands Innovations, Inc. (NYSE:FBIN) Trading At A 40% Discount?](https://finance.yahoo.com/news/fortune-brands-innovations-inc-nyse-103714111.html)
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Fortune Brands Innovations fair value...
- [Earnings Miss: Fortune Brands Innovations, Inc. Missed EPS By 47% And Analysts...](https://finance.yahoo.com/news/earnings-miss-fortune-brands-innovations-143236041.html)
  - It's shaping up to be a tough period for Fortune Brands Innovations, Inc. (NYSE:FBIN), which a week...
- [How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing...](https://finance.yahoo.com/markets/stocks/articles/investors-reacting-fortune-brands-innovations-120645876.html)
  - In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal review of strategic...
- [Analysts Offer Insights on Industrial Goods Companies: Now (DNOW) and Fortune Brands Innovations (FBIN)](https://www.theglobeandmail.com/investing/markets/stocks/DNOW/pressreleases/3778519/analysts-offer-insights-on-industrial-goods-companies-now-dnow-and-fortune-brands-innovations-fbin/)
  - According to TipRanks.com, Dankert is a 5-star analyst with an average return of 16.4% and a 74.1% success rate. Dankert covers the Industrial Goods sector, …
- [Fortune Brands Innovations: Market Conditions Worsen, Use More Caution (Downgrade) | Seeking Alpha](https://seekingalpha.com/article/4928906-fortune-brands-innovations-as-market-conditions-worsen-more-caution-is-warranted-downgrade)
  - 2 weeks ago - Jul 31, 2026, 4:17 PM ETFortune Brands Innovations, Inc. (FBIN) Stock1 Comment ... Fortune Brands Innovations is downgraded from 'buy' to 'hold…
- [Fortune Brands Innovations (FBIN) Analyst Ratings](https://stockanalysis.com/stocks/fbin/ratings/)
  - Current and historical analyst ratings for FBIN (FBIN) stock. See upgrades, downgrades, price targets and more from professional stock analysts.
- [Why Fortune Brands Innovations Stock Is Sliding Now - TipRanks.com](https://www.tipranks.com/news/catalyst/why-fortune-brands-innovations-stock-is-sliding-now-2)
  - May 15, 2026 - Adding to the negative sentiment, JPMorgan cut its price target on Fortune Brands to $39 while maintaining a Neutral rating. This downgrade, a…
- [Fortune Brands Innovations Drops 5.4% After UBS Maintains Buy - Alphastreet](https://news.alphastreet.com/fortune-brands-innovations-drops-5-4-after-ubs-maintains-buy/amp/)
  - 4 days ago - Fortune Brands Innovations plunged 5.4% on Monday despite overwhelmingly bullish analyst upgrades. Shares of the building products company fell …

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) guidance OR investor day OR catalyst: No results found.

## Web research — web_drivers

- Queries: Fortune Brands Innovations, Inc (FBIN) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers, Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers, Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position, Fortune Brands Innovations, Inc (FBIN) backlog OR contract OR refinancing OR leverage
- Unique hits: 12
- Pages fetched: 2/3

### Web synthesis — web_drivers
- | finance.yahoo.com | https://finance.yahoo.com/quote/FBIN/ Find the latest Fortune Brands Innovations, Inc.
- [HIT] Fortune Brands Innovations Inc (FBIN) AI Stock Analysis | Danelfin | danelfin.com | https://danelfin.com/stock/FBIN FBIN Stock AI Analysis.
- [HIT] FBIN Price Today: Fortune Brands Innovations, Inc.

### Sources found
- [Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote...](https://finance.yahoo.com/quote/FBIN/)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [Fortune Brands Innovations Inc (FBIN) AI Stock Analysis | Danelfin](https://danelfin.com/stock/FBIN)
  - FBIN Stock AI Analysis. Fortune Brands Innovations Inc. #315 of 748 in Industrials.
- [FBIN Price Today: Fortune Brands Innovations, Inc. Stock... | MEXC](https://www.mexc.com/stocks/fbin)
  - What is Fortune Brands Innovations, Inc. (FBIN)? Fortune Brands is a US-based homebuilding products company that sells building-related products serving R&R …
- [Fortune Brands Innovations Inc. (FBIN) - Insider Monkey](https://www.insidermonkey.com/insider-trading/company/fortune+brands+innovations+inc/1519751/)
  - Fortune Brands Innovations, Inc. (NYSE:FBIN) Q2 2025 Earnings Call Transcript. Operator: Good afternoon, everyone. My name is Paul, and I will be your confer…
- [Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript](https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript)
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Confer…
- [FBIN Stock Price | Analyst Target 48.56 & Hold Consensus](https://www.etoro.com/markets/fbin)
  - Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro. Get insights into market trends and stock performance.
- [FBIN Stock Price and Chart — NYSE:FBIN — TradingView](https://www.tradingview.com/symbols/NYSE-FBIN/)
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action. Find market predictions, FBIN financials and market news.
- [Fortune Brands Innovations Inc 's (FBIN) Outlook - CSIMarket](https://csimarket.com/stocks/FBIN-Outlook.html)
  - search. Fortune Brands Innovations Inc (NYSE: FBIN).On January 30 2024 the Fortune Brands Innovations Inc provided following guidance. our strategic initiati…
- [Investor Presentation - Fortune Brands Innovations](https://www.fbin.com/investors/investor-presentation/)
  - Download the latest Investor Presentation to learn more about Fortune Brands Innovations.
- [Investors - Fortune Brands Innovations](https://www.fbin.com/investors/)
  - Jul 9, 2026 · With our focus on brand, innovation, and channel and recent multi-year transformation, Fortune Brands has opportunities to advance digital and …
- [Fortune Brands Innovations, Inc.: Industry and Sector Chart ...](https://www.marketscreener.com/quote/stock/FORTUNE-BRANDS-INNOVATION-9016938/graphics-sector/)
  - Aug 5, 2026 · Fortune Brands Innovations, Inc.: Industry and sector chart comparison Homebuilding & Construction Supplies Stock Fortune Brands Innovations, I…
- [Fortune Brands Innovations, Inc. (FBIN) Q2 2026 Earnings Call ...](https://seekingalpha.com/article/4930451-fortune-brands-innovations-inc-fbin-q2-2026-earnings-call-transcript)
  - Aug 5, 2026 · Fortune Brands Innovations, Inc. (FBIN) Q2 2026 Earnings Call August 4, 2026 5:00 PM EDTCompany ParticipantsCurt Worthington - Vice President o…

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S25]
- Filing: 10-K dated 2026-02-23 for —
- Accession: 0001193125-26-063960
- Local extraction: succeeded (Item 1: 72,065 chars; Item 1A: 47,867 chars; Item 7: 50,000 chars)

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
  - Fortune Brands Innovations, Inc: price=47.84, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642719…
- **[S2]** FBIN EV/EBITDA valuation (multiples)
  - Base implied price=49.01075780233539, multiple=11.714750584942625
- **[S3]** FBIN DCF valuation (dcf)
  - Base share price=44.356708950000844, bull=127.84436453274107, bear=5.851399206742651
- **[S4]** FBIN peer comps (peers)
  - Peers: ; rows=1
- **[S5]** FBIN earnings history (earnings)
  - rows=12; next=2026-08-04
- **[S6]** Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets (web) — https://stockanalysis.com/stocks/fbin/forecast/
  - Fortune Brands Innovations, Inc. (FBIN) ... The 11 analysts that cover FBIN stock have a consensus rating of "Buy" and an average price target of $75.45, which forecasts a 56.02…
- **[S7]** Fortune Brands Innovations (FBIN) Stock Forecast, Price Targets and Analysts Predictions - TipRanks.com (web) — https://www.tipranks.com/stocks/fbin/forecast
  - What is Fortune Brands Innovations’s price target? The average price target for Fortune Brands Innovations is 60.71. This is based on 9 Wall Streets Analysts 12-month price targ…
- **[S8]** Fortune Brands Innovations (NYSE:FBIN) Stock Forecast & Analyst Predictions - Simply Wall St (web) — https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/future
  - 1 month ago - Net income forecast to grow 40% next year vs 11% growth forecast for Building industry in the US. Consensus price target down from US$63.00 to US$59.60. Share pric…
- **[S9]** FBIN Stock Price Prediction 2025-2026 | Fortune Brands Innovations Inc. Forecast | 24/7 Wall St. (web) — https://247wallst.com/companies/FBIN/price-prediction/
  - July 6, 2026 - In an optimistic scenario, FBIN could reach as high as $54.39, while our conservative scenario places the floor at $41.91. Wall Street analyst sentiment shows 4 B…
- **[S10]** Is Fortune Brands Innovations, Inc. (NYSE:FBIN) Trading At A 40% Discount? (web) — https://finance.yahoo.com/news/fortune-brands-innovations-inc-nyse-103714111.html
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Fortune Brands Innovations fair value...
- **[S11]** Earnings Miss: Fortune Brands Innovations, Inc. Missed EPS By 47% And Analysts... (web) — https://finance.yahoo.com/news/earnings-miss-fortune-brands-innovations-143236041.html
  - It's shaping up to be a tough period for Fortune Brands Innovations, Inc. (NYSE:FBIN), which a week...
- **[S12]** How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing... (web) — https://finance.yahoo.com/markets/stocks/articles/investors-reacting-fortune-brands-innovations-120645876.html
  - In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal review of strategic...
- **[S13]** Analysts Offer Insights on Industrial Goods Companies: Now (DNOW) and Fortune Brands Innovations (FBIN) (web) — https://www.theglobeandmail.com/investing/markets/stocks/DNOW/pressreleases/3778519/analysts-offer-insights-on-industrial-goods-companies-now-dnow-and-fortune-brands-innovations-fbin/
  - According to TipRanks.com, Dankert is a 5-star analyst with an average return of 16.4% and a 74.1% success rate. Dankert covers the Industrial Goods sector, focusing on stocks s…
- **[S14]** Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets (web_page) — https://stockanalysis.com/stocks/fbin/forecast/
  - Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets Collapse Fortune Brands Innovations, Inc. (FBIN) NYSE: FBIN · Real-Time Price · USD Full Chart Watchlist Alerts …
- **[S15]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote... (web) — https://finance.yahoo.com/quote/FBIN/
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S16]** Fortune Brands Innovations Inc (FBIN) AI Stock Analysis | Danelfin (web) — https://danelfin.com/stock/FBIN
  - FBIN Stock AI Analysis. Fortune Brands Innovations Inc. #315 of 748 in Industrials.
- **[S17]** FBIN Price Today: Fortune Brands Innovations, Inc. Stock... | MEXC (web) — https://www.mexc.com/stocks/fbin
  - What is Fortune Brands Innovations, Inc. (FBIN)? Fortune Brands is a US-based homebuilding products company that sells building-related products serving R&R and new construction…
- **[S18]** Fortune Brands Innovations Inc. (FBIN) - Insider Monkey (web) — https://www.insidermonkey.com/insider-trading/company/fortune+brands+innovations+inc/1519751/
  - Fortune Brands Innovations, Inc. (NYSE:FBIN) Q2 2025 Earnings Call Transcript. Operator: Good afternoon, everyone. My name is Paul, and I will be your conference operator today.
- **[S19]** Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript (web) — https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Conference Call. [Operator…
- **[S20]** FBIN Stock Price | Analyst Target 48.56 & Hold Consensus (web) — https://www.etoro.com/markets/fbin
  - Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro. Get insights into market trends and stock performance.
- **[S21]** FBIN Stock Price and Chart — NYSE:FBIN — TradingView (web) — https://www.tradingview.com/symbols/NYSE-FBIN/
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action. Find market predictions, FBIN financials and market news.
- **[S22]** Fortune Brands Innovations Inc 's (FBIN) Outlook - CSIMarket (web) — https://csimarket.com/stocks/FBIN-Outlook.html
  - search. Fortune Brands Innovations Inc (NYSE: FBIN).On January 30 2024 the Fortune Brands Innovations Inc provided following guidance. our strategic initiatives. For the full ye…
- **[S23]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/FBIN/
  - Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right colum…
- **[S24]** FBIN Price Today: Fortune Brands Innovations, Inc. Stock Price, Quote & Chart | MEXC (web_page) — https://www.mexc.com/stocks/fbin
  - FBIN Price Today: Fortune Brands Innovations, Inc. Stock Price, Quote & Chart | MEXC Buy Crypto Markets Spot Futures SNDK Earn Event Center Rewards Hub More $1,000,000 TradFi Ga…
- **[S25]** FBIN 10-K (sec)
  - Item 1 chars=72065, Item 1A chars=47867, Item 7 chars=50000, ok=True, source=edgartools
- **[S26]** FBIN 10-Q 2026-08-05 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526335205/fbin-20260627.htm
  - 10-Q
- **[S27]** FBIN 8-K 2026-08-04 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526332793/fbin-20260804.htm
  - 8-K
- **[S28]** FBIN 8-K 2026-07-30 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526326086/fbin-20260724.htm
  - 8-K
- **[S29]** FBIN 8-K 2026-06-29 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526286962/fbin-20260628.htm
  - 8-K
- **[S30]** FBIN 8-K 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526212065/fbin-20260505.htm
  - 8-K
- **[S31]** FBIN 10-Q 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526211916/fbin-20260328.htm
  - 10-Q
- **[S32]** FBIN 8-K 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526211899/fbin-20260507.htm
  - 8-K
- **[S33]** FBIN 8-K 2026-03-16 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526108647/d96678d8k.htm
  - 8-K
- **[S34]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for o…
- **[S35]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and th…
- **[S36]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - and Analysis of Financial Condition and Results of Operations. - Introduction  This Management’s Discussion and Analysis of Financial Condition and Results o…
- **[S37]** FBIN associate forensics (associate)
  - mode=rules
- **[S38]** FBIN scenario price ranges (scenarios)
  - ok=True; base mid=49.01075780233539; headwinds=6; tailwinds=6
- **[S39]** FBIN Altman Z-score (altman)
  - ok=True; model=classic; Z=2.615651461512492; zone=grey
- **[S40]** FBIN driver analysis (drivers)
  - ok=True; drivers=7
- **[S41]** FBIN memo sections (memo)
  - mode=rules; proxies=2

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
- Price: 47.84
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

> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). EV → equity bridge is explicit. Impaired equity uses a $0 option floor. Not investment advice; assumptions are editable heuristics.

- Spot price: $47.84
- Base revenue: $4.46B
- Shares: 119.29M
- Net debt (Debt−Cash): $2.52B

- Lease liabilities (not in funded DCF bridge): $243.80M
- Reported net debt (incl. leases): $2.52B


### EV → equity bridge (base)

- PV of explicit UFCF: $2.21B
- PV of terminal value: $5.60B
- **Enterprise value:** $7.82B
- Less net debt (Net debt (Debt−Cash)): $2.52B
- Equity value (raw): $5.29B
- Equity value (published): $5.29B
- Diluted shares: 119.29M

- **Share price:** $44.36

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">9.1%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">$3.22B</td><td class="num">$698.03M</td><td class="num">$5.85</td><td class="num">-87.8%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">11.1%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$7.82B</td><td class="num">$5.29B</td><td class="num">$44.36</td><td class="num">-7.3%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">14.1%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$17.78B</td><td class="num">$15.25B</td><td class="num">$127.84</td><td class="num">167.2%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $410.96M, D&A $194.40M, implied UFCF $493.56M.
- Reported FCF (OCF − |capex|) is $366.80M; DCF projects unlevered FCF, not levered FCF.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$21.37</td><td class="num">-55%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$39.60</td><td class="num">-17%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$57.83</td><td class="num">21%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$24.70</td><td class="num">-48%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$44.36</td><td class="num">-7%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$64.01</td><td class="num">34%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$28.25</td><td class="num">-41%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$49.43</td><td class="num">3%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$70.60</td><td class="num">48%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $523.17M (PV $475.61M)
- Year 2: revenue $5.01B, FCF $554.56M (PV $458.32M)
- Year 3: revenue $5.32B, FCF $587.84M (PV $441.65M)
- Year 4: revenue $5.63B, FCF $623.11M (PV $425.59M)
- Year 5: revenue $5.97B, FCF $660.49M (PV $410.11M)
- Terminal value $9.03B (PV $5.60B)

## Valuation — EV/EBITDA scenarios [S3]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $47.84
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

- Spot: $47.84
- Sparse Street mean target: $57.15
- Anchor multiple: 11.7x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $714.60M
- Probability-weighted midpoint: **$47.86** (heuristic weights, not a rating)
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
- **Multiple re-rating / Street upgrades** — FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings Skip to main content Fortune Brands Innova _(source: web_page)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.26 | 0.74x | 7.7x | $9.68 | $13.11 | $16.54 | -73% |
| base | 0.47 | 1.00x | 11.7x | $44.10 | $49.01 | $53.92 | +2% |
| bull | 0.26 | 1.19x | 14.5x | $72.03 | $82.39 | $92.74 | +72% |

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

- **Range:** $44.10 – $53.92 (mid $49.01) · EBITDA $714.60M · multiple 11.7x
- Driver: **Positive free cash flow** — FCF $366.80M (yield 6.4%)
- Driver: **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $72.03 – $92.74 (mid $82.39) · EBITDA $850.37M · multiple 14.5x
- Driver: **Positive free cash flow** — FCF $366.80M (yield 6.4%)
- Driver: **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Margin expansion / cost takeout** — ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or e
- Driver: **Multiple re-rating / Street upgrades** — FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings Skip to main content F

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

## Web research — web_analysts

- Queries: Fortune Brands Innovations, Inc (FBIN) stock analyst price target OR consensus, Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street, Fortune Brands Innovations, Inc (FBIN) Estimate intrinsic value under base / bull / bear scenarios analyst view
- Unique hits: 12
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
- [Fortune Brands Innovations, Inc.: Target Price Consensus and...](https://www.marketscreener.com/quote/stock/FORTUNE-BRANDS-INNOVATION-9016938/consensus/)
  - Consensus Fortune Brands Innovations, Inc. Stocks. FBIN. US34964C1062.Evolution of the Target Price: Fortune Brands Innovations, Inc.
- [FBIN Stock Forecast: Analyst Ratings, Predictions & Price Target 2026](https://public.com/stocks/fbin/forecast-price-target)
  - FBIN • Forecast. Stocks. Fortune Brands Innovations Inc.Get the latest FBIN stock forecast, including analyst ratings and price predictions, with real-time A…
- [Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance](https://finance.yahoo.com/quote/FBIN/)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [Fortune Brands Innovations (NYSE:FBIN) - Stock... - Simply Wall St](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations)
  - Fortune Brands Innovations, Inc.NYSE:FBIN Stock Report. Market Cap US$6.1b.Our industry and section metrics are calculated every 6 hours by Simply Wall St, d…
- [FBIN Stock Price | Fortune Brands Innovations Inc.... | MarketWatch](https://www.marketwatch.com/investing/stock/fbin)
  - FBIN | Complete Fortune Brands Innovations Inc. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.
- [FBIN Intrinsic Valuation and Fundamental Analysis - Fortune...](https://www.alphaspread.com/security/nyse/fbin/summary)
  - Fortune Brands Innovations Inc (NYSE:FBIN) Intrinsic Valuation. Check if FBIN is overvalued or undervalued under the Bear Case, Base Case, and Bull Case.Alte…
- [FBIN Stock Price and Chart — NYSE:FBIN — TradingView](https://www.tradingview.com/symbols/NYSE-FBIN/)
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action.
- [Estimating The Intrinsic Value Of Fortune Brands Innovations, Inc....](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/estimating-the-intrinsic-value-of-fortune-brands-innovations)
  - Fortune Brands Innovations' estimated fair value is US$93.63 based on 2 Stage Free Cash Flow to Equity. Fortune Brands Innovations' US$78.87 share price indi…
- [Bear of the day: Fortune Brands Innovation Inc. (FBIN)](https://www.msn.com/en-us/money/topstocks/bear-of-the-day-fortune-brands-innovation-inc-fbin/ar-AA20k6NF?ocid=BingNewsVerp)
  - Fortune Brands Innovation Inc. (FBIN) has endured a difficult stretch over the past several years, with shares down nearly 30% year to date and more than 50%…
- [Market Favored Fortune Brands Innovations (FBIN) Despite Soft Earnings](https://www.insidermonkey.com/blog/market-favored-fortune-brands-innovations-fbin-despite-soft-earnings-1800589/)
  - Longleaf Partners, managed by Southeastern Asset Management, released its second-quarter 2026 investor letter for its “Partners Fund”. A copy of the letter c…

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) stock analyst price target OR consensus: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street: No results found.

## Web research — web_drivers

- Queries: Fortune Brands Innovations, Inc (FBIN) Estimate intrinsic value under base / bull / bear scenarios, Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers, Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position
- Unique hits: 14
- Pages fetched: 2/3

### Web synthesis — web_drivers
- [HIT] FBIN Intrinsic Valuation and Fundamental Analysis - Fortune Brands...
- | www.alphaspread.com | https://www.alphaspread.com/security/nyse/fbin/summary Fortune Brands Innovations Inc (NYSE:FBIN) Intrinsic Valuation.
- - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/FBIN/ Find the latest Fortune Brands Innovations, Inc.

### Sources found
- [FBIN Intrinsic Valuation and Fundamental Analysis - Fortune Brands...](https://www.alphaspread.com/security/nyse/fbin/summary)
  - Fortune Brands Innovations Inc (NYSE:FBIN) Intrinsic Valuation. Check if FBIN is overvalued or undervalued under the Bear Case, Base Case, and Bull Case.FBIN…
- [Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance](https://finance.yahoo.com/quote/FBIN/)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [FBIN Stock Price and Chart — NYSE:FBIN — TradingView](https://www.tradingview.com/symbols/NYSE-FBIN/)
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action. Find market predictions, FBIN financials and market news.
- [Estimating The Intrinsic Value Of Fortune Brands Innovations, Inc....](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/estimating-the-intrinsic-value-of-fortune-brands-innovations)
  - Fortune Brands Innovations' estimated fair value is US$93.63 based on 2 Stage Free Cash Flow to Equity.Does the December share price for Fortune Brands Innov…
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
  - 2 days ago · Stock forecasts and analyst price target predictions for Fortune Brands Innovations, Inc. (FBIN) stock, with detailed revenue and earnings estim…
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
  - Fortune Brands Innovations, Inc: price=47.84, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642719…
- **[S2]** FBIN DCF valuation (dcf)
  - Base share price=44.356708950000844, bull=127.84436453274107, bear=5.851399206742651
- **[S3]** FBIN EV/EBITDA valuation (multiples)
  - Base implied price=49.01075780233539, multiple=11.714750584942625
- **[S4]** FBIN Stock Price | Analyst Target 48.56 & Hold Consensus (web) — https://www.etoro.com/markets/fbin
  - Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro. Get insights into market trends and stock performance.
- **[S5]** FBIN Stock Price Target | Fortune Brands Innovations Analyst... (web) — https://www.pricetargets.com/NYSE/FBIN/
  - Sign Up. Fortune Brands Innovations - FBIN Stock Price Target and Predictions.Consensus Price Target: $54.62. Forecasted Upside: 10.66%. Number of Analysts: 16.
- **[S6]** Fortune Brands Innovations, Inc.: Target Price Consensus and... (web) — https://www.marketscreener.com/quote/stock/FORTUNE-BRANDS-INNOVATION-9016938/consensus/
  - Consensus Fortune Brands Innovations, Inc. Stocks. FBIN. US34964C1062.Evolution of the Target Price: Fortune Brands Innovations, Inc.
- **[S7]** FBIN Stock Forecast: Analyst Ratings, Predictions & Price Target 2026 (web) — https://public.com/stocks/fbin/forecast-price-target
  - FBIN • Forecast. Stocks. Fortune Brands Innovations Inc.Get the latest FBIN stock forecast, including analyst ratings and price predictions, with real-time AI-powered fundamenta…
- **[S8]** Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance (web) — https://finance.yahoo.com/quote/FBIN/
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.Asia Markets. Cr…
- **[S9]** Fortune Brands Innovations (NYSE:FBIN) - Stock... - Simply Wall St (web) — https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations
  - Fortune Brands Innovations, Inc.NYSE:FBIN Stock Report. Market Cap US$6.1b.Our industry and section metrics are calculated every 6 hours by Simply Wall St, details of our proces…
- **[S10]** FBIN Stock Price | Fortune Brands Innovations Inc.... | MarketWatch (web) — https://www.marketwatch.com/investing/stock/fbin
  - FBIN | Complete Fortune Brands Innovations Inc. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.
- **[S11]** FBIN Intrinsic Valuation and Fundamental Analysis - Fortune... (web) — https://www.alphaspread.com/security/nyse/fbin/summary
  - Fortune Brands Innovations Inc (NYSE:FBIN) Intrinsic Valuation. Check if FBIN is overvalued or undervalued under the Bear Case, Base Case, and Bull Case.Alternatives to FBIN. Fu…
- **[S12]** FBIN Stock Price | Analyst Target 53.14 & Hold Consensus (web_page) — https://www.etoro.com/markets/fbin
  - FBIN Stock Price | Analyst Target 53.14 & Hold Consensus Fortune Brands Innovations Inc FBIN ‎$‎47.83 -0.60 (-1.24%) (1D) • Delayed prices by NASDAQ • in USD Analyst Forecast Co…
- **[S13]** FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings (web_page) — https://www.pricetargets.com/NYSE/FBIN/
  - FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings Skip to main content Fortune Brands Innovations - FBIN Stock Price Target and Predictions Target and Analyst…
- **[S14]** Fortune Brands Innovations, Inc.: Target Price Consensus and Analysts Recommendations | FBIN | US34964C1062 | MarketScreener (web_page) — https://www.marketscreener.com/quote/stock/FORTUNE-BRANDS-INNOVATION-9016938/consensus/
  - Fortune Brands Innovations, Inc.: Target Price Consensus and Analysts Recommendations | FBIN | US34964C1062 | MarketScreener FORTUNE BRANDS INNOVATIONS, INC. Add to a list PDF R…
- **[S15]** FBIN Intrinsic Valuation and Fundamental Analysis - Fortune Brands... (web) — https://www.alphaspread.com/security/nyse/fbin/summary
  - Fortune Brands Innovations Inc (NYSE:FBIN) Intrinsic Valuation. Check if FBIN is overvalued or undervalued under the Bear Case, Base Case, and Bull Case.FBIN intrinsic value, co…
- **[S16]** Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance (web) — https://finance.yahoo.com/quote/FBIN/
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S17]** FBIN Stock Price and Chart — NYSE:FBIN — TradingView (web) — https://www.tradingview.com/symbols/NYSE-FBIN/
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action. Find market predictions, FBIN financials and market news.
- **[S18]** Estimating The Intrinsic Value Of Fortune Brands Innovations, Inc.... (web) — https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations/news/estimating-the-intrinsic-value-of-fortune-brands-innovations
  - Fortune Brands Innovations' estimated fair value is US$93.63 based on 2 Stage Free Cash Flow to Equity.Does the December share price for Fortune Brands Innovations, Inc. (NYSE:F…
- **[S19]** Blackbaud and Fortune Brands Innovations have been highlighted as Zacks Bull and Bear of the Day (web) — https://www.nasdaq.com/articles/blackbaud-and-fortune-brands-innovations-have-been-highlighted-zacks-bull-and-bear-day
  - Amid the immense correction in software stocks, investors scoping out buy-the-dip targets may want to consider Blackbaud, which currently lands a Zacks Rank #1 (Strong Buy) and …
- **[S20]** Bear of the day: Fortune Brands Innovation Inc. (FBIN) (web) — https://www.msn.com/en-us/money/topstocks/bear-of-the-day-fortune-brands-innovation-inc-fbin/ar-AA20k6NF?ocid=BingNewsVerp
  - Fortune Brands Innovation Inc. (FBIN) has endured a difficult stretch over the past several years, with shares down nearly 30% year to date and more than 50% from their 2021 hig…
- **[S21]** Market Favored Fortune Brands Innovations (FBIN) Despite Soft Earnings (web) — https://www.insidermonkey.com/blog/market-favored-fortune-brands-innovations-fbin-despite-soft-earnings-1800589/
  - Longleaf Partners, managed by Southeastern Asset Management, released its second-quarter 2026 investor letter for its “Partners Fund”. A copy of the letter can be downloaded her…
- **[S22]** Investors - Fortune Brands Innovations (web) — https://www.fbin.com/investors/
  - Jul 9, 2026 · With our focus on brand, innovation, and channel and recent multi-year transformation, Fortune Brands has opportunities to advance digital and connected products t…
- **[S23]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/FBIN/
  - Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right colum…
- **[S24]** FBIN Stock Price and Chart — NYSE:FBIN — TradingView (web_page) — https://www.tradingview.com/symbols/NYSE-FBIN/
  - FBIN Stock Price and Chart — NYSE:FBIN — TradingView Search EN Get started Fortune Brands Innovations, Inc. FBIN New York Stock Exchange FBIN New York Stock Exchange FBIN New Yo…
- **[S25]** FBIN 10-K (sec)
  - Item 1 chars=72065, Item 1A chars=47867, Item 7 chars=50000, ok=True, source=cache
- **[S26]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for o…
- **[S27]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and th…
- **[S28]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - and Analysis of Financial Condition and Results of Operations. - Introduction  This Management’s Discussion and Analysis of Financial Condition and Results o…
- **[S29]** FBIN scenario price ranges (scenarios)
  - ok=True; base mid=49.01075780233539; headwinds=5; tailwinds=5
- **[S30]** FBIN Altman Z-score (altman)
  - ok=True; model=classic; Z=2.615651461512492; zone=grey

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
- **Associate forensics** (`associate`): analyze_associate
  - Quantified segments, ops, credit, and guidance from filings/transcripts
- **Altman Z — medium-term bankruptcy risk** (`altman`): run_altman_z
  - Distress screen (classic Z / Z'') for medium-term solvency risk

## Fundamentals [S1]
- Company: Fortune Brands Innovations, Inc
- Sector / industry: Industrials / Building Products & Equipment
- Price: 47.84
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

> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). EV → equity bridge is explicit. Impaired equity uses a $0 option floor. Not investment advice; assumptions are editable heuristics.

- Spot price: $47.84
- Base revenue: $4.46B
- Shares: 119.29M
- Net debt (Debt−Cash): $2.52B

- Lease liabilities (not in funded DCF bridge): $243.80M
- Reported net debt (incl. leases): $2.52B


### EV → equity bridge (base)

- PV of explicit UFCF: $2.21B
- PV of terminal value: $5.60B
- **Enterprise value:** $7.82B
- Less net debt (Net debt (Debt−Cash)): $2.52B
- Equity value (raw): $5.29B
- Equity value (published): $5.29B
- Diluted shares: 119.29M

- **Share price:** $44.36

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">9.1%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">$3.22B</td><td class="num">$698.03M</td><td class="num">$5.85</td><td class="num">-87.8%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">11.1%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$7.82B</td><td class="num">$5.29B</td><td class="num">$44.36</td><td class="num">-7.3%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">14.1%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$17.78B</td><td class="num">$15.25B</td><td class="num">$127.84</td><td class="num">167.2%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $410.96M, D&A $194.40M, implied UFCF $493.56M.
- Reported FCF (OCF − |capex|) is $366.80M; DCF projects unlevered FCF, not levered FCF.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$21.37</td><td class="num">-55%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$39.60</td><td class="num">-17%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$57.83</td><td class="num">21%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$24.70</td><td class="num">-48%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$44.36</td><td class="num">-7%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$64.01</td><td class="num">34%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$28.25</td><td class="num">-41%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$49.43</td><td class="num">3%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$70.60</td><td class="num">48%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $523.17M (PV $475.61M)
- Year 2: revenue $5.01B, FCF $554.56M (PV $458.32M)
- Year 3: revenue $5.32B, FCF $587.84M (PV $441.65M)
- Year 4: revenue $5.63B, FCF $623.11M (PV $425.59M)
- Year 5: revenue $5.97B, FCF $660.49M (PV $410.11M)
- Terminal value $9.03B (PV $5.60B)

## Altman Z-score (medium-term bankruptcy risk) [S15]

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

## Associate forensics (segments, ops, credit, guidance)

## Segment breakdown & revenue mix

- While our business segments are responsible for their own performance, we believe our aligned structure and business model, driven by the Fortune Brands Advantage, allows for us to operate with greater efficiency and agility.
- Business Segments We have three business segments: Water Innovations (herein referred to as "Water"), Outdoors and Security.
- Our segments compete on the basis of innovation, fashion, quality, price, service and responsiveness to distributor, retailer and installer needs, as well as end-user consumer preferences.
- Approximately 16% of 2025 net sales were to international markets, and sales to two of the Company’s customers, Lowe’s Companies, Inc.

## Recent operational dynamics

- (“The Home Depot”), each accounted for 11% of our net sales in 2025.
- home centers in the aggregate were approximately 26% of net sales in 2025.
- In 2025, sales to our top te --- e centers in the aggregate were approximately 26% of net sales in 2025.
- In 2025, sales to our top ten customers represented approximately 52% of total sales.

## Balance sheet forensics & refinancing

- Our Water segment manufactures or assembles and sells faucets, accessories, luxury hardware, kitchen sinks and waste disposals, predominantly under the Moen, ROHL, Riobel, Victoria+Albert, Perrin & Rowe, Aqualisa, Shaws, Emtek, Schaub and SpringWell brands.
- Although this segment sells products principally in the U.S., China and Canada, this segment also sells in Europe, Mexico, Southeast Asia and South America.
- Approximately 22% of 2025 net sales were to international markets.
- This segment sells directly through its own sales force and indirectly through independent manufacturer's representatives, primarily to wholesalers, home centers and mass merchandisers.

## Guidance evolution & sentiment

- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.

## Web research — web_research

- Queries: Fortune Brands Innovations, Inc (FBIN) Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A
- Unique hits: 5
- Pages fetched: 1/3

### Web synthesis — web_research
- [HIT] 0000950170-25-026763 - 10-K - Fortune Brands Innovations, Inc.
- | ir.fbin.com | https://ir.fbin.com/sec-filings/sec-filing/10-k/0000950170-25-026763 Dec 28, 2024 · FORTUNE BRANDS INNOVATIONS, INC.
- | app.edgar.tools | https://app.edgar.tools/companies/FBIN All of Fortune Brands Innovations, Inc.'s EDGAR filings — 10-K annual reports, 10-Q quarterly reports, 8-K material events, and insider transactions — are listed on this page, sourced live from SEC EDGAR.

### Sources found
- [0000950170-25-026763 - 10-K - Fortune Brands Innovations, Inc.](https://ir.fbin.com/sec-filings/sec-filing/10-k/0000950170-25-026763)
  - Dec 28, 2024 · FORTUNE BRANDS INNOVATIONS, INC.
- [Fortune Brands Innovations, Inc. (FBIN) SEC EDGAR Filings ...](https://app.edgar.tools/companies/FBIN)
  - All of Fortune Brands Innovations, Inc.'s EDGAR filings — 10-K annual reports, 10-Q quarterly reports, 8-K material events, and insider transactions — are li…
- [FBIN SEC Filings - Fortune Brands Innovations, Inc. 10-K, 10 ...](https://www.stocktitan.net/sec-filings/FBIN/)
  - 4 days ago · Welcome to our dedicated page for Fortune Brands Innovations SEC filings (Ticker: FBIN), a comprehensive resource for investors and traders seek…
- [Investors - Fortune Brands Innovations](https://www.fbin.com/investors/)
  - Jul 9, 2026 · With our focus on brand, innovation, and channel and recent multi-year transformation, Fortune Brands has opportunities to advance digital and …
- [Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript](https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript)
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Confer…

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-18 (DTE 35)
- Candidates: 0
- ATM IV (est.): 49.0%
- IV rank: — (1 local samples)
- HV rank (20d realized): 30.5%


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
  - Fortune Brands Innovations, Inc: price=47.84, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642719…
- **[S2]** FBIN DCF valuation (dcf)
  - Base share price=44.356708950000844, bull=127.84436453274107, bear=5.851399206742651
- **[S3]** FBIN put screen (yfinance_options)
  - Expiration 2026-09-18 (DTE 35): 0 candidates; IV=0.4897511962890626, IV rank=None, HV rank=0.30498110232828485. Delta band approximated via % OTM when greeks are unavailable; IV…
- **[S4]** 0000950170-25-026763 - 10-K - Fortune Brands Innovations, Inc. (web) — https://ir.fbin.com/sec-filings/sec-filing/10-k/0000950170-25-026763
  - Dec 28, 2024 · FORTUNE BRANDS INNOVATIONS, INC.
- **[S5]** Fortune Brands Innovations, Inc. (FBIN) SEC EDGAR Filings ... (web) — https://app.edgar.tools/companies/FBIN
  - All of Fortune Brands Innovations, Inc.'s EDGAR filings — 10-K annual reports, 10-Q quarterly reports, 8-K material events, and insider transactions — are listed on this page, s…
- **[S6]** FBIN SEC Filings - Fortune Brands Innovations, Inc. 10-K, 10 ... (web) — https://www.stocktitan.net/sec-filings/FBIN/
  - 4 days ago · Welcome to our dedicated page for Fortune Brands Innovations SEC filings (Ticker: FBIN), a comprehensive resource for investors and traders seeking official regulat…
- **[S7]** Investors - Fortune Brands Innovations (web) — https://www.fbin.com/investors/
  - Jul 9, 2026 · With our focus on brand, innovation, and channel and recent multi-year transformation, Fortune Brands has opportunities to advance digital and connected products t…
- **[S8]** Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript (web) — https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Conference Call. [Operator…
- **[S9]** FBIN SEC Filings - Fortune Brands Innovations, Inc. 10-K, 10-Q, 8-K Forms (web_page) — https://www.stocktitan.net/sec-filings/FBIN/
  - FBIN SEC Filings - Fortune Brands Innovations, Inc. 10-K, 10-Q, 8-K Forms Home SEC-Filings FBIN Fortune Brands Innovations, Inc. SEC Filings FBIN NYSE Follow Welcome to our dedi…
- **[S10]** FBIN 10-K (sec)
  - Item 1 chars=72065, Item 1A chars=47867, Item 7 chars=50000, ok=True, source=cache
- **[S11]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Forward-looking statements include all statements that are not historical statements of fact and those regarding our intent, belief or expectations for o…
- **[S12]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and th…
- **[S13]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - and Analysis of Financial Condition and Results of Operations. - Introduction  This Management’s Discussion and Analysis of Financial Condition and Results o…
- **[S14]** FBIN associate forensics (associate)
  - mode=rules
- **[S15]** FBIN Altman Z-score (altman)
  - ok=True; model=classic; Z=2.615651461512492; zone=grey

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
- Price: 47.84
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
- Pages fetched: 2/3

### Web synthesis — web_research
- | finance.yahoo.com | https://finance.yahoo.com/quote/FBIN/news/ Get the latest Fortune Brands Innovations, Inc.
- (FBIN) stock news and headlines to help you in your trading and investing decisions.Fortune Brands Innovations, Inc.
- | seekingalpha.com | https://seekingalpha.com/symbol/FBIN A high-level overview of Fortune Brands Innovations, Inc.

### Sources found
- [Fortune Brands Innovations, Inc. (FBIN) Latest Stock News...](https://finance.yahoo.com/quote/FBIN/news/)
  - Get the latest Fortune Brands Innovations, Inc. (FBIN) stock news and headlines to help you in your trading and investing decisions.Fortune Brands Innovation…
- [Fortune Brands Innovations, Inc. (FBIN) Stock Price, Quote, News...](https://seekingalpha.com/symbol/FBIN)
  - A high-level overview of Fortune Brands Innovations, Inc. (FBIN) stock. View (FBIN) real-time stock price, chart, news, analysis, analyst reviews and more.
- [Fortune Brands Innovations (FBIN) Stock Price, News & Analysis](https://www.marketbeat.com/stocks/NYSE/FBIN/)
  - FBIN Stock News Headlines.Fortune Brands Innovations, Inc. (NYSE:FBIN) announced its earnings results on Thursday, May, 7th. The company reported $0.53 earni…
- [Fortune Brands Stock Price Today | NYSE: FBIN Live - Investing.com](https://www.investing.com/equities/fortune-brands-home---security)
  - View today's Fortune Brands Home & Security Inc stock price and latest FBIN news and analysis. Create real-time notifications to follow any changes in the li…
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
- Candidates: 0
- ATM IV (est.): 49.0%
- IV rank: — (1 local samples)
- HV rank (20d realized): 30.5%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** FBIN fundamentals (yfinance)
  - Fortune Brands Innovations, Inc: price=47.84, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642719…
- **[S2]** FBIN put screen (yfinance_options)
  - Expiration 2026-09-18 (DTE 35): 0 candidates; IV=0.4897511962890626, IV rank=None, HV rank=0.3049811023282843. Delta band approximated via % OTM when greeks are unavailable; IV …
- **[S3]** Fortune Brands Innovations, Inc. (FBIN) Latest Stock News... (web) — https://finance.yahoo.com/quote/FBIN/news/
  - Get the latest Fortune Brands Innovations, Inc. (FBIN) stock news and headlines to help you in your trading and investing decisions.Fortune Brands Innovations, Inc. Q2 2026 Earn…
- **[S4]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, Quote, News... (web) — https://seekingalpha.com/symbol/FBIN
  - A high-level overview of Fortune Brands Innovations, Inc. (FBIN) stock. View (FBIN) real-time stock price, chart, news, analysis, analyst reviews and more.
- **[S5]** Fortune Brands Innovations (FBIN) Stock Price, News & Analysis (web) — https://www.marketbeat.com/stocks/NYSE/FBIN/
  - FBIN Stock News Headlines.Fortune Brands Innovations, Inc. (NYSE:FBIN) announced its earnings results on Thursday, May, 7th. The company reported $0.53 earnings per share (EPS) …
- **[S6]** Fortune Brands Stock Price Today | NYSE: FBIN Live - Investing.com (web) — https://www.investing.com/equities/fortune-brands-home---security
  - View today's Fortune Brands Home & Security Inc stock price and latest FBIN news and analysis. Create real-time notifications to follow any changes in the live stock price.
- **[S7]** FBIN - Fortune Brands Innovations Inc Earnings (web) — https://finviz.com/quote.ashx?t=FBIN&ta=1&p=d&ty=ea
  - Fortune Brands Innovations, Inc. (FBIN) Q1 2025 Earnings Call Transcript.Fortune Brands Innovations, Inc. operates as a channel leader focused on supercharged categories in the …
- **[S8]** Fortune Brands Innovations (FBIN) Earnings Date and Reports 2025 (web) — https://www.marketbeat.com/stocks/NYSE/FBIN/earnings/
  - FBIN Upcoming Earnings. Fortune Brands Innovations' next earnings date is estimated for Thursday, July 24, 2025, based on past reporting schedules.
- **[S9]** Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance (web) — https://finance.yahoo.com/quote/FBIN/
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S10]** FBIN Stock Price and Chart — NYSE:FBIN — TradingView (web) — https://www.tradingview.com/symbols/NYSE-FBIN/
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action. Find market predictions, FBIN financials and market news.
- **[S11]** Fortune Brands Innovations, Inc. (FBIN) Latest Stock News & Headlines - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/FBIN/news/
  - Fortune Brands Innovations, Inc. (FBIN) Latest Stock News & Headlines - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column NYS…
- **[S12]** Fortune Brands Innovations (FBIN) Stock Price, News & Analysis (web_page) — https://www.marketbeat.com/stocks/NYSE/FBIN/
  - Fortune Brands Innovations (FBIN) Stock Price, News & Analysis Skip to main content → The $15 Gold Fund That Pays Up to $1,152/Month (From Investors Alley) (Ad) Free FBIN Stock …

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
- Price: 47.84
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

> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). EV → equity bridge is explicit. Impaired equity uses a $0 option floor. Not investment advice; assumptions are editable heuristics.

- Spot price: $47.84
- Base revenue: $4.46B
- Shares: 119.29M
- Net debt (Debt−Cash): $2.52B

- Lease liabilities (not in funded DCF bridge): $243.80M
- Reported net debt (incl. leases): $2.52B


### EV → equity bridge (base)

- PV of explicit UFCF: $2.21B
- PV of terminal value: $5.60B
- **Enterprise value:** $7.82B
- Less net debt (Net debt (Debt−Cash)): $2.52B
- Equity value (raw): $5.29B
- Equity value (published): $5.29B
- Diluted shares: 119.29M

- **Share price:** $44.36

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">9.1%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">$3.22B</td><td class="num">$698.03M</td><td class="num">$5.85</td><td class="num">-87.8%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">11.1%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$7.82B</td><td class="num">$5.29B</td><td class="num">$44.36</td><td class="num">-7.3%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">14.1%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$17.78B</td><td class="num">$15.25B</td><td class="num">$127.84</td><td class="num">167.2%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $410.96M, D&A $194.40M, implied UFCF $493.56M.
- Reported FCF (OCF − |capex|) is $366.80M; DCF projects unlevered FCF, not levered FCF.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$21.37</td><td class="num">-55%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$39.60</td><td class="num">-17%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$57.83</td><td class="num">21%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$24.70</td><td class="num">-48%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$44.36</td><td class="num">-7%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$64.01</td><td class="num">34%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$28.25</td><td class="num">-41%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$49.43</td><td class="num">3%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$70.60</td><td class="num">48%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $523.17M (PV $475.61M)
- Year 2: revenue $5.01B, FCF $554.56M (PV $458.32M)
- Year 3: revenue $5.32B, FCF $587.84M (PV $441.65M)
- Year 4: revenue $5.63B, FCF $623.11M (PV $425.59M)
- Year 5: revenue $5.97B, FCF $660.49M (PV $410.11M)
- Terminal value $9.03B (PV $5.60B)

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-18 (DTE 35)
- Candidates: 0
- ATM IV (est.): 49.0%
- IV rank: — (1 local samples)
- HV rank (20d realized): 30.5%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** FBIN fundamentals (yfinance)
  - Fortune Brands Innovations, Inc: price=47.84, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642719…
- **[S2]** FBIN DCF valuation (dcf)
  - Base share price=44.356708950000844, bull=127.84436453274107, bear=5.851399206742651
- **[S3]** FBIN put screen (yfinance_options)
  - Expiration 2026-09-18 (DTE 35): 0 candidates; IV=0.4897511962890626, IV rank=None, HV rank=0.3049809532266315. Delta band approximated via % OTM when greeks are unavailable; IV …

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
