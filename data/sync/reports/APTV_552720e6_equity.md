# APTV — Planned Research Report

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
- Company: Aptiv PLC
- Sector / industry: Consumer Cyclical / Auto Parts
- Price: 49.56
- 52-week range: $46.16 – $88.93
- Market cap: $10.29B
- Enterprise value: $15.21B
- Shares outstanding: 207.63M
- Beta: 1.36
- Book equity: $9.21B
- Revenue (latest): $20.40B
- EBITDA (latest): $2.27B
- Free cash flow (latest): $1.53B
- Operating income: $2.02B
- Operating margin: 9.9%
- EV / EBITDA: 6.7x
- ROIC: 8.3%
- FCF yield: 14.9%
- Debt / Equity: 0.8791137178233952
- FCF / share: $7.36
- Revenue / share: $98.24

### Capital structure
- Cash: $1.85B
- Short-term debt: $81.00M
- Long-term debt: $7.47B
- Total debt (reported, may include leases): $8.09B
- Funded financial debt (bonds/bank): $7.55B
- Lease liabilities (ASC 842 / capital leases): $543.00M
- Net debt (total − cash): $6.24B
- Funded net debt (funded − cash): $5.70B
- Net debt / EBITDA (reported): 2.7x
- Funded net debt / EBITDA: 2.5x
- Working capital: $3.71B
- Total assets: $23.41B
- Total liabilities: $13.91B
- Retained earnings: $6.23B
- Current ratio: 1.7x

### Growth
- Revenue CAGR: 5.3%
- FCF CAGR: 54.0%
- Latest revenue YoY: 3.5%
- Latest FCF YoY: -5.4%

### Market expectations (yfinance, sparse)
- Mean target: $66.61
- Target range: $55.00 – $78.00
- Recommendation: buy

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $20.40B | $2.19B | $656.00M | $1.53B | $2.27B | $7.47B | $1.85B | $5.62B | $165.00M |
| 2024 | $19.71B | $2.45B | $830.00M | $1.62B | $3.45B | $7.84B | $1.57B | $6.27B | $1.79B |
| 2023 | $20.05B | $1.90B | $906.00M | $990.00M | $2.53B | $6.20B | $1.64B | $4.56B | $2.94B |
| 2022 | $17.49B | $1.26B | $844.00M | $419.00M | $1.97B | $6.45B | $1.53B | $4.92B | $594.00M |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/APTV_equity_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/APTV_equity_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/APTV_equity_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/APTV_equity_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/APTV_equity_scenario_ranges.png)

### Normalized price vs peers
![Normalized price vs peers](/charts/APTV_equity_peers_normalized.png)

## DCF valuation (base / bull / bear) [S3]

> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). EV → equity bridge is explicit. Impaired equity uses a $0 option floor. Not investment advice; assumptions are editable heuristics.

- Spot price: $49.56
- Base revenue: $20.40B
- Shares: 207.63M
- Funded net debt (ex-leases): $5.70B

- Lease liabilities (not in funded DCF bridge): $543.00M
- Reported net debt (incl. leases): $6.24B


### EV → equity bridge (base)

- PV of explicit UFCF: $5.88B
- PV of terminal value: $17.65B
- **Enterprise value:** $23.53B
- Less net debt (Funded net debt (ex-leases)): $5.70B
- Equity value (raw): $17.83B
- Equity value (published): $17.83B
- Diluted shares: 207.63M

- **Share price:** $85.87

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Yr1 g → term. g</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.5% → 1.5%</td><td class="num">4.6%</td><td class="num">10.0%</td><td class="num">1.5%</td><td class="num">$10.00B</td><td class="num">$4.30B</td><td class="num">$20.73</td><td class="num">-58.2%</td></tr><tr><td>base</td><td class="num">3.5% → 2.5%</td><td class="num">6.6%</td><td class="num">8.0%</td><td class="num">2.5%</td><td class="num">$23.53B</td><td class="num">$17.83B</td><td class="num">$85.87</td><td class="num">73.3%</td></tr><tr><td>bull</td><td class="num">10.5% → 3.0%</td><td class="num">9.6%</td><td class="num">7.0%</td><td class="num">3.0%</td><td class="num">$40.27B</td><td class="num">$34.57B</td><td class="num">$166.47</td><td class="num">235.9%</td></tr></tbody></table></div>

**Terminal-value cap (base):** PV(TV) reduced so it does not exceed 75% of enterprise value (explicit UFCF remains at least 25% of EV).

**Terminal-value cap (bull):** PV(TV) reduced so it does not exceed 75% of enterprise value (explicit UFCF remains at least 25% of EV).

### Assumption notes
- Retail/lease-heavy issuer: DCF equity bridge uses Funded Net Debt (bonds + bank debt − cash), excluding ASC 842 / capital lease liabilities.
- Base revenue growth seeded from historical rate (3.5%).
- Explicit-period revenue growth fades linearly toward terminal g (year-1 positive growth capped at 15% to avoid terminal over-inflation).
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $1.01B, D&A $991.00M, implied UFCF $1.35B.
- Reported FCF (OCF − |capex|) is $1.53B; DCF projects unlevered FCF, not levered FCF.
- Rf 4.25% (10y heuristic) + beta 1.36 × ERP 5.0% → r_e 11.05%.
- r_d 4.78% pretax, tax 21.0% → after-tax 3.78%.
- Weights E/V 57.7% / D/V 42.3% → WACC 7.97%.
- DCF net debt basis: Funded Net Debt (ex-leases).
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±20% crossed with UFCF / operating margin ±150 bps around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth-20%</td><td>margin-150bps</td><td class="num">$58.96</td><td class="num">19%</td></tr>
<tr><td>growth-20%</td><td>base margin</td><td class="num">$84.38</td><td class="num">70%</td></tr>
<tr><td>growth-20%</td><td>margin+150bps</td><td class="num">$109.80</td><td class="num">122%</td></tr>
<tr><td>base growth</td><td>margin-150bps</td><td class="num">$60.12</td><td class="num">21%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$85.87</td><td class="num">73%</td></tr>
<tr><td>base growth</td><td>margin+150bps</td><td class="num">$111.63</td><td class="num">125%</td></tr>
<tr><td>growth+20%</td><td>margin-150bps</td><td class="num">$61.28</td><td class="num">24%</td></tr>
<tr><td>growth+20%</td><td>base margin</td><td class="num">$87.38</td><td class="num">76%</td></tr>
<tr><td>growth+20%</td><td>margin+150bps</td><td class="num">$113.48</td><td class="num">129%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $21.11B, FCF $1.39B (PV $1.29B), growth 3.5%
- Year 2: revenue $21.79B, FCF $1.44B (PV $1.23B), growth 3.2%
- Year 3: revenue $22.44B, FCF $1.48B (PV $1.18B), growth 3.0%
- Year 4: revenue $23.06B, FCF $1.52B (PV $1.12B), growth 2.7%
- Year 5: revenue $23.63B, FCF $1.56B (PV $1.06B), growth 2.5%
- Terminal value $25.90B (PV $17.65B)

## Valuation — EV/EBITDA scenarios [S2]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $49.56
- Net debt used: $6.24B
- Operating metric: EBITDA

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$1.59B</td><td class="num">5.0x</td><td class="num">$7.99B</td><td class="num">$1.74B</td><td class="num">$8.40</td></tr>
<tr><td>base</td><td class="num">$2.27B</td><td class="num">6.7x</td><td class="num">$15.21B</td><td class="num">$8.97B</td><td class="num">$43.20</td></tr>
<tr><td>bull</td><td class="num">$2.73B</td><td class="num">8.4x</td><td class="num">$22.82B</td><td class="num">$16.58B</td><td class="num">$79.84</td></tr>
</tbody></table></div>

### Assumption notes
- Base EBITDA seeded from latest reported/TTM figure (2,271,000,000).
- Base multiple seeded from current EV/EBITDA (6.7x).

## Scenario price ranges (headwinds & tailwinds) [S39]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $49.56
- Sparse Street mean target: $66.61
- Anchor multiple: 6.7x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $2.27B
- Probability-weighted midpoint: **$46.41** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Auto Parts revenue=20398000000.0 ebitda=2271000000.0 fcf=1529000000.0 net_debt=6243000000.0 nd_ebitda=2.749009247027741 target=66.61111 rec=buy _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS The following management’s discussion and analysis of financial condition and results of operation _(source: item_7)_
- **Macro / demand slowdown** — Aptiv (NYSE:APTV) - Stock Analysis - Simply Wall St 5 days ago - Summary I stick with a 'Buy' rating for Aptiv PLC following my assessment of its upside potential and downside risk _(source: web)_
- **Competitive / pricing pressure** — Aptiv PLC ($APTV) Stock Forecast: Up 5.6% Today Aptiv PLC (APTV) is a global technology company that develops safer, greener, and more connected solutions enabling the future of mo _(source: web)_
- **Margin / cost headwind** — Decoding Aptiv PLC (APTV): A Strategic SWOT Insight - GuruFocus Aug 2, 2024 · APTV exhibits a strong competitive position with a focus on innovation and strategic partnerships that _(source: web)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $1.53B (yield 14.9%) _(source: fundamentals)_
- **Street target implies upside** — Mean target $66.61 vs spot $49.56 _(source: fundamentals)_
- **Product / pricing power** — ### Item 1A — Risk Factors - Set forth below are certain risks and uncertainties that could adversely affect our results of operations or financial condition and cause our actual r _(source: item_1a)_
- **Contract / backlog wins** — ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS The following management’s discussion and analysis of financial condition and results of operation _(source: item_7)_
- **Growth / execution upside** — Deutsche Bank downgrades Aptiv stock rating on growth concerns By Investing.com 1 week ago - Investing.com - Deutsche Bank downgraded Aptiv PLC (NYSE:APTV) to Hold from Buy on Tues _(source: web)_
- **Multiple re-rating / Street upgrades** — APTV Stock Price Target | Aptiv Analyst Ratings APTV Stock Price Target | Aptiv Analyst Ratings Skip to main content Aptiv - APTV Stock Price Target and Predictions Target and Anal _(source: web_page)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.24 | 0.74x | 4.4x | $2.14 | $5.72 | $9.30 | -88% |
| base | 0.46 | 1.02x | 6.7x | $39.44 | $44.67 | $49.90 | -10% |
| bull | 0.3 | 1.21x | 8.4x | $70.47 | $81.64 | $92.81 | +65% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $2.14 – $9.30 (mid $5.72) · EBITDA $1.68B · multiple 4.4x
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Auto Parts revenue=20398000000.0 ebitda=2271000000.0 fcf=1529000000.0 net_debt=6243000000.0 nd_ebitda=2.749009247027741 target
- Driver: **Regulatory / legal risk** — ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS The following management’s discussion and analysis of financial condition and 
- Driver: **Macro / demand slowdown** — Aptiv (NYSE:APTV) - Stock Analysis - Simply Wall St 5 days ago - Summary I stick with a 'Buy' rating for Aptiv PLC following my assessment of its upside potenti
- Driver: **Competitive / pricing pressure** — Aptiv PLC ($APTV) Stock Forecast: Up 5.6% Today Aptiv PLC (APTV) is a global technology company that develops safer, greener, and more connected solutions enabl
- Driver: **Margin / cost headwind** — Decoding Aptiv PLC (APTV): A Strategic SWOT Insight - GuruFocus Aug 2, 2024 · APTV exhibits a strong competitive position with a focus on innovation and strateg

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $39.44 – $49.90 (mid $44.67) · EBITDA $2.32B · multiple 6.7x
- Driver: **Positive free cash flow** — FCF $1.53B (yield 14.9%)
- Driver: **Street target implies upside** — Mean target $66.61 vs spot $49.56
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Auto Parts revenue=20398000000.0 ebitda=2271000000.0 fcf=1529000000.0 net_debt=6243000000.0 nd_ebitda=2.749009247027741 target
- Driver: **Regulatory / legal risk** — ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS The following management’s discussion and analysis of financial condition and 

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $70.47 – $92.81 (mid $81.64) · EBITDA $2.75B · multiple 8.4x
- Driver: **Positive free cash flow** — FCF $1.53B (yield 14.9%)
- Driver: **Street target implies upside** — Mean target $66.61 vs spot $49.56
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors - Set forth below are certain risks and uncertainties that could adversely affect our results of operations or financial condition an
- Driver: **Contract / backlog wins** — ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS The following management’s discussion and analysis of financial condition and 
- Driver: **Growth / execution upside** — Deutsche Bank downgrades Aptiv stock rating on growth concerns By Investing.com 1 week ago - Investing.com - Deutsche Bank downgraded Aptiv PLC (NYSE:APTV) to H

### Method notes

- Item 1A risks weighted toward headwinds.
- Peer EV/EBITDA band 4.7x–7.7x (median 6.9x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S40]

**Ticker:** APTV
**Primary model:** `classic`
**Z-score:** **2.06** — Grey zone

### Medium-term read (18–36 months)

Elevated distress risk over a medium-term window — neither clearly safe nor clearly bankrupt. Stress cash, refinancing, and earnings durability.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 2.06 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 2.97 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $23.41B |
| Total liabilities | $13.91B |
| Working capital | $3.71B |
| Current assets | $8.74B |
| Current liabilities | $5.04B |
| Retained earnings | $6.23B |
| EBIT / operating income | $1.28B |
| Sales / revenue | $20.40B |
| Market value of equity | $10.29B |
| Book equity | $9.21B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.158 |
| X2 | Retained earnings / Total assets | 0.266 |
| X3 | EBIT / Total assets | 0.055 |
| X4 | Market equity / Total liabilities | 0.740 |
| X4b | Book equity / Total liabilities (Z'') | 0.662 |
| X5 | Sales / Total assets | 0.871 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Primary screen uses classic public Altman Z (manufacturing-oriented sample)._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Peer & factor comps

- Sector / industry: Consumer Cyclical / Auto Parts
- Peers: MGA, BWA, LEA, VC, MBLY, ALV

| Ticker | Company | EV/EBITDA | P/E | FCF yield | ND/EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| APTV | Aptiv PLC | 4.7x | 7.6x | 15.7% | 1.5x | 5.2% |
| MGA | Magna International, Inc. | 5.6x | 9.1x | 12.4% | 1.2x | 6.5% |
| BWA | BorgWarner Inc. | 7.7x | 11.6x | 7.6% | 0.8x | 8.1% |
| LEA | Lear Corporation | 5.1x | 7.3x | 10.3% | 1.5x | 12.1% |
| VC | Visteon Corporation | 6.9x | 10.3x | 7.0% | -0.5x | 9.5% |
| MBLY | Mobileye Global Inc. | -25.8x | 19.0x | 8.6% | 6.1x | -40.1% |
| ALV | Autoliv, Inc. | 6.9x | 10.3x | 8.3% | 1.2x | 25.9% |
| **Peer median** | | 6.2x | 10.3x | 8.5% | 1.2x | 8.8% |

- Peer set (curated sub-industry): MGA, BWA, LEA, VC, MBLY, ALV
- Beta vs MGA (daily, ~5y overlap): 0.74

_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._

## Earnings, guidance & revision catalysts

- Next earnings (calendar): 2026-10-29

| Date | EPS est | EPS actual | Surprise | 1-day move |
|---|---:|---:|---:|---:|
| 2026-10-29 | 1.33 | — | — | — |
| 2026-08-04 | 1.43 | 1.63 | 0.20 | -1.5% |
| 2026-05-05 | 1.58 | 1.71 | 0.13 | 3.6% |
| 2026-02-02 | 1.86 | 1.86 | 0.00 | 0.3% |
| 2025-10-30 | 1.83 | 2.17 | 0.34 | -1.2% |
| 2025-07-31 | 1.83 | 2.12 | 0.29 | -4.4% |
| 2025-05-01 | 1.53 | 1.69 | 0.16 | 3.5% |
| 2025-02-06 | 1.65 | 1.75 | 0.10 | 1.0% |
| 2024-10-31 | 1.66 | 1.83 | 0.17 | -0.8% |
| 2024-08-01 | 1.42 | 1.58 | 0.16 | -4.8% |
| 2024-05-02 | 1.00 | 1.16 | 0.16 | 3.9% |
| 2024-01-31 | 1.33 | 1.40 | 0.07 | 2.7% |

_EPS surprise vs 1-day move Pearson r=-0.452 (n=11, p≈0.128); treat as suggestive only._

_Guidance vs Street and adjusted EBITDA are often missing from free feeds; use web/SEC sections for narrative guidance._

## Recent SEC filings (10-Q / 8-K)

| Date | Form | Description |
|---|---|---|
| 2026-08-04 | 10-Q | [10-Q](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000061/aptv-20260630.htm) |
| 2026-08-04 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000057/aptv-20260804.htm) |
| 2026-05-05 | 10-Q | [10-Q](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000048/aptv-20260331.htm) |
| 2026-05-05 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000044/aptv-20260505.htm) |
| 2026-04-30 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000039/aptv-20260429.htm) |
| 2026-04-06 | 8-K | [FORM 8-K](https://www.sec.gov/Archives/edgar/data/1521332/000095010326005345/dp244900_8k.htm) |
| 2026-04-01 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1521332/000119312526138225/d110967d8k.htm) |
| 2026-03-20 | 8-K | [FORM 8-K](https://www.sec.gov/Archives/edgar/data/1521332/000095010326004474/dp243887_8k.htm) |
| 2026-03-16 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000032/aptv-20260313.htm) |
| 2026-03-06 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000024/aptv-20260306.htm) |
| 2026-03-06 | 8-K | [FORM 8-K](https://www.sec.gov/Archives/edgar/data/1521332/000095010326003376/dp242855_8k.htm) |
| 2026-03-05 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000022/aptv-20260305.htm) |

_Headlines/meta only — documents not fully parsed in this pass._

## Key driver analysis (quarterly)

Pearson / Spearman correlations of quarterly stock returns with fundamentals.

| Driver | Pearson r | p | n | Spearman ρ | p |
|---|---:|---:|---:|---:|---:|
| Revenue growth (YoY) | — | — | 1 | — | — |
| Free cash flow | 0.326 | 0.550 | 5 | -0.200 | 0.724 |
| FCF margin | 0.390 | 0.464 | 5 | 0.100 | 0.862 |
| Operating cash flow | 0.369 | 0.492 | 5 | -0.100 | 0.862 |
| Long-term debt level | 0.174 | 0.760 | 5 | 0.500 | 0.317 |
| EBITDA | -0.882 | 0.001 | 5 | -0.900 | 0.000 |
| Capex (abs) | 0.180 | 0.751 | 5 | 0.500 | 0.317 |

### Regime check (FCF)

- later: r=0.326 (n=5, p≈0.55)

- Correlations describe association, not causation.
- Small samples (especially regime splits) are directional only.
- Regime split at 2023-12-31 (sample midpoint); directional only.

## 1. Executive Summary & Valuation Summary Table

| Valuation Metric | Value | Implied Upside / Downside | Methodology Description |
| :--- | :--- | :--- | :--- |
| **Current Spot Price** | $49.56 | — | Live market price |
| **DCF Intrinsic Value (Base)** | $85.87 | 73.3% | 5-Year Unlevered DCF (WACC: 8.0%, g: 2.5%) |
| **12-Month Target Price** | $59.51 | 20.1% | 40% faded UFCF DCF / 30% SOTP-EV multiples / 30% peer multiples |
| **Bear / Bull Range** | $20.73 – $166.47 | -58.2% / 235.9% | Downside stress test vs. secular upside case |

**Recommendation**: OVERWEIGHT
**12-Month Target Price**: $59.51 (Methodology: Blended weighting of DCF, Multiple Comps, and Asset/Run-Rate Multiples)
**Target Price Spread**: Base 73.3%, Bull 235.9%, Bear -58.2% vs. Spot ($49.56)

- **Pillar 1 — cash generation:** revenue $20.40B, FCF $1.53B, FCF yield 14.9%, ROIC 8.3%.
- **Pillar 2 — leverage mix:** funded ND $5.70B (2.51x EBITDA) vs reported ND $6.24B (2.75x) with leases $543.00M.
- **Pillar 3 — operating trajectory:** Rev YoY 3.5%, op. margin 9.9%.

## 2. Variant Perception & Street Consensus Debate

- **Street Consensus View:** rec=buy, mean target=$66.61. Sparse targets are not a full Street model.
- **Variant Thesis:** (1) funded-vs-lease split can re-rate equity if the market capitalizes ASC 842 as funded debt; (2) UFCF DCF vs levered FCF; (3) peer-median EV/EBITDA vs the name's print.
- **The Inflection Trigger:** funded ND/EBITDA path and whether FCF covers capex plus funded-debt service.

## 3. Segment Operating Teardown & Revenue Forensics

| Reportable Segment | Core Product Lines & Offerings | Secular / Industry Growth Driver | Margin / Pricing Dynamics |
| :--- | :--- | :--- | :--- |
| **Advanced Safety** | of 2025, Aptiv realigned its business into three reportable operating segments: and User E | End-market demand and content mix in Advanced Safety | Company-level operating margin 9.9% |
| **User Experience** | gned its business into three reportable operating segments: Advanced Safety and , Engineer | End-market demand and content mix in User Experience | Company-level operating margin 9.9% |
| **Engineered Components Group** | into three reportable operating segments: Advanced Safety and User Experience, and Electri | End-market demand and content mix in Engineered Components Group | Company-level operating margin 9.9% |
| **Electrical Distribution Systems** | segments: Advanced Safety and User Experience, Engineered Components Group and . - Prior p | End-market demand and content mix in Electrical Distribution Systems | Company-level operating margin 9.9% |

## Segment breakdown & revenue mix

- In connection with the Separation, in the first quarter of 2025, Aptiv realigned its business into three reportable operating segments: Advanced Safety and User Experience, Engineered Components Group and Electrical Distribution Systems.
- Prior period amounts have been adjusted retrospectively to reflect the change in reportable operating segments, consistent with the current year presentation, throughout the audited consolidated financial statements contained herein.
- Commencing with the first Quarterly Report on Form 10-Q of 2026, Aptiv will rename its Advanced Safety and User Experience segment to Intelligent Systems, and will rename its Engineered Components Group segment to Engineered Components.
- There is no impact to the composition of either segment.

## Recent operational dynamics

- Commencing with the first Quarterly Report on Form 10-Q of 2026, Aptiv will rename its Advanced Safety and User Experience segment to Intelligent Systems, and will rename its Engineered Components Group segment to Engineered Components.
- There is no impact to the composition of either segment.
- Our Advanced Safety and User Experience segment provides advanced software and services, intelligent sensors and high-performaeach from sensor to cloud, including the hardware and software necessary to support automotive and other industries on a global basis.
- Our Advanced Safety and User Experience segment provides advanced software and services, intelligent sensors and high-performance compute platforms; our Engineered Components Group segment provides connection systems, high-performance interconnects, and cable management and protection solutions; and our Electrical Distribution Systems segment provides low voltage and high voltage power, signal and data distribution.

## Balance sheet forensics & refinancing

- We have organized our business into three distinct segments, which enable us to develop technology solutions and manufacture highly-engineered products that enable our customers to best address these secular trends:  •Advanced Safety and User Experience - This segment, which includes our Active Safety, User Experience and Smart Vehicle Compute and Software product lines, provides critical technologies and services to enhance vehicle safety, security, comfort and convenience, including intelligent sensors, high-performance compute platforms, and advanced software tools and services.
- •Engineered Components Group - This segment provides connection systems, high-performance interconnects, and cable management and protection solutions that optimp technology solutions and manufacture highly-engineered products that enable our customers to best address these secular trends:  •Advanced Safety and User Experience - This segment, which includes our Active Safety, User Experience and Smart Vehicle Compute and Software product lines, provides critical technologies and services to enhance vehicle safety, security, comfort and convenience, including intelligent sensors, high-performance compute platforms, and advanced software tools and services.
- •Engineered Components Group - This segment provides connection systems, high-performance interconnects, and cable management and protection solutions that optimize the distribution of power, signal, and data for next-generation applications across multiple end markets.
- •Electrical Distribution Systems - This segment provides a full range of low voltage and high voltaion solutions that optimize the distribution of power, signal, and data for next-generation applications across multiple end markets.

## Guidance evolution & sentiment

- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.

- **Margin mechanics / channel mix:** Not disclosed in structured feed unless MD&A extract below states it. Company-level ROIC 8.3%.

## 4. Balance Sheet, Credit Durability & Capital Allocation

| Capital Structure Element | Amount ($M / $B) | % of Total EV | Notes & Interest Profile |
| :--- | :--- | :--- | :--- |
| Cash & Cash Equivalents | $1.85B | 12.2% | Unrestricted liquidity |
| Funded Financial Debt | $7.55B | 49.6% | Senior notes & credit facilities |
| ASC 842 Lease Liabilities | $543.00M | 3.6% | Capitalized operating leases |
| **Total Debt Stack** | **$8.09B** | **53.2%** | — |
| **Funded Net Debt / Reported Net Debt** | **$5.70B / $6.24B** | — | **2.5x / 2.7x EBITDA** |

- Cash & Equivalents: $1.85B
- Funded Financial Debt (senior notes / credit facilities): $7.55B
- ASC 842 Lease Liabilities: $543.00M
- Net Debt / EBITDA (Reported vs Funded): 2.75x vs 2.51x
- Interest coverage (EBIT / interest): 3.5x
- Liquidity runway: Trailing FCF is not a burn — runway not applicable
- Cash-burn / adaptive note: Trailing EBITDA/FCF not flagged as cash-burning on this pass.
- Debt maturity wall (1–5 years): Not disclosed in structured feed.
- Dividend yield: —; buybacks: Not disclosed.
- Altman Z: 2.057773967436754 (grey; classic). Elevated distress risk over a medium-term window — neither clearly safe nor clearly bankrupt. Stress cash, refinancing, and earnings durability.

## 5. Integrated Valuation & Scenario Blueprint

- **Cost of capital:** Rf 4.2%, beta 1.36x, ERP 5.0% → r_e 11.1%; r_d 4.8%, tax 21.0% → after-tax 3.8%; E/V 57.7% vs D/V 42.3% → WACC 8.0%
- **EV → equity (base):** PV UFCF $5.88B + PV TV $17.65B = EV $23.53B; less funded ND $5.70B → raw equity $17.83B → published $17.83B / $85.87.

| Metric | Bear Case | Base Case | Bull Case |
| :--- | :--- | :--- | :--- |
| Operating Metric Anchor | Fade: -3.5% → 1.5% | Fade: 3.5% → 2.5% | Fade: 10.5% → 3.0% |
| Target Multiple / WACC | 10.0% / 1.5% | 8.0% / 2.5% | 7.0% / 3.0% |
| Implied Enterprise Value | $10.00B | $23.53B | $40.27B |
| Less: Net Debt & Leases | $5.70B | $5.70B | $5.70B |
| **Target Share Price** | **$20.73** | **$85.87** | **$166.47** |
| **Implied Upside / Downside** | **-58.2%** | **73.3%** | **235.9%** |


**Institutional Peer Comps Matrix**

| Ticker | Company Name | EV / Sales | EV / EBITDA | P / E | ND / EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| APTV | Aptiv PLC | 0.7x | 4.7x | 7.6x | 1.5x | 5.2% |
| MGA | Magna International, Inc. | 0.6x | 5.6x | 9.1x | 1.2x | 6.5% |
| BWA | BorgWarner Inc. | 1.1x | 7.7x | 11.6x | 0.8x | 8.1% |
| LEA | Lear Corporation | 0.4x | 5.1x | 7.3x | 1.5x | 12.1% |
| VC | Visteon Corporation | 0.7x | 6.9x | 10.3x | -0.5x | 9.5% |
| MBLY | Mobileye Global Inc. | 3.0x | -25.8x | 19.0x | 6.1x | -40.1% |
| ALV | Autoliv, Inc. | 1.0x | 6.9x | 10.3x | 1.2x | 25.9% |
| Peer Median | — | 0.8x | 6.2x | 10.3x | 1.2x | 8.8% |

| Top-Line Growth \ UFCF Margin | Margin -150 bps | Base Margin | Margin +150 bps |
| :--- | :--- | :--- | :--- |
| **Lower Growth Path** | $58.96 (19.0%) | $84.38 (70.3%) | $109.80 (121.6%) |
| **Base Growth Path** | $60.12 (21.3%) | **$85.87 (73.3%)** | $111.63 (125.2%) |
| **Higher Growth Path** | $61.28 (23.6%) | $87.38 (76.3%) | $113.48 (129.0%) |

## 6. Catalyst Roadmap & Thesis Falsification Criteria

| Date / Window | Event / Filing | Expected Focus & Key Metric to Monitor |
| :--- | :--- | :--- |
| 2026-10-29 | Earnings | Next print from calendar |
| 2026-08-04 | 10-Q | 10-Q |
| 2026-08-04 | 8-K | 8-K |
| 2026-05-05 | 10-Q | 10-Q |
| 2026-05-05 | 8-K | 8-K |
| 2026-04-30 | 8-K | 8-K |

- Peer tape: MGA, BWA, LEA, VC, MBLY, ALV.

**Thesis Falsifiers (Kill Switches)**

- *Kill Switch 1 (Liquidity / Cash Burn)*: Cash runway below six months at trailing FCF burn, or a primary raise that dilutes shares >15% without a contracted capacity offset. Current cash $1.85B.
- *Kill Switch 2 (Execution / Contract Failure)*: Contracted pipeline, lease, or MW energization slips more than two quarters vs the last disclosed timetable.
- *Kill Switch 3 (Unit Cost / Margin Break)*: Company-level operating margin break vs last reported print (9.9%) without a disclosed price/mix or unit-cost offset.
- *Credit overlay*: Funded ND/EBITDA sustained above 2.51x without EBITDA growth (or >4.0x if funded print was lower).

_Source limits: yfinance + SEC extracts + public web. Heuristic peers. Local draft — not investment advice._

## Early proxy tracker

| Proxy | Why it matters | Current signal | Source |
| --- | --- | --- | --- |
| Guidance / outlook | Forward cash/earnings path | Aptiv PLC (APTV) Stock Forecast & Analyst Ratings - Moomoo Free Aptiv PLC (APTV) analysis tools, including analyst ratings and target price forecasts, help you make informed invest | Aptiv PLC (APTV) Stock Forecast & Analyst Ratings - Moomoo |
| Margin / EBITDA | Mix and operating leverage | Is It Too Late to Buy Aptiv PLC (APTV) After 7.0% Rally? GF Valu Is APTV Overvalued or Undervalued? Aptiv PLC's current stock price of $49.55 positions it significantly below the G | Is It Too Late to Buy Aptiv PLC (APTV) After 7.0% Rally? GF Valu |
| Contract / backlog | Demand durability | Decoding Aptiv PLC (APTV): A Strategic SWOT Insight - GuruFocus Aug 2, 2024 · APTV exhibits a strong competitive position with a focus on innovation and strategic partnerships that | Decoding Aptiv PLC (APTV): A Strategic SWOT Insight - GuruFocus |

_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._

## Catalyst calendar

| Window | Catalyst | Notes |
|---|---|---|
| 2026-10-29 | Earnings | Next report date from yfinance calendar |
| 2026-08-04 | 10-Q | 10-Q |
| 2026-08-04 | 8-K | 8-K |
| 2026-05-05 | 10-Q | 10-Q |
| 2026-05-05 | 8-K | 8-K |
| 2026-04-30 | 8-K | 8-K |
| 2026-04-06 | 8-K | FORM 8-K |
| 2026-04-01 | 8-K | 8-K |
| 2026-03-20 | 8-K | FORM 8-K |
| 2026-03-16 | 8-K | 8-K |
| 2026-03-06 | 8-K | 8-K |
| 2026-03-06 | 8-K | FORM 8-K |
| 2026-03-05 | 8-K | 8-K |
| Nov 1, 2025 | Web event | Aptiv: Business Model, SWOT Analysis, and Competitors 2026 |
| Aug 2, 2024 | Web event | Decoding Aptiv PLC (APTV): A Strategic SWOT Insight - GuruFocus |
| Oct 30, 2025 | Web event | Aptiv PLC - Aptiv Reports Third Quarter 2025 Financial Results |
| Oct 30, 2025 | Web event | Aptiv PLC (APTV) Q3 2025 Earnings Call Highlights: Record ... |

## Web research — web_analysts

- Queries: Aptiv PLC (APTV) stock analyst price target OR consensus, Aptiv PLC (APTV) stock rating OR upgrade OR downgrade OR wall street, Aptiv PLC (APTV) guidance OR investor day OR catalyst
- Unique hits: 12
- Pages fetched: 2/3

### Web synthesis — web_analysts
- Over the past month,  [HIT] Analysts Are Bullish on These Consumer Cyclical Stocks: DraftKings (DKNG), Aptiv (APTV) | The Globe and Mail | https://www.theglobeandmail.com/investing/markets/stocks/APTV/pressreleases/3776255/analysts-are-bullish-on-these-consumer-cyclical-stocks-draftkings-dkng-aptiv-aptv/ There's a lot to be optimistic about in the Consumer Cyclical sector as 3 analysts just weighed in on DraftKings , Aptiv and Kontoor Brands with bullish sentiments.
- Claim 55% Of  [HIT] Aptiv: Q2 Highlights My Forecasted Risks, Still A Buy | Seeking Alpha | https://seekingalpha.com/article/4930622-aptiv-stock-q2-highlights-my-forecasted-risks-still-buy It's also why, despite my "BUY" rating did not buy into the company, and highlighted the significant risks of the spin-off and the cyclicality of automotive end markets.
- What I said exactly (in the article linked above) was: " My "Buy" rating comes with the risks of Aptiv's spin-off not going as planned,  [HIT] Aptiv (NYSE:APTV) - Stock Analysis - Simply Wall St | simplywall.st | https://simplywall.st/stocks/us/automobiles/nyse-aptv/aptiv 5 days ago - Summary I stick with a 'Buy' rating for Aptiv PLC following my assessment of its upside potential and downside risks.

### Sources found
- [APTIV PLC(NYSE:APTV) stock Analyst Ratings | ChartMill.com](https://www.chartmill.com/stock/quote/APTV/analyst-ratings)
  - Aptiv plc / aptv FAQ. What is the price target for APTV stock? 28 analysts have analysed APTV and the average price target is 98.99 USD. This implies a price…
- [Aptiv PLC (APTV) Stock Forecast & Analyst Ratings - Moomoo](https://www.moomoo.com/stock/APTV-US/analysis)
  - Free Aptiv PLC (APTV) analysis tools, including analyst ratings and target price forecasts, help you make informed investment decisions.
- [APTV Stock Price Target | Aptiv Analyst Ratings](https://www.pricetargets.com/NYSE/APTV/)
  - Sign Up. Aptiv - APTV Stock Price Target and Predictions.Consensus Price Target: $77.50. Forecasted Upside: 59.04%. Number of Analysts: 24.
- [Aptiv PLC (APTV) Stock Forecast, Price Targets and Analysts...](https://www.tipranks.com/stocks/aptv/forecast)
  - The highest analyst price target is $94.00 ,the lowest forecast is $55.00. The average price target represents 25.55% Increase from the current price of $56.…
- [Is Wall Street bullish or bearish on Aptiv stock?](https://www.msn.com/en-us/money/top-stocks/is-wall-street-bullish-or-bearish-on-aptiv-stock/ar-AA29nZGA)
  - Schaffhausen, Switzerland-based Aptiv PLC (APTV) is a global automotive technology company that develops advanced software, electrical architecture, and conn…
- [Aptiv PLC (APTV) is attracting investor attention: Here is what you should know](https://www.msn.com/en-us/money/topstocks/aptiv-plc-aptv-is-attracting-investor-attention-here-is-what-you-should-know/ar-AA299bD6)
  - Aptiv PLC (APTV) has been one of the most searched-for stocks on Zacks.com lately. So, you might want to look at some of the facts that could shape the stock…
- [Analysts Are Bullish on These Consumer Cyclical Stocks: DraftKings (DKNG), Aptiv (APTV)](https://www.theglobeandmail.com/investing/markets/stocks/APTV/pressreleases/3776255/analysts-are-bullish-on-these-consumer-cyclical-stocks-draftkings-dkng-aptiv-aptv/)
  - There's a lot to be optimistic about in the Consumer Cyclical sector as 3 analysts just weighed in on DraftKings , Aptiv and Kontoor Brands with bullish sent…
- [Aptiv: Q2 Highlights My Forecasted Risks, Still A Buy](https://seekingalpha.com/article/4930622-aptiv-stock-q2-highlights-my-forecasted-risks-still-buy)
  - It's also why, despite my "BUY" rating did not buy into the company, and highlighted the significant risks of the spin-off and the cyclicality of automotive …
- [Aptiv (NYSE:APTV) - Stock Analysis - Simply Wall St](https://simplywall.st/stocks/us/automobiles/nyse-aptv/aptiv)
  - 5 days ago - Summary I stick with a 'Buy' rating for Aptiv PLC following my assessment of its upside potential and downside risks. Investors are likely to be…
- [Morgan Stanley cuts Aptiv stock rating on auto business headwinds By Investing.com](https://m.investing.com/news/analyst-ratings/morgan-stanley-cuts-aptiv-stock-rating-on-auto-business-headwinds-93CH-4836562?ampMode=1)
  - 1 week ago - Investing.com - Morgan Stanley downgraded Aptiv PLC (NYSE:APTV) to Equalweight from Overweight and lowered its price target to $55 from $71, cit…
- [Deutsche Bank downgrades Aptiv stock rating on growth concerns By Investing.com](https://m.investing.com/news/analyst-ratings/deutsche-bank-downgrades-aptiv-stock-rating-on-growth-concerns-93CH-4837968?ampMode=1)
  - 1 week ago - Investing.com - Deutsche Bank downgraded Aptiv PLC (NYSE:APTV) to Hold from Buy on Tuesday, cutting its price target to $56.00 from $75.00.
- [APTIV PLC (APTV) Is Considered a Good Investment by Brokers: Is That True?](https://finance.yahoo.com/markets/stocks/articles/aptiv-plc-aptv-considered-good-133004394.html)
  - 1 week ago - Analysts' growing pessimism over ... along with three other factors related to earnings estimates, has resulted in a Zacks Rank #4 (Sell) for AP…

### Search warnings
- news:Aptiv PLC (APTV) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:Aptiv PLC (APTV) guidance OR investor day OR catalyst: No results found.

## Web research — web_drivers

- Queries: Aptiv PLC (APTV) outlook OR catalyst OR commodity OR demand drivers, Aptiv PLC (APTV) sector drivers OR market demand OR competitive position, Aptiv PLC (APTV) backlog OR contract OR refinancing OR leverage
- Unique hits: 14
- Pages fetched: 2/3

### Web synthesis — web_drivers
- | finance.yahoo.com | https://finance.yahoo.com/markets/stocks/articles/aptv-cuts-2026-outlook-q2-144500180.html Aptiv PLC APTV cleared second-quarter earnings expectations, but the quarter's more consequential signal came from a reduced 2026 outlook.The reduced full-year ranges place second-half demand, launch execution and revenue timing at the center of the 2026 outlook.
- [HIT] Aptiv PLC ($APTV) Stock Forecast: Up 5.6% Today | www.morpher.com | https://www.morpher.com/en/insights/market/stock/APTV Aptiv PLC (APTV) is a global technology company that develops safer, greener, and more connected solutions enabling the future of mobility.Trade Aptiv PLC and 700+ other stocks, cryptocurrencies, commodities and more on Morpher.
- Aptiv PLC's current stock price of $49.55 positions it significantly below the GF Value™ estimate of $68.24, representing a 27.4% margin of safety.

### Sources found
- [APTV Cuts 2026 Outlook After Q2 Beat as China and Launch Delays...](https://finance.yahoo.com/markets/stocks/articles/aptv-cuts-2026-outlook-q2-144500180.html)
  - Aptiv PLC APTV cleared second-quarter earnings expectations, but the quarter's more consequential signal came from a reduced 2026 outlook.The reduced full-ye…
- [Aptiv PLC ($APTV) Stock Forecast: Up 5.6% Today](https://www.morpher.com/en/insights/market/stock/APTV)
  - Aptiv PLC (APTV) is a global technology company that develops safer, greener, and more connected solutions enabling the future of mobility.Trade Aptiv PLC an…
- [Is It Too Late to Buy Aptiv PLC (APTV) After 7.0% Rally? GF Valu](https://www.gurufocus.com/news/9018724/is-it-too-late-to-buy-aptiv-plc-aptv-after-70-rally-gf-value-says-undervalued)
  - Is APTV Overvalued or Undervalued? Aptiv PLC's current stock price of $49.55 positions it significantly below the GF Value™ estimate of $68.24, representing …
- [Aptiv PLC (APTV) Dips More Than Broader Market: What... - Zacks.com](https://www.zacks.com/stock/news/2933470/aptiv-plc-aptv-dips-more-than-broader-market-what-you-should-know)
  - Aptiv PLC. (APTV Quick Quote. APTV - Free Report) closed at $68.60 in the latest trading session, marking a -5.92% move from the prior day. The stock trailed…
- [Aptiv: Business Model, SWOT Analysis, and Competitors 2026](https://pitchgrade.com/companies/aptiv)
  - Nov 1, 2025 · These advantages contribute to the company's durable competitive position in the Auto Parts sector. 4. 4. Who are Aptiv's main competitors? Apt…
- [Aptiv PLC: Business Segments and Geographical Breakdown of ...](https://uk.marketscreener.com/quote/stock/APTIV-PLC-9428309/finances-segments/)
  - 3 days ago · Understand how activity and revenue gets distributed for Aptiv PLC (APTV). Ten-year segmentation history. The entire stock market is on MarketSc…
- [Decoding Aptiv PLC (APTV): A Strategic SWOT Insight - GuruFocus](https://www.gurufocus.com/news/2491524/decoding-aptiv-plc-aptv-a-strategic-swot-insight)
  - Aug 2, 2024 · APTV exhibits a strong competitive position with a focus on innovation and strategic partnerships that drive its market leadership. However, th…
- [Aptiv Plc (APTV) Quarterly and Annual Segment Results by ...](https://csimarket.com/stocks/APTV-Business-Segments)
  - Description of Aptiv Plc's Business Segments Aptiv Plc is a prominent global technology company that specializes in designing and manufacturing advanced elec…
- [Aptiv PLC (APTV): A Bull Case Theory](https://finance.yahoo.com/news/aptiv-plc-aptv-bull-case-153500513.html)
  - We came across a bullish thesis on Aptiv PLC (APTV) on Rock and Turner Investment Analysis’ Substack by James Emanuel. In this article, we will summarize...
- [Multiple Acquisitions Benefit Aptiv Despite Escalating Costs](https://finance.yahoo.com/news/multiple-acquisitions-benefit-aptiv-despite-152900888.html)
  - Aptiv PLC APTV finds a competitive edge in the market, driven by its smart architecture. It is...
- [Technological Investments & Acquisitions Aid Aptiv Amid Low Liquidity](https://finance.yahoo.com/news/technological-investments-acquisitions-aid-aptiv-152500374.html)
  - APTV's strong Q4 results and push into electrification, connectivity and autonomy drive growth....
- [Is Aptiv (APTV) the Best High Short Interest Stock to Invest In Now?](https://finance.yahoo.com/news/aptiv-aptv-best-high-short-102500707.html)
  - We recently compiled a list of the 7 Best High Short Interest Stocks To Invest In. In this article,...

### Search warnings
- news:Aptiv PLC (APTV) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Aptiv PLC (APTV) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S26]
- Filing: 10-K dated 2026-02-06 for —
- Accession: 0001521332-26-000009
- Local extraction: succeeded (Item 1: 49,199 chars; Item 1A: 49,791 chars; Item 7: 49,939 chars)

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** APTV fundamentals (yfinance)
  - Aptiv PLC: price=49.56, rev=20398000000.0, fcf=1529000000.0, shares=207633331.0, rev_cagr=0.052626267311163044, ROIC=0.08284789644012945, FCF yield=0.14858641604660464
- **[S2]** APTV EV/EBITDA valuation (multiples)
  - Base implied price=43.20263929108761, multiple=6.698946677234698
- **[S3]** APTV DCF valuation (dcf)
  - Base share price=85.87407659587876, bull=166.47223337254448, bear=20.727600558194684
- **[S4]** APTV peer comps (peers)
  - Peers: MGA, BWA, LEA, VC, MBLY, ALV; rows=7
- **[S5]** APTV earnings history (earnings)
  - rows=12; next=2026-10-29
- **[S6]** APTIV PLC(NYSE:APTV) stock Analyst Ratings | ChartMill.com (web) — https://www.chartmill.com/stock/quote/APTV/analyst-ratings
  - Aptiv plc / aptv FAQ. What is the price target for APTV stock? 28 analysts have analysed APTV and the average price target is 98.99 USD. This implies a price increase of 13.49% …
- **[S7]** Aptiv PLC (APTV) Stock Forecast & Analyst Ratings - Moomoo (web) — https://www.moomoo.com/stock/APTV-US/analysis
  - Free Aptiv PLC (APTV) analysis tools, including analyst ratings and target price forecasts, help you make informed investment decisions.
- **[S8]** APTV Stock Price Target | Aptiv Analyst Ratings (web) — https://www.pricetargets.com/NYSE/APTV/
  - Sign Up. Aptiv - APTV Stock Price Target and Predictions.Consensus Price Target: $77.50. Forecasted Upside: 59.04%. Number of Analysts: 24.
- **[S9]** Aptiv PLC (APTV) Stock Forecast, Price Targets and Analysts... (web) — https://www.tipranks.com/stocks/aptv/forecast
  - The highest analyst price target is $94.00 ,the lowest forecast is $55.00. The average price target represents 25.55% Increase from the current price of $56.55. What do analysts…
- **[S10]** Is Wall Street bullish or bearish on Aptiv stock? (web) — https://www.msn.com/en-us/money/top-stocks/is-wall-street-bullish-or-bearish-on-aptiv-stock/ar-AA29nZGA
  - Schaffhausen, Switzerland-based Aptiv PLC (APTV) is a global automotive technology company that develops advanced software, electrical architecture, and connectivity solutions f…
- **[S11]** Aptiv PLC (APTV) is attracting investor attention: Here is what you should know (web) — https://www.msn.com/en-us/money/topstocks/aptiv-plc-aptv-is-attracting-investor-attention-here-is-what-you-should-know/ar-AA299bD6
  - Aptiv PLC (APTV) has been one of the most searched-for stocks on Zacks.com lately. So, you might want to look at some of the facts that could shape the stock's performance in th…
- **[S12]** Analysts Are Bullish on These Consumer Cyclical Stocks: DraftKings (DKNG), Aptiv (APTV) (web) — https://www.theglobeandmail.com/investing/markets/stocks/APTV/pressreleases/3776255/analysts-are-bullish-on-these-consumer-cyclical-stocks-draftkings-dkng-aptiv-aptv/
  - There's a lot to be optimistic about in the Consumer Cyclical sector as 3 analysts just weighed in on DraftKings , Aptiv and Kontoor Brands with bullish sentiments. Claim 55% Of
- **[S13]** Aptiv: Q2 Highlights My Forecasted Risks, Still A Buy (web) — https://seekingalpha.com/article/4930622-aptiv-stock-q2-highlights-my-forecasted-risks-still-buy
  - It's also why, despite my "BUY" rating did not buy into the company, and highlighted the significant risks of the spin-off and the cyclicality of automotive end markets. What I …
- **[S14]** Document (web_page) — https://www.moomoo.com/stock/APTV-US/analysis
  - Document
- **[S15]** APTV Stock Price Target | Aptiv Analyst Ratings (web_page) — https://www.pricetargets.com/NYSE/APTV/
  - APTV Stock Price Target | Aptiv Analyst Ratings Skip to main content Aptiv - APTV Stock Price Target and Predictions Target and Analyst Ratings Price Target History Upgrades and…
- **[S16]** APTV Cuts 2026 Outlook After Q2 Beat as China and Launch Delays... (web) — https://finance.yahoo.com/markets/stocks/articles/aptv-cuts-2026-outlook-q2-144500180.html
  - Aptiv PLC APTV cleared second-quarter earnings expectations, but the quarter's more consequential signal came from a reduced 2026 outlook.The reduced full-year ranges place seco…
- **[S17]** Aptiv PLC ($APTV) Stock Forecast: Up 5.6% Today (web) — https://www.morpher.com/en/insights/market/stock/APTV
  - Aptiv PLC (APTV) is a global technology company that develops safer, greener, and more connected solutions enabling the future of mobility.Trade Aptiv PLC and 700+ other stocks,…
- **[S18]** Is It Too Late to Buy Aptiv PLC (APTV) After 7.0% Rally? GF Valu (web) — https://www.gurufocus.com/news/9018724/is-it-too-late-to-buy-aptiv-plc-aptv-after-70-rally-gf-value-says-undervalued
  - Is APTV Overvalued or Undervalued? Aptiv PLC's current stock price of $49.55 positions it significantly below the GF Value™ estimate of $68.24, representing a 27.4% margin of sa…
- **[S19]** Aptiv PLC (APTV) Dips More Than Broader Market: What... - Zacks.com (web) — https://www.zacks.com/stock/news/2933470/aptiv-plc-aptv-dips-more-than-broader-market-what-you-should-know
  - Aptiv PLC. (APTV Quick Quote. APTV - Free Report) closed at $68.60 in the latest trading session, marking a -5.92% move from the prior day. The stock trailed the S&P 500, which …
- **[S20]** Aptiv: Business Model, SWOT Analysis, and Competitors 2026 (web) — https://pitchgrade.com/companies/aptiv
  - Nov 1, 2025 · These advantages contribute to the company's durable competitive position in the Auto Parts sector. 4. 4. Who are Aptiv's main competitors? Aptiv PLC competes in t…
- **[S21]** Aptiv PLC: Business Segments and Geographical Breakdown of ... (web) — https://uk.marketscreener.com/quote/stock/APTIV-PLC-9428309/finances-segments/
  - 3 days ago · Understand how activity and revenue gets distributed for Aptiv PLC (APTV). Ten-year segmentation history. The entire stock market is on MarketScreener UK.
- **[S22]** Decoding Aptiv PLC (APTV): A Strategic SWOT Insight - GuruFocus (web) — https://www.gurufocus.com/news/2491524/decoding-aptiv-plc-aptv-a-strategic-swot-insight
  - Aug 2, 2024 · APTV exhibits a strong competitive position with a focus on innovation and strategic partnerships that drive its market leadership. However, the company must addre…
- **[S23]** Aptiv Plc (APTV) Quarterly and Annual Segment Results by ... (web) — https://csimarket.com/stocks/APTV-Business-Segments
  - Description of Aptiv Plc's Business Segments Aptiv Plc is a prominent global technology company that specializes in designing and manufacturing advanced electronic components, s…
- **[S24]** APTV Cuts 2026 Outlook After Q2 Beat as China and Launch Delays Weigh (web_page) — https://finance.yahoo.com/markets/stocks/articles/aptv-cuts-2026-outlook-q2-144500180.html
  - APTV Cuts 2026 Outlook After Q2 Beat as China and Launch Delays Weigh Oops, something went wrong Skip to navigation Skip to main content Skip to right column APTV Cuts 2026 Outl…
- **[S25]** Morpher — Close your positions (web_page) — https://www.morpher.com/en/insights/market/stock/APTV
  - Morpher — Close your positions Close your Morpher positions Wind down your positions on Base, then move your MPH wherever you want. Morpher markets are being wound down. Close y…
- **[S26]** APTV 10-K (sec)
  - Item 1 chars=49199, Item 1A chars=49791, Item 7 chars=49939, ok=True, source=edgartools
- **[S27]** APTV 10-Q 2026-08-04 (sec) — https://www.sec.gov/Archives/edgar/data/1521332/000152133226000061/aptv-20260630.htm
  - 10-Q
- **[S28]** APTV 8-K 2026-08-04 (sec) — https://www.sec.gov/Archives/edgar/data/1521332/000152133226000057/aptv-20260804.htm
  - 8-K
- **[S29]** APTV 10-Q 2026-05-05 (sec) — https://www.sec.gov/Archives/edgar/data/1521332/000152133226000048/aptv-20260331.htm
  - 10-Q
- **[S30]** APTV 8-K 2026-05-05 (sec) — https://www.sec.gov/Archives/edgar/data/1521332/000152133226000044/aptv-20260505.htm
  - 8-K
- **[S31]** APTV 8-K 2026-04-30 (sec) — https://www.sec.gov/Archives/edgar/data/1521332/000152133226000039/aptv-20260429.htm
  - 8-K
- **[S32]** APTV 8-K 2026-04-06 (sec) — https://www.sec.gov/Archives/edgar/data/1521332/000095010326005345/dp244900_8k.htm
  - FORM 8-K
- **[S33]** APTV 8-K 2026-04-01 (sec) — https://www.sec.gov/Archives/edgar/data/1521332/000119312526138225/d110967d8k.htm
  - 8-K
- **[S34]** APTV 8-K 2026-03-20 (sec) — https://www.sec.gov/Archives/edgar/data/1521332/000095010326004474/dp243887_8k.htm
  - FORM 8-K
- **[S35]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Following consummation of the Transaction, holders of Old Aptiv shares became ordinary shareholders of New Aptiv, Old Aptiv became a wholly-owned subsidi…
- **[S36]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Set forth below are certain risks and uncertainties that could adversely affect our results of operations or financial condition and cause our actua…
- **[S37]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS  The following management’s discussion and analysis of financial condition and results of opera…
- **[S38]** APTV associate forensics (associate)
  - mode=rules
- **[S39]** APTV scenario price ranges (scenarios)
  - ok=True; base mid=44.66804061473155; headwinds=5; tailwinds=6
- **[S40]** APTV Altman Z-score (altman)
  - ok=True; model=classic; Z=2.057773967436754; zone=grey
- **[S41]** APTV driver analysis (drivers)
  - ok=True; drivers=7
- **[S42]** APTV equity-analyst note (memo)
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
