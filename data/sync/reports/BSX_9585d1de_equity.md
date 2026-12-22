# BSX — Planned Research Report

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
- Company: Boston Scientific Corporation
- Sector / industry: Healthcare / Medical Devices
- Price: 51.83
- 52-week range: $42.20 – $109.50
- Market cap: $75.11B
- Enterprise value: $87.24B
- Shares outstanding: 1.45B
- Beta: 0.566
- Book equity: $24.23B
- Revenue (latest): $20.07B
- EBITDA (latest): $5.10B
- Free cash flow (latest): $3.40B
- Operating income: $3.97B
- Operating margin: 19.8%
- EV / EBITDA: 17.1x
- ROIC: 11.1%
- FCF yield: 4.5%
- Debt / Equity: 0.4719379333113239
- FCF / share: $2.35
- Revenue / share: $13.85

### Capital structure
- Cash: $1.97B
- Short-term debt: $299.00M
- Long-term debt: $11.01B
- Total debt (reported, may include leases): $11.44B
- Funded financial debt (bonds/bank): $11.31B
- Lease liabilities (ASC 842 / capital leases): $125.00M
- Net debt (total − cash): $9.47B
- Funded net debt (funded − cash): $9.35B
- Net debt / EBITDA (reported): 1.9x
- Funded net debt / EBITDA: 1.8x
- Working capital: $3.35B
- Total assets: $43.67B
- Total liabilities: $19.20B
- Retained earnings: $5.57B
- Current ratio: 1.6x

### Growth
- Revenue CAGR: 16.5%
- FCF CAGR: 55.0%
- Latest revenue YoY: 19.9%
- Latest FCF YoY: 43.9%

### Market expectations (yfinance, sparse)
- Mean target: $62.69
- Target range: $44.00 – $94.00
- Recommendation: buy

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $20.07B | $4.53B | $1.13B | $3.40B | $5.10B | $11.01B | $1.97B | $9.05B | $2.90B |
| 2024 | $16.75B | $3.44B | $1.07B | $2.37B | $3.86B | $8.84B | $414.00M | $8.43B | $1.85B |
| 2023 | $14.24B | $2.50B | $800.00M | $1.70B | $3.45B | $8.57B | $865.00M | $7.70B | $1.59B |
| 2022 | $12.68B | $1.53B | $612.00M | $914.00M | $2.75B | $8.91B | $928.00M | $7.98B | $698.00M |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/BSX_equity_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/BSX_equity_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/BSX_equity_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/BSX_equity_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/BSX_equity_scenario_ranges.png)

### Normalized price vs peers
![Normalized price vs peers](/charts/BSX_equity_peers_normalized.png)

## DCF valuation (base / bull / bear) [S3]

> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). EV → equity bridge is explicit. Impaired equity uses a $0 option floor. Not investment advice; assumptions are editable heuristics.

- Spot price: $51.83
- Base revenue: $20.07B
- Shares: 1.45B
- Net debt (Debt−Cash): $9.47B

- Lease liabilities (not in funded DCF bridge): $125.00M
- Reported net debt (incl. leases): $9.47B


### EV → equity bridge (base)

- PV of explicit UFCF: $23.09B
- PV of terminal value: $147.93B
- **Enterprise value:** $171.02B
- Less net debt (Net debt (Debt−Cash)): $9.47B
- Equity value (raw): $161.55B
- Equity value (published): $161.55B
- Diluted shares: 1.45B

- **Share price:** $111.47

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">12.9%</td><td class="num">13.9%</td><td class="num">8.5%</td><td class="num">1.5%</td><td class="num">$65.10B</td><td class="num">$55.63B</td><td class="num">$38.38</td><td class="num">-25.9%</td></tr><tr><td>base</td><td class="num">19.9%</td><td class="num">15.9%</td><td class="num">6.5%</td><td class="num">2.5%</td><td class="num">$171.02B</td><td class="num">$161.55B</td><td class="num">$111.47</td><td class="num">115.1%</td></tr><tr><td>bull</td><td class="num">26.9%</td><td class="num">18.9%</td><td class="num">5.5%</td><td class="num">3.0%</td><td class="num">$427.74B</td><td class="num">$418.26B</td><td class="num">$288.61</td><td class="num">456.8%</td></tr></tbody></table></div>

**Valuation Model Anomaly Warning (bull):** implied upside 457% exceeds 300%. Often driven by normalized UFCF margins on currently depressed cash flow or aggressive growth — see sensitivity matrix.

### Assumption notes
- Base revenue growth seeded from historical rate (19.9%).
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $2.95B, D&A $1.37B, implied UFCF $3.19B.
- Reported FCF (OCF − |capex|) is $3.40B; DCF projects unlevered FCF, not levered FCF.
- Rf 4.25% (10y heuristic) + beta 0.57 × ERP 5.0% → r_e 7.08%.
- r_d 3.09% pretax, tax 14.6% → after-tax 2.64%.
- Weights E/V 86.9% / D/V 13.1% → WACC 6.50%.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±20% crossed with UFCF / operating margin ±150 bps around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth-20%</td><td>margin-150bps</td><td class="num">$84.50</td><td class="num">63%</td></tr>
<tr><td>growth-20%</td><td>base margin</td><td class="num">$93.99</td><td class="num">81%</td></tr>
<tr><td>growth-20%</td><td>margin+150bps</td><td class="num">$103.47</td><td class="num">100%</td></tr>
<tr><td>base growth</td><td>margin-150bps</td><td class="num">$100.34</td><td class="num">94%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$111.47</td><td class="num">115%</td></tr>
<tr><td>base growth</td><td>margin+150bps</td><td class="num">$122.60</td><td class="num">137%</td></tr>
<tr><td>growth+20%</td><td>margin-150bps</td><td class="num">$118.36</td><td class="num">128%</td></tr>
<tr><td>growth+20%</td><td>base margin</td><td class="num">$131.37</td><td class="num">153%</td></tr>
<tr><td>growth+20%</td><td>margin+150bps</td><td class="num">$144.38</td><td class="num">179%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $24.07B, FCF $3.83B (PV $3.59B)
- Year 2: revenue $28.86B, FCF $4.59B (PV $4.05B)
- Year 3: revenue $34.60B, FCF $5.50B (PV $4.55B)
- Year 4: revenue $41.49B, FCF $6.60B (PV $5.13B)
- Year 5: revenue $49.74B, FCF $7.91B (PV $5.77B)
- Terminal value $202.67B (PV $147.93B)

## Valuation — EV/EBITDA scenarios [S2]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $51.83
- Net debt used: $9.47B
- Operating metric: EBITDA

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$3.57B</td><td class="num">12.8x</td><td class="num">$45.78B</td><td class="num">$36.31B</td><td class="num">$25.06</td></tr>
<tr><td>base</td><td class="num">$5.10B</td><td class="num">17.1x</td><td class="num">$87.20B</td><td class="num">$77.73B</td><td class="num">$53.64</td></tr>
<tr><td>bull</td><td class="num">$6.12B</td><td class="num">21.4x</td><td class="num">$130.81B</td><td class="num">$121.33B</td><td class="num">$83.72</td></tr>
</tbody></table></div>

### Assumption notes
- Base EBITDA seeded from latest reported/TTM figure (5,102,000,000).
- Base multiple seeded from current EV/EBITDA (17.1x).

## Scenario price ranges (headwinds & tailwinds) [S41]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $51.83
- Sparse Street mean target: $62.69
- Anchor multiple: 17.1x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $5.10B
- Probability-weighted midpoint: **$65.81** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Healthcare industry=Medical Devices revenue=20074000000.0 ebitda=5102000000.0 fcf=3404000000.0 net_debt=9471000000.0 nd_ebitda=1.8563308506468053 target=62.68966 rec=buy _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of intervention _(source: item_1)_
- **Competitive / pricing pressure** — Boston Scientific Market share relative to its competitors... - CSIMarket Boston Scientific Corporation (NYSE: BSX).Sector • Healthcare. BSX's Market share relative to its competit _(source: web)_

### Tailwinds (bull-case fuel)

- **Manageable leverage** — Net debt / EBITDA ≈ 1.9x — room for reinvestment or returns _(source: fundamentals)_
- **Positive free cash flow** — FCF $3.40B (yield 4.5%) _(source: fundamentals)_
- **Revenue growth momentum** — Latest revenue YoY ≈ 19.9% _(source: fundamentals)_
- **Contract / backlog wins** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk fact _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk fact _(source: item_1a)_
- **Growth / execution upside** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of intervention _(source: item_1)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.18 | 0.78x | 7.7x | $12.41 | $14.52 | $16.62 | -72% |
| base | 0.44 | 1.06x | 17.1x | $52.81 | $57.27 | $61.74 | +11% |
| bull | 0.38 | 1.21x | 25.0x | $89.34 | $99.99 | $110.65 | +93% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $12.41 – $16.62 (mid $14.52) · EBITDA $3.98B · multiple 7.7x
- Driver: **Balance-sheet / refinancing pressure** — sector=Healthcare industry=Medical Devices revenue=20074000000.0 ebitda=5102000000.0 fcf=3404000000.0 net_debt=9471000000.0 nd_ebitda=1.8563308506468053 target=
- Driver: **Regulatory / legal risk** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad r
- Driver: **Competitive / pricing pressure** — Boston Scientific Market share relative to its competitors... - CSIMarket Boston Scientific Corporation (NYSE: BSX).Sector • Healthcare. BSX's Market share rela

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $52.81 – $61.74 (mid $57.27) · EBITDA $5.41B · multiple 17.1x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ 1.9x — room for reinvestment or returns
- Driver: **Positive free cash flow** — FCF $3.40B (yield 4.5%)
- Driver: **Balance-sheet / refinancing pressure** — sector=Healthcare industry=Medical Devices revenue=20074000000.0 ebitda=5102000000.0 fcf=3404000000.0 net_debt=9471000000.0 nd_ebitda=1.8563308506468053 target=
- Driver: **Regulatory / legal risk** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad r

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $89.34 – $110.65 (mid $99.99) · EBITDA $6.17B · multiple 25.0x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ 1.9x — room for reinvestment or returns
- Driver: **Positive free cash flow** — FCF $3.40B (yield 4.5%)
- Driver: **Revenue growth momentum** — Latest revenue YoY ≈ 19.9%
- Driver: **Contract / backlog wins** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the

### Method notes

- Item 1A risks weighted toward headwinds.
- Peer EV/EBITDA band 8.1x–26.3x (median 16.5x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S42]

**Ticker:** BSX
**Primary model:** `z_double_prime`
**Z-score:** **2.82** — Safe zone (Z'')

### Medium-term read (18–36 months)

Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 3.36 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 2.82 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $43.67B |
| Total liabilities | $19.20B |
| Working capital | $3.35B |
| Current assets | $8.79B |
| Current liabilities | $5.44B |
| Retained earnings | $5.57B |
| EBIT / operating income | $3.73B |
| Sales / revenue | $20.07B |
| Market value of equity | $75.11B |
| Book equity | $24.23B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.077 |
| X2 | Retained earnings / Total assets | 0.128 |
| X3 | EBIT / Total assets | 0.085 |
| X4 | Market equity / Total liabilities | 3.912 |
| X4b | Book equity / Total liabilities (Z'') | 1.262 |
| X5 | Sales / Total assets | 0.460 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Healthcare / Medical Devices) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Peer & factor comps

- Sector / industry: Healthcare / Medical Devices
- Peers: PFE, JNJ, MRK, LLY, ABBV

| Ticker | Company | EV/EBITDA | P/E | FCF yield | ND/EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| BSX | Boston Scientific Corporatio | 15.3x | 15.1x | 3.3% | 2.1x | 15.3% |
| PFE | Pfizer, Inc. | 8.1x | 9.3x | 8.2% | 2.0x | 5.0% |
| JNJ | Johnson & Johnson | 18.8x | 21.2x | 2.7% | 0.8x | 25.7% |
| MRK | Merck & Company, Inc. | 13.2x | 14.2x | 4.5% | 1.6x | 7.0% |
| LLY | Eli Lilly and Company | 26.3x | 24.9x | 1.1% | 1.1x | 102.3% |
| ABBV | AbbVie Inc. | 16.5x | 15.3x | 3.8% | 2.1x | — |
| **Peer median** | | 16.5x | 15.3x | 3.8% | 1.6x | 16.4% |

- Peer set (heuristic by sector/industry): PFE, JNJ, MRK, LLY, ABBV
- Beta vs PFE (daily, ~5y overlap): 0.09

_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._

## Earnings, guidance & revision catalysts

- Next earnings (calendar): 2026-10-28

| Date | EPS est | EPS actual | Surprise | 1-day move |
|---|---:|---:|---:|---:|
| 2026-10-28 | 0.81 | — | — | — |
| 2026-07-29 | 0.83 | 0.86 | 0.03 | -0.1% |
| 2026-04-22 | 0.79 | 0.80 | 0.01 | 1.3% |
| 2026-02-04 | 0.78 | 0.80 | 0.02 | 2.8% |
| 2025-10-22 | 0.71 | 0.75 | 0.04 | -1.4% |
| 2025-07-23 | 0.73 | 0.75 | 0.02 | -1.4% |
| 2025-04-23 | 0.67 | 0.75 | 0.08 | 2.2% |
| 2025-02-05 | 0.66 | 0.70 | 0.04 | 0.0% |
| 2024-10-23 | 0.59 | 0.63 | 0.04 | -2.7% |
| 2024-07-24 | 0.58 | 0.62 | 0.04 | -4.5% |
| 2024-04-24 | 0.51 | 0.56 | 0.05 | 0.5% |
| 2024-01-31 | 0.51 | 0.55 | 0.04 | 2.5% |

_EPS surprise vs 1-day move Pearson r=0.065 (n=11, p≈0.845); treat as suggestive only._

_Guidance vs Street and adjusted EBITDA are often missing from free feeds; use web/SEC sections for narrative guidance._

## Recent SEC filings (10-Q / 8-K)

| Date | Form | Description |
|---|---|---|
| 2026-08-03 | 10-Q | [10-Q](https://www.sec.gov/Archives/edgar/data/885725/000088572526000053/bsx-20260630.htm) |
| 2026-07-29 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000051/bsx-20260729.htm) |
| 2026-07-27 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000049/bsx-20260721.htm) |
| 2026-05-18 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000042/bsx-20260518.htm) |
| 2026-05-18 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000041/bsx-20260518.htm) |
| 2026-05-05 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000036/bsx-20260430.htm) |
| 2026-05-01 | 10-Q | [10-Q](https://www.sec.gov/Archives/edgar/data/885725/000088572526000033/bsx-20260331.htm) |
| 2026-04-22 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000031/bsx-20260422.htm) |
| 2026-03-30 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000029/bsx-20260328.htm) |
| 2026-02-26 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000017/bsx-20260226.htm) |
| 2026-02-23 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000013/bsx-20260218.htm) |
| 2026-02-17 | 10-K | [10-K](https://www.sec.gov/Archives/edgar/data/885725/000088572526000010/bsx-20251231.htm) |

_Headlines/meta only — documents not fully parsed in this pass._

## Key driver analysis (quarterly)

Pearson / Spearman correlations of quarterly stock returns with fundamentals.

| Driver | Pearson r | p | n | Spearman ρ | p |
|---|---:|---:|---:|---:|---:|
| Revenue growth (YoY) | — | — | 1 | — | — |
| Free cash flow | 0.867 | 0.003 | 5 | 0.600 | 0.194 |
| FCF margin | 0.869 | 0.002 | 5 | 0.600 | 0.194 |
| Operating cash flow | 0.498 | 0.320 | 5 | 0.100 | 0.862 |
| Long-term debt level | 0.882 | 0.001 | 5 | 0.600 | 0.194 |
| EBITDA | -0.795 | 0.023 | 5 | -0.900 | 0.000 |
| Capex (abs) | -0.489 | 0.331 | 5 | 0.300 | 0.586 |

### Regime check (FCF)

- later: r=0.867 (n=5, p≈0.003)

- Correlations describe association, not causation.
- Small samples (especially regime splits) are directional only.
- Regime split at 2023-12-31 (sample midpoint); directional only.

## 1. Executive Summary & Investment Recommendation

**Recommendation**: OVERWEIGHT
**12-Month Price Target**: $76.17 (Triangulation: 40% UFCF DCF, 30% EV/EBITDA Scenarios, 30% Peer Multiples)
**Target Price Upside / Downside**: Base 115.1%, Bull 456.8%, Bear -25.9%

- **Pillar 1 — cash generation:** revenue $20.07B, FCF $3.40B, FCF yield 4.5%, ROIC 11.1%.
- **Pillar 2 — leverage mix:** funded ND $9.35B (1.83x EBITDA) vs reported ND $9.47B (1.86x) with leases $125.00M.
- **Pillar 3 — operating trajectory:** Rev YoY 19.9%, op. margin 19.8%.

## 2. Variant Perception & Street Consensus Debate

- **Street Consensus View:** rec=buy, mean target=$62.69. Sparse targets are not a full Street model.
- **Variant Thesis:** (1) funded-vs-lease split can re-rate equity if the market capitalizes ASC 842 as funded debt; (2) UFCF DCF vs levered FCF; (3) peer-median EV/EBITDA vs the name's print.
- **The Inflection Trigger:** funded ND/EBITDA path and whether FCF covers capex plus funded-debt service.

## 3. Segment Operating Teardown & Revenue Forensics

| Segment Name | Flagship Brands | Revenue Mix (%) | Adj. Operating Margin (%) | End-Market Exposure |
| :--- | :--- | :--- | :--- | :--- |
| Company-level | Not disclosed | 100.0% | 19.8% | Not disclosed |
| **Total / Consolidated** | — | **100.0%** | **19.8%** | — |

## Segment breakdown & revenue mix

- Our core businesses are organized into two reportable segments: MedSurg and Cardiovascular.
- The change had no impact on our reportable segments.
- The following describes our key product offerings and new product innovations by reportable segment and business unit.
- The change had no impact on our reportable segments.

## Recent operational dynamics

- The following describes our key product offerings and new product innovations by reportable segment and business unit.
- Markets  Competition  We encounter significant competition across our business segments, product lines and markets, from global and local competitors.
- Our primary competitors include large manufacturers with multiple lines of business and competing products, as well as a wide range of medical device companies that sell a single or limited number of competitive products or participate in only a specific market segment.
- We also face competition from non-medical device companies, which may offercompeting products, as well as a wide range of medical device companies that sell a single or limited number of competitive products or participate in only a specific market segment.

## Balance sheet forensics & refinancing

- The United States has not enacted the Pillar Two global minimum tax and on January 5, 2026, the OECD released new Administrative Guidance that introduced two new safe harbors which would effectively exempt US-based multinational companies and their subsidiaries from certain elements of the OECD global minimum tax framework beginning in 2026.
- However, Pillar Two remains enacted law and significant uncertainty exists regarding the implementation of the January 5th guidance as well as the interpretation of the existinficial to our tax rate from continuing operations.
- However, Pillar Two remains enacted law and significant uncertainty exists regarding the implementation of the January 5th guidance as well as the interpretation of the existing Pillar Two rules, whether such rules will be implemented consistently across taxing jurisdictions, how such rules interact with existing national tax laws and whether such rules are consistent with existing tax treaty obligations.
- The purchase price is valued at $374 per share, or approximately $14.500 billion.

## Guidance evolution & sentiment

- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.

- **Margin mechanics / channel mix:** Not disclosed in structured feed unless MD&A extract below states it. Company-level ROIC 11.1%.

## 4. Balance Sheet, Credit Durability & Capital Allocation

| Capital Structure Element | Amount ($M / $B) | % of Total EV | Notes & Interest Profile |
| :--- | :--- | :--- | :--- |
| Cash & Cash Equivalents | $1.97B | 2.3% | Unrestricted liquidity |
| Funded Financial Debt | $11.31B | 13.0% | Senior notes & credit facilities |
| ASC 842 Lease Liabilities | $125.00M | 0.1% | Capitalized operating leases |
| **Total Debt Stack** | **$11.44B** | **13.1%** | — |
| **Funded Net Debt / Reported Net Debt** | **$9.35B / $9.47B** | — | **1.8x / 1.9x EBITDA** |

- Cash & Equivalents: $1.97B
- Funded Financial Debt (senior notes / credit facilities): $11.31B
- ASC 842 Lease Liabilities: $125.00M
- Net Debt / EBITDA (Reported vs Funded): 1.86x vs 1.83x
- Interest coverage (EBIT / interest): 10.7x
- Debt maturity wall (1–5 years): Not disclosed in structured feed.
- Dividend yield: —; buybacks: Not disclosed.
- Altman Z: 2.8194683105366325 (safe; z_double_prime). Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

## 5. Integrated Valuation & Scenario Blueprint

- **Cost of capital:** Rf 4.2%, beta 0.57x, ERP 5.0% → r_e 7.1%; r_d 3.1%, tax 14.6% → after-tax 2.6%; E/V 86.9% vs D/V 13.1% → WACC 6.5%
- **EV → equity (base):** PV UFCF $23.09B + PV TV $147.93B = EV $171.02B; less reported ND $9.47B → raw equity $161.55B → published $161.55B / $111.47.

| Metric | Bear Case | Base Case | Bull Case |
| :--- | :--- | :--- | :--- |
| Top-Line 5-Year CAGR | 12.9% | 19.9% | 26.9% |
| Normalized UFCF Margin | 13.9% | 15.9% | 18.9% |
| WACC | 8.5% | 6.5% | 5.5% |
| Perpetuity Growth Rate (g) | 1.5% | 2.5% | 3.0% |
| Implied Enterprise Value | $65.10B | $171.02B | $427.74B |
| Less: Net Debt & Leases | $9.47B | $9.47B | $9.47B |
| **Implied Equity Value** | **$55.63B** | **$161.55B** | **$418.26B** |
| **Target Share Price** | **$38.38** | **$111.47** | **$288.61** |
| **Implied Upside / Downside** | **-25.9%** | **115.1%** | **456.8%** |


**Institutional Peer Comps Matrix**

| Ticker | Company Name | EV / NTM EBITDA | P / NTM EPS | FCF Yield | ND / EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| BSX | Boston Scientific Corporatio | 15.3x | 15.1x | 3.3% | 2.1x | 15.3% |
| PFE | Pfizer, Inc. | 8.1x | 9.3x | 8.2% | 2.0x | 5.0% |
| JNJ | Johnson & Johnson | 18.8x | 21.2x | 2.7% | 0.8x | 25.7% |
| MRK | Merck & Company, Inc. | 13.2x | 14.2x | 4.5% | 1.6x | 7.0% |
| LLY | Eli Lilly and Company | 26.3x | 24.9x | 1.1% | 1.1x | N/M (Capital Base Distortion) |
| ABBV | AbbVie Inc. | 16.5x | 15.3x | 3.8% | 2.1x | N/A |
| Peer Median | — | 16.5x | 15.3x | 3.8% | 1.6x | 16.4% |

| Revenue Growth \ Margin | Margin -150 bps | Base Margin | Margin +150 bps |
| :--- | :--- | :--- | :--- |
| **Growth -20%** | $84.50 (63.0%) | $93.99 (81.3%) | $103.47 (99.6%) |
| **Base Growth** | $100.34 (93.6%) | **$111.47 (115.1%)** | $122.60 (136.6%) |
| **Growth +20%** | $118.36 (128.4%) | $131.37 (153.5%) | $144.38 (178.6%) |

## 6. Catalyst Roadmap & Thesis Falsification Criteria

| Date / Window | Event / Filing | Expected Focus & Key Metric to Monitor |
| :--- | :--- | :--- |
| 2026-10-28 | Earnings | Next print from calendar |
| 2026-08-03 | 10-Q | 10-Q |
| 2026-07-29 | 8-K | 8-K |
| 2026-07-27 | 8-K | 8-K |
| 2026-05-18 | 8-K | 8-K |
| 2026-05-18 | 8-K | 8-K |

- Peer tape: PFE, JNJ, MRK, LLY, ABBV.

**Thesis Falsifiers (Kill Switches)**

- *Falsifier 1 (Leverage Breakdown)*: Funded ND/EBITDA sustained above 1.83x without EBITDA growth (or >4.0x if funded print was lower).
- *Falsifier 2 (Margin Erosion)*: Company-level operating margin break vs last reported print without a disclosed mix/price offset.
- *Falsifier 3 (Cash Flow Divergence)*: FCF negative for two consecutive reported years without a disclosed one-time explanation.
- Material covenant / refinancing stress disclosed in 8-K that is not in this extract.

_Source limits: yfinance + SEC extracts + public web. Heuristic peers. Local draft — not investment advice._

## Early proxy tracker

| Proxy | Why it matters | Current signal | Source |
| --- | --- | --- | --- |
| Guidance / outlook | Forward cash/earnings path | Boston Scientific (BSX) Stock Forecast and Price Target 2026 Based on 30 Wall Street analysts who have issued ratings for Boston Scientific in the last 12 months , the stock has a | Boston Scientific (BSX) Stock Forecast and Price Target 2026 |
| Leverage / leases / refinancing | Balance-sheet repair | Should Investors Buy Boston Scientific Stock Despite Near-Term Risks? Boston Scientific's cheaper valuation offers upside, but weaker guidance, share losses, higher debt... | Should Investors Buy Boston Scientific Stock Despite Near-Term Risks? |
| Margin / EBITDA | Mix and operating leverage | Is Boston Scientific Corp. (BSX) Positioned for Solid, Durable... Boston Scientific Corporation (NYSE:BSX) manufactures and markets medical devices that operate in the MedSurg and | Is Boston Scientific Corp. (BSX) Positioned for Solid, Durable... |

_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._

## Catalyst calendar

| Window | Catalyst | Notes |
|---|---|---|
| 2026-10-28 | Earnings | Next report date from yfinance calendar |
| 2026-08-03 | 10-Q | 10-Q |
| 2026-07-29 | 8-K | 8-K |
| 2026-07-27 | 8-K | 8-K |
| 2026-05-18 | 8-K | 8-K |
| 2026-05-18 | 8-K | 8-K |
| 2026-05-05 | 8-K | 8-K |
| 2026-05-01 | 10-Q | 10-Q |
| 2026-04-22 | 8-K | 8-K |
| 2026-03-30 | 8-K | 8-K |
| 2026-02-26 | 8-K | 8-K |
| 2026-02-23 | 8-K | 8-K |
| 2026-02-17 | 10-K | 10-K |
| April 22, 2026 | Web event | Boston Scientific Stock Guidance | NYSE:BSX | Benzinga |
| August 5, 2026 | Web event | Boston Scientific Director Habiger Buys $100k of... | The Motley Fool |

## Web research — web_analysts

- Queries: Boston Scientific Corporation (BSX) stock analyst price target OR consensus, Boston Scientific Corporation (BSX) stock rating OR upgrade OR downgrade OR wall street, Boston Scientific Corporation (BSX) guidance OR investor day OR catalyst
- Unique hits: 19
- Pages fetched: 3/3

### Web synthesis — web_analysts
- | Barchart · via Yahoo Finance | https://finance.yahoo.com/markets/stocks/articles/wall-street-analysts-target-price-105120549.html Boston Scientific underperformed the broader market, though analysts remain optimistic, citing...
- View the BSX premarket stock price ahead of the market session or assess the after hours quote.
- [HIT] Boston Scientific (BSX) Stock Forecast and Price Target 2026 | www.marketbeat.com | https://www.marketbeat.com/stocks/NYSE/BSX/forecast/ Based on 30 Wall Street analysts who have issued ratings for Boston Scientific in the last 12 months , the stock has a consensus rating of "Moderate Buy." Out of the 30 analysts, 2 have given a sell rating, 4 have given a hold rating, 23 have given a buy rating...

### Sources found
- [Boston Scientific Corporation (BSX) Maintains Analyst Ratings Amid Target...](https://finance.yahoo.com/news/boston-scientific-corporation-bsx-maintains-115253002.html)
  - Boston Scientific Corporation (NYSE:BSX) is one of the best medical technology stocks to invest in....
- [What Are Wall Street Analysts' Target Price for Boston Scientific Stock?](https://finance.yahoo.com/markets/stocks/articles/wall-street-analysts-target-price-105120549.html)
  - Boston Scientific underperformed the broader market, though analysts remain optimistic, citing...
- [Here is Why Boston Scientific Corporation (BSX) is Highly Favored by Hedge Funds](https://finance.yahoo.com/news/why-boston-scientific-corporation-bsx-203522267.html)
  - Boston Scientific Corporation (NYSE:BSX) is one of the 10 best healthcare equipment stocks to buy...
- [Are Boston Scientific Corporation (NYSE:BSX) Investors Paying Above The...](https://finance.yahoo.com/news/boston-scientific-corporation-nyse-bsx-130014799.html)
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Boston Scientific fair value estimate is...
- [Boston Scientific Corporation (BSX) Stock Price... - Yahoo Finance](https://finance.yahoo.com/quote/BSX/)
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Boston Scientific Stock Price Today | NYSE: BSX Live - Investing.com](https://www.investing.com/equities/boston-scien-cp)
  - Boston Scientific Corp stock price live, this page displays NYSE BSX stock exchange data. View the BSX premarket stock price ahead of the market session or a…
- [Boston Scientific (BSX) Stock Forecast and Price Target 2026](https://www.marketbeat.com/stocks/NYSE/BSX/forecast/)
  - Based on 30 Wall Street analysts who have issued ratings for Boston Scientific in the last 12 months , the stock has a consensus rating of "Moderate Buy." Ou…
- [BSX Stock Price Target | Boston Scientific Analyst Ratings](https://www.pricetargets.com/NYSE/BSX/)
  - Where is Boston Scientific stock heading? Wall Street analysts weigh in with their latest ratings and BSX price targets at PriceTargets.com.
- [Brokers suggest investing in Boston Scientific (BSX): Read this before placing a bet](https://www.msn.com/en-us/money/top-stocks/brokers-suggest-investing-in-boston-scientific-bsx-read-this-before-placing-a-bet/ar-AA2a1Vtk)
  - When deciding whether to buy, sell, or hold a stock, investors often rely on analyst recommendations. Media reports about rating changes by these brokerage-f…
- [Why did SPCX, IBM, BSX drop to 52-week lows today?](https://www.msn.com/en-us/money/topstocks/why-did-spcx-ibm-bsx-drop-to-52-week-lows-today/ar-AA280sMi)
  - SpaceX, IBM and Boston Scientific fell to 52-week lows on Wednesday as Wall Street concerns and profit-taking sent the stocks lower.
- [Boston Scientific: The Time Has Come To Catch This Falling Knife](https://seekingalpha.com/article/4920074-boston-scientific-time-has-come-to-catch-this-falling-knife)
  - Relative to its all-time high of $109.50 reached in September 2025, Boston Scientific Corporation's share price has declined by almost 60% to trade at around…
- [TD Cowen Maintains a Buy Rating on Boston Scientific (BSX)](https://www.insidermonkey.com/blog/td-cowen-maintains-a-buy-rating-on-boston-scientific-bsx-1789027/)
  - Boston Scientific Corporation (NYSE:BSX) is one of the Stocks Expected to Bounce Back According to Analysts. The stock has fallen more than 52% year-to-date,…

### Search warnings
- text:Boston Scientific Corporation (BSX) stock analyst price target OR consensus: No results found.

## Web research — web_drivers

- Queries: Boston Scientific Corporation (BSX) outlook OR catalyst OR commodity OR demand drivers, Boston Scientific Corporation (BSX) sector drivers OR market demand OR competitive position, Boston Scientific Corporation (BSX) backlog OR contract OR refinancing OR leverage
- Unique hits: 10
- Pages fetched: 3/3

### Web synthesis — web_drivers
- Find market predictions, BSX financials and market news.
- [HIT] Boston Scientific Corporation ($BSX) Stock Forecast | www.morpher.com | https://www.morpher.com/insights/market/stock/BSX Boston Scientific Corp.
- (BSX) saw a bearish market movement today.

### Sources found
- [Boston Scientific Corporation (BSX) Stock Price... - Yahoo Finance](https://finance.yahoo.com/quote/BSX/)
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [BSX Stock Price and Chart — NYSE:BSX — TradingView](https://www.tradingview.com/symbols/NYSE-BSX/)
  - View live Boston Scientific Corporation chart to track its stock's price action. Find market predictions, BSX financials and market news.
- [Boston Scientific Corporation ($BSX) Stock Forecast](https://www.morpher.com/insights/market/stock/BSX)
  - Boston Scientific Corp. (BSX) saw a bearish market movement today. A decision to lower the price target for BSX, based on electrophysiology hospital-purchasi…
- [Boston Scientific Corporation (BSX) Stock Price... | Seeking Alpha](https://seekingalpha.com/symbol/BSX)
  - A high-level overview of Boston Scientific Corporation (BSX) stock. View (BSX) real-time stock price, chart, news, analysis, analyst reviews and more.
- [Is Boston Scientific Corp. (BSX) a Buy for 2026? Evaluating Durable...](https://www.ainvest.com/news/boston-scientific-corp-bsx-buy-2026-evaluating-durable-growth-premium-valuation-macroeconomic-headwinds-2512/)
  - Boston Scientific Corp. (BSX) has emerged as a standout performer in the medical device sector, driven by robust revenue growth, strategic innovation, and a …
- [Is Boston Scientific Corp. (BSX) Positioned for Solid, Durable...](https://finviz.com/news/260798/is-boston-scientific-corp-bsx-positioned-for-solid-durable-growth)
  - Boston Scientific Corporation (NYSE:BSX) manufactures and markets medical devices that operate in the MedSurg and Cardiovascular segments.With consistent exe…
- [Boston Scientific Market share relative to its competitors... - CSIMarket](https://csimarket.com/stocks/competitionSEG2.php?code=BSX)
  - Boston Scientific Corporation (NYSE: BSX).Sector • Healthcare. BSX's Market share relative to its competitors, as of Q1 2026.
- [Top Stock Reports for Goldman Sachs, Progressive & Boston Scientific](https://finance.yahoo.com/news/top-stock-reports-goldman-sachs-212500233.html)
  - Today's Research Daily features new research reports on 16 major stocks, including The Goldman Sachs...
- [Boston Scientific Corporation (BSX) Stock Price... - Yahoo Finance](https://finance.yahoo.com/quote/BSX/?p=BSX)
  - Boston Scientific Corporation (BSX). Time to act on BSX?Boston Scientific (BSX) faces significant challenges, including a 52% year-to-date decline and a rece…
- [Boston Scientific Director Habiger Buys $100k of... | The Motley Fool](https://www.fool.com/coverage/filings/2026/08/10/boston-scientific-director-habiger-buys-usd100k-of-shares-amid-54-decline-what-does-this-mean-for-bsx-in-2026/)
  - David C. Habiger, a Director at Boston Scientific Corporation (BSX +1.45%), purchased 2,100 shares of Common Stock on August 5, 2026, according to an SEC For…

### Search warnings
- news:Boston Scientific Corporation (BSX) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Boston Scientific Corporation (BSX) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S28]
- Filing: 10-K dated — for —
- Accession: —
- Local extraction: succeeded (Item 1: 42,071 chars; Item 1A: 49,941 chars; Item 7: 40,719 chars)

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** BSX fundamentals (yfinance)
  - Boston Scientific Corporation: price=51.83, rev=20074000000.0, fcf=3404000000.0, shares=1449229526.0, rev_cagr=0.16541890019606442, ROIC=0.11079132421446163, FCF yield=0.0453180…
- **[S2]** BSX EV/EBITDA valuation (multiples)
  - Base implied price=53.63710449176989, multiple=17.098720689925518
- **[S3]** BSX DCF valuation (dcf)
  - Base share price=111.47163691529623, bull=288.611866081, bear=38.384607888218945
- **[S4]** BSX peer comps (peers)
  - Peers: PFE, JNJ, MRK, LLY, ABBV; rows=6
- **[S5]** BSX earnings history (earnings)
  - rows=12; next=2026-10-28
- **[S6]** Boston Scientific Corporation (BSX) Maintains Analyst Ratings Amid Target... (web) — https://finance.yahoo.com/news/boston-scientific-corporation-bsx-maintains-115253002.html
  - Boston Scientific Corporation (NYSE:BSX) is one of the best medical technology stocks to invest in....
- **[S7]** What Are Wall Street Analysts' Target Price for Boston Scientific Stock? (web) — https://finance.yahoo.com/markets/stocks/articles/wall-street-analysts-target-price-105120549.html
  - Boston Scientific underperformed the broader market, though analysts remain optimistic, citing...
- **[S8]** Here is Why Boston Scientific Corporation (BSX) is Highly Favored by Hedge Funds (web) — https://finance.yahoo.com/news/why-boston-scientific-corporation-bsx-203522267.html
  - Boston Scientific Corporation (NYSE:BSX) is one of the 10 best healthcare equipment stocks to buy...
- **[S9]** Are Boston Scientific Corporation (NYSE:BSX) Investors Paying Above The... (web) — https://finance.yahoo.com/news/boston-scientific-corporation-nyse-bsx-130014799.html
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Boston Scientific fair value estimate is...
- **[S10]** Boston Scientific Corporation (BSX) Stock Price... - Yahoo Finance (web) — https://finance.yahoo.com/quote/BSX/
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S11]** Boston Scientific Stock Price Today | NYSE: BSX Live - Investing.com (web) — https://www.investing.com/equities/boston-scien-cp
  - Boston Scientific Corp stock price live, this page displays NYSE BSX stock exchange data. View the BSX premarket stock price ahead of the market session or assess the after hour…
- **[S12]** Boston Scientific (BSX) Stock Forecast and Price Target 2026 (web) — https://www.marketbeat.com/stocks/NYSE/BSX/forecast/
  - Based on 30 Wall Street analysts who have issued ratings for Boston Scientific in the last 12 months , the stock has a consensus rating of "Moderate Buy." Out of the 30 analysts…
- **[S13]** BSX Stock Price Target | Boston Scientific Analyst Ratings (web) — https://www.pricetargets.com/NYSE/BSX/
  - Where is Boston Scientific stock heading? Wall Street analysts weigh in with their latest ratings and BSX price targets at PriceTargets.com.
- **[S14]** Boston Scientific Corporation (BSX) Maintains Analyst Ratings Amid Target Adjustments (web_page) — https://finance.yahoo.com/news/boston-scientific-corporation-bsx-maintains-115253002.html
  - Boston Scientific Corporation (BSX) Maintains Analyst Ratings Amid Target Adjustments Oops, something went wrong Skip to navigation Skip to main content Skip to right column Bos…
- **[S15]** What Are Wall Street Analysts' Target Price for Boston Scientific Stock? (web_page) — https://finance.yahoo.com/markets/stocks/articles/wall-street-analysts-target-price-105120549.html
  - What Are Wall Street Analysts' Target Price for Boston Scientific Stock? Oops, something went wrong Skip to navigation Skip to main content Skip to right column What Are Wall St…
- **[S16]** Here is Why Boston Scientific Corporation (BSX) is Highly Favored by Hedge Funds (web_page) — https://finance.yahoo.com/news/why-boston-scientific-corporation-bsx-203522267.html
  - Here is Why Boston Scientific Corporation (BSX) is Highly Favored by Hedge Funds Oops, something went wrong Skip to navigation Skip to main content Skip to right column Here is …
- **[S17]** Boston Scientific Corporation (BSX) Stock Price... - Yahoo Finance (web) — https://finance.yahoo.com/quote/BSX/
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S18]** BSX Stock Price and Chart — NYSE:BSX — TradingView (web) — https://www.tradingview.com/symbols/NYSE-BSX/
  - View live Boston Scientific Corporation chart to track its stock's price action. Find market predictions, BSX financials and market news.
- **[S19]** Boston Scientific Corporation ($BSX) Stock Forecast (web) — https://www.morpher.com/insights/market/stock/BSX
  - Boston Scientific Corp. (BSX) saw a bearish market movement today. A decision to lower the price target for BSX, based on electrophysiology hospital-purchasing data and mixed re…
- **[S20]** Boston Scientific Corporation (BSX) Stock Price... | Seeking Alpha (web) — https://seekingalpha.com/symbol/BSX
  - A high-level overview of Boston Scientific Corporation (BSX) stock. View (BSX) real-time stock price, chart, news, analysis, analyst reviews and more.
- **[S21]** Is Boston Scientific Corp. (BSX) a Buy for 2026? Evaluating Durable... (web) — https://www.ainvest.com/news/boston-scientific-corp-bsx-buy-2026-evaluating-durable-growth-premium-valuation-macroeconomic-headwinds-2512/
  - Boston Scientific Corp. (BSX) has emerged as a standout performer in the medical device sector, driven by robust revenue growth, strategic innovation, and a strong competitive p…
- **[S22]** Is Boston Scientific Corp. (BSX) Positioned for Solid, Durable... (web) — https://finviz.com/news/260798/is-boston-scientific-corp-bsx-positioned-for-solid-durable-growth
  - Boston Scientific Corporation (NYSE:BSX) manufactures and markets medical devices that operate in the MedSurg and Cardiovascular segments.With consistent execution, expanding ma…
- **[S23]** Boston Scientific Market share relative to its competitors... - CSIMarket (web) — https://csimarket.com/stocks/competitionSEG2.php?code=BSX
  - Boston Scientific Corporation (NYSE: BSX).Sector • Healthcare. BSX's Market share relative to its competitors, as of Q1 2026.
- **[S24]** Top Stock Reports for Goldman Sachs, Progressive & Boston Scientific (web) — https://finance.yahoo.com/news/top-stock-reports-goldman-sachs-212500233.html
  - Today's Research Daily features new research reports on 16 major stocks, including The Goldman Sachs...
- **[S25]** Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/BSX/
  - Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column NY…
- **[S26]** BSX Stock Price and Chart — NYSE:BSX — TradingView (web_page) — https://www.tradingview.com/symbols/NYSE-BSX/
  - BSX Stock Price and Chart — NYSE:BSX — TradingView Search EN Get started Boston Scientific Corporation BSX New York Stock Exchange BSX New York Stock Exchange BSX New York Stock…
- **[S27]** Morpher — Close your positions (web_page) — https://www.morpher.com/insights/market/stock/BSX
  - Morpher — Close your positions Close your Morpher positions Wind down your positions on Base, then move your MPH wherever you want. Morpher markets are being wound down. Close y…
- **[S28]** BSX 10-K (sec)
  - Item 1 chars=42071, Item 1A chars=49941, Item 7 chars=40719, ok=True, source=cache
- **[S29]** BSX 10-Q 2026-08-03 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000053/bsx-20260630.htm
  - 10-Q
- **[S30]** BSX 8-K 2026-07-29 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000051/bsx-20260729.htm
  - 8-K
- **[S31]** BSX 8-K 2026-07-27 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000049/bsx-20260721.htm
  - 8-K
- **[S32]** BSX 8-K 2026-05-18 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000042/bsx-20260518.htm
  - 8-K
- **[S33]** BSX 8-K 2026-05-18 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000041/bsx-20260518.htm
  - 8-K
- **[S34]** BSX 8-K 2026-05-05 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000036/bsx-20260430.htm
  - 8-K
- **[S35]** BSX 10-Q 2026-05-01 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000033/bsx-20260331.htm
  - 10-Q
- **[S36]** BSX 8-K 2026-04-22 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000031/bsx-20260422.htm
  - 8-K
- **[S37]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Our Company  Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of interven…
- **[S38]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk f…
- **[S39]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS  The following discussion and analysis provides information management believes to be relevant …
- **[S40]** BSX associate forensics (associate)
  - mode=rules
- **[S41]** BSX scenario price ranges (scenarios)
  - ok=True; base mid=57.272455362326085; headwinds=3; tailwinds=6
- **[S42]** BSX Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=2.8194683105366325; zone=safe
- **[S43]** BSX driver analysis (drivers)
  - ok=True; drivers=7
- **[S44]** BSX equity-analyst note (memo)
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
