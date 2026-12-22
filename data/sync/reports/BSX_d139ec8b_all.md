# BSX — Full research pack

> Not investment advice. Local research draft only.

**Templates:** memo, valuation, deep, income, fast
**Generated:** 2026-08-09T03:39:23.809913+00:00



---

# Template: Institutional deep dive (memo) (`memo`)

# BSX — Planned Research Report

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
- Company: Boston Scientific Corporation
- Sector / industry: Healthcare / Medical Devices
- Price: 49.31
- 52-week range: $42.20 – $109.50
- Market cap: $71.46B
- Enterprise value: $83.79B
- Shares outstanding: 1.45B
- Beta: 0.566
- Book equity: $24.23B
- Revenue (latest): $20.07B
- EBITDA (latest): $5.10B
- Free cash flow (latest): $3.40B
- Operating income: $3.97B
- Operating margin: 19.8%
- EV / EBITDA: 16.4x
- ROIC: 11.1%
- FCF yield: 4.8%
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
![Revenue & FCF history](/charts/BSX_memo_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/BSX_memo_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/BSX_memo_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/BSX_memo_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/BSX_memo_scenario_ranges.png)

### Normalized price vs peers
![Normalized price vs peers](/charts/BSX_memo_peers_normalized.png)

## DCF valuation (base / bull / bear) [S3]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $49.31
- Base revenue: $20.07B
- Shares: 1.45B
- Net debt (Debt−Cash): $9.47B

- Lease liabilities (not in funded DCF bridge): $125.00M
- Reported net debt (incl. leases): $9.47B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">12.9%</td><td class="num">15.0%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">$36.06B</td><td class="num">$24.88</td><td class="num">-49.5%</td></tr><tr><td>base</td><td class="num">19.9%</td><td class="num">17.0%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$84.19B</td><td class="num">$58.09</td><td class="num">17.8%</td></tr><tr><td>bull</td><td class="num">26.9%</td><td class="num">20.0%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$169.74B</td><td class="num">$117.13</td><td class="num">137.5%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (19.9%).


### Base-case projected FCF

- Year 1: revenue $24.06B, FCF $4.08B (PV $3.71B)
- Year 2: revenue $28.84B, FCF $4.89B (PV $4.04B)
- Year 3: revenue $34.57B, FCF $5.86B (PV $4.40B)
- Year 4: revenue $41.44B, FCF $7.03B (PV $4.80B)
- Year 5: revenue $49.67B, FCF $8.42B (PV $5.23B)
- Terminal value $115.12B (PV $71.48B)

## Valuation — EV/EBITDA scenarios [S2]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $49.31
- Net debt used: $9.47B
- Operating metric: EBITDA

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$3.57B</td><td class="num">12.3x</td><td class="num">$43.99B</td><td class="num">$34.52B</td><td class="num">$23.82</td></tr>
<tr><td>base</td><td class="num">$5.10B</td><td class="num">16.4x</td><td class="num">$83.79B</td><td class="num">$74.32B</td><td class="num">$51.28</td></tr>
<tr><td>bull</td><td class="num">$6.12B</td><td class="num">20.5x</td><td class="num">$125.68B</td><td class="num">$116.21B</td><td class="num">$80.19</td></tr>
</tbody></table></div>

### Assumption notes
- Base EBITDA seeded from latest reported/TTM figure (5,102,000,000).
- Base multiple seeded from current EV/EBITDA (16.4x).

## Scenario price ranges (headwinds & tailwinds) [S39]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $49.31
- Sparse Street mean target: $62.69
- Anchor multiple: 16.4x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $5.10B
- Probability-weighted midpoint: **$70.03** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Healthcare industry=Medical Devices revenue=20074000000.0 ebitda=5102000000.0 fcf=3404000000.0 net_debt=9471000000.0 nd_ebitda=1.8563308506468053 target=62.68966 rec=buy _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of intervention _(source: item_1)_
- **Macro / demand slowdown** — BSX Analysis | SymThesis Institutional Research View the latest proprietary conviction mandates for BSX (Boston Scientific Corporation). Real-time macro sentiment and institutional _(source: web)_

### Tailwinds (bull-case fuel)

- **Manageable leverage** — Net debt / EBITDA ≈ 1.9x — room for reinvestment or returns _(source: fundamentals)_
- **Positive free cash flow** — FCF $3.40B (yield 4.8%) _(source: fundamentals)_
- **Revenue growth momentum** — Latest revenue YoY ≈ 19.9% _(source: fundamentals)_
- **Street target implies upside** — Mean target $62.69 vs spot $49.31 _(source: fundamentals)_
- **Contract / backlog wins** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk fact _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk fact _(source: item_1a)_
- **Growth / execution upside** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of intervention _(source: item_1)_
- **Multiple re-rating / Street upgrades** — Boston Scientific (BSX) Stock Forecast, Price Targets and Analysts Predictions - TipRanks.com Can I see which stocks the top-ranking analysts are rating? Yes, go to the Analysts’ T _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.17 | 0.78x | 7.7x | $12.39 | $14.49 | $16.60 | -71% |
| base | 0.39 | 1.08x | 16.4x | $51.54 | $55.91 | $60.28 | +13% |
| bull | 0.44 | 1.25x | 25.1x | $92.96 | $104.01 | $115.07 | +111% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $12.39 – $16.60 (mid $14.49) · EBITDA $3.98B · multiple 7.7x
- Driver: **Balance-sheet / refinancing pressure** — sector=Healthcare industry=Medical Devices revenue=20074000000.0 ebitda=5102000000.0 fcf=3404000000.0 net_debt=9471000000.0 nd_ebitda=1.8563308506468053 target=
- Driver: **Regulatory / legal risk** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad r
- Driver: **Macro / demand slowdown** — BSX Analysis | SymThesis Institutional Research View the latest proprietary conviction mandates for BSX (Boston Scientific Corporation). Real-time macro sentime

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $51.54 – $60.28 (mid $55.91) · EBITDA $5.51B · multiple 16.4x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ 1.9x — room for reinvestment or returns
- Driver: **Positive free cash flow** — FCF $3.40B (yield 4.8%)
- Driver: **Balance-sheet / refinancing pressure** — sector=Healthcare industry=Medical Devices revenue=20074000000.0 ebitda=5102000000.0 fcf=3404000000.0 net_debt=9471000000.0 nd_ebitda=1.8563308506468053 target=
- Driver: **Regulatory / legal risk** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad r

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $92.96 – $115.07 (mid $104.01) · EBITDA $6.38B · multiple 25.1x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ 1.9x — room for reinvestment or returns
- Driver: **Positive free cash flow** — FCF $3.40B (yield 4.8%)
- Driver: **Revenue growth momentum** — Latest revenue YoY ≈ 19.9%
- Driver: **Street target implies upside** — Mean target $62.69 vs spot $49.31
- Driver: **Contract / backlog wins** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the

### Method notes

- Item 1A risks weighted toward headwinds.
- Peer EV/EBITDA band 8.1x–26.4x (median 18.7x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S40]

**Ticker:** BSX
**Primary model:** `z_double_prime`
**Z-score:** **2.82** — Safe zone (Z'')

### Medium-term read (18–36 months)

Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 3.25 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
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
| Market value of equity | $71.46B |
| Book equity | $24.23B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.077 |
| X2 | Retained earnings / Total assets | 0.128 |
| X3 | EBIT / Total assets | 0.085 |
| X4 | Market equity / Total liabilities | 3.722 |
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

| Ticker | Mkt cap | EV/EBITDA | ND/EBITDA | Beta | 1y | 5y | Vol |
|---|---:|---:|---:|---:|---:|---:|---:|
| BSX | $71.5B | 14.7x | 2.1x | 0.57 | -52.1% | 12.6% | 26.1% |
| PFE | $152.5B | 8.1x | 2.0x | 0.28 | 18.2% | -24.2% | 25.5% |
| JNJ | $624.7B | 18.7x | 0.8x | 0.23 | 54.9% | 71.8% | 17.5% |
| MRK | — | 23.8x | 2.9x | 0.21 | 65.3% | 99.5% | 24.1% |
| LLY | $1057.3B | 26.4x | 1.1x | 0.51 | 86.3% | 365.3% | 32.7% |
| ABBV | $434.8B | 16.2x | 2.1x | 0.28 | 27.6% | 159.2% | 23.5% |

- Peer set (heuristic by sector/industry): PFE, JNJ, MRK, LLY, ABBV
- Beta vs PFE (daily, ~5y overlap): 0.09

_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._

## Earnings, guidance & revision catalysts

- Next earnings (calendar): 2026-10-21

| Date | EPS est | EPS actual | Surprise | 1-day move |
|---|---:|---:|---:|---:|
| 2026-10-21 | 0.81 | — | — | — |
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
| Free cash flow | 0.886 | 0.001 | 5 | 0.800 | 0.021 |
| FCF margin | 0.888 | 0.001 | 5 | 0.800 | 0.021 |
| Operating cash flow | 0.498 | 0.320 | 5 | 0.100 | 0.862 |
| Long-term debt level | 0.882 | 0.001 | 5 | 0.600 | 0.194 |
| EBITDA | -0.795 | 0.023 | 5 | -0.900 | 0.000 |
| Capex (abs) | -0.505 | 0.311 | 5 | 0.100 | 0.862 |

### Regime check (FCF)

- later: r=0.886 (n=5, p≈0.001)

- Correlations describe association, not causation.
- Small samples (especially regime splits) are directional only.
- Regime split at 2023-12-31 (sample midpoint); directional only.

## Executive Summary & Investment Thesis

Boston Scientific Corporation (BSX) trades near $49.31 with market cap $71.46B and EV $83.79B. Reported net debt is $9.47B (ND/EBITDA 1.86x); funded net debt is $9.35B (funded ND/EBITDA 1.83x). Latest revenue $20.07B, EBITDA $5.10B, FCF $3.40B; operating margin 19.8%.

**Goal focus:** Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers.

- **Bull:** cash generation and strategic optionality re-rate equity as funded leverage falls and mix improves.
- **Bear:** lease and funded debt overhang + execution risk dominate; FCF fails to fund reinvestment and refinancing.
- **12–18m focus:** funded vs lease leverage trajectory, FCF durability, and whether sparse street targets already price execution risk.

EV/EBITDA implied prices — bear $23.82 / base $51.28 / bull $80.19.

## Financial Health & Quality of Earnings

- Revenue $20.07B; Rev YoY 19.9%; Rev CAGR 16.5%.
- Margins: operating 19.8%; FCF $3.40B (FCF YoY 43.9%); FCF yield 4.8%; ROIC 11.1%.
- Net income vs FCF (newest first):
  - 2025-12-31: NI $2.90B vs FCF $3.40B
  - 2024-12-31: NI $1.85B vs FCF $2.37B
  - 2023-12-31: NI $1.59B vs FCF $1.70B
  - 2022-12-31: NI $698.00M vs FCF $914.00M
- Capital structure: total debt $11.44B, funded debt $11.31B, lease liabilities $125.00M, cash $1.97B, reported net debt $9.47B (ND/EBITDA 1.86x), funded net debt $9.35B (funded ND/EBITDA 1.83x), D/E 0.4719379333113239, book equity $24.23B.
- Liquidity / WC: working capital $3.35B, current ratio 1.6168413311270453.
- Interest coverage (EBIT / interest): interest expense not systematically in free pack — mark unavailable.
- Altman Z: 2.8194683105366325 (safe; model=z_double_prime). Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

## Valuation Analysis (DCF & EV/EBITDA Sensitivity)

- DCF framing: spot $49.31, base revenue $20.07B, shares 1449229526.0, net debt $9.47B (basis=reported).
- DCF bear: revenue growth 12.9%, FCF margin 15.0%, WACC 12.0%, terminal g 1.5% → share $24.88.
- DCF base: revenue growth 19.9%, FCF margin 17.0%, WACC 10.0%, terminal g 2.5% → share $58.09.
- DCF bull: revenue growth 26.9%, FCF margin 20.0%, WACC 9.0%, terminal g 3.0% → share $117.13.
- EV/EBITDA bear: EBITDA $3.57B × 12.317008784006273 → equity $34.52B, share $23.82.
- EV/EBITDA base: EBITDA $5.10B × 16.42267837867503 → equity $74.32B, share $51.28.
- EV/EBITDA bull: EBITDA $6.12B × 20.528347973343788 → equity $116.21B, share $80.19.
- Peer multiples (heuristic set PFE, JNJ, MRK, LLY, ABBV): BSX EV/EBITDA=14.671424295049702; PFE EV/EBITDA=8.060562642876098; JNJ EV/EBITDA=18.72620133827096; MRK EV/EBITDA=23.78692920502169; LLY EV/EBITDA=26.44277910463504.

## SEC Qualitative Analysis (Items 1, 1A, & 7)

### Item 1 — Business

- Our Company  Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of interventional medical specialties.
- We believe that our  execution of these strategic imperatives will help us deliver on our mission, drive innovation and increase value for our customers and employees, while strengthening our leadership position in the medical device industry and delivering profitable revenue growth.
- We expect to continue to invest in our core businesses and pursue opportunities to diversify and further expand our presence in strategic, high-growth adjacencies and new global markets, including growth within the countries we define as emerging markets.

### Item 1A — Risk Factors

- In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk factors should be considered carefully in evaluating our business.
- Our business, financial condition, cash flows or results of operations could be materially adversely affected by any of these risks.
- The considerations and risks that follow are organized within relevant headings but may be relevant to other headings as well.

### Item 7 — MD&A

- AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS  The following discussion and analysis provides information management believes to be relevant to understanding the financial condition and results of operations of Boston Scientific Corporation and its subsidiaries for the years ended December 31, 2025 and 2024.
- For a full understanding of our financial condition and results of operations, this discussion should be read in conjunction with our consolidated financial statements and accompanying notes included in Part II, Item 8.
- For additional information on our financial condition and results of operations for the year ended December 31, 2023, refer to Part II, Item 7.

## Catalyst Calendar & Falsification Framework

- Next earnings window (calendar): 2026-10-21
- Peer tape to watch: PFE, JNJ, MRK, LLY, ABBV
- Monitor: FCF vs funded net debt, lease liabilities, reported ND/EBITDA, refinancing headlines, material 8-K strategy updates, and margin / WC trends next print.
- Recent filing: 10-Q on 2026-08-03 — 10-Q
- Recent filing: 8-K on 2026-07-29 — 8-K
- Recent filing: 8-K on 2026-07-27 — 8-K
- Recent filing: 8-K on 2026-05-18 — 8-K
- Recent filing: 8-K on 2026-05-18 — 8-K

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
| Guidance / outlook | Forward cash/earnings path | Boston Scientific (BSX) Stock Forecast & Analyst Price Targets Boston Scientific Corporation (BSX) ... analysts polled by S&P Global, Boston Scientific stock has a consensus rating | Boston Scientific (BSX) Stock Forecast & Analyst Price Targets |
| Leverage / leases / refinancing | Balance-sheet repair | Should Investors Buy Boston Scientific Stock Despite Near-Term... Boston Scientific Corporation BSX retains durable medical-device franchises, but its investment case has become ha | Should Investors Buy Boston Scientific Stock Despite Near-Term... |
| Contract / backlog | Demand durability | Advancing Science for Life - US - Boston Scientific Skip to main content My account Sign in or create account Boston Scientific accounts are for healthcare professionals only. Crea | Advancing Science for Life - US - Boston Scientific |

_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._

## Catalyst calendar

| Window | Catalyst | Notes |
|---|---|---|
| 2026-10-21 | Earnings | Next report date from yfinance calendar |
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
| Aug 1, 2025 | Web event | Boston Scientific (BSX) Analyst Ratings |
| May 12, 2026 | Web event | Boston Scientific Corporation (BSX) — Investment Thesis ... |
| May 12, 2026 | Web event | Boston Scientific Corporation (BSX) — Equity Research ... |
| Jul 12, 2026 | Web event | BSX Stock Research: Price, Thesis and Risks | AlphaVue |
| April 22, 2026 | Web event | Boston Scientific Stock Guidance | NYSE:BSX | Benzinga |
| Apr 22, 2026 | Web event | Boston Scientific Corporation (BSX) Q1 2026 Earnings Call ... |

## Web research — web_analysts

- Queries: Boston Scientific Corporation (BSX) stock analyst price target OR consensus, Boston Scientific Corporation (BSX) stock rating OR upgrade OR downgrade OR wall street, Boston Scientific Corporation (BSX) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers analyst view, Boston Scientific Corporation (BSX) guidance OR investor day OR catalyst
- Unique hits: 20
- Pages fetched: 2/3

### Web synthesis — web_analysts
- [HIT] Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/BSX/ 4 days ago - Boston Scientific (BSX) faces challenges from recent product recalls and lowered guidance for 2026.
- Despite reporting $5.44 billion in Q2 sales, analysts express caution due to potential impacts on growth and margins.
- | Barchart | https://www.msn.com/en-us/money/top-stocks/what-are-wall-street-analysts-target-price-for-boston-scientific-stock/ar-AA294gGT Marlborough, Massachusetts-based Boston Scientific Corporation (BSX) is a global medical technology company that develops, manufactures, and markets minimally invasive medical devices.

### Sources found
- [Boston Scientific (BSX) Stock Forecast & Analyst Price Targets](https://stockanalysis.com/stocks/bsx/forecast/)
  - Boston Scientific Corporation (BSX) ... analysts polled by S&P Global, Boston Scientific stock has a consensus rating of "Buy" and an average price target of…
- [Boston Scientific (BSX) Stock Forecast, Price Targets and Analysts Predictions - TipRanks.com](https://www.tipranks.com/stocks/bsx/forecast)
  - Can I see which stocks the top-ranking analysts are rating? Yes, go to the Analysts’ Top Stocks tool to see stocks with a Strong Buy or Strong Sell analyst r…
- [Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance](https://finance.yahoo.com/quote/BSX/)
  - 4 days ago - Boston Scientific (BSX) faces challenges from recent product recalls and lowered guidance for 2026. Despite reporting $5.44 billion in Q2 sales,…
- [Boston Scientific (NYSE:BSX) Stock Forecast & Analyst Predictions - Simply Wall St](https://simplywall.st/stocks/us/healthcare/nyse-bsx/boston-scientific/future)
  - 4 days ago - Consensus price target down from US$96.66 to US$85.19. Share price fell 12% to US$57.15 over the past week. ... Boston Scientific Corporation an…
- [What are Wall Street analysts' target price for Boston Scientific stock?](https://www.msn.com/en-us/money/top-stocks/what-are-wall-street-analysts-target-price-for-boston-scientific-stock/ar-AA294gGT)
  - Marlborough, Massachusetts-based Boston Scientific Corporation (BSX) is a global medical technology company that develops, manufactures, and markets minimall…
- [Analysts Are Neutral on Top Healthcare Stocks: Boston Scientific (BSX), Capricor Therapeutics (CAPR)](https://www.theglobeandmail.com/investing/markets/stocks/BSX/pressreleases/3572199/analysts-are-neutral-on-top-healthcare-stocks-boston-scientific-bsx-capricor-therapeutics-capr/)
  - Detailed price information for Boston Scientific Corp (BSX-N) from The Globe and Mail including charting and trades.
- [Analysts Are Bullish on These Healthcare Stocks: Boston Scientific (BSX), Ligand Pharma (LGND)](https://www.theglobeandmail.com/investing/markets/stocks/BSX/pressreleases/3314592/analysts-are-bullish-on-these-healthcare-stocks-boston-scientific-bsx-ligand-pharma-lgnd/)
  - Detailed price information for Boston Scientific Corp (BSX-N) from The Globe and Mail including charting and trades.
- [Boston Scientific stock: Is Wall Street bullish or bearish?](https://www.msn.com/en-us/money/top-stocks/boston-scientific-stock-is-wall-street-bullish-or-bearish/ar-AA225cdy)
  - Marlborough, Massachusetts-based Boston Scientific Corporation (BSX) develops, manufactures, and markets medical devices for use in various interventional me…
- [BSX Forecast, Price Target & Analyst Ratings | BOSTON SCIENTIFIC CORP (NYSE:BSX) | ChartMill.com](https://www.chartmill.com/stock/quote/BSX/analyst-ratings)
  - 2 weeks ago - The consensus rating for BOSTON SCIENTIFIC CORP (BSX) is 83.9024 / 100 . This indicates that analysts generally have a positive outlook on the …
- [What Are Wall Street Analysts' Target Price for Boston Scientific Stock?](https://finance.yahoo.com/markets/stocks/articles/wall-street-analysts-target-price-105120549.html)
  - 1 week ago - For the current fiscal year, ending in December 2026, analysts expect BSX's EPS to increase 9.5% to $3.35 on a diluted basis.
- [Boston Scientific (BSX) Analyst Ratings](https://stockanalysis.com/stocks/bsx/ratings/)
  - Boston Scientific Corporation (BSX) NYSE: BSX · Real-Time Price · USD · 105.41 · +0.49 (0.47%) At close: Aug 1, 2025, 4:00 PM · 105.00 · -0.41 (-0.39%) After…
- [Top Stock Reports for Tesla, Home Depot & Boston Scientific](https://finance.yahoo.com/news/top-stock-reports-tesla-home-205300241.html)
  - Today's Research Daily features new research reports on 16 major stocks, including Tesla, Inc....

### Search warnings
- news:Boston Scientific Corporation (BSX) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers analyst view: No results found.
- news:Boston Scientific Corporation (BSX) guidance OR investor day OR catalyst: No results found.

## Web research — web_drivers

- Queries: Boston Scientific Corporation (BSX) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers, Boston Scientific Corporation (BSX) outlook OR catalyst OR commodity OR demand drivers, Boston Scientific Corporation (BSX) sector drivers OR market demand OR competitive position, Boston Scientific Corporation (BSX) backlog OR contract OR refinancing OR leverage
- Unique hits: 12
- Pages fetched: 3/3

### Web synthesis — web_drivers
- Find market predictions, BSX financials and market news.
- [HIT] Boston Scientific Corporation (BSX) Stock Research Report | Flash | flash.stocksentinel.ai | https://flash.stocksentinel.ai/research/BSX Boston Scientific Corp (BSX) Investment Analysis.Boston Scientific operates in rapidly expanding clinical markets, supported by demographic tailwinds from an aging population and increasing disease prevalence [cite: 3, 11].
- | finance.yahoo.com | https://finance.yahoo.com/quote/BSX/analysis/ See Boston Scientific Corporation (BSX) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.

### Sources found
- [Boston Scientific Corporation (BSX) Stock Price... - Yahoo Finance](https://finance.yahoo.com/quote/BSX/)
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Advancing Science for Life - US - Boston Scientific](https://www.bostonscientific.com/)
  - Boston Scientific is dedicated to transforming lives through innovative medical solutions that improve the health of patients around the world.
- [BSX Stock Price and Chart — NYSE:BSX — TradingView](https://www.tradingview.com/symbols/NYSE-BSX/)
  - View live Boston Scientific Corporation chart to track its stock's price action. Find market predictions, BSX financials and market news.
- [Boston Scientific Corporation (BSX) Stock Research Report | Flash](https://flash.stocksentinel.ai/research/BSX)
  - Boston Scientific Corp (BSX) Investment Analysis.Boston Scientific operates in rapidly expanding clinical markets, supported by demographic tailwinds from an…
- [Boston Scientific Corporation (BSX): A Bull Case Theory](https://www.insidermonkey.com/blog/boston-scientific-corporation-bsx-a-bull-case-theory-3-1682951/)
  - We came across a bullish thesis on Boston Scientific Corporation on R. Dennis’s Substack by OppCost. In this article, we will summarize the bulls’ thesis on …
- [Boston Scientific Corporation (BSX) Analyst Ratings, Estimates ...](https://finance.yahoo.com/quote/BSX/analysis/)
  - See Boston Scientific Corporation (BSX) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- [Boston Scientific slips as outlook trails consensus](https://seekingalpha.com/news/4620324-boston-scientific-stock-slips-as-outlook-disappoints)
  - Boston Scientific (BSX) stock falls after the company's Q2 2026 results as its Q3 and full-year earnings forecasts trail consensus. Read more here.
- [BSX News Today | Why did Boston Scientific stock go up today?](https://www.marketbeat.com/stocks/NYSE/BSX/news/)
  - What's going on at Boston Scientific (NYSE:BSX)? Read today's BSX news from trusted media outlets at MarketBeat.
- [Boston Scientific Corporation: Business Segments and ...](https://www.marketscreener.com/quote/stock/BOSTON-SCIENTIFIC-CORPORA-11935/finances-segments/)
  - 4 days ago · Understand how activity and revenue gets distributed for Boston Scientific Corporation (BSX). Ten-year segmentation history. The entire stock ma…
- [Boston Scientific Corporation (BSX) Q1 2026 Earnings Call ...](https://seekingalpha.com/article/4892860-boston-scientific-corporation-bsx-q1-2026-earnings-call-transcript)
  - Apr 22, 2026 · Boston Scientific Corporation (BSX) Q1 2026 Earnings Call April 22, 2026 8:00 AM EDTCompany ParticipantsLauren Tengler - Director of Investor...
- [Business Overview – Boston Scientific | Advancing Science For ...](https://investors.bostonscientific.com/business-overview)
  - Our Business Boston Scientific seeks to consistently grow sales faster than average market revenue growth 1 for our target markets, through our strategy of c…
- [Top Stock Reports for Goldman Sachs, Progressive & Boston Scientific](https://finance.yahoo.com/news/top-stock-reports-goldman-sachs-212500233.html)
  - Today's Research Daily features new research reports on 16 major stocks, including The Goldman Sachs...

### Search warnings
- news:Boston Scientific Corporation (BSX) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Boston Scientific Corporation (BSX) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S27]
- Filing: 10-K dated 2026-02-17 for —
- Accession: 0000885725-26-000010
- Local extraction: succeeded (Item 1: 42,116 chars; Item 1A: 50,000 chars; Item 7: 50,000 chars)

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** BSX fundamentals (yfinance)
  - Boston Scientific Corporation: price=49.31, rev=20074000000.0, fcf=3404000000.0, shares=1449229526.0, rev_cagr=0.16541890019606442, ROIC=0.11079132421446163, FCF yield=0.0476340…
- **[S2]** BSX EV/EBITDA valuation (multiples)
  - Base implied price=51.2807003685074, multiple=16.42267837867503
- **[S3]** BSX DCF valuation (dcf)
  - Base share price=58.094833021954166, bull=117.1271404644911, bear=24.880687458634615
- **[S4]** BSX peer comps (peers)
  - Peers: PFE, JNJ, MRK, LLY, ABBV; rows=6
- **[S5]** BSX earnings history (earnings)
  - rows=12; next=2026-10-21
- **[S6]** Boston Scientific (BSX) Stock Forecast & Analyst Price Targets (web) — https://stockanalysis.com/stocks/bsx/forecast/
  - Boston Scientific Corporation (BSX) ... analysts polled by S&P Global, Boston Scientific stock has a consensus rating of "Buy" and an average price target of $72.43....
- **[S7]** Boston Scientific (BSX) Stock Forecast, Price Targets and Analysts Predictions - TipRanks.com (web) — https://www.tipranks.com/stocks/bsx/forecast
  - Can I see which stocks the top-ranking analysts are rating? Yes, go to the Analysts’ Top Stocks tool to see stocks with a Strong Buy or Strong Sell analyst rating consensus, acc…
- **[S8]** Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance (web) — https://finance.yahoo.com/quote/BSX/
  - 4 days ago - Boston Scientific (BSX) faces challenges from recent product recalls and lowered guidance for 2026. Despite reporting $5.44 billion in Q2 sales, analysts express ca…
- **[S9]** Boston Scientific (NYSE:BSX) Stock Forecast & Analyst Predictions - Simply Wall St (web) — https://simplywall.st/stocks/us/healthcare/nyse-bsx/boston-scientific/future
  - 4 days ago - Consensus price target down from US$96.66 to US$85.19. Share price fell 12% to US$57.15 over the past week. ... Boston Scientific Corporation announced data support…
- **[S10]** What are Wall Street analysts' target price for Boston Scientific stock? (web) — https://www.msn.com/en-us/money/top-stocks/what-are-wall-street-analysts-target-price-for-boston-scientific-stock/ar-AA294gGT
  - Marlborough, Massachusetts-based Boston Scientific Corporation (BSX) is a global medical technology company that develops, manufactures, and markets minimally invasive medical d…
- **[S11]** Analysts Are Neutral on Top Healthcare Stocks: Boston Scientific (BSX), Capricor Therapeutics (CAPR) (web) — https://www.theglobeandmail.com/investing/markets/stocks/BSX/pressreleases/3572199/analysts-are-neutral-on-top-healthcare-stocks-boston-scientific-bsx-capricor-therapeutics-capr/
  - Detailed price information for Boston Scientific Corp (BSX-N) from The Globe and Mail including charting and trades.
- **[S12]** Analysts Are Bullish on These Healthcare Stocks: Boston Scientific (BSX), Ligand Pharma (LGND) (web) — https://www.theglobeandmail.com/investing/markets/stocks/BSX/pressreleases/3314592/analysts-are-bullish-on-these-healthcare-stocks-boston-scientific-bsx-ligand-pharma-lgnd/
  - Detailed price information for Boston Scientific Corp (BSX-N) from The Globe and Mail including charting and trades.
- **[S13]** Boston Scientific stock: Is Wall Street bullish or bearish? (web) — https://www.msn.com/en-us/money/top-stocks/boston-scientific-stock-is-wall-street-bullish-or-bearish/ar-AA225cdy
  - Marlborough, Massachusetts-based Boston Scientific Corporation (BSX) develops, manufactures, and markets medical devices for use in various interventional medical specialties wo…
- **[S14]** Boston Scientific (BSX) Stock Forecast & Analyst Price Targets (web_page) — https://stockanalysis.com/stocks/bsx/forecast/
  - Boston Scientific (BSX) Stock Forecast & Analyst Price Targets Collapse Boston Scientific Corporation (BSX) NYSE: BSX · Real-Time Price · USD Full Chart Watchlist Alerts Compare…
- **[S15]** Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/BSX/
  - Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column NY…
- **[S16]** Boston Scientific Corporation (BSX) Stock Price... - Yahoo Finance (web) — https://finance.yahoo.com/quote/BSX/
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S17]** Advancing Science for Life - US - Boston Scientific (web) — https://www.bostonscientific.com/
  - Boston Scientific is dedicated to transforming lives through innovative medical solutions that improve the health of patients around the world.
- **[S18]** BSX Stock Price and Chart — NYSE:BSX — TradingView (web) — https://www.tradingview.com/symbols/NYSE-BSX/
  - View live Boston Scientific Corporation chart to track its stock's price action. Find market predictions, BSX financials and market news.
- **[S19]** Boston Scientific Corporation (BSX) Stock Research Report | Flash (web) — https://flash.stocksentinel.ai/research/BSX
  - Boston Scientific Corp (BSX) Investment Analysis.Boston Scientific operates in rapidly expanding clinical markets, supported by demographic tailwinds from an aging population an…
- **[S20]** Boston Scientific Corporation (BSX): A Bull Case Theory (web) — https://www.insidermonkey.com/blog/boston-scientific-corporation-bsx-a-bull-case-theory-3-1682951/
  - We came across a bullish thesis on Boston Scientific Corporation on R. Dennis’s Substack by OppCost. In this article, we will summarize the bulls’ thesis on BSX. Boston Scientif…
- **[S21]** Boston Scientific Corporation (BSX) Analyst Ratings, Estimates ... (web) — https://finance.yahoo.com/quote/BSX/analysis/
  - See Boston Scientific Corporation (BSX) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- **[S22]** Boston Scientific slips as outlook trails consensus (web) — https://seekingalpha.com/news/4620324-boston-scientific-stock-slips-as-outlook-disappoints
  - Boston Scientific (BSX) stock falls after the company's Q2 2026 results as its Q3 and full-year earnings forecasts trail consensus. Read more here.
- **[S23]** BSX News Today | Why did Boston Scientific stock go up today? (web) — https://www.marketbeat.com/stocks/NYSE/BSX/news/
  - What's going on at Boston Scientific (NYSE:BSX)? Read today's BSX news from trusted media outlets at MarketBeat.
- **[S24]** Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/BSX/
  - Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column NY…
- **[S25]** Advancing Science for Life - US  
       - Boston Scientific (web_page) — https://www.bostonscientific.com/
  - Advancing Science for Life - US          - Boston Scientific Skip to main content My account Sign in or create account Boston Scientific accounts are for healthcare professional…
- **[S26]** BSX Stock Price and Chart — NYSE:BSX — TradingView (web_page) — https://www.tradingview.com/symbols/NYSE-BSX/
  - BSX Stock Price and Chart — NYSE:BSX — TradingView Search EN Get started Boston Scientific Corporation BSX New York Stock Exchange BSX New York Stock Exchange BSX New York Stock…
- **[S27]** BSX 10-K (sec)
  - Item 1 chars=42116, Item 1A chars=50000, Item 7 chars=50000, ok=True, source=edgartools
- **[S28]** BSX 10-Q 2026-08-03 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000053/bsx-20260630.htm
  - 10-Q
- **[S29]** BSX 8-K 2026-07-29 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000051/bsx-20260729.htm
  - 8-K
- **[S30]** BSX 8-K 2026-07-27 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000049/bsx-20260721.htm
  - 8-K
- **[S31]** BSX 8-K 2026-05-18 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000042/bsx-20260518.htm
  - 8-K
- **[S32]** BSX 8-K 2026-05-18 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000041/bsx-20260518.htm
  - 8-K
- **[S33]** BSX 8-K 2026-05-05 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000036/bsx-20260430.htm
  - 8-K
- **[S34]** BSX 10-Q 2026-05-01 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000033/bsx-20260331.htm
  - 10-Q
- **[S35]** BSX 8-K 2026-04-22 (sec) — https://www.sec.gov/Archives/edgar/data/885725/000088572526000031/bsx-20260422.htm
  - 8-K
- **[S36]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Our Company  Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of interven…
- **[S37]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk f…
- **[S38]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS  The following discussion and analysis provides information management believes to be relevant …
- **[S39]** BSX scenario price ranges (scenarios)
  - ok=True; base mid=55.90597213311262; headwinds=3; tailwinds=8
- **[S40]** BSX Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=2.8194683105366325; zone=safe
- **[S41]** BSX driver analysis (drivers)
  - ok=True; drivers=7
- **[S42]** BSX memo sections (memo)
  - mode=rules; proxies=3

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

# Template: Valuation (DCF + Street + drivers) (`valuation`)

# BSX — Planned Research Report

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
- Company: Boston Scientific Corporation
- Sector / industry: Healthcare / Medical Devices
- Price: 49.31
- 52-week range: $42.20 – $109.50
- Market cap: $71.46B
- Enterprise value: $83.79B
- Shares outstanding: 1.45B
- Beta: 0.566
- Book equity: $24.23B
- Revenue (latest): $20.07B
- EBITDA (latest): $5.10B
- Free cash flow (latest): $3.40B
- Operating income: $3.97B
- Operating margin: 19.8%
- EV / EBITDA: 16.4x
- ROIC: 11.1%
- FCF yield: 4.8%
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
![Revenue & FCF history](/charts/BSX_valuation_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/BSX_valuation_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/BSX_valuation_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/BSX_valuation_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/BSX_valuation_scenario_ranges.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $49.31
- Base revenue: $20.07B
- Shares: 1.45B
- Net debt (Debt−Cash): $9.47B

- Lease liabilities (not in funded DCF bridge): $125.00M
- Reported net debt (incl. leases): $9.47B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">12.9%</td><td class="num">15.0%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">$36.06B</td><td class="num">$24.88</td><td class="num">-49.5%</td></tr><tr><td>base</td><td class="num">19.9%</td><td class="num">17.0%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$84.19B</td><td class="num">$58.09</td><td class="num">17.8%</td></tr><tr><td>bull</td><td class="num">26.9%</td><td class="num">20.0%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$169.74B</td><td class="num">$117.13</td><td class="num">137.5%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (19.9%).


### Base-case projected FCF

- Year 1: revenue $24.06B, FCF $4.08B (PV $3.71B)
- Year 2: revenue $28.84B, FCF $4.89B (PV $4.04B)
- Year 3: revenue $34.57B, FCF $5.86B (PV $4.40B)
- Year 4: revenue $41.44B, FCF $7.03B (PV $4.80B)
- Year 5: revenue $49.67B, FCF $8.42B (PV $5.23B)
- Terminal value $115.12B (PV $71.48B)

## Valuation — EV/EBITDA scenarios [S3]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $49.31
- Net debt used: $9.47B
- Operating metric: EBITDA

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$3.57B</td><td class="num">12.3x</td><td class="num">$43.99B</td><td class="num">$34.52B</td><td class="num">$23.82</td></tr>
<tr><td>base</td><td class="num">$5.10B</td><td class="num">16.4x</td><td class="num">$83.79B</td><td class="num">$74.32B</td><td class="num">$51.28</td></tr>
<tr><td>bull</td><td class="num">$6.12B</td><td class="num">20.5x</td><td class="num">$125.68B</td><td class="num">$116.21B</td><td class="num">$80.19</td></tr>
</tbody></table></div>

### Assumption notes
- Base EBITDA seeded from latest reported/TTM figure (5,102,000,000).
- Base multiple seeded from current EV/EBITDA (16.4x).

## Scenario price ranges (headwinds & tailwinds) [S30]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $49.31
- Sparse Street mean target: $62.69
- Anchor multiple: 16.4x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $5.10B
- Probability-weighted midpoint: **$64.52** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Healthcare industry=Medical Devices revenue=20074000000.0 ebitda=5102000000.0 fcf=3404000000.0 net_debt=9471000000.0 nd_ebitda=1.8563308506468053 target=62.68966 rec=buy _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of intervention _(source: item_1)_
- **Competitive / pricing pressure** — Boston Scientific Corporation (BSX) Stock Analysis: Exploring A 34% Potential Upside With Strong Buy Ratings 5 days ago - A significant aspect of Boston ... is its consistent reven _(source: web)_

### Tailwinds (bull-case fuel)

- **Manageable leverage** — Net debt / EBITDA ≈ 1.9x — room for reinvestment or returns _(source: fundamentals)_
- **Positive free cash flow** — FCF $3.40B (yield 4.8%) _(source: fundamentals)_
- **Revenue growth momentum** — Latest revenue YoY ≈ 19.9% _(source: fundamentals)_
- **Street target implies upside** — Mean target $62.69 vs spot $49.31 _(source: fundamentals)_
- **Contract / backlog wins** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk fact _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk fact _(source: item_1a)_
- **Growth / execution upside** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of intervention _(source: item_1)_
- **Capital returns / FCF inflection** — Boston Scientific Corporation (BSX) Stock Analysis: 66% Potential Upside With Strong Buy Ratings July 6, 2026 - The company’s investment in cutting-edge technologies such as the WA _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.17 | 0.78x | 11.5x | $21.88 | $25.03 | $28.19 | -49% |
| base | 0.39 | 1.08x | 16.4x | $51.54 | $55.91 | $60.28 | +13% |
| bull | 0.44 | 1.25x | 21.3x | $78.02 | $87.42 | $96.81 | +77% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $21.88 – $28.19 (mid $25.03) · EBITDA $3.98B · multiple 11.5x
- Driver: **Balance-sheet / refinancing pressure** — sector=Healthcare industry=Medical Devices revenue=20074000000.0 ebitda=5102000000.0 fcf=3404000000.0 net_debt=9471000000.0 nd_ebitda=1.8563308506468053 target=
- Driver: **Regulatory / legal risk** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad r
- Driver: **Competitive / pricing pressure** — Boston Scientific Corporation (BSX) Stock Analysis: Exploring A 34% Potential Upside With Strong Buy Ratings 5 days ago - A significant aspect of Boston ... is 

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $51.54 – $60.28 (mid $55.91) · EBITDA $5.51B · multiple 16.4x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ 1.9x — room for reinvestment or returns
- Driver: **Positive free cash flow** — FCF $3.40B (yield 4.8%)
- Driver: **Balance-sheet / refinancing pressure** — sector=Healthcare industry=Medical Devices revenue=20074000000.0 ebitda=5102000000.0 fcf=3404000000.0 net_debt=9471000000.0 nd_ebitda=1.8563308506468053 target=
- Driver: **Regulatory / legal risk** — ### Item 1 — Business - Our Company Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad r

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $78.02 – $96.81 (mid $87.42) · EBITDA $6.38B · multiple 21.3x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ 1.9x — room for reinvestment or returns
- Driver: **Positive free cash flow** — FCF $3.40B (yield 4.8%)
- Driver: **Revenue growth momentum** — Latest revenue YoY ≈ 19.9%
- Driver: **Street target implies upside** — Mean target $62.69 vs spot $49.31
- Driver: **Contract / backlog wins** — ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the

### Method notes

- Item 1A risks weighted toward headwinds.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S31]

**Ticker:** BSX
**Primary model:** `z_double_prime`
**Z-score:** **2.82** — Safe zone (Z'')

### Medium-term read (18–36 months)

Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 3.25 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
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
| Market value of equity | $71.46B |
| Book equity | $24.23B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.077 |
| X2 | Retained earnings / Total assets | 0.128 |
| X3 | EBIT / Total assets | 0.085 |
| X4 | Market equity / Total liabilities | 3.722 |
| X4b | Book equity / Total liabilities (Z'') | 1.262 |
| X5 | Sales / Total assets | 0.460 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Healthcare / Medical Devices) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Web research — web_analysts

- Queries: Boston Scientific Corporation (BSX) stock analyst price target OR consensus, Boston Scientific Corporation (BSX) stock rating OR upgrade OR downgrade OR wall street, Boston Scientific Corporation (BSX) Estimate intrinsic value under base / bull / bear scenarios analyst view
- Unique hits: 13
- Pages fetched: 3/3

### Web synthesis — web_analysts
- | Barchart · via Yahoo Finance | https://finance.yahoo.com/markets/stocks/articles/wall-street-analysts-target-price-105120549.html Boston Scientific underperformed the broader market, though analysts remain optimistic, citing...
- Analyst Estimates | MarketWatch | www.marketwatch.com | https://www.marketwatch.com/investing/stock/bsx/analystestimates | bsx u.s.: NYSE.
- Find market predictions, BSX financials and market news.

### Sources found
- [BSX Stock Price Target | Boston Scientific Analyst Ratings](https://www.pricetargets.com/NYSE/BSX/)
  - Boston Scientific - BSX Stock Price Target and Predictions.The average price target represents a 47.80% upside from the last price of $48.46. This chart show…
- [Boston Scientific (BSX) Stock Forecast: Analyst Ratings, Predictions...](https://public.com/stocks/bsx/forecast-price-target)
  - 22 analysts have given Boston Scientific (BSX) a consensus rating of Buy while the Boston Scientific (BSX) price prediction in 2026 is $78.82.
- [Boston Scientific Corporation (BSX) Stock Price... - Yahoo Finance](https://finance.yahoo.com/quote/BSX/)
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.…
- [BOSTON SCIENTIFIC CORP(NYSE:BSX) stock Analyst Ratings](https://www.chartmill.com/stock/quote/BSX/analyst-ratings)
  - What is the average price target for BOSTON SCIENTIFIC CORP (BSX) stock? 40 analysts have analysed BSX and the average price target is 127.2 USD. This implie…
- [Boston Scientific Corporation (BSX) Maintains Analyst Ratings Amid Target...](https://finance.yahoo.com/news/boston-scientific-corporation-bsx-maintains-115253002.html)
  - Boston Scientific Corporation (NYSE:BSX) is one of the best medical technology stocks to invest in....
- [What Are Wall Street Analysts' Target Price for Boston Scientific Stock?](https://finance.yahoo.com/markets/stocks/articles/wall-street-analysts-target-price-105120549.html)
  - Boston Scientific underperformed the broader market, though analysts remain optimistic, citing...
- [Here is Why Boston Scientific Corporation (BSX) is Highly Favored by Hedge Funds](https://finance.yahoo.com/news/why-boston-scientific-corporation-bsx-203522267.html)
  - Boston Scientific Corporation (NYSE:BSX) is one of the 10 best healthcare equipment stocks to buy...
- [Are Boston Scientific Corporation (NYSE:BSX) Investors Paying Above The...](https://finance.yahoo.com/news/boston-scientific-corporation-nyse-bsx-130014799.html)
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Boston Scientific fair value estimate is...
- [Boston Scientific (BSX) Analyst Ratings](https://stockanalysis.com/stocks/bsx/ratings/)
  - Boston Scientific Corporation (BSX) NYSE: BSX · Real-Time Price · USD · 105.41 · +0.49 (0.47%) At close: Aug 1, 2025, 4:00 PM · 105.00 · -0.41 (-0.39%) After…
- [BSX | Boston Scientific Corp. Analyst Estimates | MarketWatch](https://www.marketwatch.com/investing/stock/bsx/analystestimates)
  - | bsx u.s.: NYSE. Boston Scientific Corp. + Watchlist. Alert.Yearly Numbers. Estimates. BSX will report 2026 earnings on 02/03/2027. 2025.
- [BSX Stock Price and Chart — NYSE:BSX — TradingView](https://www.tradingview.com/symbols/NYSE-BSX/)
  - View live Boston Scientific Corporation chart to track its stock's price action. Find market predictions, BSX financials and market news.
- [Is Boston Scientific Corporation (BSX) overvalued... | MARKETSnap](https://marketsnap.com/bsx/)
  - Get comprehensive analysis for Boston Scientific Corporation (BSX) with earnings summaries, SWOT analysis, revenue segmentation, financial analysis, and stoc…

### Search warnings
- news:Boston Scientific Corporation (BSX) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:Boston Scientific Corporation (BSX) Estimate intrinsic value under base / bull / bear scenarios analyst view: No results found.

## Web research — web_drivers

- Queries: Boston Scientific Corporation (BSX) Estimate intrinsic value under base / bull / bear scenarios, Boston Scientific Corporation (BSX) outlook OR catalyst OR commodity OR demand drivers, Boston Scientific Corporation (BSX) sector drivers OR market demand OR competitive position
- Unique hits: 14
- Pages fetched: 3/3

### Web synthesis — web_drivers
- Compare how changes in revenue growth, operating margins, and wacc impact the final intrinsic value estimate and downside risk.
- See the Boston Scientific intrinsic value estimate from a two-stage DCF, with sensitivity range and margin of safety.
- | app.marginofinsight.com | https://app.marginofinsight.com/stocks/bsx/thesis May 12, 2026 · Investment thesis, moat analysis, bull/bear scenarios, risk register, and institutional ownership analysis for Boston Scientific Corporation.

### Sources found
- [Boston Scientific Corporation (BSX) Intrinsic Value & DCF ...](https://vcpscanner.com/valuation/bsx/dcf)
  - Analyze the Bear, Base, and Bull case DCF scenarios. Compare how changes in revenue growth, operating margins, and wacc impact the final intrinsic value esti…
- [BSX Fair Value 2026 — 13 Valuation Models | CirclFi](https://circlfi.com/stock/BSX/)
  - 5 days ago · CirclFi puts Boston Scientific Corporation (BSX)'s intrinsic value at $45.44 — the median of 11 independent model estimates as of 2026-08-04, ra…
- [BSX Intrinsic Value: Is Boston Scientific Undervalued?](https://minivaluator.com/dcf/BSX)
  - Jul 30, 2026 · Is BSX undervalued? See the Boston Scientific intrinsic value estimate from a two-stage DCF, with sensitivity range and margin of safety.
- [Boston Scientific Corporation (BSX) — Investment Thesis ...](https://app.marginofinsight.com/stocks/bsx/thesis)
  - May 12, 2026 · Investment thesis, moat analysis, bull/bear scenarios, risk register, and institutional ownership analysis for Boston Scientific Corporation. …
- [Boston Scientific Corporation (BSX) is attracting investor attention: Here is what you should know](https://www.msn.com/en-us/money/topstocks/boston-scientific-corporation-bsx-is-attracting-investor-attention-here-is-what-you-should-know/ar-AA226ePf?ocid=BingNewsVerp)
  - Boston Scientific (BSX) has recently been on Zacks.com's list of the most searched stocks. Therefore, you might want to consider some of the key factors that…
- [Boston Scientific (BSX) Stock Price & Overview](https://stockanalysis.com/stocks/bsx/)
  - 2 weeks ago - Full-year 2026 outlook was revised down due to WATCHMAN and EP headwinds, with organic revenue now expected to grow 5%-6% and adjusted EPS 7%-8…
- [Boston Scientific (BSX) Stock Analysis](https://tickeron.com/ticker/BSX/)
  - 5 days ago - Over the past 30 days, shares have traded in a relatively tight band between approximately $42.25 and $45.30, reflecting a market that is largel…
- [Boston Scientific Corp (BSX)](https://www.morningstar.com/stocks/xnys/bsx/quote)
  - July 6, 2026 - Boston reported second-quarter results that included revenue of $5.44 billion (up 7% operationally) and net income of $905 million (up 14% yea…
- [Boston Scientific BSX Draws Bullish Targets Despite Lawsuit Hit - StocksToTrade](https://stockstotrade.com/news/boston-scientific-corporation-bsx-news-2026_04_22-2/)
  - April 22, 2026 - For active traders, this sets the stage: a quality earnings engine, a stretched but normal MedTech multiple, and a chart trying to repair da…
- [Boston Scientific Corporation (BSX) Stock Analysis: Exploring A 34% Potential Upside With Strong Buy Ratings](https://www.directorstalkinterviews.com/boston-scientific-corporation-bsx-stock-analysis-exploring-a-34-potential-upside-with-strong-buy-ratings/4121258935)
  - 5 days ago - A significant aspect of Boston ... is its consistent revenue growth, clocking in at 7.50%. This growth underscores the company’s ability to expa…
- [Boston Scientific Corporation (BSX) Stock Analysis: 66% Potential Upside With Strong Buy Ratings](https://www.directorstalkinterviews.com/boston-scientific-corporation-bsx-stock-analysis-66-potential-upside-with-strong-buy-ratings/4121255490)
  - July 6, 2026 - The company’s investment in cutting-edge technologies such as the WATCHMAN FLX LAAC device and its extensive range of cardiac, gastrointestina…
- [Boston Scientific stock reflects steady medtech demand](https://www.ad-hoc-news.de/boerse/news/ueberblick/boston-scientific-stock-reflects-steady-medtech-demand/69762743)
  - 1 month ago - Boston Scientific stock continues to mirror the long-term growth story in minimally invasive medical devices, supported by a diversified portfo…

### Search warnings
- news:Boston Scientific Corporation (BSX) outlook OR catalyst OR commodity OR demand drivers: No results found.

## SEC filing [S26]
- Filing: 10-K dated — for —
- Accession: —
- Local extraction: succeeded (Item 1: 42,116 chars; Item 1A: 50,000 chars; Item 7: 50,000 chars)

## Company setup & business model

- Our Company  Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of interventional medical specialties.
- We believe that our  execution of these strategic imperatives will help us deliver on our mission, drive innovation and increase value for our customers and employees, while strengthening our leadership position in the medical device industry and delivering profitable revenue growth.
- We expect to continue to invest in our core businesses and pursue opportunities to diversify and further expand our presence in strategic, high-growth adjacencies and new global markets, including growth within the countries we define as emerging markets.

_Source: latest 10-K Item 1 (Business), summarized locally._

## SEC Qualitative Analysis (Items 1, 1A, & 7)

### Item 1 — Business
- Our Company  Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of interventional medical specialties.
- We believe that our  execution of these strategic imperatives will help us deliver on our mission, drive innovation and increase value for our customers and employees, while strengthening our leadership position in the medical device industry and delivering profitable revenue growth.
- We expect to continue to invest in our core businesses and pursue opportunities to diversify and further expand our presence in strategic, high-growth adjacencies and new global markets, including growth within the countries we define as emerging markets.

### Item 1A — Risk Factors
- In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk factors should be considered carefully in evaluating our business.
- Our business, financial condition, cash flows or results of operations could be materially adversely affected by any of these risks.
- The considerations and risks that follow are organized within relevant headings but may be relevant to other headings as well.

### Item 7 — MD&A
- AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS  The following discussion and analysis provides information management believes to be relevant to understanding the financial condition and results of operations of Boston Scientific Corporation and its subsidiaries for the years ended December 31, 2025 and 2024.
- For a full understanding of our financial condition and results of operations, this discussion should be read in conjunction with our consolidated financial statements and accompanying notes included in Part II, Item 8.
- For additional information on our financial condition and results of operations for the year ended December 31, 2023, refer to Part II, Item 7.

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** BSX fundamentals (yfinance)
  - Boston Scientific Corporation: price=49.31, rev=20074000000.0, fcf=3404000000.0, shares=1449229526.0, rev_cagr=0.16541890019606442, ROIC=0.11079132421446163, FCF yield=0.0476340…
- **[S2]** BSX DCF valuation (dcf)
  - Base share price=58.094833021954166, bull=117.1271404644911, bear=24.880687458634615
- **[S3]** BSX EV/EBITDA valuation (multiples)
  - Base implied price=51.2807003685074, multiple=16.42267837867503
- **[S4]** BSX Stock Price Target | Boston Scientific Analyst Ratings (web) — https://www.pricetargets.com/NYSE/BSX/
  - Boston Scientific - BSX Stock Price Target and Predictions.The average price target represents a 47.80% upside from the last price of $48.46. This chart shows the closing price …
- **[S5]** Boston Scientific (BSX) Stock Forecast: Analyst Ratings, Predictions... (web) — https://public.com/stocks/bsx/forecast-price-target
  - 22 analysts have given Boston Scientific (BSX) a consensus rating of Buy while the Boston Scientific (BSX) price prediction in 2026 is $78.82.
- **[S6]** Boston Scientific Corporation (BSX) Stock Price... - Yahoo Finance (web) — https://finance.yahoo.com/quote/BSX/
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.What Are Wall Street…
- **[S7]** BOSTON SCIENTIFIC CORP(NYSE:BSX) stock Analyst Ratings (web) — https://www.chartmill.com/stock/quote/BSX/analyst-ratings
  - What is the average price target for BOSTON SCIENTIFIC CORP (BSX) stock? 40 analysts have analysed BSX and the average price target is 127.2 USD. This implies a price increase o…
- **[S8]** Boston Scientific Corporation (BSX) Maintains Analyst Ratings Amid Target... (web) — https://finance.yahoo.com/news/boston-scientific-corporation-bsx-maintains-115253002.html
  - Boston Scientific Corporation (NYSE:BSX) is one of the best medical technology stocks to invest in....
- **[S9]** What Are Wall Street Analysts' Target Price for Boston Scientific Stock? (web) — https://finance.yahoo.com/markets/stocks/articles/wall-street-analysts-target-price-105120549.html
  - Boston Scientific underperformed the broader market, though analysts remain optimistic, citing...
- **[S10]** Here is Why Boston Scientific Corporation (BSX) is Highly Favored by Hedge Funds (web) — https://finance.yahoo.com/news/why-boston-scientific-corporation-bsx-203522267.html
  - Boston Scientific Corporation (NYSE:BSX) is one of the 10 best healthcare equipment stocks to buy...
- **[S11]** Are Boston Scientific Corporation (NYSE:BSX) Investors Paying Above The... (web) — https://finance.yahoo.com/news/boston-scientific-corporation-nyse-bsx-130014799.html
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Boston Scientific fair value estimate is...
- **[S12]** BSX Stock Price Target | Boston Scientific Analyst Ratings (web_page) — https://www.pricetargets.com/NYSE/BSX/
  - BSX Stock Price Target | Boston Scientific Analyst Ratings Skip to main content Boston Scientific - BSX Stock Price Target and Predictions Target and Analyst Ratings Price Targe…
- **[S13]** Boston Scientific (BSX) Stock Forecast: Analyst Ratings, Predictions & Price Target 2026 (web_page) — https://public.com/stocks/bsx/forecast-price-target
  - Boston Scientific (BSX) Stock Forecast: Analyst Ratings, Predictions & Price Target 2026 Skip to main About BSX Options chain Market cap P/E ratio Forecast Earnings News Pre-mar…
- **[S14]** Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/BSX/
  - Boston Scientific Corporation (BSX) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column NY…
- **[S15]** Boston Scientific Corporation (BSX) Intrinsic Value & DCF ... (web) — https://vcpscanner.com/valuation/bsx/dcf
  - Analyze the Bear, Base, and Bull case DCF scenarios. Compare how changes in revenue growth, operating margins, and wacc impact the final intrinsic value estimate and downside risk.
- **[S16]** BSX Fair Value 2026 — 13 Valuation Models | CirclFi (web) — https://circlfi.com/stock/BSX/
  - 5 days ago · CirclFi puts Boston Scientific Corporation (BSX)'s intrinsic value at $45.44 — the median of 11 independent model estimates as of 2026-08-04, ranging from $5.77 to …
- **[S17]** BSX Intrinsic Value: Is Boston Scientific Undervalued? (web) — https://minivaluator.com/dcf/BSX
  - Jul 30, 2026 · Is BSX undervalued? See the Boston Scientific intrinsic value estimate from a two-stage DCF, with sensitivity range and margin of safety.
- **[S18]** Boston Scientific Corporation (BSX) — Investment Thesis ... (web) — https://app.marginofinsight.com/stocks/bsx/thesis
  - May 12, 2026 · Investment thesis, moat analysis, bull/bear scenarios, risk register, and institutional ownership analysis for Boston Scientific Corporation. Narrow moat. Top hol…
- **[S19]** Boston Scientific Corporation (BSX) is attracting investor attention: Here is what you should know (web) — https://www.msn.com/en-us/money/topstocks/boston-scientific-corporation-bsx-is-attracting-investor-attention-here-is-what-you-should-know/ar-AA226ePf?ocid=BingNewsVerp
  - Boston Scientific (BSX) has recently been on Zacks.com's list of the most searched stocks. Therefore, you might want to consider some of the key factors that could influence the…
- **[S20]** Boston Scientific (BSX) Stock Price & Overview (web) — https://stockanalysis.com/stocks/bsx/
  - 2 weeks ago - Full-year 2026 outlook was revised down due to WATCHMAN and EP headwinds, with organic revenue now expected to grow 5%-6% and adjusted EPS 7%-8%. Restructuring and…
- **[S21]** Boston Scientific (BSX) Stock Analysis (web) — https://tickeron.com/ticker/BSX/
  - 5 days ago - Over the past 30 days, shares have traded in a relatively tight band between approximately $42.25 and $45.30, reflecting a market that is largely awaiting the next …
- **[S22]** Boston Scientific Corp (BSX) (web) — https://www.morningstar.com/stocks/xnys/bsx/quote
  - July 6, 2026 - Boston reported second-quarter results that included revenue of $5.44 billion (up 7% operationally) and net income of $905 million (up 14% year over year), along …
- **[S23]** Boston Scientific Corporation (BSX) Intrinsic Value & DCF Model 2026 | VCP Scanner (web_page) — https://vcpscanner.com/valuation/bsx/dcf
  - Boston Scientific Corporation (BSX) Intrinsic Value & DCF Model 2026 | VCP Scanner Boston Scientific Corporation ( BSX ) DCF Valuation • Discounted Cash Flow intrinsic value wit…
- **[S24]** BSX Fair Value 2026 — 13 Valuation Models | CirclFi (web_page) — https://circlfi.com/stock/BSX/
  - BSX Fair Value 2026 — 13 Valuation Models | CirclFi Skip to main content Boston Scientific Corporation (BSX) Fair Value 2026 BSX · Medical Devices · 2026-08-08 By CirclFi Resear…
- **[S25]** BSX Intrinsic Value: Is Boston Scientific Undervalued? (web_page) — https://minivaluator.com/dcf/BSX
  - BSX Intrinsic Value: Is Boston Scientific Undervalued? DCF Valuations › Healthcare › BSX Boston Scientific Corporation (BSX) Intrinsic Value & DCF Valuation Medical - Devices · …
- **[S26]** BSX 10-K (sec)
  - Item 1 chars=42116, Item 1A chars=50000, Item 7 chars=50000, ok=True, source=cache
- **[S27]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Our Company  Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of interven…
- **[S28]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk f…
- **[S29]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS  The following discussion and analysis provides information management believes to be relevant …
- **[S30]** BSX scenario price ranges (scenarios)
  - ok=True; base mid=55.90597213311262; headwinds=3; tailwinds=8
- **[S31]** BSX Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=2.8194683105366325; zone=safe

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

# BSX — Planned Research Report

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
- Company: Boston Scientific Corporation
- Sector / industry: Healthcare / Medical Devices
- Price: 49.31
- 52-week range: $42.20 – $109.50
- Market cap: $71.46B
- Enterprise value: $83.79B
- Shares outstanding: 1.45B
- Beta: 0.566
- Book equity: $24.23B
- Revenue (latest): $20.07B
- EBITDA (latest): $5.10B
- Free cash flow (latest): $3.40B
- Operating income: $3.97B
- Operating margin: 19.8%
- EV / EBITDA: 16.4x
- ROIC: 11.1%
- FCF yield: 4.8%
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
![Revenue & FCF history](/charts/BSX_deep_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/BSX_deep_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/BSX_deep_base_fcf_path.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $49.31
- Base revenue: $20.07B
- Shares: 1.45B
- Net debt (Debt−Cash): $9.47B

- Lease liabilities (not in funded DCF bridge): $125.00M
- Reported net debt (incl. leases): $9.47B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">12.9%</td><td class="num">15.0%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">$36.06B</td><td class="num">$24.88</td><td class="num">-49.5%</td></tr><tr><td>base</td><td class="num">19.9%</td><td class="num">17.0%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$84.19B</td><td class="num">$58.09</td><td class="num">17.8%</td></tr><tr><td>bull</td><td class="num">26.9%</td><td class="num">20.0%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$169.74B</td><td class="num">$117.13</td><td class="num">137.5%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (19.9%).


### Base-case projected FCF

- Year 1: revenue $24.06B, FCF $4.08B (PV $3.71B)
- Year 2: revenue $28.84B, FCF $4.89B (PV $4.04B)
- Year 3: revenue $34.57B, FCF $5.86B (PV $4.40B)
- Year 4: revenue $41.44B, FCF $7.03B (PV $4.80B)
- Year 5: revenue $49.67B, FCF $8.42B (PV $5.23B)
- Terminal value $115.12B (PV $71.48B)

## Altman Z-score (medium-term bankruptcy risk) [S15]

**Ticker:** BSX
**Primary model:** `z_double_prime`
**Z-score:** **2.82** — Safe zone (Z'')

### Medium-term read (18–36 months)

Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 3.25 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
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
| Market value of equity | $71.46B |
| Book equity | $24.23B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.077 |
| X2 | Retained earnings / Total assets | 0.128 |
| X3 | EBIT / Total assets | 0.085 |
| X4 | Market equity / Total liabilities | 3.722 |
| X4b | Book equity / Total liabilities (Z'') | 1.262 |
| X5 | Sales / Total assets | 0.460 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Healthcare / Medical Devices) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Web research — web_research

- Queries: Boston Scientific Corporation (BSX) Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A
- Unique hits: 4
- Pages fetched: 3/3

### Web synthesis — web_research
- Find market predictions, BSX financials and market news.
- How we ensure product and patient safety.
- | finance.yahoo.com | https://finance.yahoo.com/markets/stocks/articles/investors-buy-boston-scientific-stock-155100262.html Boston Scientific Corporation BSX retains durable medical-device franchises, but its investment case has become harder to defend.

### Sources found
- [BSX Stock Price and Chart — NYSE:BSX — TradingView](https://www.tradingview.com/symbols/NYSE-BSX/)
  - View live Boston Scientific Corporation chart to track its stock's price action. Find market predictions, BSX financials and market news.
- [Advancing Science for Life - US - Boston Scientific](https://www.bostonscientific.com/)
  - Boston Scientific employees signs a Boston Scientific quality wall. Corporate responsibility. How we ensure product and patient safety. At Boston Scientific,…
- [Boston Scientific Corporation (BSX) Stock Research Report | Flash](https://flash.stocksentinel.ai/research/BSX)
  - Boston Scientific Corp (BSX) Investment Analysis. 1. Executive Summary. Boston Scientific Corporation is a leading global medical device manufacturer dedicat…
- [Should Investors Buy Boston Scientific Stock Despite Near-Term...](https://finance.yahoo.com/markets/stocks/articles/investors-buy-boston-scientific-stock-155100262.html)
  - Boston Scientific Corporation BSX retains durable medical-device franchises, but its investment case has become harder to defend. Management lowered its 2026…

### Search warnings
- news:Boston Scientific Corporation (BSX) Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A: No results found.

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-11 (DTE 34)
- Candidates: 0
- ATM IV (est.): 54.4%
- IV rank: — (1 local samples)
- HV rank (20d realized): 32.6%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## SEC filing [S11]
- Filing: 10-K dated — for —
- Accession: —
- Local extraction: succeeded (Item 1: 42,116 chars; Item 1A: 50,000 chars; Item 7: 50,000 chars)

## Company setup & business model

- Our Company  Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of interventional medical specialties.
- We believe that our  execution of these strategic imperatives will help us deliver on our mission, drive innovation and increase value for our customers and employees, while strengthening our leadership position in the medical device industry and delivering profitable revenue growth.
- We expect to continue to invest in our core businesses and pursue opportunities to diversify and further expand our presence in strategic, high-growth adjacencies and new global markets, including growth within the countries we define as emerging markets.

_Source: latest 10-K Item 1 (Business), summarized locally._

## SEC Qualitative Analysis (Items 1, 1A, & 7)

### Item 1 — Business
- Our Company  Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of interventional medical specialties.
- We believe that our  execution of these strategic imperatives will help us deliver on our mission, drive innovation and increase value for our customers and employees, while strengthening our leadership position in the medical device industry and delivering profitable revenue growth.
- We expect to continue to invest in our core businesses and pursue opportunities to diversify and further expand our presence in strategic, high-growth adjacencies and new global markets, including growth within the countries we define as emerging markets.

### Item 1A — Risk Factors
- In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk factors should be considered carefully in evaluating our business.
- Our business, financial condition, cash flows or results of operations could be materially adversely affected by any of these risks.
- The considerations and risks that follow are organized within relevant headings but may be relevant to other headings as well.

### Item 7 — MD&A
- AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS  The following discussion and analysis provides information management believes to be relevant to understanding the financial condition and results of operations of Boston Scientific Corporation and its subsidiaries for the years ended December 31, 2025 and 2024.
- For a full understanding of our financial condition and results of operations, this discussion should be read in conjunction with our consolidated financial statements and accompanying notes included in Part II, Item 8.
- For additional information on our financial condition and results of operations for the year ended December 31, 2023, refer to Part II, Item 7.

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** BSX fundamentals (yfinance)
  - Boston Scientific Corporation: price=49.31, rev=20074000000.0, fcf=3404000000.0, shares=1449229526.0, rev_cagr=0.16541890019606442, ROIC=0.11079132421446163, FCF yield=0.0476340…
- **[S2]** BSX DCF valuation (dcf)
  - Base share price=58.094833021954166, bull=117.1271404644911, bear=24.880687458634615
- **[S3]** BSX put screen (yfinance_options)
  - Expiration 2026-09-11 (DTE 34): 0 candidates; IV=0.5441940112304688, IV rank=None, HV rank=0.3258379154190522. Delta band approximated via % OTM when greeks are unavailable; IV …
- **[S4]** BSX Stock Price and Chart — NYSE:BSX — TradingView (web) — https://www.tradingview.com/symbols/NYSE-BSX/
  - View live Boston Scientific Corporation chart to track its stock's price action. Find market predictions, BSX financials and market news.
- **[S5]** Advancing Science for Life - US - Boston Scientific (web) — https://www.bostonscientific.com/
  - Boston Scientific employees signs a Boston Scientific quality wall. Corporate responsibility. How we ensure product and patient safety. At Boston Scientific, every employee play…
- **[S6]** Boston Scientific Corporation (BSX) Stock Research Report | Flash (web) — https://flash.stocksentinel.ai/research/BSX
  - Boston Scientific Corp (BSX) Investment Analysis. 1. Executive Summary. Boston Scientific Corporation is a leading global medical device manufacturer dedicated to advancing pati…
- **[S7]** Should Investors Buy Boston Scientific Stock Despite Near-Term... (web) — https://finance.yahoo.com/markets/stocks/articles/investors-buy-boston-scientific-stock-155100262.html
  - Boston Scientific Corporation BSX retains durable medical-device franchises, but its investment case has become harder to defend. Management lowered its 2026 outlook as WATCHMAN…
- **[S8]** BSX Stock Price and Chart — NYSE:BSX — TradingView (web_page) — https://www.tradingview.com/symbols/NYSE-BSX/
  - BSX Stock Price and Chart — NYSE:BSX — TradingView Search EN Get started Boston Scientific Corporation BSX New York Stock Exchange BSX New York Stock Exchange BSX New York Stock…
- **[S9]** Advancing Science for Life - US  
       - Boston Scientific (web_page) — https://www.bostonscientific.com/
  - Advancing Science for Life - US          - Boston Scientific Skip to main content My account Sign in or create account Boston Scientific accounts are for healthcare professional…
- **[S10]** Boston Scientific Corporation (BSX) Stock Research Report | Flash (web_page) — https://flash.stocksentinel.ai/research/BSX
  - Boston Scientific Corporation (BSX) Stock Research Report | Flash Boston Scientific Corporation (BSX) Stock Research Report Boston Scientific’s pressured core franchises create …
- **[S11]** BSX 10-K (sec)
  - Item 1 chars=42116, Item 1A chars=50000, Item 7 chars=50000, ok=True, source=cache
- **[S12]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Our Company  Boston Scientific Corporation is a global developer, manufacturer and marketer of medical devices that are used in a broad range of interven…
- **[S13]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - In addition to the other information contained in this Annual Report on Form 10-K (this Annual Report) and the exhibits hereto, the following risk f…
- **[S14]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS  The following discussion and analysis provides information management believes to be relevant …
- **[S15]** BSX Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=2.8194683105366325; zone=safe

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

# BSX — Planned Research Report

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
- Company: Boston Scientific Corporation
- Sector / industry: Healthcare / Medical Devices
- Price: 49.31
- 52-week range: $42.20 – $109.50
- Market cap: $71.46B
- Enterprise value: $83.79B
- Shares outstanding: 1.45B
- Beta: 0.566
- Book equity: $24.23B
- Revenue (latest): $20.07B
- EBITDA (latest): $5.10B
- Free cash flow (latest): $3.40B
- Operating income: $3.97B
- Operating margin: 19.8%
- EV / EBITDA: 16.4x
- ROIC: 11.1%
- FCF yield: 4.8%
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
![Revenue & FCF history](/charts/BSX_income_revenue_fcf.png)

## Web research — web_research

- Queries: Boston Scientific Corporation (BSX) stock news OR headline risk, Boston Scientific Corporation (BSX) earnings OR catalyst OR guidance
- Unique hits: 8
- Pages fetched: 3/3

### Web synthesis — web_research
- | www.marketbeat.com | https://www.marketbeat.com/stocks/NYSE/BSX/news/ What's going on at Boston Scientific (NYSE:BSX)?
- Read today's BSX news from trusted media outlets at MarketBeat.
- [HIT] Boston Scientific (BSX) Stock Price, News & Analysis | www.marketbeat.com | https://www.marketbeat.com/stocks/NYSE/BSX/ Should You Buy or Sell Boston Scientific Stock?

### Sources found
- [BSX News Today | Why did Boston Scientific stock go up today?](https://www.marketbeat.com/stocks/NYSE/BSX/news/)
  - What's going on at Boston Scientific (NYSE:BSX)? Read today's BSX news from trusted media outlets at MarketBeat.
- [Boston Scientific Corp (BSX) Stock Price & News - Google Finance](https://www.google.com/finance/quote/BSX:NYSE)
  - Get real-time stock quotes, news, financial details, and analytics for Boston Scientific Corp from Google Finance.
- [Boston Scientific (BSX) Stock Price, News & Analysis](https://www.marketbeat.com/stocks/NYSE/BSX/)
  - Should You Buy or Sell Boston Scientific Stock? Get The Latest BSX Stock Analysis, Price Target, Earnings Estimates, Headlines, and Short Interest at MarketB…
- [Boston Scientific Corporation (BSX) - Yahoo Finance](https://finance.yahoo.com/quote/BSX/)
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Boston Scientific | Advancing Science For Life](https://investors.bostonscientific.com/)
  - Boston Scientific Conference Call Discussing Second Quarter Financial Results. July 29, 2026.
- [Boston Scientific (BSX) Earnings Date and Reports 2026](https://www.marketbeat.com/stocks/NYSE/BSX/earnings/)
  - BSX Upcoming Earnings. Boston Scientific's Q2 2026 earnings is estimated for Wednesday, July 29, 2026, based on past reporting schedules, with a conference c…
- [Boston Scientific (NYSE:BSX) - Earnings... - Simply Wall St](https://simplywall.st/stocks/us/healthcare/nyse-bsx/boston-scientific/past)
  - Boston Scientific Corporation announced earnings guidance for the fourth quarter and full year 2025. For the quarter, the company estimates net sales growth …
- [BSX - Boston Scientific Corp Earnings](https://finviz.com/quote.ashx?t=BSX&ty=ea)
  - BSX - Boston Scientific Corp - Stock screener for investors and traders, financial visualizations.Truist Cuts Boston Scientific Corporation (BSX) Price Targe…

### Search warnings
- news:Boston Scientific Corporation (BSX) stock news OR headline risk: No results found.
- news:Boston Scientific Corporation (BSX) earnings OR catalyst OR guidance: No results found.

## Put opportunities (heuristic) [S2]
- Expiration: 2026-09-11 (DTE 34)
- Candidates: 0
- ATM IV (est.): 54.4%
- IV rank: — (1 local samples)
- HV rank (20d realized): 32.6%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** BSX fundamentals (yfinance)
  - Boston Scientific Corporation: price=49.31, rev=20074000000.0, fcf=3404000000.0, shares=1449229526.0, rev_cagr=0.16541890019606442, ROIC=0.11079132421446163, FCF yield=0.0476340…
- **[S2]** BSX put screen (yfinance_options)
  - Expiration 2026-09-11 (DTE 34): 0 candidates; IV=0.5441940112304688, IV rank=None, HV rank=0.3258379154190522. Delta band approximated via % OTM when greeks are unavailable; IV …
- **[S3]** BSX News Today | Why did Boston Scientific stock go up today? (web) — https://www.marketbeat.com/stocks/NYSE/BSX/news/
  - What's going on at Boston Scientific (NYSE:BSX)? Read today's BSX news from trusted media outlets at MarketBeat.
- **[S4]** Boston Scientific Corp (BSX) Stock Price & News - Google Finance (web) — https://www.google.com/finance/quote/BSX:NYSE
  - Get real-time stock quotes, news, financial details, and analytics for Boston Scientific Corp from Google Finance.
- **[S5]** Boston Scientific (BSX) Stock Price, News & Analysis (web) — https://www.marketbeat.com/stocks/NYSE/BSX/
  - Should You Buy or Sell Boston Scientific Stock? Get The Latest BSX Stock Analysis, Price Target, Earnings Estimates, Headlines, and Short Interest at MarketBeat.
- **[S6]** Boston Scientific Corporation (BSX) - Yahoo Finance (web) — https://finance.yahoo.com/quote/BSX/
  - Find the latest Boston Scientific Corporation (BSX) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S7]** Boston Scientific | Advancing Science For Life (web) — https://investors.bostonscientific.com/
  - Boston Scientific Conference Call Discussing Second Quarter Financial Results. July 29, 2026.
- **[S8]** Boston Scientific (BSX) Earnings Date and Reports 2026 (web) — https://www.marketbeat.com/stocks/NYSE/BSX/earnings/
  - BSX Upcoming Earnings. Boston Scientific's Q2 2026 earnings is estimated for Wednesday, July 29, 2026, based on past reporting schedules, with a conference call scheduled at 8:0…
- **[S9]** Boston Scientific (NYSE:BSX) - Earnings... - Simply Wall St (web) — https://simplywall.st/stocks/us/healthcare/nyse-bsx/boston-scientific/past
  - Boston Scientific Corporation announced earnings guidance for the fourth quarter and full year 2025. For the quarter, the company estimates net sales growth to be in a range of …
- **[S10]** BSX - Boston Scientific Corp Earnings (web) — https://finviz.com/quote.ashx?t=BSX&ty=ea
  - BSX - Boston Scientific Corp - Stock screener for investors and traders, financial visualizations.Truist Cuts Boston Scientific Corporation (BSX) Price Target but Maintains Buy …
- **[S11]** BSX News Today | Why did Boston Scientific stock go up today? (web_page) — https://www.marketbeat.com/stocks/NYSE/BSX/news/
  - BSX News Today | Why did Boston Scientific stock go up today? Skip to main content → Barricks gold output fell from 2 million ounces to 719000 (From Golden Portfolio) (Ad) Free …
- **[S12]** Boston Scientific Corp (BSX) Stock Price & News - Google Finance (web_page) — https://www.google.com/finance/quote/BSX:NYSE
  - Boston Scientific Corp (BSX) Stock Price & News - Google Finance Finance Finance Finance finance_mode Home manage_search Market trends Portfolios add Create portfolio Watchlists…
- **[S13]** Boston Scientific (BSX) Stock Price, News & Analysis (web_page) — https://www.marketbeat.com/stocks/NYSE/BSX/
  - Boston Scientific (BSX) Stock Price, News & Analysis Skip to main content → Barricks gold output fell from 2 million ounces to 719000 (From Golden Portfolio) (Ad) Free BSX Stock…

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

# BSX — Planned Research Report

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
- Company: Boston Scientific Corporation
- Sector / industry: Healthcare / Medical Devices
- Price: 49.31
- 52-week range: $42.20 – $109.50
- Market cap: $71.46B
- Enterprise value: $83.79B
- Shares outstanding: 1.45B
- Beta: 0.566
- Book equity: $24.23B
- Revenue (latest): $20.07B
- EBITDA (latest): $5.10B
- Free cash flow (latest): $3.40B
- Operating income: $3.97B
- Operating margin: 19.8%
- EV / EBITDA: 16.4x
- ROIC: 11.1%
- FCF yield: 4.8%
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
![Revenue & FCF history](/charts/BSX_fast_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/BSX_fast_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/BSX_fast_base_fcf_path.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $49.31
- Base revenue: $20.07B
- Shares: 1.45B
- Net debt (Debt−Cash): $9.47B

- Lease liabilities (not in funded DCF bridge): $125.00M
- Reported net debt (incl. leases): $9.47B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">12.9%</td><td class="num">15.0%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">$36.06B</td><td class="num">$24.88</td><td class="num">-49.5%</td></tr><tr><td>base</td><td class="num">19.9%</td><td class="num">17.0%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$84.19B</td><td class="num">$58.09</td><td class="num">17.8%</td></tr><tr><td>bull</td><td class="num">26.9%</td><td class="num">20.0%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$169.74B</td><td class="num">$117.13</td><td class="num">137.5%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (19.9%).


### Base-case projected FCF

- Year 1: revenue $24.06B, FCF $4.08B (PV $3.71B)
- Year 2: revenue $28.84B, FCF $4.89B (PV $4.04B)
- Year 3: revenue $34.57B, FCF $5.86B (PV $4.40B)
- Year 4: revenue $41.44B, FCF $7.03B (PV $4.80B)
- Year 5: revenue $49.67B, FCF $8.42B (PV $5.23B)
- Terminal value $115.12B (PV $71.48B)

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-11 (DTE 34)
- Candidates: 0
- ATM IV (est.): 54.4%
- IV rank: — (1 local samples)
- HV rank (20d realized): 32.6%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** BSX fundamentals (yfinance)
  - Boston Scientific Corporation: price=49.31, rev=20074000000.0, fcf=3404000000.0, shares=1449229526.0, rev_cagr=0.16541890019606442, ROIC=0.11079132421446163, FCF yield=0.0476340…
- **[S2]** BSX DCF valuation (dcf)
  - Base share price=58.094833021954166, bull=117.1271404644911, bear=24.880687458634615
- **[S3]** BSX put screen (yfinance_options)
  - Expiration 2026-09-11 (DTE 34): 0 candidates; IV=0.5441940112304688, IV rank=None, HV rank=0.3258379154190522. Delta band approximated via % OTM when greeks are unavailable; IV …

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
