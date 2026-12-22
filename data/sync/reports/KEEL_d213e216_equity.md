# KEEL — Planned Research Report

> Not investment advice. Local research draft only.

**Goal:** MD equity-analyst note: table-first segments, WACC, DCF, peer comps, kill switches
**Mode:** deep
**Template:** equity
**Planner:** template

## Plan executed

- **(1) Snapshot, KPIs & capital structure** (`fundamentals`): get_fundamentals
  - Multi-year KPI table, leverage, EV/EBITDA snapshot. Focus: institutional deep-dive: thesis, priced-in scenarios, catalysts, falsifiers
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
- **(9) MD equity-analyst note** (`memo`): draft_memo_sections
  - Single-pass MD note: table-first segments, debt stack, WACC, DCF matrix, peer comps, 3x3 grid, catalyst kill switches

## Fundamentals [S1]
- Company: Keel Infrastructure Corp.
- Sector / industry: Technology / Information Technology Services
- Price: 3.51
- 52-week range: $1.18 – $7.37
- Market cap: $2.17B
- Enterprise value: $2.37B
- Shares outstanding: 617.57M
- Beta: 4.113
- Book equity: $560.38M
- Revenue (latest): $229.28M
- EBITDA (latest): -$74.01M
- Free cash flow (latest): -$347.06M
- Operating income: -$97.24M
- Operating margin: -42.4%
- EV / EBITDA: -32.0x
- ROIC: -29.3%
- FCF yield: -16.0%
- Debt / Equity: 1.2202150345750613
- FCF / share: -$0.56
- Revenue / share: $0.37

### Capital structure
- Cash: $573.46M
- Short-term debt: $97.02M
- Long-term debt: $572.45M
- Total debt (reported, may include leases): $683.78M
- Funded financial debt (bonds/bank): $669.47M
- Lease liabilities (ASC 842 / capital leases): $14.31M
- Net debt (total − cash): $110.32M
- Funded net debt (funded − cash): $96.01M
- Net debt / EBITDA (reported): -1.5x
- Funded net debt / EBITDA: -1.3x
- Working capital: $678.35M
- Total assets: $1.30B
- Total liabilities: $735.97M
- Retained earnings: -$612.48M
- Current ratio: 5.6x

### Growth
- Revenue CAGR: 17.2%
- FCF CAGR: —
- Latest revenue YoY: 72.0%
- Latest FCF YoY: 27.9%

### Market expectations (yfinance, sparse)
- Mean target: $6.45
- Target range: $4.50 – $10.00
- Recommendation: strong_buy

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $229.28M | -$226.59M | $120.46M | -$347.06M | -$74.01M | $572.45M | $573.46M | -$1.01M | -$208.51M |
| 2024 | $133.27M | -$141.71M | $339.85M | -$481.56M | $129.16M | $1.43M | $59.54M | -$58.11M | -$7.36M |
| 2023 | $120.40M | -$106.89M | $71.31M | -$178.19M | $47.10M | — | $84.04M | -$84.04M | -$39.93M |
| 2022 | $142.43M | -$122.42M | $194.98M | -$317.40M | -$106.42M | $4.09M | $30.81M | -$26.72M | -$175.64M |
| 2021 | — | — | — | — | — | $910.00K | — | $910.00K | — |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/KEEL_equity_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/KEEL_equity_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/KEEL_equity_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/KEEL_equity_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/KEEL_equity_scenario_ranges.png)

### Normalized price vs peers
![Normalized price vs peers](/charts/KEEL_equity_peers_normalized.png)

## DCF valuation (base / bull / bear) [S3]

> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). EV → equity bridge is explicit. Impaired equity uses a $0 option floor. Not investment advice; assumptions are editable heuristics.

- Spot price: $3.51
- Base revenue: $229.28M
- Shares: 617.57M
- Net debt (Debt−Cash): $110.32M

- Lease liabilities (not in funded DCF bridge): $14.31M
- Reported net debt (incl. leases): $110.32M


### EV → equity bridge (base)

- PV of explicit UFCF: $30.14M
- PV of terminal value: $37.66M
- **Enterprise value:** $67.80M
- Less net debt (Net debt (Debt−Cash)): $110.32M
- Equity value (raw): -$42.52M
- Equity value (published): $0 — **option floor $0.00/sh applied**
- Diluted shares: 617.57M
- Implied debt recovery (EV / net debt): 61.5%
- **Share price:** $0.00

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Yr1 g → term. g</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">15.0% → 1.5%</td><td class="num">1.0%</td><td class="num">18.0%</td><td class="num">1.5%</td><td class="num">$18.61M</td><td class="num">$0</td><td class="num">$0.00</td><td class="num">-100.0%</td></tr><tr><td>base</td><td class="num">15.0% → 2.5%</td><td class="num">3.0%</td><td class="num">16.0%</td><td class="num">2.5%</td><td class="num">$67.80M</td><td class="num">$0</td><td class="num">$0.00</td><td class="num">-100.0%</td></tr><tr><td>bull</td><td class="num">15.0% → 3.0%</td><td class="num">8.0%</td><td class="num">14.0%</td><td class="num">3.0%</td><td class="num">$221.55M</td><td class="num">$111.24M</td><td class="num">$0.18</td><td class="num">-94.9%</td></tr></tbody></table></div>

**Equity option floor (base):** unlevered DCF enterprise value ($67.80M) does not cover net debt ($110.32M); implied debt recovery ≈ 61% of par. Residual equity is impaired — published share price is **$0.00** (call-option floor), not a negative print.

**Valuation Model Anomaly Warning (bull):** implied downside -95% is extreme versus spot.

**Equity option floor (bear):** unlevered DCF enterprise value ($18.61M) does not cover net debt ($110.32M); implied debt recovery ≈ 17% of par. Residual equity is impaired — published share price is **$0.00** (call-option floor), not a negative print.

### Assumption notes
- Base revenue growth seeded from historical rate (72.0%).
- Explicit-period revenue growth fades linearly toward terminal g (year-1 positive growth capped at 15% to avoid terminal over-inflation).
- UFCF margin approximated from reported FCF / revenue (OCF − |capex|); interest in OCF means this is a levered-FCF proxy.
- Latest FCF margin was -151.4%; scenarios use normalized positive margins for a going-concern DCF.
- Rf 4.25% (10y heuristic) + beta 4.11 × ERP 5.0% → r_e 24.82%.
- r_d 1.76% pretax, tax 0.0% → after-tax 1.76%.
- Weights E/V 76.4% / D/V 23.6% → WACC 19.37%.
- DCF uses clamped WACC 16.00% (raw 19.37%) for terminal-value stability.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±20% crossed with UFCF / operating margin ±150 bps around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth-20%</td><td>margin-150bps</td><td class="num">$0.00</td><td class="num">-100%</td></tr>
<tr><td>growth-20%</td><td>base margin</td><td class="num">$0.00</td><td class="num">-100%</td></tr>
<tr><td>growth-20%</td><td>margin+150bps</td><td class="num">$0.00</td><td class="num">-100%</td></tr>
<tr><td>base growth</td><td>margin-150bps</td><td class="num">$0.00</td><td class="num">-100%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$0.00</td><td class="num">-100%</td></tr>
<tr><td>base growth</td><td>margin+150bps</td><td class="num">$0.00</td><td class="num">-100%</td></tr>
<tr><td>growth+20%</td><td>margin-150bps</td><td class="num">$0.00</td><td class="num">-100%</td></tr>
<tr><td>growth+20%</td><td>base margin</td><td class="num">$0.00</td><td class="num">-100%</td></tr>
<tr><td>growth+20%</td><td>margin+150bps</td><td class="num">$0.00</td><td class="num">-100%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $263.67M, FCF $7.91M (PV $6.82M), growth 15.0%
- Year 2: revenue $294.98M, FCF $8.85M (PV $6.58M), growth 11.9%
- Year 3: revenue $320.79M, FCF $9.62M (PV $6.17M), growth 8.8%
- Year 4: revenue $338.83M, FCF $10.16M (PV $5.61M), growth 5.6%
- Year 5: revenue $347.30M, FCF $10.42M (PV $4.96M), growth 2.5%
- Terminal value $79.11M (PV $37.66M)

## Valuation — EV/Sales scenarios

> Priced-in model: implied price = (Revenue × EV/Sales − net debt) ÷ shares. Not a forecast.

- Spot: $3.51
- Net debt used: $110.32M
- Operating metric: Revenue (EV/Sales)

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Revenue (EV/Sales)</th><th class="num">EV/Sales</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$194.88M</td><td class="num">6.7x</td><td class="num">$1.31B</td><td class="num">$1.20B</td><td class="num">$1.94</td></tr>
<tr><td>base</td><td class="num">$229.28M</td><td class="num">10.3x</td><td class="num">$2.37B</td><td class="num">$2.26B</td><td class="num">$3.65</td></tr>
<tr><td>bull</td><td class="num">$263.67M</td><td class="num">13.9x</td><td class="num">$3.67B</td><td class="num">$3.56B</td><td class="num">$5.77</td></tr>
</tbody></table></div>

### Assumption notes
- EBITDA missing or non-positive — switched priced-in model to EV/Sales (no placeholder EBITDA).
- Base EV/Sales seeded from current EV ÷ revenue (10.3x).

## Scenario price ranges (headwinds & tailwinds) [S40]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $3.51
- Sparse Street mean target: $6.45
- Anchor multiple: 10.3x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $229.28M
- Probability-weighted midpoint: **$11.02** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Negative free cash flow** — Latest FCF -$347.06M — cash burn raises financing risk _(source: fundamentals)_
- **Balance-sheet / refinancing pressure** — sector=Technology industry=Information Technology Services revenue=229276000.0 ebitda=-74012000.0 fcf=-347055000.0 net_debt=110316000.0 nd_ebitda=-1.490515051613252 target=6.45 rec _(source: fundamentals)_

### Tailwinds (bull-case fuel)

- **Manageable leverage** — Net debt / EBITDA ≈ -1.5x — room for reinvestment or returns _(source: fundamentals)_
- **Revenue growth momentum** — Latest revenue YoY ≈ 72.0% _(source: fundamentals)_
- **Street target implies upside** — Mean target $6.45 vs spot $3.51 _(source: fundamentals)_
- **Product / pricing power** — ### Item 1A — Risk Factors - Company Overview Bitfarms is a North American digital and energy infrastructure company that develops, owns and plans to operate data centers and energ _(source: item_1a)_
- **Contract / backlog wins** — ### Item 7 — MD&A - ’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS I. - Introduction The following Management’s Discussion and Analysis of Financial Co _(source: item_7)_
- **Growth / execution upside** — Keel Infrastructure (KEEL) Stock Forecast and Price Target ... KEEL's current price target is $6.25. Learn why top analysts are making this stock forecast for Keel Infrastructure a _(source: web)_
- **Multiple re-rating / Street upgrades** — KEEL Stock Quote Price and Forecast | CNN 2 days ago - with shares up 5.67% by TipRanks Jul 31, 2026 10:16am ET Crypto Currents: Coinbase, Strategy report weak Q2 earnings by TipRa _(source: web)_
- **Capital returns / FCF inflection** — Leverage Wiki - FandomLEVERAGE- RUTH KADIRI VAN VICKER SAMARA ADAEZE - YouTubeAI infrastructure debt and leverage draw market scrutiny - CNBCKEEL Stock Price Quote | MorningstarLis _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.17 | 0.78x | 7.2x | $1.70 | $1.91 | $2.12 | -45% |
| base | 0.38 | 1.08x | 10.3x | $3.67 | $3.96 | $4.25 | +13% |
| bull | 0.45 | 1.25x | 44.4x | $18.36 | $20.42 | $22.48 | +482% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $1.70 – $2.12 (mid $1.91) · EBITDA $178.84M · multiple 7.2x
- Driver: **Negative free cash flow** — Latest FCF -$347.06M — cash burn raises financing risk
- Driver: **Balance-sheet / refinancing pressure** — sector=Technology industry=Information Technology Services revenue=229276000.0 ebitda=-74012000.0 fcf=-347055000.0 net_debt=110316000.0 nd_ebitda=-1.49051505161

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $3.67 – $4.25 (mid $3.96) · EBITDA $247.62M · multiple 10.3x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ -1.5x — room for reinvestment or returns
- Driver: **Revenue growth momentum** — Latest revenue YoY ≈ 72.0%
- Driver: **Negative free cash flow** — Latest FCF -$347.06M — cash burn raises financing risk
- Driver: **Balance-sheet / refinancing pressure** — sector=Technology industry=Information Technology Services revenue=229276000.0 ebitda=-74012000.0 fcf=-347055000.0 net_debt=110316000.0 nd_ebitda=-1.49051505161

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $18.36 – $22.48 (mid $20.42) · EBITDA $286.60M · multiple 44.4x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ -1.5x — room for reinvestment or returns
- Driver: **Revenue growth momentum** — Latest revenue YoY ≈ 72.0%
- Driver: **Street target implies upside** — Mean target $6.45 vs spot $3.51
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors - Company Overview Bitfarms is a North American digital and energy infrastructure company that develops, owns and plans to operate da
- Driver: **Contract / backlog wins** — ### Item 7 — MD&A - ’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS I. - Introduction The following Management’s Discussion and Anal

### Method notes

- Item 1A risks weighted toward headwinds.
- Current ev_ebitda multiple missing; anchored at 10.3x.
- Peer EV/EBITDA band 10.9x–46.7x (median 18.8x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S41]

**Ticker:** KEEL
**Primary model:** `z_double_prime`
**Z-score:** **1.67** — Grey zone (Z'')

### Medium-term read (18–36 months)

Medium-term credit risk is ambiguous under the non-manufacturer model — watch WC, RE, and EBIT trends.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 1.41 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 1.67 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $1.30B |
| Total liabilities | $736.0M |
| Working capital | $678.4M |
| Current assets | $826.5M |
| Current liabilities | $148.1M |
| Retained earnings | $-612.5M |
| EBIT / operating income | $-196.6M |
| Sales / revenue | $229.3M |
| Market value of equity | $2.17B |
| Book equity | $560.4M |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.523 |
| X2 | Retained earnings / Total assets | -0.472 |
| X3 | EBIT / Total assets | -0.152 |
| X4 | Market equity / Total liabilities | 2.945 |
| X4b | Book equity / Total liabilities (Z'') | 0.761 |
| X5 | Sales / Total assets | 0.177 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Technology / Information Technology Services) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Peer & factor comps

- Sector / industry: Technology / Information Technology Services
- Peers: MSFT, ORCL, ADBE, CRM, NOW

| Ticker | Company | EV/EBITDA | P/E | FCF yield | ND/EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| KEEL | Keel Infrastructure Corp. | -40.6x | -14.8x | -8.3% | -5.5x | -75.6% |
| MSFT | Microsoft Corporation | 19.3x | 21.0x | 0.4% | 0.3x | 34.0% |
| ORCL | Oracle Corporation | 18.8x | 13.8x | -5.7% | 4.4x | 53.4% |
| ADBE | Adobe Inc. | 10.9x | 9.6x | 8.8% | 0.1x | 63.0% |
| CRM | Salesforce, Inc. | 14.8x | 12.6x | — | 2.4x | 16.9% |
| NOW | ServiceNow, Inc. | 46.7x | 24.8x | 4.0% | 1.3x | 14.2% |
| **Peer median** | | 18.8x | 13.8x | 2.2% | 1.3x | 34.0% |

- Peer set (heuristic sector/industry): MSFT, ORCL, ADBE, CRM, NOW
- Beta vs MSFT (daily, ~5y overlap): 1.25

_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._

## Earnings, guidance & revision catalysts

- Next earnings (calendar): 2026-11-09

| Date | EPS est | EPS actual | Surprise | 1-day move |
|---|---:|---:|---:|---:|
| 2026-11-09 | -0.11 | — | — | — |
| 2026-08-10 | -0.07 | -0.19 | -0.12 | -3.2% |
| 2026-05-11 | -0.04 | -0.09 | -0.05 | -5.3% |
| 2026-03-31 | -0.02 | -0.11 | -0.09 | 1.5% |
| 2025-11-13 | -0.02 | -0.15 | -0.13 | -0.8% |
| 2025-08-12 | -0.02 | -0.05 | -0.03 | 0.0% |
| 2025-05-14 | -0.03 | -0.07 | -0.04 | -1.8% |
| 2025-03-27 | -0.04 | 0.03 | 0.07 | -11.5% |
| 2024-11-13 | -0.10 | -0.08 | 0.02 | -6.8% |
| 2024-08-08 | -0.11 | -0.07 | 0.04 | -1.3% |
| 2024-05-15 | -0.04 | -0.04 | 0.00 | -4.9% |
| 2024-03-07 | -0.02 | -0.04 | -0.02 | 6.4% |

_EPS surprise vs 1-day move Pearson r=-0.441 (n=11, p≈0.141); treat as suggestive only._

_Guidance vs Street and adjusted EBITDA are often missing from free feeds; use web/SEC sections for narrative guidance._

## Recent SEC filings (10-Q / 8-K)

| Date | Form | Description |
|---|---|---|
| 2026-08-10 | 10-Q | [10-Q](https://www.sec.gov/Archives/edgar/data/1812477/000181247726000023/keel-20260630.htm) |
| 2026-08-10 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1812477/000181247726000021/keel-20260810.htm) |
| 2026-07-06 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026075205/ea0297077-8k_keelinfra.htm) |
| 2026-06-16 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026069269/ea0294938-8k_keelinfra.htm) |
| 2026-06-10 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026067042/ea0294115-8k_keelinfra.htm) |
| 2026-06-05 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026065506/ea0293748-8k_keelinfra.htm) |
| 2026-06-04 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026065369/ea0293674-8k_keelinfra.htm) |
| 2026-05-11 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026054167/ea0289914-8k_keelinfra.htm) |
| 2026-05-11 | 10-Q | [QUARTERLY REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026054166/ea0288134-10q_keel.htm) |
| 2026-04-03 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026039924/ea0284972-8k_keelinfra.htm) |
| 2026-04-01 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026038080/ea0284500-8k_keelinfra.htm) |
| 2026-03-31 | 10-K | [ANNUAL REPORT](https://www.sec.gov/Archives/edgar/data/1812477/000121390026037514/ea0282809-10k_bitfarms.htm) |

_Headlines/meta only — documents not fully parsed in this pass._

## Key driver analysis (quarterly)

Pearson / Spearman correlations of quarterly stock returns with fundamentals.

| Driver | Pearson r | p | n | Spearman ρ | p |
|---|---:|---:|---:|---:|---:|
| Revenue growth (YoY) | — | — | 1 | — | — |
| Free cash flow | 0.446 | 0.388 | 5 | 0.000 | 1.000 |
| FCF margin | 0.478 | 0.346 | 5 | 0.700 | 0.090 |
| Operating cash flow | -0.187 | 0.742 | 5 | -0.400 | 0.450 |
| Long-term debt level | -0.348 | 0.520 | 5 | 0.000 | 1.000 |
| EBITDA | 0.329 | 0.546 | 5 | 0.100 | 0.862 |
| Capex (abs) | -0.760 | 0.043 | 5 | -0.900 | 0.000 |

### Regime check (FCF)

- later: r=0.446 (n=5, p≈0.388)

- Correlations describe association, not causation.
- Small samples (especially regime splits) are directional only.
- Regime split at 2023-12-31 (sample midpoint); directional only.

## 1. Executive Summary & Investment Recommendation

**Recommendation**: UNDERWEIGHT
**12-Month Price Target**: $1.10 (Weighted: 40% Faded UFCF DCF, 30% SOTP/EV-EBITDA, 30% Peer Multiples)
**Target Price Spread**: Base -100.0%, Bull -94.9%, Bear -100.0% vs. Spot ($3.51)

- **Pillar 1 — cash generation:** revenue $229.28M, FCF -$347.06M, FCF yield -16.0%, ROIC -29.3%.
- **Pillar 2 — leverage mix:** funded ND $96.01M (-1.30x EBITDA) vs reported ND $110.32M (-1.49x) with leases $14.31M.
- **Pillar 3 — operating trajectory:** Rev YoY 72.0%, op. margin -42.4%.

## 2. Variant Perception & Street Consensus Debate

- **Street Consensus View:** rec=strong_buy, mean target=$6.45. Sparse targets are not a full Street model.
- **Variant Thesis:** (1) funded-vs-lease split can re-rate equity if the market capitalizes ASC 842 as funded debt; (2) UFCF DCF vs levered FCF; (3) peer-median EV/EBITDA vs the name's print.
- **The Inflection Trigger:** funded ND/EBITDA path and whether FCF covers capex plus funded-debt service.

## 3. Segment Operating Teardown & Revenue Forensics

| Segment Name | Core Divisions / Key Products | Est. Revenue Share (%) | Operating Margin (%) | Primary Growth Drivers |
| :--- | :--- | :--- | :--- | :--- |
| Company-level | See SEC extract | 100.0% | -42.4% | Not disclosed |
| **Total Consolidated** | — | **100.0%** | **-42.4%** | — |

## Segment breakdown & revenue mix

- During the fiscal year ended December 31, 2025, one Mining Pool operator accounted for 88% of our total revenue.
- Market Opportunity and Competitive Advantages  Market Opportunity  Growing enterprise and retail demand for HPC and AI workloads is driving unprecedented buildout of next-generation data centers, with McKinsey estimating that AI data centers may require approximately $5.2 trillion in global capital expenditures by 2030.
- We believe that this is an effective reallocation of our Infrastructure Assets, anchored by an opportunity to shift from a commodity-exposed, cyclical revenue stream to a business that we expect to be underpinned by multi-year lease agreements with higher revenue per unit of power, improved revenue visibility, and stronger risk-adjusted returns compared to Bitcoin Mining.
- During 2025, we executed on the decision to strategically pivot through a series of acquisitions, capital raises, development commitments, and divestitures that are expected to reposition the Company as a 100% North American digital and energy infrastructure company.

## Recent operational dynamics

- By entering such commercial discussions regarding lease negotiations with reduced development risk, shorter time to revenue, and higher actionability, we believe these factors, combined with our positioning in supply-constrained markets, are expected to enhance our ability to negotiate favorable rates and terms under multi-year agreements with creditworthy counterparties.
- As of the date of this Annual Report, we have not yet entered into any HPC data center lease agreements.
- During FY 2025 the cost per kWh was $0.049 compared to $0.047 in FY 2024.
- The 4% increase is mainly due to higher cost of energy for the Panther Creek and Scrubgrass data centers.

## Balance sheet forensics & refinancing

- During FY 2024 the cost per kWh was $0.047 compared to $0.049 in FY 2023.
- The 5% decrease is mainly due to lower cost in North American Bitcoin data centers.
- The increase of $96.0 million, or 72% is mainly due to a $78.0 million increase in Bitcoin Mining revenue resulting from the increase in average Bitcoin price and the increase in Bitfarms’ average hashrate.
- During FY 2025, we mined 2,008 Bitcoins with an average Bitcoin price of $100,942, compared to 1,992 Bitcoins with an average Bitcoin price of $63,715 in FY 2024.

## Guidance evolution & sentiment

- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.

- **Margin mechanics / channel mix:** Not disclosed in structured feed unless MD&A extract below states it. Company-level ROIC -29.3%.

## 4. Balance Sheet, Credit Durability & Capital Allocation

| Capital Structure Element | Amount ($M / $B) | % of Total EV | Notes & Interest Profile |
| :--- | :--- | :--- | :--- |
| Cash & Cash Equivalents | $573.46M | 24.2% | Unrestricted liquidity |
| Funded Financial Debt | $669.47M | 28.3% | Senior notes & credit facilities |
| ASC 842 Lease Liabilities | $14.31M | 0.6% | Capitalized operating leases |
| **Total Debt Stack** | **$683.78M** | **28.9%** | — |
| **Funded Net Debt / Reported Net Debt** | **$96.01M / $110.32M** | — | **-1.3x / -1.5x EBITDA** |

- Cash & Equivalents: $573.46M
- Funded Financial Debt (senior notes / credit facilities): $669.47M
- ASC 842 Lease Liabilities: $14.31M
- Net Debt / EBITDA (Reported vs Funded): -1.49x vs -1.30x
- Interest coverage (EBIT / interest): -16.7x
- Debt maturity wall (1–5 years): Not disclosed in structured feed.
- Dividend yield: —; buybacks: Not disclosed.
- Altman Z: 1.6726090371986206 (grey; z_double_prime). Medium-term credit risk is ambiguous under the non-manufacturer model — watch WC, RE, and EBIT trends.

## 5. Integrated Valuation & Scenario Blueprint

- **Cost of capital:** Rf 4.2%, beta 4.11x, ERP 5.0% → r_e 24.8%; r_d 1.8%, tax 0.0% → after-tax 1.8%; E/V 76.4% vs D/V 23.6% → WACC 16.0%
- **EV → equity (base):** PV UFCF $30.14M + PV TV $37.66M = EV $67.80M; less reported ND $110.32M → raw equity -$42.52M → published $0 (option floor $0.00/sh) / $0.00.

| Metric | Bear Case | Base Case | Bull Case |
| :--- | :--- | :--- | :--- |
| Year 1–5 Revenue Growth Path | Fade: 15.0% → 1.5% | Fade: 15.0% → 2.5% | Fade: 15.0% → 3.0% |
| Normalized UFCF Margin | 1.0% | 3.0% | 8.0% |
| WACC / Terminal Growth (g) | 18.0% / 1.5% | 16.0% / 2.5% | 14.0% / 3.0% |
| Enterprise Value / Net Debt | $18.61M / $110.32M | $67.80M / $110.32M | $221.55M / $110.32M |
| **Target Share Price** | **$0.00** | **$0.00** | **$0.18** |
| **Implied Return vs. Spot** | **-100.0%** | **-100.0%** | **-94.9%** |


**Institutional Peer Comps Matrix**

| Ticker | Company Name | EV / NTM EBITDA | P / NTM EPS | FCF Yield | ND / EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| KEEL | Keel Infrastructure Corp. | -40.6x | -14.8x | -8.3% | -5.5x | N/M (Capital Base Distortion) |
| MSFT | Microsoft Corporation | 19.3x | 21.0x | 0.4% | 0.3x | 34.0% |
| ORCL | Oracle Corporation | 18.8x | 13.8x | -5.7% | 4.4x | 53.4% |
| ADBE | Adobe Inc. | 10.9x | 9.6x | 8.8% | 0.1x | 63.0% |
| CRM | Salesforce, Inc. | 14.8x | 12.6x | N/A | 2.4x | 16.9% |
| NOW | ServiceNow, Inc. | 46.7x | 24.8x | 4.0% | 1.3x | 14.2% |
| Peer Median | — | 18.8x | 13.8x | 2.2% | 1.3x | 34.0% |

| Top-Line Growth \ UFCF Margin | Margin -150 bps | Base Margin | Margin +150 bps |
| :--- | :--- | :--- | :--- |
| **Lower Growth Path** | $0.00 (-100.0%) | $0.00 (-100.0%) | $0.00 (-100.0%) |
| **Base Growth Path** | $0.00 (-100.0%) | **$0.00 (-100.0%)** | $0.00 (-100.0%) |
| **Higher Growth Path** | $0.00 (-100.0%) | $0.00 (-100.0%) | $0.00 (-100.0%) |

## 6. Catalyst Roadmap & Thesis Falsification Criteria

| Date / Window | Event / Filing | Expected Focus & Key Metric to Monitor |
| :--- | :--- | :--- |
| 2026-11-09 | Earnings | Next print from calendar |
| 2026-08-10 | 10-Q | 10-Q |
| 2026-08-10 | 8-K | 8-K |
| 2026-07-06 | 8-K | CURRENT REPORT |
| 2026-06-16 | 8-K | CURRENT REPORT |
| 2026-06-10 | 8-K | CURRENT REPORT |

- Peer tape: MSFT, ORCL, ADBE, CRM, NOW.

**Thesis Falsifiers (Kill Switches)**

- *Kill Switch 1 (Core Growth Deceleration)*: Segment organic growth turning negative for two consecutive prints without a disclosed one-time mix shift.
- *Kill Switch 2 (Margin Breakdown)*: Company-level operating margin break vs last reported print (-42.4%) without a disclosed price/mix offset.
- *Kill Switch 3 (Integration / Regulatory Friction)*: Material clinical, regulatory, or integration setback disclosed in 8-K that is not in this extract.
- *Credit overlay*: Funded ND/EBITDA sustained above -1.30x without EBITDA growth (or >4.0x if funded print was lower).

_Source limits: yfinance + SEC extracts + public web. Heuristic peers. Local draft — not investment advice._

## Early proxy tracker

| Proxy | Why it matters | Current signal | Source |
| --- | --- | --- | --- |
| Guidance / outlook | Forward cash/earnings path | Keel Infrastructure (KEEL) Stock Forecast and Price Target ... KEEL's current price target is $6.25. Learn why top analysts are making this stock forecast for Keel Infrastructure a | Keel Infrastructure (KEEL) Stock Forecast and Price Target ... |
| Leverage / leases / refinancing | Balance-sheet repair | KEEL Q2 Earnings Call Highlights 2027 Power and Leasing Push KEEL is pressing 2027 power availability to deepen lease talks at Moses Lake, Sharon and Panther... | KEEL Q2 Earnings Call Highlights 2027 Power and Leasing Push |

_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._

## Catalyst calendar

| Window | Catalyst | Notes |
|---|---|---|
| 2026-11-09 | Earnings | Next report date from yfinance calendar |
| 2026-08-10 | 10-Q | 10-Q |
| 2026-08-10 | 8-K | 8-K |
| 2026-07-06 | 8-K | CURRENT REPORT |
| 2026-06-16 | 8-K | CURRENT REPORT |
| 2026-06-10 | 8-K | CURRENT REPORT |
| 2026-06-05 | 8-K | CURRENT REPORT |
| 2026-06-04 | 8-K | CURRENT REPORT |
| 2026-05-11 | 8-K | CURRENT REPORT |
| 2026-05-11 | 10-Q | QUARTERLY REPORT |
| 2026-04-03 | 8-K | CURRENT REPORT |
| 2026-04-01 | 8-K | CURRENT REPORT |
| 2026-03-31 | 10-K | ANNUAL REPORT |
| Jul 31, 2026 | Web event | KEEL Stock Quote Price and Forecast | CNN |
| Jul 27, 2026 | Web event | Keel Infrastructure Q2 2026 Earnings Call Set for Aug. 10 - Stock Titan |
| Apr 9, 2026 | Web event | Leverage Wiki - FandomLEVERAGE- RUTH KADIRI VAN VICKER SAMARA ADAEZE - YouTubeAI infrastructure debt and leverage draw market scrutiny - CNB |

## Web research — web_analysts

- Queries: Keel Infrastructure Corp. (KEEL) stock analyst price target OR consensus, Keel Infrastructure Corp. (KEEL) stock rating OR upgrade OR downgrade OR wall street, Keel Infrastructure Corp. (KEEL) guidance OR investor day OR catalyst
- Unique hits: 16
- Pages fetched: 3/3

### Web synthesis — web_analysts
- | www.marketbeat.com | https://www.marketbeat.com/stocks/NASDAQ/KEEL/forecast/ KEEL's current price target is $6.25.
- Learn why top analysts are making this stock forecast for Keel Infrastructure at MarketBeat.
- (KEEL) stock, with detailed revenue and earnings estimates.

### Sources found
- [Keel Infrastructure (KEEL) Stock Forecast and Price Target ...](https://www.marketbeat.com/stocks/NASDAQ/KEEL/forecast/)
  - KEEL's current price target is $6.25. Learn why top analysts are making this stock forecast for Keel Infrastructure at MarketBeat.
- [Keel Infrastructure (KEEL) Stock Forecast & Analyst Price Targets](https://stockanalysis.com/stocks/keel/forecast/)
  - Stock forecasts and analyst price target predictions for Keel Infrastructure Corp. (KEEL) stock, with detailed revenue and earnings estimates.
- [What is the current Price Target and Forecast for Keel ...](https://www.zacks.com/stock/research/KEEL/price-target-stock-forecast)
  - 4 hours ago · Price Target Based on short-term price targets offered by 12 analysts, the average price target for Keel Infrastructure Corp comes to $6.33. Th…
- [Keel Infrastructure Corp. (KEEL) Stock Forecast, Price ...](https://www.tipranks.com/stocks/tse:keel/forecast)
  - Keel Infrastructure Corp. has a consensus rating of Strong Buy which is based on 7 buy ratings, 1 hold ratings and 0 sell ratings. What is Keel Infrastructur…
- [News Flash: 6 Analysts Think Keel Infrastructure Corp. (NASDAQ:KEEL) Earnings...](https://finance.yahoo.com/news/news-flash-6-analysts-think-125153945.html)
  - Market forces rained on the parade of Keel Infrastructure Corp. (NASDAQ:KEEL) shareholders today,...
- [Keel Infrastructure Soars 455% in a Year: Buy, Hold or Fold the Stock?](https://finance.yahoo.com/markets/stocks/articles/keel-infrastructure-soars-455-buy-134100467.html)
  - Keel Infrastructure Corp.’s KEEL share price movement over the past year has been truly remarkable. ...
- [KEEL Q2 Earnings Call Highlights 2027 Power and Leasing Push](https://finance.yahoo.com/markets/stocks/articles/keel-q2-earnings-call-highlights-140000957.html)
  - KEEL is pressing 2027 power availability to deepen lease talks at Moses Lake, Sharon and Panther...
- [Clear Street Keeps Their Buy Rating on Keel Infrastructure (KEEL)](https://www.theglobeandmail.com/investing/markets/stocks/KEEL/pressreleases/3800768/clear-street-keeps-their-buy-rating-on-keel-infrastructure-keel/)
  - Detailed price information for Keel Infrastructure Corp (KEEL-Q) from The Globe and Mail including charting and trades.
- [KEEL Stock Heads For Worst Month In 2026: Retail Turns Bearish On 'Dead' Company](https://stocktwits.com/news-articles/markets/equity/keel-stock-heads-for-worst-month-in-2026-retail-turns-bearish-on-dead-company/cZZYSsfR7U6)
  - 1 week ago - On Stocktwits, retail sentiment ... 24 hours. Wall Street analysts are, however, optimistic about KEEL stock, which has a 12-month average price…
- [KEEL Stock Quote Price and Forecast | CNN](https://www.cnn.com/markets/stocks/KEEL)
  - 2 days ago - with shares up 5.67% by TipRanks Jul 31, 2026 10:16am ET Crypto Currents: Coinbase, Strategy report weak Q2 earnings by TipRanks Jul 30, 2026 12…
- [Keel Infrastructure (Nasdaq:KEEL) - Stock Analysis - Simply Wall St](https://simplywall.st/stocks/us/software/nasdaq-keel/keel-infrastructure)
  - 4 days ago - Volatility Over Time: KEEL's weekly volatility (15%) has been stable over the past year, but is still higher than 75% of US stocks.
- [KEEL Stock Slides As Traders Eye Support Levels - StocksToTrade](https://stockstotrade.com/news/keel-infrastructure-corp-keel-news-2026_07_16/)
  - 1 month ago - Keel Infrastructure Corp. faces heightened pressure as regulatory probes into project delays weigh on sentiment, with stocks trading down by -9…

### Search warnings
- news:Keel Infrastructure Corp. (KEEL) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:Keel Infrastructure Corp. (KEEL) guidance OR investor day OR catalyst: No results found.

## Web research — web_drivers

- Queries: Keel Infrastructure Corp. (KEEL) outlook OR catalyst OR commodity OR demand drivers, Keel Infrastructure Corp. (KEEL) sector drivers OR market demand OR competitive position, Keel Infrastructure Corp. (KEEL) backlog OR contract OR refinancing OR leverage
- Unique hits: 9
- Pages fetched: 2/3

### Web synthesis — web_drivers
- | www.marketwatch.com | https://www.marketwatch.com/investing/stock/keel 1 day ago · KEEL | Complete Keel Infrastructure Corp.
- | quartr.com | https://quartr.com/companies/keel-infrastructure-corp_5845 5 days ago · Access Keel Infrastructure (KEEL) IR material: earnings summary, earnings date, guidance, transcripts, filings & reports, and live & recorded earnings calls.
- Get top stock picks.Keel Infrastructure is set to report its Q2 2026 earnings today, with analysts projecting a 55.1% decline in revenue to $35 million amid a strategic shift towards high-performance computing.

### Sources found
- [KEEL Stock Price | Keel Infrastructure Corp. Stock Quote (U.S ...](https://www.marketwatch.com/investing/stock/keel)
  - 1 day ago · KEEL | Complete Keel Infrastructure Corp. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.
- [Keel Infrastructure Corp. (KEEL.TO) Stock Price, News, Quote ...](https://ca.finance.yahoo.com/quote/KEEL.TO/)
  - Find the latest Keel Infrastructure Corp. (KEEL.TO) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Keel Infrastructure Corp. (KEEL) Latest Stock News ...](https://finance.yahoo.com/quote/KEEL/news/?fr=sycsrp_catchall)
  - Get the latest Keel Infrastructure Corp. (KEEL) stock news and headlines to help you in your trading and investing decisions.
- [Keel Infrastructure (KEEL) Investor Relations, Earnings ...](https://quartr.com/companies/keel-infrastructure-corp_5845)
  - 5 days ago · Access Keel Infrastructure (KEEL) IR material: earnings summary, earnings date, guidance, transcripts, filings & reports, and live & recorded ea…
- [Keel Infrastructure Corp. (KEEL) Stock Price, News... - Yahoo Finance](https://finance.yahoo.com/quote/KEEL/)
  - Keel Infrastructure Corp. (KEEL). Get top stock picks.Keel Infrastructure is set to report its Q2 2026 earnings today, with analysts projecting a 55.1% decli…
- [Keel Infrastructure Corp NASDAQ Stock Price Today - Investing.com](https://www.investing.com/equities/bitfarms-ltd?cid=1173542)
  - Keel Infrastructure Corp stock price live, this page displays TSX KEEL stock exchange data. View the KEEL premarket stock price ahead of the market session o…
- [KEEL Price Today: Keel Infrastructure Corp. Stock Price... | MEXC](https://www.mexc.co/stocks/keel)
  - Keel Infrastructure Corp. (KEEL) 7-Day Stock Price Changes. Over the past seven days, Keel Infrastructure Corp. has traded within a short-term range shaped b…
- [Investor Overview | Keel Infrastructure](https://ir.keelinfra.com/)
  - Keel Infrastructure Investor relations (IR) website contains information about our business for stockholders, potential investors, and financial analysts.
- [Leverage Wiki - FandomLEVERAGE- RUTH KADIRI VAN VICKER SAMARA ADAEZE - YouTubeAI infrastructure debt and leverage draw market scrutiny - CNBCKEEL Stock Price Quote | MorningstarList of Leverage episodes - Wikipedia](https://leverage.fandom.com/wiki/Leverage_Wiki)
  - Mysterious, and elusive, the most formidable adversary the team has faced is Damien Moreau, the international bank of crime. Operating from his base on the s…

### Search warnings
- news:Keel Infrastructure Corp. (KEEL) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Keel Infrastructure Corp. (KEEL) sector drivers OR market demand OR competitive position: No results found.
- news:Keel Infrastructure Corp. (KEEL) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S27]
- Filing: 10-K dated 2026-03-31 for —
- Accession: 0001213900-26-037514
- Local extraction: succeeded (Item 1: 34,539 chars; Item 1A: 44,865 chars; Item 7: 44,872 chars)

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** KEEL fundamentals (yfinance)
  - Keel Infrastructure Corp.: price=3.51, rev=229276000.0, fcf=-347055000.0, shares=617573212.0, rev_cagr=0.1719823559397149, ROIC=-0.29319313961272775, FCF yield=-0.1601042188391459
- **[S2]** KEEL EV/EBITDA valuation (multiples)
  - Base implied price=3.65412580103944, multiple=10.32382895723931
- **[S3]** KEEL DCF valuation (dcf)
  - Base share price=0.0, bull=0.1801189974456471, bear=0.0
- **[S4]** KEEL peer comps (peers)
  - Peers: MSFT, ORCL, ADBE, CRM, NOW; rows=6
- **[S5]** KEEL earnings history (earnings)
  - rows=12; next=2026-11-09
- **[S6]** Keel Infrastructure (KEEL) Stock Forecast and Price Target ... (web) — https://www.marketbeat.com/stocks/NASDAQ/KEEL/forecast/
  - KEEL's current price target is $6.25. Learn why top analysts are making this stock forecast for Keel Infrastructure at MarketBeat.
- **[S7]** Keel Infrastructure (KEEL) Stock Forecast & Analyst Price Targets (web) — https://stockanalysis.com/stocks/keel/forecast/
  - Stock forecasts and analyst price target predictions for Keel Infrastructure Corp. (KEEL) stock, with detailed revenue and earnings estimates.
- **[S8]** What is the current Price Target and Forecast for Keel ... (web) — https://www.zacks.com/stock/research/KEEL/price-target-stock-forecast
  - 4 hours ago · Price Target Based on short-term price targets offered by 12 analysts, the average price target for Keel Infrastructure Corp comes to $6.33. The forecasts range fr…
- **[S9]** Keel Infrastructure Corp. (KEEL) Stock Forecast, Price ... (web) — https://www.tipranks.com/stocks/tse:keel/forecast
  - Keel Infrastructure Corp. has a consensus rating of Strong Buy which is based on 7 buy ratings, 1 hold ratings and 0 sell ratings. What is Keel Infrastructure Corp.’s price targ…
- **[S10]** News Flash: 6 Analysts Think Keel Infrastructure Corp. (NASDAQ:KEEL) Earnings... (web) — https://finance.yahoo.com/news/news-flash-6-analysts-think-125153945.html
  - Market forces rained on the parade of Keel Infrastructure Corp. (NASDAQ:KEEL) shareholders today,...
- **[S11]** Keel Infrastructure Soars 455% in a Year: Buy, Hold or Fold the Stock? (web) — https://finance.yahoo.com/markets/stocks/articles/keel-infrastructure-soars-455-buy-134100467.html
  - Keel Infrastructure Corp.’s KEEL share price movement over the past year has been truly remarkable. ...
- **[S12]** KEEL Q2 Earnings Call Highlights 2027 Power and Leasing Push (web) — https://finance.yahoo.com/markets/stocks/articles/keel-q2-earnings-call-highlights-140000957.html
  - KEEL is pressing 2027 power availability to deepen lease talks at Moses Lake, Sharon and Panther...
- **[S13]** Clear Street Keeps Their Buy Rating on Keel Infrastructure (KEEL) (web) — https://www.theglobeandmail.com/investing/markets/stocks/KEEL/pressreleases/3800768/clear-street-keeps-their-buy-rating-on-keel-infrastructure-keel/
  - Detailed price information for Keel Infrastructure Corp (KEEL-Q) from The Globe and Mail including charting and trades.
- **[S14]** Keel Infrastructure (KEEL) Stock Forecast and Price Target 2026 (web_page) — https://www.marketbeat.com/stocks/NASDAQ/KEEL/forecast/
  - Keel Infrastructure (KEEL) Stock Forecast and Price Target 2026 Skip to main content → The cat is out the bag (From Porter & Company) (Ad) Free KEEL Stock Alerts Keel Infrastruc…
- **[S15]** Keel Infrastructure (KEEL) Stock Forecast & Analyst Price Targets (web_page) — https://stockanalysis.com/stocks/keel/forecast/
  - Keel Infrastructure (KEEL) Stock Forecast & Analyst Price Targets Collapse Keel Infrastructure Corp. (KEEL) NASDAQ: KEEL · Real-Time Price · USD Full Chart Watchlist Alerts Comp…
- **[S16]** What is the current Price Target and Forecast for Keel ... (web_page) — https://www.zacks.com/stock/research/KEEL/price-target-stock-forecast
  - Pardon Our Interruption As you were browsing something about your browser made us think you were a bot. There are a few reasons this might happen: You're a power user moving thr…
- **[S17]** KEEL Stock Price | Keel Infrastructure Corp. Stock Quote (U.S ... (web) — https://www.marketwatch.com/investing/stock/keel
  - 1 day ago · KEEL | Complete Keel Infrastructure Corp. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.
- **[S18]** Keel Infrastructure Corp. (KEEL.TO) Stock Price, News, Quote ... (web) — https://ca.finance.yahoo.com/quote/KEEL.TO/
  - Find the latest Keel Infrastructure Corp. (KEEL.TO) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S19]** Keel Infrastructure Corp. (KEEL) Latest Stock News ... (web) — https://finance.yahoo.com/quote/KEEL/news/?fr=sycsrp_catchall
  - Get the latest Keel Infrastructure Corp. (KEEL) stock news and headlines to help you in your trading and investing decisions.
- **[S20]** Keel Infrastructure (KEEL) Investor Relations, Earnings ... (web) — https://quartr.com/companies/keel-infrastructure-corp_5845
  - 5 days ago · Access Keel Infrastructure (KEEL) IR material: earnings summary, earnings date, guidance, transcripts, filings & reports, and live & recorded earnings calls.
- **[S21]** Keel Infrastructure Corp. (KEEL) Stock Price, News... - Yahoo Finance (web) — https://finance.yahoo.com/quote/KEEL/
  - Keel Infrastructure Corp. (KEEL). Get top stock picks.Keel Infrastructure is set to report its Q2 2026 earnings today, with analysts projecting a 55.1% decline in revenue to $35…
- **[S22]** Keel Infrastructure Corp NASDAQ Stock Price Today - Investing.com (web) — https://www.investing.com/equities/bitfarms-ltd?cid=1173542
  - Keel Infrastructure Corp stock price live, this page displays TSX KEEL stock exchange data. View the KEEL premarket stock price ahead of the market session or assess the after h…
- **[S23]** KEEL Price Today: Keel Infrastructure Corp. Stock Price... | MEXC (web) — https://www.mexc.co/stocks/keel
  - Keel Infrastructure Corp. (KEEL) 7-Day Stock Price Changes. Over the past seven days, Keel Infrastructure Corp. has traded within a short-term range shaped by market sentiment i…
- **[S24]** Investor Overview | Keel Infrastructure (web) — https://ir.keelinfra.com/
  - Keel Infrastructure Investor relations (IR) website contains information about our business for stockholders, potential investors, and financial analysts.
- **[S25]** Keel Infrastructure Corp. (KEEL.TO) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://ca.finance.yahoo.com/quote/KEEL.TO/
  - Keel Infrastructure Corp. (KEEL.TO) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column To…
- **[S26]** Keel Infrastructure Corp. (KEEL) Latest Stock News & Headlines - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/KEEL/news/?fr=sycsrp_catchall
  - Keel Infrastructure Corp. (KEEL) Latest Stock News & Headlines - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column NasdaqGM -…
- **[S27]** KEEL 10-K (sec)
  - Item 1 chars=34539, Item 1A chars=44865, Item 7 chars=44872, ok=True, source=edgartools
- **[S28]** KEEL 10-Q 2026-08-10 (sec) — https://www.sec.gov/Archives/edgar/data/1812477/000181247726000023/keel-20260630.htm
  - 10-Q
- **[S29]** KEEL 8-K 2026-08-10 (sec) — https://www.sec.gov/Archives/edgar/data/1812477/000181247726000021/keel-20260810.htm
  - 8-K
- **[S30]** KEEL 8-K 2026-07-06 (sec) — https://www.sec.gov/Archives/edgar/data/1812477/000121390026075205/ea0297077-8k_keelinfra.htm
  - CURRENT REPORT
- **[S31]** KEEL 8-K 2026-06-16 (sec) — https://www.sec.gov/Archives/edgar/data/1812477/000121390026069269/ea0294938-8k_keelinfra.htm
  - CURRENT REPORT
- **[S32]** KEEL 8-K 2026-06-10 (sec) — https://www.sec.gov/Archives/edgar/data/1812477/000121390026067042/ea0294115-8k_keelinfra.htm
  - CURRENT REPORT
- **[S33]** KEEL 8-K 2026-06-05 (sec) — https://www.sec.gov/Archives/edgar/data/1812477/000121390026065506/ea0293748-8k_keelinfra.htm
  - CURRENT REPORT
- **[S34]** KEEL 8-K 2026-06-04 (sec) — https://www.sec.gov/Archives/edgar/data/1812477/000121390026065369/ea0293674-8k_keelinfra.htm
  - CURRENT REPORT
- **[S35]** KEEL 8-K 2026-05-11 (sec) — https://www.sec.gov/Archives/edgar/data/1812477/000121390026054167/ea0289914-8k_keelinfra.htm
  - CURRENT REPORT
- **[S36]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Company Overview  Bitfarms is a North American digital and energy infrastructure company that develops, owns, and plans to operate data centers and energ…
- **[S37]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Company Overview  Bitfarms is a North American digital and energy infrastructure company that develops, owns and plans to operate data centers and e…
- **[S38]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - ’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS  I. - Introduction  The following Management’s Discussion and Analysis of Financi…
- **[S39]** KEEL associate forensics (associate)
  - mode=rules
- **[S40]** KEEL scenario price ranges (scenarios)
  - ok=True; base mid=3.9607461222589433; headwinds=2; tailwinds=8
- **[S41]** KEEL Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=1.6726090371986206; zone=grey
- **[S42]** KEEL driver analysis (drivers)
  - ok=True; drivers=7
- **[S43]** KEEL equity-analyst note (memo)
  - mode=rules; proxies=2

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Base-case implies deep downside vs spot (<-70%); confirm whether near-term FCF normalization is appropriate for this business.
- Draft uses strong recommendation language; this local agent should stay descriptive, not advisory.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.
