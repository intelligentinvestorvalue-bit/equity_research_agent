# FBIN — Full research pack

> Not investment advice. Local research draft only.

**Templates:** memo, valuation, deep, income, fast
**Generated:** 2026-08-14T22:44:06.119108+00:00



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

- PV of explicit UFCF: $2.29B
- PV of terminal value: $7.09B
- **Enterprise value:** $9.37B
- Less net debt (Net debt (Debt−Cash)): $2.52B
- Equity value (raw): $6.85B
- Equity value (published): $6.85B
- Diluted shares: 119.29M

- **Share price:** $57.42

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">9.1%</td><td class="num">10.8%</td><td class="num">1.5%</td><td class="num">$3.63B</td><td class="num">$1.11B</td><td class="num">$9.30</td><td class="num">-80.6%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">11.1%</td><td class="num">8.8%</td><td class="num">2.5%</td><td class="num">$9.37B</td><td class="num">$6.85B</td><td class="num">$57.42</td><td class="num">20.0%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">14.1%</td><td class="num">7.8%</td><td class="num">3.0%</td><td class="num">$22.56B</td><td class="num">$20.04B</td><td class="num">$167.97</td><td class="num">251.1%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $410.96M, D&A $194.40M, implied UFCF $493.56M.
- Reported FCF (OCF − |capex|) is $366.80M; DCF projects unlevered FCF, not levered FCF.
- Rf 4.25% (10y heuristic) + beta 1.39 × ERP 5.0% → r_e 11.20%.
- r_d 4.53% pretax, tax 26.2% → after-tax 3.34%.
- Weights E/V 69.2% / D/V 30.8% → WACC 8.77%.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±20% crossed with UFCF / operating margin ±150 bps around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth-20%</td><td>margin-150bps</td><td class="num">$43.37</td><td class="num">-9%</td></tr>
<tr><td>growth-20%</td><td>base margin</td><td class="num">$53.50</td><td class="num">12%</td></tr>
<tr><td>growth-20%</td><td>margin+150bps</td><td class="num">$63.62</td><td class="num">33%</td></tr>
<tr><td>base growth</td><td>margin-150bps</td><td class="num">$46.76</td><td class="num">-2%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$57.42</td><td class="num">20%</td></tr>
<tr><td>base growth</td><td>margin+150bps</td><td class="num">$68.07</td><td class="num">42%</td></tr>
<tr><td>growth+20%</td><td>margin-150bps</td><td class="num">$50.29</td><td class="num">5%</td></tr>
<tr><td>growth+20%</td><td>base margin</td><td class="num">$61.51</td><td class="num">29%</td></tr>
<tr><td>growth+20%</td><td>margin+150bps</td><td class="num">$72.72</td><td class="num">52%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $523.17M (PV $480.98M)
- Year 2: revenue $5.01B, FCF $554.56M (PV $468.72M)
- Year 3: revenue $5.32B, FCF $587.84M (PV $456.77M)
- Year 4: revenue $5.63B, FCF $623.11M (PV $445.13M)
- Year 5: revenue $5.97B, FCF $660.49M (PV $433.78M)
- Terminal value $10.79B (PV $7.09B)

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

## Scenario price ranges (headwinds & tailwinds) [S37]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $47.84
- Sparse Street mean target: $57.15
- Anchor multiple: 11.7x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $714.60M
- Probability-weighted midpoint: **$55.07** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793731 target=57.15385  _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Competitive / pricing pressure** — Fortune Brands Innovations Inc (FBIN) Q3 2025 Earnings Call ... Oct 31, 2025 · Despite a challenging macroeconomic environment, Fortune Brands Innovations Inc (FBIN) demonstrates r _(source: web)_
- **Macro / demand slowdown** — Fortune Brands Innovations Inc (FBIN) Q3 2025 Earnings Call ... Oct 31, 2025 · Despite a challenging macroeconomic environment, Fortune Brands Innovations Inc (FBIN) demonstrates r _(source: web)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $366.80M (yield 6.4%) _(source: fundamentals)_
- **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Multiple re-rating / Street upgrades** — Truist upgrades Fortune Brands to Buy, lifts price target Shares of Fortune Brands Innovations (FBIN) rose about 2% in the premarket trading on Tuesday after Truist Securities upgr _(source: web)_
- **Margin expansion / cost takeout** — Fortune Brands outlines $3.35-$3.65 EPS guidance for 2026 and ... Feb 13, 2026 · Fortune Brands (FBIN) Q4 2025 earnings call: CEO transition, 2026 guidance, margin/tariff headwinds _(source: web)_
- **Contract / backlog wins** — Fortune Brands outlines $3.35-$3.65 EPS guidance for 2026 and ... Feb 13, 2026 · Fortune Brands (FBIN) Q4 2025 earnings call: CEO transition, 2026 guidance, margin/tariff headwinds _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.21 | 0.76x | 7.3x | $8.89 | $12.23 | $15.57 | -74% |
| base | 0.45 | 1.04x | 11.7x | $46.71 | $51.82 | $56.93 | +8% |
| bull | 0.34 | 1.21x | 14.8x | $75.13 | $85.82 | $96.52 | +79% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $8.89 – $15.57 (mid $12.23) · EBITDA $543.10M · multiple 7.3x
- Driver: **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i
- Driver: **Competitive / pricing pressure** — Fortune Brands Innovations Inc (FBIN) Q3 2025 Earnings Call ... Oct 31, 2025 · Despite a challenging macroeconomic environment, Fortune Brands Innovations Inc (
- Driver: **Macro / demand slowdown** — Fortune Brands Innovations Inc (FBIN) Q3 2025 Earnings Call ... Oct 31, 2025 · Despite a challenging macroeconomic environment, Fortune Brands Innovations Inc (

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $46.71 – $56.93 (mid $51.82) · EBITDA $743.18M · multiple 11.7x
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
- Driver: **Multiple re-rating / Street upgrades** — Truist upgrades Fortune Brands to Buy, lifts price target Shares of Fortune Brands Innovations (FBIN) rose about 2% in the premarket trading on Tuesday after Tr
- Driver: **Margin expansion / cost takeout** — Fortune Brands outlines $3.35-$3.65 EPS guidance for 2026 and ... Feb 13, 2026 · Fortune Brands (FBIN) Q4 2025 earnings call: CEO transition, 2026 guidance, mar

### Method notes

- Item 1A risks weighted toward headwinds.
- Peer EV/EBITDA band 7.7x–15.3x (median 11.8x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S38]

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
- Peers: MAS, AOS, ALLE, LII, SPB

| Ticker | Company | EV/EBITDA | P/E | FCF yield | ND/EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| FBIN | Fortune Brands Innovations,  | 10.0x | 13.8x | 6.3% | 3.1x | 6.4% |
| MAS | Masco Corporation | 11.8x | 15.9x | 6.1% | 2.0x | 5862.5% |
| AOS | A.O. Smith Corporation | 11.5x | 15.2x | 5.7% | 0.6x | 27.1% |
| ALLE | Allegion plc | 15.3x | 16.9x | 3.5% | 1.8x | 33.7% |
| LII | Lennox International, Inc. | 14.0x | 16.0x | 1.9% | 1.7x | 71.8% |
| SPB | Spectrum Brands Holdings, In | 7.7x | 16.0x | 13.2% | 1.4x | 4.5% |
| **Peer median** | | 11.8x | 16.0x | 5.7% | 1.7x | 33.7% |

- Peer set (heuristic by sector/industry): MAS, AOS, ALLE, LII, SPB
- Beta vs MAS (daily, ~5y overlap): 1.00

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

## 1. Executive Summary & Recommendation

**Recommendation: NEUTRAL** — local research draft, not a solicitation.
**12-Month Target Price:** $53.20 (Bridge: 40% UFCF DCF $57.42, 30% SOTP / EV-EBITDA $49.01, 30% Peer multiples $51.78).
**Asymmetric Payoff:** spot $47.84 vs DCF bear/base/bull $9.30 / $57.42 / $167.97 (11.2% vs spot on the blend).

- **Pillar 1 — cash generation:** revenue $4.46B, FCF $366.80M, FCF yield 6.4%, ROIC 10.6%.
- **Pillar 2 — leverage mix:** funded ND $2.28B (3.19x EBITDA) vs reported ND $2.52B (3.53x) with leases $243.80M.
- **Pillar 3 — operating trajectory:** Rev YoY -3.2%, op. margin 13.9%.

## 2. Variant Perception & Street Debate

- **Street Consensus View:** rec=hold, mean target=$57.15. Sparse targets are not a full Street model.
- **Variant Thesis:** (1) funded-vs-lease split can re-rate equity if the market capitalizes ASC 842 as funded debt; (2) UFCF DCF vs levered FCF; (3) peer-median EV/EBITDA vs the name's print.
- **The Inflection Trigger:** funded ND/EBITDA path and whether FCF covers capex plus funded-debt service.

## 3. Segment Operating Teardown & Revenue Forensics

| Segment | Key Brands / Products | Revenue Share (%) | Operating Margin (%) | End-Market Exposure (R&R vs. New Build) |
|---|---|---:|---:|---|
| Company-level | Not disclosed in structured feed | 100% | 13.9% | Not disclosed |

## Segment breakdown & revenue mix

- While our business segments are responsible for their own performance, we believe our aligned structure and business model, driven by the Fortune Brands Advantage, allows for us to operate with greater efficiency and agility.
- Business Segments  We have three business segments: Water Innovations (herein referred to as "Water"), Outdoors and Security.
- Our segments compete on the basis of innovation, fashion, quality, price, service and responsiveness to distributor, retailer and installer needs, as well as end-user consumer preferences.
- Approximately 16% of 2025 net sales were to international markets, and sales to two of the Company’s customers, Lowe’s Companies, Inc.

## Recent operational dynamics

- (“The Home Depot”), each accounted for 11% of our net sales in 2025.
- home centers in the aggregate were approximately 26% of net sales in 2025.
- In 2025, sales to our topcenters in the aggregate were approximately 26% of net sales in 2025.
- In 2025, sales to our top ten customers represented approximately 52% of total sales.

## Balance sheet forensics & refinancing

- Our Water segment manufactures or assembles and sells faucets, accessories, luxury hardware, kitchen sinks and waste disposals, predominantly under the Moen, ROHL, Riobel, Victoria+Albert, Perrin & Rowe, Aqualisa, Shaws, Emtek, Schaub and SpringWell brands.
- Although this segment sells products principally in the U.S., China and Canada, this segment also sells in Europe, Mexico, Southeast Asia and South America.
- Approximately 22% of 2025 net sales were to international markets.
- This segment sells directly through its own sales force and indirectly through independent manufacturer's representatives, primarily to wholesalers, home centers and mass merchandisers.

## Guidance evolution & sentiment

- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.

- **Margin mechanics / channel mix:** Not disclosed in structured feed unless MD&A extract below states it. Company-level ROIC 10.6%.

## 4. Balance Sheet, Liquidity & Capital Allocation

- Cash & Equivalents: $264.00M
- Funded Financial Debt (senior notes / credit facilities): $2.54B
- ASC 842 Lease Liabilities: $243.80M
- Net Debt / EBITDA (Reported vs Funded): 3.53x vs 3.19x
- Interest coverage (EBIT / interest): 4.5x
- Debt maturity wall (1–5 years): Not disclosed in structured feed.
- Dividend yield: 215.0%; buybacks: Not disclosed.
- Altman Z: 2.615651461512492 (grey; classic). Elevated distress risk over a medium-term window — neither clearly safe nor clearly bankrupt. Stress cash, refinancing, and earnings durability.

## 5. Integrated Valuation & Scenario Blueprint

- **WACC:** Rf 4.2%, beta 1.389, ERP 5.0% → r_e 11.2%; r_d 4.5% after-tax 3.3%; E/V 69.2% D/V 30.8% → WACC 8.8%.
- **EV → equity (base):** PV UFCF $2.29B + PV TV $7.09B = EV $9.37B; less reported ND $2.52B → raw equity $6.85B → published $6.85B / $57.42.

| Scenario | Top-line CAGR | Operating / UFCF Margin | WACC | Terminal g | Exit Multiple | Implied EV | Implied Share Price | Upside/Downside |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Bear** | -3.2% | 9.1% | 10.8% | 1.5% | 10.9x | $3.63B | $9.30 | -81% |
| **Base** | 6.0% | 11.1% | 8.8% | 2.5% | 16.3x | $9.37B | $57.42 | 20% |
| **Bull** | 15.0% | 14.1% | 7.8% | 3.0% | 21.6x | $22.56B | $167.97 | 251% |

**Institutional Peer Comps Matrix**

| Ticker | Company Name | EV / NTM EBITDA | P / NTM EPS | FCF Yield | ND / EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| FBIN | Fortune Brands Innovations,  | 10.018382920057444 | 13.812418 | 6.3% | 3.0998084059358546 | 6.4% |
| MAS | Masco Corporation | 11.836168827586206 | 15.948556 | 6.1% | 1.952917729442971 | 5862.5% |
| AOS | A.O. Smith Corporation | 11.471463364918755 | 15.177889 | 5.7% | 0.6327676665159695 | 27.1% |
| ALLE | Allegion plc | 15.300888937032733 | 16.900965 | 3.5% | 1.812351054984498 | 33.7% |
| LII | Lennox International, Inc. | 14.032862589682269 | 16.028559 | 1.9% | 1.6848309121967886 | 71.8% |
| SPB | Spectrum Brands Holdings, In | 7.720558196193265 | 16.045834 | 13.2% | 1.432796486090776 | 4.5% |
| **Peer Median** | | 11.836168827586206 | 16.028559 | 5.7% | 1.6848309121967886 | 33.7% |

**3×3 sensitivity (revenue growth ±20% × UFCF/operating margin ±150 bps):**

| Growth case | Margin case | Share price | Upside vs spot |
|---|---|---:|---:|
| growth-20% | margin-150bps | $43.37 | -9% |
| growth-20% | base margin | $53.50 | 12% |
| growth-20% | margin+150bps | $63.62 | 33% |
| base growth | margin-150bps | $46.76 | -2% |
| base growth | base margin | $57.42 | 20% |
| base growth | margin+150bps | $68.07 | 42% |
| growth+20% | margin-150bps | $50.29 | 5% |
| growth+20% | base margin | $61.51 | 29% |
| growth+20% | margin+150bps | $72.72 | 52% |

## 6. Catalyst Roadmap & Thesis Falsifiers

| Window | Catalyst | Notes |
|---|---|---|
| 2026-08-04 | Earnings | Next print from calendar |
| 2026-08-05 | 10-Q | 10-Q |
| 2026-08-04 | 8-K | 8-K |
| 2026-07-30 | 8-K | 8-K |
| 2026-06-29 | 8-K | 8-K |
| 2026-05-07 | 8-K | 8-K |

- Peer tape: MAS, AOS, ALLE, LII, SPB.

### Falsification Triggers (Kill Switches)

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
| Margin / EBITDA | Mix and operating leverage | Fortune Brands outlines $3.35-$3.65 EPS guidance for 2026 and ... Feb 13, 2026 · Fortune Brands (FBIN) Q4 2025 earnings call: CEO transition, 2026 guidance, margin/tariff headwinds | Fortune Brands outlines $3.35-$3.65 EPS guidance for 2026 and ... |
| Contract / backlog | Demand durability | Leverage Wiki - FandomFortune Brands Innovations, Inc. (FBIN) Q3 2025 Earnings Call ...Contract Data / SAM.govLEVERAGE- RUTH KADIRI VAN VICKER SAMARA ADAEZE - YouTube2024 Annual Re | Leverage Wiki - FandomFortune Brands Innovations, Inc. (FBIN) Q3 2025 Earnings Call ...Contract Data / SAM.govLEVERAGE- RUTH KADIRI VAN VICKER SAMARA ADAEZE - YouTube2024 Annual Report - SEC.gov |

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
| Jul 9, 2026 | Web event | Investors - Fortune Brands Innovations |
| Feb 12, 2026 | Web event | Fortune Brands Innovations Announces Fourth Quarter and Full ... |
| Feb 13, 2026 | Web event | Fortune Brands outlines $3.35-$3.65 EPS guidance for 2026 and ... |
| January 30 2024 | Web event | Fortune Brands Innovations Inc 's (FBIN) Outlook - CSIMarket |
| Oct 31, 2025 | Web event | Fortune Brands Innovations Inc (FBIN) Q3 2025 Earnings Call ... |
| Oct 31, 2025 | Web event | Leverage Wiki - FandomFortune Brands Innovations, Inc. (FBIN) Q3 2025 Earnings Call ...Contract Data | SAM.govLEVERAGE- RUTH KADIRI VAN VICK |
| Oct 31, 2025 | Web event | Fortune Brands Innovations, Inc. (FBIN) Q3 2025 Earnings Call ... |

## Web research — web_analysts

- Queries: Fortune Brands Innovations, Inc (FBIN) stock analyst price target OR consensus, Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street, Fortune Brands Innovations, Inc (FBIN) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers analyst view, Fortune Brands Innovations, Inc (FBIN) guidance OR investor day OR catalyst
- Unique hits: 21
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
- [Analysts Offer Insights on Industrial Goods Companies: Now (DNOW) and Fortune Brands Innovations (FBIN)](https://www.theglobeandmail.com/investing/markets/stocks/DNOW/pressreleases/3778519/analysts-offer-insights-on-industrial-goods-companies-now-dnow-and-fortune-brands-innovations-fbin/)
  - According to TipRanks.com, Dankert is a 5-star analyst with an average return of 16.4% and a 74.1% success rate. Dankert covers the Industrial Goods sector, …
- [Analysts' Opinions Are Mixed on These Industrial Goods Stocks: Delta Air Lines (DAL), Fortune Brands Innovations (FBIN) and Eaton (ETN)](https://www.theglobeandmail.com/investing/markets/stocks/ETN-N/pressreleases/3275014/analysts-opinions-are-mixed-on-these-industrial-goods-stocks-delta-air-lines-dal-fortune-brands-innovations-fbin-and-eaton-etn/)
  - Analysts have been eager to weigh in on the Industrial Goods sector with new ratings on Delta Air Lines , Fortune Brands Innovations and Eaton . TipRanks Wel…
- [Fortune Brands Innovations (FBIN) Q1 earnings: Taking a look at key metrics versus estimates](https://www.msn.com/en-us/money/topstocks/fortune-brands-innovations-fbin-q1-earnings-taking-a-look-at-key-metrics-versus-estimates/ar-AA22Eqco)
  - For the quarter ended March 2026, Fortune Brands Innovations (FBIN) reported revenue of $1.01 billion, down 2.1% over the same period last year. EPS came in …
- [Truist upgrades Fortune Brands to Buy, lifts price target](https://seekingalpha.com/news/4608425-truist-upgrades-fortune-brands-to-buy-lifts-price-target)
  - Shares of Fortune Brands Innovations (FBIN) rose about 2% in the premarket trading on Tuesday after Truist Securities upgraded the stock to Buy from Hold and…
- [Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance](https://finance.yahoo.com/quote/FBIN/)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [Fortune Brands Innovations (NYSE:FBIN) - Stock... - Simply Wall St](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations)
  - Fortune Brands Innovations, Inc.NYSE:FBIN Stock Report. Market Cap US$6.1b.Our industry and section metrics are calculated every 6 hours by Simply Wall St, d…
- [FBIN Stock Price Target | Fortune Brands Innovations Analyst...](https://www.pricetargets.com/NYSE/FBIN/)
  - Where is Fortune Brands Innovations stock heading? Wall Street analysts weigh in with their latest ratings and FBIN price targets at PriceTargets.com.
- [FBIN Stock Price | Fortune Brands Innovations Inc.... | MarketWatch](https://www.marketwatch.com/investing/stock/fbin)
  - FBIN | Complete Fortune Brands Innovations Inc. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) guidance OR investor day OR catalyst: No results found.

## Web research — web_drivers

- Queries: Fortune Brands Innovations, Inc (FBIN) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers, Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers, Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position, Fortune Brands Innovations, Inc (FBIN) backlog OR contract OR refinancing OR leverage
- Unique hits: 16
- Pages fetched: 1/3

### Web synthesis — web_drivers
- | finance.yahoo.com | https://finance.yahoo.com/quote/FBIN/ Find the latest Fortune Brands Innovations, Inc.
- [HIT] Decoding Fortune Brands Innovations Inc (FBIN): A Strategic SWOT | www.gurufocus.com | https://www.gurufocus.com/news/2721234/decoding-fortune-brands-innovations-inc-fbin-a-strategic-swot-insight Market Leadership and Brand Equity: Fortune Brands Innovations Inc FBIN stands out in the market with its strong brand portfolio, including Moen, Therma-Tru, and Master Lock.
- [HIT] Fortune Brands Innovations Inc (FBIN) AI Stock Analysis | Danelfin | danelfin.com | https://danelfin.com/stock/FBIN FBIN Stock AI Analysis.

### Sources found
- [Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote...](https://finance.yahoo.com/quote/FBIN/)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [Decoding Fortune Brands Innovations Inc (FBIN): A Strategic SWOT](https://www.gurufocus.com/news/2721234/decoding-fortune-brands-innovations-inc-fbin-a-strategic-swot-insight)
  - Market Leadership and Brand Equity: Fortune Brands Innovations Inc FBIN stands out in the market with its strong brand portfolio, including Moen, Therma-Tru,…
- [Fortune Brands Innovations Inc (FBIN) AI Stock Analysis | Danelfin](https://danelfin.com/stock/FBIN)
  - FBIN Stock AI Analysis. Fortune Brands Innovations Inc. #315 of 748 in Industrials.
- [FBIN Price Today: Fortune Brands Innovations, Inc. Stock... | MEXC](https://www.mexc.com/stocks/fbin)
  - What is Fortune Brands Innovations, Inc. (FBIN)? Fortune Brands is a US-based homebuilding products company that sells building-related products serving R&R …
- [Fortune Brands Innovations, Inc. (FBIN) Q1 2026 Earnings Call Transcript](https://seekingalpha.com/article/4901072-fortune-brands-innovations-inc-fbin-q1-2026-earnings-call-transcript)
  - Greetings, and welcome to the Fortune Brands Innovations First Quarter 2026 Earnings Conference Call. [Operator Instructions] Please note that this conferenc…
- [Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript](https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript)
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Confer…
- [FBIN Stock Price | Analyst Target 48.56 & Hold Consensus](https://www.etoro.com/markets/fbin)
  - Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro. Get insights into market trends and stock performance.
- [Fortune Brands Innovations Inc 's (FBIN) Outlook - CSIMarket](https://csimarket.com/stocks/FBIN-Outlook.html)
  - search. Fortune Brands Innovations Inc (NYSE: FBIN).On January 30 2024 the Fortune Brands Innovations Inc provided following guidance. our strategic initiati…
- [FBIN Stock Price and Chart — NYSE:FBIN — TradingView](https://www.tradingview.com/symbols/NYSE-FBIN/)
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action. Find market predictions, FBIN financials and market news.
- [Fortune Brands Innovations: Business Model, SWOT... - PitchGrade](https://pitchgrade.com/companies/fortune-brands-innovations)
  - Fortune Brands Innovations, Inc. competes against Honeywell (HON), Caterpillar (CAT), 3M (MMM), Boeing (BA), General Electric (GE) and others in the Building…
- [Fortune Brands Innovations (FBIN) | Trefis](https://www.trefis.com/data/companies/FBIN)
  - Fortune Brands Innovations (FBIN). Market Price (1/20/2026): $61.6 Market Cap: $7.4 Bil Sector: Industrials Industry: Building Products.
- [Fortune Brands Innovations, Inc. (FBIN) Stock Price, Market Cap...](https://www.datainsightsmarket.com/companies/FBIN)
  - Fortune Brands Innovations holds a strong market position across several key home improvement and security categories.His role is pivotal in ensuring Fortune…

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S24]
- Filing: 10-K dated 2026-02-23 for —
- Accession: 0001193125-26-063960
- Local extraction: succeeded (Item 1: 66,663 chars; Item 1A: 47,816 chars; Item 7: 47,360 chars)

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** FBIN fundamentals (yfinance)
  - Fortune Brands Innovations, Inc: price=47.84, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642719…
- **[S2]** FBIN EV/EBITDA valuation (multiples)
  - Base implied price=49.01075780233539, multiple=11.714750584942625
- **[S3]** FBIN DCF valuation (dcf)
  - Base share price=57.41579172243469, bull=167.9656704099432, bear=9.303287306446544
- **[S4]** FBIN peer comps (peers)
  - Peers: MAS, AOS, ALLE, LII, SPB; rows=6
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
- **[S10]** Analysts Offer Insights on Industrial Goods Companies: Now (DNOW) and Fortune Brands Innovations (FBIN) (web) — https://www.theglobeandmail.com/investing/markets/stocks/DNOW/pressreleases/3778519/analysts-offer-insights-on-industrial-goods-companies-now-dnow-and-fortune-brands-innovations-fbin/
  - According to TipRanks.com, Dankert is a 5-star analyst with an average return of 16.4% and a 74.1% success rate. Dankert covers the Industrial Goods sector, focusing on stocks s…
- **[S11]** Analysts' Opinions Are Mixed on These Industrial Goods Stocks: Delta Air Lines (DAL), Fortune Brands Innovations (FBIN) and Eaton (ETN) (web) — https://www.theglobeandmail.com/investing/markets/stocks/ETN-N/pressreleases/3275014/analysts-opinions-are-mixed-on-these-industrial-goods-stocks-delta-air-lines-dal-fortune-brands-innovations-fbin-and-eaton-etn/
  - Analysts have been eager to weigh in on the Industrial Goods sector with new ratings on Delta Air Lines , Fortune Brands Innovations and Eaton . TipRanks Welcomes a New ETF - NY
- **[S12]** Fortune Brands Innovations (FBIN) Q1 earnings: Taking a look at key metrics versus estimates (web) — https://www.msn.com/en-us/money/topstocks/fortune-brands-innovations-fbin-q1-earnings-taking-a-look-at-key-metrics-versus-estimates/ar-AA22Eqco
  - For the quarter ended March 2026, Fortune Brands Innovations (FBIN) reported revenue of $1.01 billion, down 2.1% over the same period last year. EPS came in at $0.53, compared t…
- **[S13]** Truist upgrades Fortune Brands to Buy, lifts price target (web) — https://seekingalpha.com/news/4608425-truist-upgrades-fortune-brands-to-buy-lifts-price-target
  - Shares of Fortune Brands Innovations (FBIN) rose about 2% in the premarket trading on Tuesday after Truist Securities upgraded the stock to Buy from Hold and raised its price ta…
- **[S14]** Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets (web_page) — https://stockanalysis.com/stocks/fbin/forecast/
  - Fortune Brands Innovations (FBIN) Stock Forecast & Price Targets Collapse Fortune Brands Innovations, Inc. (FBIN) NYSE: FBIN · Real-Time Price · USD Full Chart Watchlist Alerts …
- **[S15]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote... (web) — https://finance.yahoo.com/quote/FBIN/
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S16]** Decoding Fortune Brands Innovations Inc (FBIN): A Strategic SWOT (web) — https://www.gurufocus.com/news/2721234/decoding-fortune-brands-innovations-inc-fbin-a-strategic-swot-insight
  - Market Leadership and Brand Equity: Fortune Brands Innovations Inc FBIN stands out in the market with its strong brand portfolio, including Moen, Therma-Tru, and Master Lock.
- **[S17]** Fortune Brands Innovations Inc (FBIN) AI Stock Analysis | Danelfin (web) — https://danelfin.com/stock/FBIN
  - FBIN Stock AI Analysis. Fortune Brands Innovations Inc. #315 of 748 in Industrials.
- **[S18]** FBIN Price Today: Fortune Brands Innovations, Inc. Stock... | MEXC (web) — https://www.mexc.com/stocks/fbin
  - What is Fortune Brands Innovations, Inc. (FBIN)? Fortune Brands is a US-based homebuilding products company that sells building-related products serving R&R and new construction…
- **[S19]** Fortune Brands Innovations, Inc. (FBIN) Q1 2026 Earnings Call Transcript (web) — https://seekingalpha.com/article/4901072-fortune-brands-innovations-inc-fbin-q1-2026-earnings-call-transcript
  - Greetings, and welcome to the Fortune Brands Innovations First Quarter 2026 Earnings Conference Call. [Operator Instructions] Please note that this conference is being recorded.…
- **[S20]** Fortune Brands Innovations, Inc. (FBIN) Q4 2025 Earnings Call Transcript (web) — https://seekingalpha.com/article/4869820-fortune-brands-innovations-inc-fbin-q4-2025-earnings-call-transcript
  - Good afternoon, everyone. My name is Shamali, and I will be your conference operator today. Welcome to the Fortune Brands Fourth Quarter 2025 Earnings Conference Call. [Operator…
- **[S21]** FBIN Stock Price | Analyst Target 48.56 & Hold Consensus (web) — https://www.etoro.com/markets/fbin
  - Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro. Get insights into market trends and stock performance.
- **[S22]** Fortune Brands Innovations Inc 's (FBIN) Outlook - CSIMarket (web) — https://csimarket.com/stocks/FBIN-Outlook.html
  - search. Fortune Brands Innovations Inc (NYSE: FBIN).On January 30 2024 the Fortune Brands Innovations Inc provided following guidance. our strategic initiatives. For the full ye…
- **[S23]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/FBIN/
  - Fortune Brands Innovations, Inc. (FBIN) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right colum…
- **[S24]** FBIN 10-K (sec)
  - Item 1 chars=66663, Item 1A chars=47816, Item 7 chars=47360, ok=True, source=edgartools
- **[S25]** FBIN 10-Q 2026-08-05 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526335205/fbin-20260627.htm
  - 10-Q
- **[S26]** FBIN 8-K 2026-08-04 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526332793/fbin-20260804.htm
  - 8-K
- **[S27]** FBIN 8-K 2026-07-30 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526326086/fbin-20260724.htm
  - 8-K
- **[S28]** FBIN 8-K 2026-06-29 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526286962/fbin-20260628.htm
  - 8-K
- **[S29]** FBIN 8-K 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526212065/fbin-20260505.htm
  - 8-K
- **[S30]** FBIN 10-Q 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526211916/fbin-20260328.htm
  - 10-Q
- **[S31]** FBIN 8-K 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526211899/fbin-20260507.htm
  - 8-K
- **[S32]** FBIN 8-K 2026-03-16 (sec) — https://www.sec.gov/Archives/edgar/data/1519751/000119312526108647/d96678d8k.htm
  - 8-K
- **[S33]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Cautionary Statement Concerning Forward-Looking Statements  This Annual Report on Form 10-K contains certain “forward-looking statements” made pursuant t…
- **[S34]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and th…
- **[S35]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - and Analysis of Financial Condition and Results of Operations. - Introduction  This Management’s Discussion and Analysis of Financial Condition and Results o…
- **[S36]** FBIN associate forensics (associate)
  - mode=rules
- **[S37]** FBIN scenario price ranges (scenarios)
  - ok=True; base mid=51.81773943754163; headwinds=4; tailwinds=6
- **[S38]** FBIN Altman Z-score (altman)
  - ok=True; model=classic; Z=2.615651461512492; zone=grey
- **[S39]** FBIN driver analysis (drivers)
  - ok=True; drivers=7
- **[S40]** FBIN memo sections (memo)
  - mode=rules; proxies=4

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

- PV of explicit UFCF: $2.29B
- PV of terminal value: $7.09B
- **Enterprise value:** $9.37B
- Less net debt (Net debt (Debt−Cash)): $2.52B
- Equity value (raw): $6.85B
- Equity value (published): $6.85B
- Diluted shares: 119.29M

- **Share price:** $57.42

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">9.1%</td><td class="num">10.8%</td><td class="num">1.5%</td><td class="num">$3.63B</td><td class="num">$1.11B</td><td class="num">$9.30</td><td class="num">-80.6%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">11.1%</td><td class="num">8.8%</td><td class="num">2.5%</td><td class="num">$9.37B</td><td class="num">$6.85B</td><td class="num">$57.42</td><td class="num">20.0%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">14.1%</td><td class="num">7.8%</td><td class="num">3.0%</td><td class="num">$22.56B</td><td class="num">$20.04B</td><td class="num">$167.97</td><td class="num">251.1%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $410.96M, D&A $194.40M, implied UFCF $493.56M.
- Reported FCF (OCF − |capex|) is $366.80M; DCF projects unlevered FCF, not levered FCF.
- Rf 4.25% (10y heuristic) + beta 1.39 × ERP 5.0% → r_e 11.20%.
- r_d 4.53% pretax, tax 26.2% → after-tax 3.34%.
- Weights E/V 69.2% / D/V 30.8% → WACC 8.77%.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±20% crossed with UFCF / operating margin ±150 bps around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth-20%</td><td>margin-150bps</td><td class="num">$43.37</td><td class="num">-9%</td></tr>
<tr><td>growth-20%</td><td>base margin</td><td class="num">$53.50</td><td class="num">12%</td></tr>
<tr><td>growth-20%</td><td>margin+150bps</td><td class="num">$63.62</td><td class="num">33%</td></tr>
<tr><td>base growth</td><td>margin-150bps</td><td class="num">$46.76</td><td class="num">-2%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$57.42</td><td class="num">20%</td></tr>
<tr><td>base growth</td><td>margin+150bps</td><td class="num">$68.07</td><td class="num">42%</td></tr>
<tr><td>growth+20%</td><td>margin-150bps</td><td class="num">$50.29</td><td class="num">5%</td></tr>
<tr><td>growth+20%</td><td>base margin</td><td class="num">$61.51</td><td class="num">29%</td></tr>
<tr><td>growth+20%</td><td>margin+150bps</td><td class="num">$72.72</td><td class="num">52%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $523.17M (PV $480.98M)
- Year 2: revenue $5.01B, FCF $554.56M (PV $468.72M)
- Year 3: revenue $5.32B, FCF $587.84M (PV $456.77M)
- Year 4: revenue $5.63B, FCF $623.11M (PV $445.13M)
- Year 5: revenue $5.97B, FCF $660.49M (PV $433.78M)
- Terminal value $10.79B (PV $7.09B)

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
- Probability-weighted midpoint: **$61.90** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793731 target=57.15385  _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $366.80M (yield 6.4%) _(source: fundamentals)_
- **Growth / execution upside** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the a _(source: item_1a)_
- **Contract / backlog wins** — How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing... In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal review of strategic... _(source: web)_
- **Capital returns / FCF inflection** — FBIN Intrinsic Value | Fortune Brands Innovations Inc (FBIN)Fortune Brands Innovations, Inc. (FBIN) Estimates — EPS ...Fortune Brands Innovations (NYSE:FBIN) - Stock Analysis ...Fo _(source: web)_
- **Multiple re-rating / Street upgrades** — FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings Skip to main content Fortune Brands Innova _(source: web_page)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.17 | 0.78x | 8.2x | $13.32 | $17.15 | $20.98 | -64% |
| base | 0.42 | 1.08x | 11.7x | $49.32 | $54.62 | $59.93 | +14% |
| bull | 0.42 | 1.21x | 14.8x | $75.13 | $85.82 | $96.52 | +79% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $13.32 – $20.98 (mid $17.15) · EBITDA $557.39M · multiple 8.2x
- Driver: **Balance-sheet / refinancing pressure** — sector=Industrials industry=Building Products & Equipment revenue=4463200000.0 ebitda=714600000.0 fcf=366800000.0 net_debt=2524700000.0 nd_ebitda=3.533025468793
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current i

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $49.32 – $59.93 (mid $54.62) · EBITDA $771.77M · multiple 11.7x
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
- Driver: **Contract / backlog wins** — How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing... In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal revie
- Driver: **Capital returns / FCF inflection** — FBIN Intrinsic Value | Fortune Brands Innovations Inc (FBIN)Fortune Brands Innovations, Inc. (FBIN) Estimates — EPS ...Fortune Brands Innovations (NYSE:FBIN) - 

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
- Unique hits: 15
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
- [Is Fortune Brands Innovations, Inc. (NYSE:FBIN) Trading At A 40% Discount?](https://finance.yahoo.com/news/fortune-brands-innovations-inc-nyse-103714111.html)
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Fortune Brands Innovations fair value...
- [Earnings Miss: Fortune Brands Innovations, Inc. Missed EPS By 47% And Analysts...](https://finance.yahoo.com/news/earnings-miss-fortune-brands-innovations-143236041.html)
  - It's shaping up to be a tough period for Fortune Brands Innovations, Inc. (NYSE:FBIN), which a week...
- [How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing...](https://finance.yahoo.com/markets/stocks/articles/investors-reacting-fortune-brands-innovations-120645876.html)
  - In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal review of strategic...
- [Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance](https://finance.yahoo.com/quote/FBIN/)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [Fortune Brands Innovations (NYSE:FBIN) - Stock... - Simply Wall St](https://simplywall.st/stocks/us/capital-goods/nyse-fbin/fortune-brands-innovations)
  - Fortune Brands Innovations, Inc.NYSE:FBIN Stock Report. Market Cap US$6.1b.Our industry and section metrics are calculated every 6 hours by Simply Wall St, d…
- [FBIN Stock Price | Fortune Brands Innovations Inc.... | MarketWatch](https://www.marketwatch.com/investing/stock/fbin)
  - FBIN | Complete Fortune Brands Innovations Inc. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.
- [FBIN Intrinsic Value | Fortune Brands Innovations Inc (FBIN)Fortune Brands Innovations, Inc. (FBIN) Intrinsic Value & DCF ...FBIN Intrinsic Valuation and Fundamental Analysis - Fortune ...Fortune Brands Innovations (NYSE:FBIN) - Stock Analysis ...Fortune Brands Innovations, Inc. (FBIN) Estimates — EPS ...Fortune Brands Innovations (FBIN) Statistics & ValuationFortune Brands Innovations (FBIN) - The Bull & Bear Case](https://valueinvesting.io/FBIN/valuation/intrinsic-value)
  - Is FBIN undervalued or overvalued? Based on its market price of 51.09 USD and our intrinsic valuation, Fortune Brands Innovations Inc (FBIN) is undervalued b…
- [Fortune Brands Innovations, Inc. (FBIN) Intrinsic Value & DCF ...](https://vcpscanner.com/valuation/fbin/dcf)
  - Most tested scenarios still show Fortune Brands Innovations, Inc. trading above intrinsic value, but a few forgiving combinations bring it close to fair valu…

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) stock rating OR upgrade OR downgrade OR wall street: No results found.

## Web research — web_drivers

- Queries: Fortune Brands Innovations, Inc (FBIN) Estimate intrinsic value under base / bull / bear scenarios, Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers, Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position
- Unique hits: 15
- Pages fetched: 2/3

### Web synthesis — web_drivers
- | vcpscanner.com | https://vcpscanner.com/valuation/fbin/dcf Most tested scenarios still show Fortune Brands Innovations, Inc.
- [HIT] FBIN Fair Value 2026 — 13 Valuation Models | CirclFi | circlfi.com | https://circlfi.com/stock/FBIN/ Jul 17, 2026 · Based on CirclFi's 13-model analysis, Fortune Brands Innovations, Inc (FBIN) has multiple fair value estimates.
- [HIT] FBIN Intrinsic Value | Fortune Brands Innovations Inc (FBIN)Fortune Brands Innovations, Inc.

### Sources found
- [FBIN Intrinsic Valuation and Fundamental Analysis - Fortune ...](https://www.alphaspread.com/security/NYSE/FBIN/summary)
  - Alpha Spread calculates intrinsic value for each stock based on historical data, allowing you to see how undervalued or overvalued a stock has been on averag…
- [Fortune Brands Innovations, Inc. (FBIN) Intrinsic Value & DCF ...](https://vcpscanner.com/valuation/fbin/dcf)
  - Most tested scenarios still show Fortune Brands Innovations, Inc. trading above intrinsic value, but a few forgiving combinations bring it close to fair valu…
- [FBIN Fair Value 2026 — 13 Valuation Models | CirclFi](https://circlfi.com/stock/FBIN/)
  - Jul 17, 2026 · Based on CirclFi's 13-model analysis, Fortune Brands Innovations, Inc (FBIN) has multiple fair value estimates. The Bayesian DCF model runs 10…
- [FBIN Intrinsic Value | Fortune Brands Innovations Inc (FBIN)Fortune Brands Innovations, Inc. (FBIN) Estimates — EPS ...Fortune Brands Innovations (NYSE:FBIN) - Stock Analysis ...Fortune Brands Innovations (FBIN) Statistics & Valuation](https://valueinvesting.io/FBIN/valuation/intrinsic-value)
  - Is FBIN undervalued or overvalued? Based on its market price of 51.09 USD and our intrinsic valuation, Fortune Brands Innovations Inc (FBIN) is undervalued b…
- [Blackbaud and Fortune Brands Innovations have been highlighted as Zacks Bull and Bear of the Day](https://www.nasdaq.com/articles/blackbaud-and-fortune-brands-innovations-have-been-highlighted-zacks-bull-and-bear-day)
  - Amid the immense correction in software stocks, investors scoping out buy-the-dip targets may want to consider Blackbaud, which currently lands a Zacks Rank …
- [Bear of the day: Fortune Brands Innovation Inc. (FBIN)](https://www.msn.com/en-us/money/topstocks/bear-of-the-day-fortune-brands-innovation-inc-fbin/ar-AA20k6NF?ocid=BingNewsVerp)
  - Fortune Brands Innovation Inc. (FBIN) has endured a difficult stretch over the past several years, with shares down nearly 30% year to date and more than 50%…
- [Market Favored Fortune Brands Innovations (FBIN) Despite Soft Earnings](https://www.insidermonkey.com/blog/market-favored-fortune-brands-innovations-fbin-despite-soft-earnings-1800589/)
  - Longleaf Partners, managed by Southeastern Asset Management, released its second-quarter 2026 investor letter for its “Partners Fund”. A copy of the letter c…
- [Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance](https://finance.yahoo.com/quote/FBIN/)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [FBIN Stock Price and Chart — NYSE:FBIN — TradingView](https://www.tradingview.com/symbols/NYSE-FBIN/)
  - View live Fortune Brands Innovations, Inc. chart to track its stock's price action. Find market predictions, FBIN financials and market news.
- [Fortune Brands Innovations Inc 's (FBIN) Outlook - CSIMarket](https://csimarket.com/stocks/FBIN-Outlook.html)
  - search. Fortune Brands Innovations Inc (NYSE: FBIN).On January 30 2024 the Fortune Brands Innovations Inc provided following guidance. our strategic initiati…
- [FBIN Stock Price | Analyst Target 48.56 & Hold Consensus](https://www.etoro.com/markets/fbin)
  - Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro. Get insights into market trends and stock performance.
- [Investor Presentation - Fortune Brands Innovations](https://www.fbin.com/investors/investor-presentation/)
  - Download the latest Investor Presentation to learn more about Fortune Brands Innovations.

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) sector drivers OR market demand OR competitive position: No results found.

## SEC filing [S25]
- Filing: 10-K dated — for —
- Accession: —
- Local extraction: succeeded (Item 1: 66,663 chars; Item 1A: 47,816 chars; Item 7: 47,360 chars)

## Company setup & business model

- Cautionary Statement Concerning Forward-Looking Statements  This Annual Report on Form 10-K contains certain “forward-looking statements” made pursuant to the  Unless the context otherwise requires, references in this Annual Report on Form 10-K to “Fortune Brands,” the “Company,” “we,” “our” or “us” refer to Fortune Brands Innovations, Inc.
- Our Company  We are an industry leading home, security and digital products company whose purpose is to elevate every life by transforming spaces into havens.
- We sell our products through a wide array of sales channels, including kitchen and bath dealers, wholesalers oriented toward builders or professional remodelers, industrial and locksmith distributors, “do-it-yourself” remodeling-oriented home centers, showrooms, direct to consumer, e-commerce and other retail outlets.

_Source: latest 10-K Item 1 (Business), summarized locally._

## SEC Qualitative Analysis (Items 1, 1A, & 7)

### Item 1 — Business
- Cautionary Statement Concerning Forward-Looking Statements  This Annual Report on Form 10-K contains certain “forward-looking statements” made pursuant to the  Unless the context otherwise requires, references in this Annual Report on Form 10-K to “Fortune Brands,” the “Company,” “we,” “our” or “us” refer to Fortune Brands Innovations, Inc.
- Our Company  We are an industry leading home, security and digital products company whose purpose is to elevate every life by transforming spaces into havens.
- We sell our products through a wide array of sales channels, including kitchen and bath dealers, wholesalers oriented toward builders or professional remodelers, industrial and locksmith distributors, “do-it-yourself” remodeling-oriented home centers, showrooms, direct to consumer, e-commerce and other retail outlets.

### Item 1A — Risk Factors
- Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the applicable laws and regulations currently in effect, is not expected to have, a material effect on our capital expenditures, results of operations or competitive position.
- However, laws and regulations may be changed, accelerated or adopted in a manner that could impose significant operational restrictions and compliance requirements upon us and that could negatively impact our operating results and financial condition.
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
  - Base share price=57.41579172243469, bull=167.9656704099432, bear=9.303287306446544
- **[S3]** FBIN EV/EBITDA valuation (multiples)
  - Base implied price=49.01075780233539, multiple=11.714750584942625
- **[S4]** FBIN Stock Price | Analyst Target 48.56 & Hold Consensus (web) — https://www.etoro.com/markets/fbin
  - Find real-time Fortune Brands Innovations Inc share price, quotes, news and analyst forecast on eToro. Get insights into market trends and stock performance.
- **[S5]** FBIN Stock Price Target | Fortune Brands Innovations Analyst... (web) — https://www.pricetargets.com/NYSE/FBIN/
  - Sign Up. Fortune Brands Innovations - FBIN Stock Price Target and Predictions.Consensus Price Target: $54.62. Forecasted Upside: 10.66%. Number of Analysts: 16.
- **[S6]** FBIN Stock Forecast: Analyst Ratings, Predictions & Price Target 2026 (web) — https://public.com/stocks/fbin/forecast-price-target
  - FBIN • Forecast. Stocks. Fortune Brands Innovations Inc.Get the latest FBIN stock forecast, including analyst ratings and price predictions, with real-time AI-powered fundamenta…
- **[S7]** Fortune Brands Innovations, Inc.: Target Price Consensus and... (web) — https://www.marketscreener.com/quote/stock/FORTUNE-BRANDS-INNOVATION-9016938/consensus/
  - Consensus Fortune Brands Innovations, Inc. Stocks. FBIN. US34964C1062.Evolution of the Target Price: Fortune Brands Innovations, Inc.
- **[S8]** Is Fortune Brands Innovations, Inc. (NYSE:FBIN) Trading At A 40% Discount? (web) — https://finance.yahoo.com/news/fortune-brands-innovations-inc-nyse-103714111.html
  - Key Insights Using the 2 Stage Free Cash Flow to Equity, Fortune Brands Innovations fair value...
- **[S9]** Earnings Miss: Fortune Brands Innovations, Inc. Missed EPS By 47% And Analysts... (web) — https://finance.yahoo.com/news/earnings-miss-fortune-brands-innovations-143236041.html
  - It's shaping up to be a tough period for Fortune Brands Innovations, Inc. (NYSE:FBIN), which a week...
- **[S10]** How Investors Are Reacting To Fortune Brands Innovations (FBIN) Reviewing... (web) — https://finance.yahoo.com/markets/stocks/articles/investors-reacting-fortune-brands-innovations-120645876.html
  - In May 2026, Fortune Brands Innovations, Inc. announced it had begun a formal review of strategic...
- **[S11]** Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance (web) — https://finance.yahoo.com/quote/FBIN/
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.Asia Markets. Cr…
- **[S12]** FBIN Stock Price | Analyst Target 53.14 & Hold Consensus (web_page) — https://www.etoro.com/markets/fbin
  - FBIN Stock Price | Analyst Target 53.14 & Hold Consensus Fortune Brands Innovations Inc FBIN ‎$‎47.84 -0.59 (-1.22%) (1D) • Delayed prices by NASDAQ • in USD Analyst Forecast Co…
- **[S13]** FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings (web_page) — https://www.pricetargets.com/NYSE/FBIN/
  - FBIN Stock Price Target | Fortune Brands Innovations Analyst Ratings Skip to main content Fortune Brands Innovations - FBIN Stock Price Target and Predictions Target and Analyst…
- **[S14]** FBIN Stock Forecast: Analyst Ratings, Predictions & Price Target 2026 (web_page) — https://public.com/stocks/fbin/forecast-price-target
  - FBIN Stock Forecast: Analyst Ratings, Predictions & Price Target 2026 Skip to main About FBIN Options chain Market cap P/E ratio Forecast Earnings News Pre-market After-hours FB…
- **[S15]** FBIN Intrinsic Valuation and Fundamental Analysis - Fortune ... (web) — https://www.alphaspread.com/security/NYSE/FBIN/summary
  - Alpha Spread calculates intrinsic value for each stock based on historical data, allowing you to see how undervalued or overvalued a stock has been on average in the past.
- **[S16]** Fortune Brands Innovations, Inc. (FBIN) Intrinsic Value & DCF ... (web) — https://vcpscanner.com/valuation/fbin/dcf
  - Most tested scenarios still show Fortune Brands Innovations, Inc. trading above intrinsic value, but a few forgiving combinations bring it close to fair value. The key question:…
- **[S17]** FBIN Fair Value 2026 — 13 Valuation Models | CirclFi (web) — https://circlfi.com/stock/FBIN/
  - Jul 17, 2026 · Based on CirclFi's 13-model analysis, Fortune Brands Innovations, Inc (FBIN) has multiple fair value estimates. The Bayesian DCF model runs 10,000 Monte Carlo sim…
- **[S18]** FBIN Intrinsic Value | Fortune Brands Innovations Inc (FBIN)Fortune Brands Innovations, Inc. (FBIN) Estimates — EPS ...Fortune Brands Innovations (NYSE:FBIN) - Stock Analysis ...Fortune Brands Innovations (FBIN) Statistics & Valuation (web) — https://valueinvesting.io/FBIN/valuation/intrinsic-value
  - Is FBIN undervalued or overvalued? Based on its market price of 51.09 USD and our intrinsic valuation, Fortune Brands Innovations Inc (FBIN) is undervalued by 1.20%. Jun 15, 202…
- **[S19]** Blackbaud and Fortune Brands Innovations have been highlighted as Zacks Bull and Bear of the Day (web) — https://www.nasdaq.com/articles/blackbaud-and-fortune-brands-innovations-have-been-highlighted-zacks-bull-and-bear-day
  - Amid the immense correction in software stocks, investors scoping out buy-the-dip targets may want to consider Blackbaud, which currently lands a Zacks Rank #1 (Strong Buy) and …
- **[S20]** Bear of the day: Fortune Brands Innovation Inc. (FBIN) (web) — https://www.msn.com/en-us/money/topstocks/bear-of-the-day-fortune-brands-innovation-inc-fbin/ar-AA20k6NF?ocid=BingNewsVerp
  - Fortune Brands Innovation Inc. (FBIN) has endured a difficult stretch over the past several years, with shares down nearly 30% year to date and more than 50% from their 2021 hig…
- **[S21]** Market Favored Fortune Brands Innovations (FBIN) Despite Soft Earnings (web) — https://www.insidermonkey.com/blog/market-favored-fortune-brands-innovations-fbin-despite-soft-earnings-1800589/
  - Longleaf Partners, managed by Southeastern Asset Management, released its second-quarter 2026 investor letter for its “Partners Fund”. A copy of the letter can be downloaded her…
- **[S22]** Fortune Brands Innovations, Inc. (FBIN) Stock... - Yahoo Finance (web) — https://finance.yahoo.com/quote/FBIN/
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S23]** Fortune Brands Innovations, Inc. (FBIN) Intrinsic Value & DCF Model 2026 | VCP Scanner (web_page) — https://vcpscanner.com/valuation/fbin/dcf
  - Fortune Brands Innovations, Inc. (FBIN) Intrinsic Value & DCF Model 2026 | VCP Scanner Fortune Brands Innovations, Inc. ( FBIN ) DCF Valuation • Discounted Cash Flow intrinsic v…
- **[S24]** FBIN Fair Value 2026 — 13 Valuation Models | CirclFi (web_page) — https://circlfi.com/stock/FBIN/
  - FBIN Fair Value 2026 — 13 Valuation Models | CirclFi Skip to main content Fortune Brands Innovations, Inc. (FBIN) Fair Value 2026 FBIN · Building Products & Equipment · 2026-08-…
- **[S25]** FBIN 10-K (sec)
  - Item 1 chars=66663, Item 1A chars=47816, Item 7 chars=47360, ok=True, source=cache
- **[S26]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Cautionary Statement Concerning Forward-Looking Statements  This Annual Report on Form 10-K contains certain “forward-looking statements” made pursuant t…
- **[S27]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors - Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and th…
- **[S28]** Item 7 summary (nlp)
  - ### Item 7 — MD&A - and Analysis of Financial Condition and Results of Operations. - Introduction  This Management’s Discussion and Analysis of Financial Condition and Results o…
- **[S29]** FBIN scenario price ranges (scenarios)
  - ok=True; base mid=54.62472107274787; headwinds=2; tailwinds=6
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

- PV of explicit UFCF: $2.29B
- PV of terminal value: $7.09B
- **Enterprise value:** $9.37B
- Less net debt (Net debt (Debt−Cash)): $2.52B
- Equity value (raw): $6.85B
- Equity value (published): $6.85B
- Diluted shares: 119.29M

- **Share price:** $57.42

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">9.1%</td><td class="num">10.8%</td><td class="num">1.5%</td><td class="num">$3.63B</td><td class="num">$1.11B</td><td class="num">$9.30</td><td class="num">-80.6%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">11.1%</td><td class="num">8.8%</td><td class="num">2.5%</td><td class="num">$9.37B</td><td class="num">$6.85B</td><td class="num">$57.42</td><td class="num">20.0%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">14.1%</td><td class="num">7.8%</td><td class="num">3.0%</td><td class="num">$22.56B</td><td class="num">$20.04B</td><td class="num">$167.97</td><td class="num">251.1%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $410.96M, D&A $194.40M, implied UFCF $493.56M.
- Reported FCF (OCF − |capex|) is $366.80M; DCF projects unlevered FCF, not levered FCF.
- Rf 4.25% (10y heuristic) + beta 1.39 × ERP 5.0% → r_e 11.20%.
- r_d 4.53% pretax, tax 26.2% → after-tax 3.34%.
- Weights E/V 69.2% / D/V 30.8% → WACC 8.77%.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±20% crossed with UFCF / operating margin ±150 bps around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth-20%</td><td>margin-150bps</td><td class="num">$43.37</td><td class="num">-9%</td></tr>
<tr><td>growth-20%</td><td>base margin</td><td class="num">$53.50</td><td class="num">12%</td></tr>
<tr><td>growth-20%</td><td>margin+150bps</td><td class="num">$63.62</td><td class="num">33%</td></tr>
<tr><td>base growth</td><td>margin-150bps</td><td class="num">$46.76</td><td class="num">-2%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$57.42</td><td class="num">20%</td></tr>
<tr><td>base growth</td><td>margin+150bps</td><td class="num">$68.07</td><td class="num">42%</td></tr>
<tr><td>growth+20%</td><td>margin-150bps</td><td class="num">$50.29</td><td class="num">5%</td></tr>
<tr><td>growth+20%</td><td>base margin</td><td class="num">$61.51</td><td class="num">29%</td></tr>
<tr><td>growth+20%</td><td>margin+150bps</td><td class="num">$72.72</td><td class="num">52%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $523.17M (PV $480.98M)
- Year 2: revenue $5.01B, FCF $554.56M (PV $468.72M)
- Year 3: revenue $5.32B, FCF $587.84M (PV $456.77M)
- Year 4: revenue $5.63B, FCF $623.11M (PV $445.13M)
- Year 5: revenue $5.97B, FCF $660.49M (PV $433.78M)
- Terminal value $10.79B (PV $7.09B)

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
- Business Segments  We have three business segments: Water Innovations (herein referred to as "Water"), Outdoors and Security.
- Our segments compete on the basis of innovation, fashion, quality, price, service and responsiveness to distributor, retailer and installer needs, as well as end-user consumer preferences.
- Approximately 16% of 2025 net sales were to international markets, and sales to two of the Company’s customers, Lowe’s Companies, Inc.

## Recent operational dynamics

- (“The Home Depot”), each accounted for 11% of our net sales in 2025.
- home centers in the aggregate were approximately 26% of net sales in 2025.
- In 2025, sales to our topcenters in the aggregate were approximately 26% of net sales in 2025.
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
- Local extraction: succeeded (Item 1: 66,663 chars; Item 1A: 47,816 chars; Item 7: 47,360 chars)

## Company setup & business model

- Cautionary Statement Concerning Forward-Looking Statements  This Annual Report on Form 10-K contains certain “forward-looking statements” made pursuant to the  Unless the context otherwise requires, references in this Annual Report on Form 10-K to “Fortune Brands,” the “Company,” “we,” “our” or “us” refer to Fortune Brands Innovations, Inc.
- Our Company  We are an industry leading home, security and digital products company whose purpose is to elevate every life by transforming spaces into havens.
- We sell our products through a wide array of sales channels, including kitchen and bath dealers, wholesalers oriented toward builders or professional remodelers, industrial and locksmith distributors, “do-it-yourself” remodeling-oriented home centers, showrooms, direct to consumer, e-commerce and other retail outlets.

_Source: latest 10-K Item 1 (Business), summarized locally._

## SEC Qualitative Analysis (Items 1, 1A, & 7)

### Item 1 — Business
- Cautionary Statement Concerning Forward-Looking Statements  This Annual Report on Form 10-K contains certain “forward-looking statements” made pursuant to the  Unless the context otherwise requires, references in this Annual Report on Form 10-K to “Fortune Brands,” the “Company,” “we,” “our” or “us” refer to Fortune Brands Innovations, Inc.
- Our Company  We are an industry leading home, security and digital products company whose purpose is to elevate every life by transforming spaces into havens.
- We sell our products through a wide array of sales channels, including kitchen and bath dealers, wholesalers oriented toward builders or professional remodelers, industrial and locksmith distributors, “do-it-yourself” remodeling-oriented home centers, showrooms, direct to consumer, e-commerce and other retail outlets.

### Item 1A — Risk Factors
- Compliance with government regulations, including environmental and climate change regulations, has not had, and based on current information and the applicable laws and regulations currently in effect, is not expected to have, a material effect on our capital expenditures, results of operations or competitive position.
- However, laws and regulations may be changed, accelerated or adopted in a manner that could impose significant operational restrictions and compliance requirements upon us and that could negatively impact our operating results and financial condition.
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
  - Base share price=57.41579172243469, bull=167.9656704099432, bear=9.303287306446544
- **[S3]** FBIN put screen (yfinance_options)
  - Expiration 2026-09-18 (DTE 35): 0 candidates; IV=0.4897511962890626, IV rank=None, HV rank=0.304980834913907. Delta band approximated via % OTM when greeks are unavailable; IV r…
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
  - Item 1 chars=66663, Item 1A chars=47816, Item 7 chars=47360, ok=True, source=cache
- **[S11]** Item 1 Business summary (nlp)
  - ### Item 1 — Business - Cautionary Statement Concerning Forward-Looking Statements  This Annual Report on Form 10-K contains certain “forward-looking statements” made pursuant t…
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
- Pages fetched: 3/3

### Web synthesis — web_research
- [HIT] Fortune Brands Innovations (FBIN) News Today - MarketBeat | www.marketbeat.com | https://www.marketbeat.com/stocks/NYSE/FBIN/news/ 1 day ago · What's going on at Fortune Brands Innovations (NYSE:FBIN)?
- Read today's FBIN news from trusted media outlets at MarketBeat.
- [HIT] Fortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc.

### Sources found
- [Fortune Brands Innovations (FBIN) News Today - MarketBeat](https://www.marketbeat.com/stocks/NYSE/FBIN/news/)
  - 1 day ago · What's going on at Fortune Brands Innovations (NYSE:FBIN)? Read today's FBIN news from trusted media outlets at MarketBeat.
- [Fortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc. (FBIN) Stock Price, News ...FBIN | Fortune Brands Innovations Inc. Stock Price & News - WSJFBIN : FORTUNE BRANDS INNOVATIONS, INC. - MSN MoneyFortune Brands Innovations (FBIN) Stock Price & OverviewFortune Brands Innovations - FBIN - Stock Price & News | The ...](https://www.marketbeat.com/stocks/NYSE/FBIN/)
  - 22 hours ago · Should You Buy or Sell Fortune Brands Innovations Stock? Get The Latest FBIN Stock Analysis, Price Target, Dividend Info, Headlines, and Short…
- [Fortune Brands Innovations, Inc. (FBIN) Stock Price, News ...](https://finance.yahoo.com/quote/FBIN/?fr=sycsrp_catchall)
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and invest…
- [FBIN | Fortune Brands Innovations Inc. Stock Price & News - WSJ](https://www.wsj.com/market-data/quotes/US/XNYS/FBIN)
  - View the latest Fortune Brands Innovations Inc. (FBIN) stock price, news, historical charts, analyst ratings and financial information from WSJ.
- [Investors - Fortune Brands Innovations](https://www.fbin.com/investors/)
  - Jul 9, 2026 · With our focus on brand, innovation, and channel and recent multi-year transformation, Fortune Brands has opportunities to advance digital and …
- [Latest Earnings Calls - Fortune Brands Innovations, Inc.](https://ir.fbin.com/archived-earnings-webcasts-and-quarterly-results)
  - Feb 12, 2026 · The Investor Relations website contains information about Fortune Brands Innovations, Inc.'s business for stockholders, potential investors, a…
- [Fortune Brands Innovations, Inc. (FBIN) Earnings Dates ...](https://seekingalpha.com/symbol/FBIN/earnings)
  - 22 hours ago · Fortune Brands Innovations, Inc. (FBIN) earnings report: revenue, EPS, surprise, history, news and analysis.
- [Fortune Brands Innovations (FBIN) Earnings Date and Reports ...](https://www.marketbeat.com/stocks/NYSE/FBIN/earnings/)
  - Aug 4, 2026 · When is Fortune Brands Innovations' next earnings announcement? View the latest FBIN earnings date, analysts forecasts, earnings history, and c…

### Search warnings
- news:Fortune Brands Innovations, Inc (FBIN) stock news OR headline risk: No results found.
- news:Fortune Brands Innovations, Inc (FBIN) earnings OR catalyst OR guidance: No results found.

## Put opportunities (heuristic) [S2]
- Expiration: 2026-09-18 (DTE 35)
- Candidates: 0
- ATM IV (est.): 49.0%
- IV rank: — (1 local samples)
- HV rank (20d realized): 33.5%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** FBIN fundamentals (yfinance)
  - Fortune Brands Innovations, Inc: price=47.84, rev=4463200000.0, fcf=366800000.0, shares=119293417.0, rev_cagr=-0.018682672069841977, ROIC=0.1058758878961187, FCF yield=0.0642719…
- **[S2]** FBIN put screen (yfinance_options)
  - Expiration 2026-09-18 (DTE 35): 0 candidates; IV=0.4897511962890626, IV rank=None, HV rank=0.3346132609394544. Delta band approximated via % OTM when greeks are unavailable; IV …
- **[S3]** Fortune Brands Innovations (FBIN) News Today - MarketBeat (web) — https://www.marketbeat.com/stocks/NYSE/FBIN/news/
  - 1 day ago · What's going on at Fortune Brands Innovations (NYSE:FBIN)? Read today's FBIN news from trusted media outlets at MarketBeat.
- **[S4]** Fortune Brands Innovations (FBIN) Stock Price, News ...Fortune Brands Innovations, Inc. (FBIN) Stock Price, News ...FBIN | Fortune Brands Innovations Inc. Stock Price & News - WSJFBIN : FORTUNE BRANDS INNOVATIONS, INC. - MSN MoneyFortune Brands Innovations (FBIN) Stock Price & OverviewFortune Brands Innovations - FBIN - Stock Price & News | The ... (web) — https://www.marketbeat.com/stocks/NYSE/FBIN/
  - 22 hours ago · Should You Buy or Sell Fortune Brands Innovations Stock? Get The Latest FBIN Stock Analysis, Price Target, Dividend Info, Headlines, and Short Interest at MarketB…
- **[S5]** Fortune Brands Innovations, Inc. (FBIN) Stock Price, News ... (web) — https://finance.yahoo.com/quote/FBIN/?fr=sycsrp_catchall
  - Find the latest Fortune Brands Innovations, Inc. (FBIN) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S6]** FBIN | Fortune Brands Innovations Inc. Stock Price & News - WSJ (web) — https://www.wsj.com/market-data/quotes/US/XNYS/FBIN
  - View the latest Fortune Brands Innovations Inc. (FBIN) stock price, news, historical charts, analyst ratings and financial information from WSJ.
- **[S7]** Investors - Fortune Brands Innovations (web) — https://www.fbin.com/investors/
  - Jul 9, 2026 · With our focus on brand, innovation, and channel and recent multi-year transformation, Fortune Brands has opportunities to advance digital and connected products t…
- **[S8]** Latest Earnings Calls - Fortune Brands Innovations, Inc. (web) — https://ir.fbin.com/archived-earnings-webcasts-and-quarterly-results
  - Feb 12, 2026 · The Investor Relations website contains information about Fortune Brands Innovations, Inc.'s business for stockholders, potential investors, and financial analysts.
- **[S9]** Fortune Brands Innovations, Inc. (FBIN) Earnings Dates ... (web) — https://seekingalpha.com/symbol/FBIN/earnings
  - 22 hours ago · Fortune Brands Innovations, Inc. (FBIN) earnings report: revenue, EPS, surprise, history, news and analysis.
- **[S10]** Fortune Brands Innovations (FBIN) Earnings Date and Reports ... (web) — https://www.marketbeat.com/stocks/NYSE/FBIN/earnings/
  - Aug 4, 2026 · When is Fortune Brands Innovations' next earnings announcement? View the latest FBIN earnings date, analysts forecasts, earnings history, and conference call trans…
- **[S11]** FBIN News Today | Why did Fortune Brands Innovations stock go down today? (web_page) — https://www.marketbeat.com/stocks/NYSE/FBIN/news/
  - FBIN News Today | Why did Fortune Brands Innovations stock go down today? Skip to main content → They didn't warn anyone in 1971. This time someone is warning you. (From Reagan …
- **[S12]** Fortune Brands Innovations (FBIN) Stock Price, News & Analysis (web_page) — https://www.marketbeat.com/stocks/NYSE/FBIN/
  - Fortune Brands Innovations (FBIN) Stock Price, News & Analysis Skip to main content → Barricks gold output fell from 2 million ounces to 719000 (From Golden Portfolio) (Ad) Free…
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

- PV of explicit UFCF: $2.29B
- PV of terminal value: $7.09B
- **Enterprise value:** $9.37B
- Less net debt (Net debt (Debt−Cash)): $2.52B
- Equity value (raw): $6.85B
- Equity value (published): $6.85B
- Diluted shares: 119.29M

- **Share price:** $57.42

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.2%</td><td class="num">9.1%</td><td class="num">10.8%</td><td class="num">1.5%</td><td class="num">$3.63B</td><td class="num">$1.11B</td><td class="num">$9.30</td><td class="num">-80.6%</td></tr><tr><td>base</td><td class="num">6.0%</td><td class="num">11.1%</td><td class="num">8.8%</td><td class="num">2.5%</td><td class="num">$9.37B</td><td class="num">$6.85B</td><td class="num">$57.42</td><td class="num">20.0%</td></tr><tr><td>bull</td><td class="num">15.0%</td><td class="num">14.1%</td><td class="num">7.8%</td><td class="num">3.0%</td><td class="num">$22.56B</td><td class="num">$20.04B</td><td class="num">$167.97</td><td class="num">251.1%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (-3.2%).
- Recent revenue declined (-3.2% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.
- UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). NOPAT $410.96M, D&A $194.40M, implied UFCF $493.56M.
- Reported FCF (OCF − |capex|) is $366.80M; DCF projects unlevered FCF, not levered FCF.
- Rf 4.25% (10y heuristic) + beta 1.39 × ERP 5.0% → r_e 11.20%.
- r_d 4.53% pretax, tax 26.2% → after-tax 3.34%.
- Weights E/V 69.2% / D/V 30.8% → WACC 8.77%.
- Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).


### Normalized DCF sensitivity matrix

> Growth ±20% crossed with UFCF / operating margin ±150 bps around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth-20%</td><td>margin-150bps</td><td class="num">$43.37</td><td class="num">-9%</td></tr>
<tr><td>growth-20%</td><td>base margin</td><td class="num">$53.50</td><td class="num">12%</td></tr>
<tr><td>growth-20%</td><td>margin+150bps</td><td class="num">$63.62</td><td class="num">33%</td></tr>
<tr><td>base growth</td><td>margin-150bps</td><td class="num">$46.76</td><td class="num">-2%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$57.42</td><td class="num">20%</td></tr>
<tr><td>base growth</td><td>margin+150bps</td><td class="num">$68.07</td><td class="num">42%</td></tr>
<tr><td>growth+20%</td><td>margin-150bps</td><td class="num">$50.29</td><td class="num">5%</td></tr>
<tr><td>growth+20%</td><td>base margin</td><td class="num">$61.51</td><td class="num">29%</td></tr>
<tr><td>growth+20%</td><td>margin+150bps</td><td class="num">$72.72</td><td class="num">52%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $4.73B, FCF $523.17M (PV $480.98M)
- Year 2: revenue $5.01B, FCF $554.56M (PV $468.72M)
- Year 3: revenue $5.32B, FCF $587.84M (PV $456.77M)
- Year 4: revenue $5.63B, FCF $623.11M (PV $445.13M)
- Year 5: revenue $5.97B, FCF $660.49M (PV $433.78M)
- Terminal value $10.79B (PV $7.09B)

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
  - Base share price=57.41579172243469, bull=167.9656704099432, bear=9.303287306446544
- **[S3]** FBIN put screen (yfinance_options)
  - Expiration 2026-09-18 (DTE 35): 0 candidates; IV=0.4897511962890626, IV rank=None, HV rank=0.30498110232828457. Delta band approximated via % OTM when greeks are unavailable; IV…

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
