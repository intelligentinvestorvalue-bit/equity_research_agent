# ACI — Full research pack

> Not investment advice. Local research draft only.

**Templates:** memo, valuation, deep, income, fast
**Generated:** 2026-08-08T04:28:53.488209+00:00



---

# Template: Institutional deep dive (memo) (`memo`)

# ACI — Planned Research Report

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
- Company: Albertsons Companies, Inc.
- Sector / industry: Consumer Defensive / Grocery Stores
- Price: 12.01
- 52-week range: $10.86 – $20.00
- Market cap: $5.83B
- Enterprise value: $21.22B
- Shares outstanding: 485.33M
- Beta: 0.188
- Book equity: $1.84B
- Revenue (latest): $83.17B
- EBITDA (latest): $3.40B
- Free cash flow (latest): $527.30M
- Operating income: $715.40M
- Operating margin: 0.9%
- EV / EBITDA: 6.2x
- ROIC: 4.5%
- FCF yield: 9.0%
- Debt / Equity: 8.330737392440911
- FCF / share: $1.09
- Revenue / share: $171.37

### Capital structure
- Cash: $198.60M
- Short-term debt: $485.10M
- Long-term debt: $8.05B
- Total debt: $15.30B
- Net debt: $15.10B
- Net debt / EBITDA: 4.4x
- Working capital: -$1.11B
- Total assets: $26.77B
- Total liabilities: $24.93B
- Retained earnings: $1.38B
- Current ratio: 0.9x

### Growth
- Revenue CAGR: 2.3%
- FCF CAGR: -9.0%
- Latest revenue YoY: 3.5%
- Latest FCF YoY: -29.6%

### Market expectations (yfinance, sparse)
- Mean target: $14.19
- Target range: $10.00 – $24.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | $83.17B | $2.37B | $1.84B | $527.30M | $3.40B | $8.05B | $198.60M | $7.85B | $217.40M |
| 2025 | $80.39B | $2.68B | $1.93B | $749.40M | $4.08B | $7.39B | $293.60M | $7.10B | $958.60M |
| 2024 | $79.24B | $2.66B | $2.03B | $628.20M | $4.53B | $7.39B | $188.70M | $7.20B | $1.30B |
| 2023 | $77.65B | $2.85B | $2.15B | $700.00M | $4.85B | $7.39B | $455.80M | $6.94B | $1.51B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/ACI_memo_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/ACI_memo_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/ACI_memo_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/ACI_memo_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/ACI_memo_scenario_ranges.png)

### Normalized price vs peers
![Normalized price vs peers](/charts/ACI_memo_peers_normalized.png)

## DCF valuation (base / bull / bear) [S3]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $12.01
- Base revenue: $83.17B
- Shares: 485.33M
- Net debt (Debt−Cash): $15.10B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.5%</td><td class="num">0.5%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$11.84B</td><td class="num">$-24.39</td><td class="num">-303.0%</td></tr><tr><td>base</td><td class="num">3.5%</td><td class="num">1.0%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">-$3.26B</td><td class="num">$-6.71</td><td class="num">-155.9%</td></tr><tr><td>bull</td><td class="num">10.5%</td><td class="num">4.0%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$63.26B</td><td class="num">$130.34</td><td class="num">985.3%</td></tr></tbody></table></div>

**Valuation Model Anomaly Warning (base):** model equity value is negative after net debt (-3,258,684,122) — likely net-debt overhang vs unadjusted FCF path; showing $-6.71/sh as a stress illustration.

**Valuation Model Anomaly Warning (base):** implied downside -156% is extreme versus spot.

**Valuation Model Anomaly Warning (bull):** implied upside 985% exceeds 300%. Often driven by normalized FCF margins on currently depressed cash flow or aggressive growth — see sensitivity matrix.

**Valuation Model Anomaly Warning (bear):** model equity value is negative after net debt (-11,835,225,465) — likely net-debt overhang vs unadjusted FCF path; showing $-24.39/sh as a stress illustration.

**Valuation Model Anomaly Warning (bear):** implied downside -303% is extreme versus spot.

### Assumption notes
- Base revenue growth seeded from historical rate (3.5%).


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$-14.77</td><td class="num">-223%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$-7.77</td><td class="num">-165%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$-0.76</td><td class="num">-106%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$-14.03</td><td class="num">-217%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$-6.71</td><td class="num">-156%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$0.60</td><td class="num">-95%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$-13.27</td><td class="num">-210%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$-5.62</td><td class="num">-147%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$2.02</td><td class="num">-83%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $86.05B, FCF $860.50M (PV $782.28M)
- Year 2: revenue $89.03B, FCF $890.28M (PV $735.77M)
- Year 3: revenue $92.11B, FCF $921.08M (PV $692.02M)
- Year 4: revenue $95.30B, FCF $952.95M (PV $650.88M)
- Year 5: revenue $98.59B, FCF $985.93M (PV $612.18M)
- Terminal value $13.47B (PV $8.37B)

## Valuation — EV/EBITDA scenarios [S2]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $12.01
- Net debt used: $15.10B
- Operating metric: EBITDA

**Valuation Model Anomaly Warning (bear):** implied equity is negative after net debt — typically a debt overhang vs the chosen operating metric. Treat the share price as a stress illustration, not a target.

**Valuation Model Anomaly Warning (bear):** implied downside -168% is extreme — check metric quality and leverage.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$2.38B</td><td class="num">4.7x</td><td class="num">$11.14B</td><td class="num">-$3.96B</td><td class="num">$-8.15</td></tr>
<tr><td>base</td><td class="num">$3.40B</td><td class="num">6.2x</td><td class="num">$21.22B</td><td class="num">$6.12B</td><td class="num">$12.62</td></tr>
<tr><td>bull</td><td class="num">$4.08B</td><td class="num">7.8x</td><td class="num">$31.83B</td><td class="num">$16.73B</td><td class="num">$34.48</td></tr>
</tbody></table></div>

### Normalized sensitivity matrix

> Cross-check of metric ±15% vs multiple ±25% when the base path looks anomalous.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Metric case</th><th>Multiple case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>metric−15%</td><td>−25% multiple</td><td class="num">$-3.23</td><td class="num">-127%</td></tr>
<tr><td>metric−15%</td><td>base multiple</td><td class="num">$6.06</td><td class="num">-50%</td></tr>
<tr><td>metric−15%</td><td>+25% multiple</td><td class="num">$15.35</td><td class="num">28%</td></tr>
<tr><td>base metric</td><td>−25% multiple</td><td class="num">$1.69</td><td class="num">-86%</td></tr>
<tr><td>base metric</td><td>base multiple</td><td class="num">$12.62</td><td class="num">5%</td></tr>
<tr><td>base metric</td><td>+25% multiple</td><td class="num">$23.55</td><td class="num">96%</td></tr>
<tr><td>metric+15%</td><td>−25% multiple</td><td class="num">$6.60</td><td class="num">-45%</td></tr>
<tr><td>metric+15%</td><td>base multiple</td><td class="num">$19.18</td><td class="num">60%</td></tr>
<tr><td>metric+15%</td><td>+25% multiple</td><td class="num">$31.75</td><td class="num">164%</td></tr>
</tbody></table></div>

### Assumption notes
- Base EBITDA seeded from latest reported/TTM figure (3,397,700,000).
- Base multiple seeded from current EV/EBITDA (6.2x).

## Scenario price ranges (headwinds & tailwinds) [S39]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $12.01
- Sparse Street mean target: $14.19
- Anchor multiple: 6.2x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $3.40B
- Probability-weighted midpoint: **$17.25** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Elevated leverage (ND/EBITDA)** — Net debt / EBITDA ≈ 4.4x — refinancing and equity duration risk _(source: fundamentals)_
- **Balance-sheet / refinancing pressure** — sector=Consumer Defensive industry=Grocery Stores revenue=83172500000.0 ebitda=3397700000.0 fcf=527300000.0 net_debt=15098300000.0 nd_ebitda=4.443682491096919 target=14.1875 rec=ho _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations - " reg _(source: item_1a)_
- **Margin / cost headwind** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations - " reg _(source: item_1a)_
- **Competitive / pricing pressure** — ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, oper _(source: item_1)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $527.30M (yield 9.0%) _(source: fundamentals)_
- **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations - " reg _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations - " reg _(source: item_1a)_
- **Growth / execution upside** — ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, oper _(source: item_7)_
- **Contract / backlog wins** — ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, oper _(source: item_7)_
- **Multiple re-rating / Street upgrades** — Albertsons Companies, Inc. (ACI) Stock Forecast, Price Targets and Analysts Predictions - TipRanks.com What is ACI’s upside potential, based on the analysts’ average price target?  _(source: web)_
- **Capital returns / FCF inflection** — Albertsons Companies (ACI) Stock Price & Overview Albertsons Companies (ACI) Stock Price & Overview Collapse Albertsons Companies, Inc. (ACI) NYSE: ACI · Real-Time Price · USD Full _(source: web_page)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.21 | 0.74x | 4.1x | $-11.89 | $-9.75 | $-7.62 | -181% |
| base | 0.45 | 1.04x | 6.2x | $11.18 | $14.37 | $17.55 | +20% |
| bull | 0.34 | 1.23x | 8.0x | $30.85 | $37.73 | $44.62 | +214% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $-11.89 – $-7.62 (mid $-9.75) · EBITDA $2.51B · multiple 4.1x
- Driver: **Elevated leverage (ND/EBITDA)** — Net debt / EBITDA ≈ 4.4x — refinancing and equity duration risk
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Defensive industry=Grocery Stores revenue=83172500000.0 ebitda=3397700000.0 fcf=527300000.0 net_debt=15098300000.0 nd_ebitda=4.443682491096919 t
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Margin / cost headwind** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Competitive / pricing pressure** — ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, s

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $11.18 – $17.55 (mid $14.37) · EBITDA $3.53B · multiple 6.2x
- Driver: **Positive free cash flow** — FCF $527.30M (yield 9.0%)
- Driver: **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Elevated leverage (ND/EBITDA)** — Net debt / EBITDA ≈ 4.4x — refinancing and equity duration risk
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Defensive industry=Grocery Stores revenue=83172500000.0 ebitda=3397700000.0 fcf=527300000.0 net_debt=15098300000.0 nd_ebitda=4.443682491096919 t

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $30.85 – $44.62 (mid $37.73) · EBITDA $4.18B · multiple 8.0x
- Driver: **Positive free cash flow** — FCF $527.30M (yield 9.0%)
- Driver: **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Growth / execution upside** — ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, s
- Driver: **Contract / backlog wins** — ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, s

### Method notes

- Item 1A risks weighted toward headwinds.
- Peer EV/EBITDA band 6.1x–6.1x (median 6.1x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S40]

**Ticker:** ACI
**Primary model:** `z_double_prime`
**Z-score:** **0.16** — Distress zone (Z'')

### Medium-term read (18–36 months)

Elevated medium-term bankruptcy risk under the non-manufacturer Altman model.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 3.36 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 0.16 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $26.77B |
| Total liabilities | $24.93B |
| Working capital | $-1.11B |
| Current assets | $6.72B |
| Current liabilities | $7.82B |
| Retained earnings | $1.38B |
| EBIT / operating income | $756.8M |
| Sales / revenue | $83.17B |
| Market value of equity | $5.83B |
| Book equity | $1.84B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | -0.041 |
| X2 | Retained earnings / Total assets | 0.051 |
| X3 | EBIT / Total assets | 0.028 |
| X4 | Market equity / Total liabilities | 0.234 |
| X4b | Book equity / Total liabilities (Z'') | 0.074 |
| X5 | Sales / Total assets | 3.107 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Consumer Defensive / Grocery Stores) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Peer & factor comps

- Sector / industry: Consumer Defensive / Grocery Stores
- Peers: —

| Ticker | Mkt cap | EV/EBITDA | ND/EBITDA | Beta | 1y | 5y | Vol |
|---|---:|---:|---:|---:|---:|---:|---:|
| ACI | $5.8B | 6.1x | 4.4x | 0.19 | -37.0% | -26.4% | 31.9% |

- No industry peer map match; comps limited to the subject ticker.

_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._

## Earnings, guidance & revision catalysts

- Next earnings (calendar): 2026-10-13

| Date | EPS est | EPS actual | Surprise | 1-day move |
|---|---:|---:|---:|---:|
| 2026-10-13 | 0.40 | — | — | — |
| 2026-07-23 | 0.54 | 0.42 | -0.12 | -2.1% |
| 2026-04-14 | 0.44 | 0.48 | 0.04 | 1.6% |
| 2026-01-07 | 0.68 | 0.72 | 0.04 | 3.4% |
| 2025-10-14 | 0.40 | 0.44 | 0.04 | -0.3% |
| 2025-07-15 | 0.54 | 0.55 | 0.01 | -2.3% |
| 2025-04-15 | 0.41 | 0.46 | 0.05 | 6.1% |
| 2025-01-08 | 0.64 | 0.71 | 0.07 | 0.4% |
| 2024-10-15 | 0.48 | 0.51 | 0.03 | -0.8% |
| 2024-07-23 | 0.68 | 0.66 | -0.02 | -0.1% |
| 2024-04-22 | 0.52 | 0.54 | 0.02 | 0.4% |
| 2024-01-09 | 0.66 | 0.79 | 0.13 | -0.2% |

_EPS surprise vs 1-day move Pearson r=0.371 (n=11, p≈0.231); treat as suggestive only._

_Guidance vs Street and adjusted EBITDA are often missing from free feeds; use web/SEC sections for narrative guidance._

## Recent SEC filings (10-Q / 8-K)

| Date | Form | Description |
|---|---|---|
| 2026-07-28 | 10-Q | [10-Q](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000046/aci-20260620.htm) |
| 2026-07-23 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000041/aci-20260723.htm) |
| 2026-07-23 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000040/aci-20260723.htm) |
| 2026-04-27 | 10-K | [10-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000032/aci-20260228.htm) |
| 2026-04-14 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000028/aci-20260414.htm) |
| 2026-02-27 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000023/aci-20260225.htm) |
| 2026-02-02 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000019/aci-20260202.htm) |
| 2026-01-22 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000015/aci-20260122.htm) |
| 2026-01-07 | 10-Q | [10-Q](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000010/aci-20251129.htm) |
| 2026-01-07 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697226000007/aci-20260107.htm) |
| 2025-11-14 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697225000108/aci-20251112.htm) |
| 2025-11-10 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/1646972/000164697225000098/aci-20251110.htm) |

_Headlines/meta only — documents not fully parsed in this pass._

## Key driver analysis (quarterly)

Pearson / Spearman correlations of quarterly stock returns with fundamentals.

| Driver | Pearson r | p | n | Spearman ρ | p |
|---|---:|---:|---:|---:|---:|
| Revenue growth (YoY) | — | — | — | — | — |
| Free cash flow | — | — | — | — | — |
| FCF margin | — | — | — | — | — |
| Operating cash flow | — | — | — | — | — |
| Long-term debt level | — | — | — | — | — |
| EBITDA | — | — | — | — | — |
| Capex (abs) | — | — | — | — | — |

- Correlations describe association, not causation.
- Small samples (especially regime splits) are directional only.
- Regime split at 2023-12-31 (sample midpoint); directional only.
- Insufficient quarterly overlap for driver correlations.

## Executive summary

Albertsons Companies, Inc. (ACI) trades near $12.01 with market cap $5.83B and EV $21.22B. Net debt is $15.10B (ND/EBITDA 4.44x). Latest revenue $83.17B, EBITDA $3.40B, FCF $527.30M; operating margin 0.9%.

**Goal focus:** Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers.

- **Moat / value prop:** Infer only from Item 1 Business below; do not invent switching costs or network effects.
- **Bull:** cash generation and strategic optionality re-rate equity as leverage falls and growth/mix improves.
- **Bear:** leverage and execution risk dominate; FCF fails to cover refinancing / reinvestment; equity stays debt-constrained.
- **12–18m focus:** balance-sheet trajectory, FCF vs leverage, and whether sparse street targets already price execution risk.

EV/EBITDA implied prices — bear $-8.15 / base $12.62 / bull $34.48.

## Company setup & business model

**Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, operations, network

- Retail Operations  Albertsons is one of the largest food and drug retailers in the United States, with both strong local presence and national scale.
- We operate 22 well known banners including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets andBalducci's Food Lovers Market, with approximately 280,000  talented and dedicated employees.
- Our stores operate in premier locations and have leading market share within attractive and growing geographies.
- Our portfolio of well-located, full-service stores provides the foundation of our omnichannel platform, and we have continued to enhance our capabilities, including automated self-checkout options, to meet customer demand for convenience and flexibility.
- We offer delivery services in more than 2,200 of our stores and our Drive Up & Go curbside pickup service is offered in more than  2,100 stores.
- In our delivery service, we engage customers on the platform of their choice, providing customers the ability to place delivery orders from our platform as well as delivery orders placed through our third-party partners.
- Our eCommerce capabilities are integrated with our store network, supporting store‑based fulfillment and allowing customers to engage with our banners seamlessly across digital and in‑store channels.
- Through our loyalty programs and digital platforms, we collect customer transaction and engagement data that supports personalized offers, targeted marketing and enhanced customer experiences across both digital and in-store channels.
- These capabilities also support improved marketing efficiency and inform merchandising, pricing and promotional decisions across our operations.
- Our business strategy is centered around driving customer growth and engagement through digital connection, enhancing the customer value proposition, modernizing capabilities through technology and driving productivity.
- We seek to tailor our offerings to local demographics and preferences of the markets in which we operate.
- OurLocally Great, Nationally Strong operating structure empowers decision making at the local level, which we believe better serves our customers and communities, while also  providing the technology platforms, systems, analytics and buying power afforded by an organization with national scale.
- Improvements in productivity, combined with data-enabled insights and automation, support reinvestment in customer value, digital capabilities and store operations across the business.
- Segments  We are engaged in the operation of food and drug retail stores that offer grocery products, general merchandise, health and beauty care products, pharmacy, fuel and other items and services in our stores or through digital channels.
- Our operating segments and reporting units are made up of our operating divisions, which are reported in one  reportable segment.
- Across all operating segments, we operate primarily one store format.
- Each division offers, through its stores and digital channels, the same general mix of products with similar pricing to similar categories of customers, has similar distribution  methods, operates in similar regulatory environments and purchases merchandise from similar or the same vendors.
- Products  We offer grocery products, general merchandise, health and beauty care products, pharmacy, vaccines, fuel and other items and services through our stores and digital channels, including delivery and curbside pickup.
- Merchandising and Manufacturing  Our Own Brands portfolio provides high-quality products to our customers at an attractive price point, offering more than 14,000 unique items.
- Our Own Brands products resonate well with our customers, as evidenced by Own Brands retail sales of $16.9 billion in fiscal 2025.
- As measured by units for fiscal 2025, 9.9% of our Own Brands products were manufactured in Company-owned facilities, and the remainder was purchased from third parties.
- As of February 28, 2026, we operated 19 food production plants.
- We own numerous registered trademarks and service marks and seek to obtain and preserve intellectual property protection of our marks and to ensure that any third-party uses are properly licensed.
- Marketing and Advertising  Our marketing efforts involve collaboration between our national marketing and merchandising team and local divisions and stores.
- Our corporate teams support divisions by providing strategic guidance in order to drive key areas of our business, including pharmacy, general merchandise and our  Own Brands.
- Our local marketing teams set brand strategy and communicate brand messages through our integrated digital and physical marketing and advertising channels.
- We devote significant resources to differentiating our banners in the local markets where we operate and invest in loyalty programs to drive traffic through our omnichannel approach.
- We also strive to achieve and maintain favorable recognition of our Own Brands offerings by marketing them to consumers and enhancing value for consumers, relative to the cost of  branded products.

_Source: latest 10-K Item 1 (Business), summarized locally._

## Quality of earnings

- Revenue: $83.17B; Rev YoY 3.5%; Rev CAGR 2.3%. Organic vs inorganic / customer concentration: not quantified in free-data pack — check Item 1 / MD&A.
- Margins: operating 0.9%; FCF $527.30M (FCF YoY -29.6%, FCF CAGR -9.0%); FCF yield 9.0%; ROIC 4.5%.
- Net income vs FCF (newest first):
  - 2026-02-28: NI $217.40M vs FCF $527.30M
  - 2025-02-28: NI $958.60M vs FCF $749.40M
  - 2024-02-29: NI $1.30B vs FCF $628.20M
  - 2023-02-28: NI $1.51B vs FCF $700.00M
- Latest FCF − NI = $309.90M. Persistent FCF >> NI can reflect non-cash charges / WC; FCF << NI warrants working-capital or capitalization scrutiny in filings.
- Aggressive revenue recognition / capitalized costs: not evidenced in structured data — mark unknown unless MD&A / notes flag it.

## Financial health

- Capital structure: total debt $15.30B, cash $198.60M, net debt $15.10B, ND/EBITDA 4.44x, D/E 8.330737392440911, book equity $1.84B.
- Liquidity / WC: working capital -$1.11B, current ratio 0.8583461145194274; total assets $26.77B, total liabilities $24.93B.
- Interest coverage (EBIT / interest): interest expense not systematically in free pack — mark unavailable.
- Altman Z: 0.16356153928790162 (distress; model=z_double_prime). Elevated medium-term bankruptcy risk under the non-manufacturer Altman model.

## Valuation assumptions

- DCF framing: spot $12.01, base revenue $83.17B, shares 485325683.0, net debt $15.10B.
- DCF bear: revenue growth -3.5%, FCF margin 0.5%, WACC 12.0%, terminal g 1.5% → share $-24.39.
- DCF base: revenue growth 3.5%, FCF margin 1.0%, WACC 10.0%, terminal g 2.5% → share $-6.71.
- DCF bull: revenue growth 10.5%, FCF margin 4.0%, WACC 9.0%, terminal g 3.0% → share $130.34.
- EV/EBITDA bear: EBITDA $2.38B × 4.684461851252317 → equity -$3.96B, share $-8.15.
- EV/EBITDA base: EBITDA $3.40B × 6.24594913500309 → equity $6.12B, share $12.62.
- EV/EBITDA bull: EBITDA $4.08B × 7.807436418753863 → equity $16.73B, share $34.48.
- Peer multiples (heuristic set n/a): ACI EV/EBITDA=6.0666823618918375.
- P/E and P/S vs history: often sparse in free data — do not invent multiples.

## Variant perception

- **Consensus frame (sparse):** recommendation=hold, mean target=14.1875.
- **Bear:** leverage and execution risk dominate; cash generation fails to cover refinancing / reinvestment; equity remains constrained by net debt.
- **Bull:** cash-flow and strategic optionality re-rate the equity as leverage falls and growth/mix improves.
- **Middle:** returns may track free-cash-flow more than headline revenue — verify with driver analysis tab.

## Catalysts & monitoring

- Next earnings window (calendar): 2026-10-13
- Peer tape to watch: n/a
- Monitor: FCF vs net debt, leverage (ND/EBITDA), refinancing headlines, material 8-K strategy updates, and margin / WC trends next print.
- Recent filing: 10-Q on 2026-07-28 — 10-Q
- Recent filing: 8-K on 2026-07-23 — 8-K
- Recent filing: 8-K on 2026-07-23 — 8-K
- Recent filing: 10-K on 2026-04-27 — 10-K
- Recent filing: 8-K on 2026-04-14 — 8-K

## Falsification triggers

- Leverage (net debt/EBITDA) re-rises sustainably above prior repaired levels without offsetting EBITDA growth.
- Underlying FCF (ex one-times, when identifiable) trends below levels needed to service debt and fund required capex.
- Strategic thesis KPIs (from filings/web) stall for consecutive reporting periods.
- Distressed refinancing, covenant stress, or major customer/contract loss headlines.
- Structural / regulatory / macro downside only when evidenced in Item 1A or web — do not invent.

## Source quality & limitations

- Quantitative data from yfinance (statements, prices, sparse targets); qualitative from SEC + public web.
- Consensus revenue/EBITDA estimates and adjusted metrics are often unavailable — do not treat missing fields as zero.
- Peer sets are heuristic by sector/industry keyword maps.
- This is a local research draft only — not investment advice and not a rating.

## Early proxy tracker

| Proxy | Why it matters | Current signal | Source |
| --- | --- | --- | --- |
| Guidance / outlook | Forward cash/earnings path | Albertsons Companies (ACI) Stock Forecast & Price Targets Stock forecasts and analyst price target predictions for Albertsons Companies, Inc. (ACI) stock, with detailed revenue and | Albertsons Companies (ACI) Stock Forecast & Price Targets |
| Margin / EBITDA | Mix and operating leverage | Albertsons Companies (NYSE:ACI) - Stock Analysis - Simply Wall St 1 week ago - Analysts have reduced their average price target on Albertsons Companies by $1 to $19. This reflects | Albertsons Companies (NYSE:ACI) - Stock Analysis - Simply Wall St |
| Contract / backlog | Demand durability | Albertsons Companies, Inc. - Investors Corporate Overview As one of the largest food and drug retailers in the United States, Albertsons Companies operates stores to be locally gre | Albertsons Companies, Inc. - Investors |
| Leverage / refinancing | Balance-sheet repair | Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 / FinancialContent April 14, 2026 - 10-Year Context: Compared to the broader S&P 500, | Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 / FinancialContent |

_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._

## Catalyst calendar

| Window | Catalyst | Notes |
|---|---|---|
| 2026-10-13 | Earnings | Next report date from yfinance calendar |
| 2026-07-28 | 10-Q | 10-Q |
| 2026-07-23 | 8-K | 8-K |
| 2026-07-23 | 8-K | 8-K |
| 2026-04-27 | 10-K | 10-K |
| 2026-04-14 | 8-K | 8-K |
| 2026-02-27 | 8-K | 8-K |
| 2026-02-02 | 8-K | 8-K |
| 2026-01-22 | 8-K | 8-K |
| 2026-01-07 | 10-Q | 10-Q |
| 2026-01-07 | 8-K | 8-K |
| 2025-11-14 | 8-K | 8-K |
| 2025-11-10 | 8-K | 8-K |
| Jul 29, 2026 | Web event | Albertsons Companies (ACI) — MCH Advisory Research |
| April 14, 2026 | Web event | Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 | FinancialContent |
| April 14, 2026 | Web event | FinancialContent - Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 |
| October 23, 2025 | Web event | Albertsons Companies, Inc. (ACI): A Bull Case Theory - Insider Monkey |
| Jul 23, 2026 | Web event | Albertsons® Companies, Inc. Reports First Quarter Fiscal 2026 ... |

## Web research — web_analysts

- Queries: Albertsons Companies, Inc. (ACI) stock analyst price target OR consensus, Albertsons Companies, Inc. (ACI) stock rating OR upgrade OR downgrade OR wall street, Albertsons Companies, Inc. (ACI) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers analyst view, Albertsons Companies, Inc. (ACI) guidance OR investor day OR catalyst
- Unique hits: 19
- Pages fetched: 2/3

### Web synthesis — web_analysts (rule-based fallback — LLM unavailable)
**Keyword hits:** guidance, revenue, margin, supply chain, customer, product, service, market

- This reflects updated views on sector conditions and company specific drivers, while core model assumptions such as fair value and profit margin remain ...
- | MarketBeat · via Yahoo Finance | https://finance.yahoo.com/markets/stocks/articles/albertsons-best-buy-grocery-aisle-114000781.html Key Points Albertsons' stock is deeply undervalued due to a lingering market disconnect tied to its failed merger.
- [HIT] Analysts Offer Insights on Consumer Goods Companies: Colgate-Palmolive (CL) and Albertsons Companies (ACI) | The Globe and Mail | https://www.theglobeandmail.com/investing/markets/stocks/ACI/pressreleases/3661608/analysts-offer-insights-on-consumer-goods-companies-colgate-palmolive-cl-and-albertsons-companies-aci/ Detailed price information for Albertsons Companies Inc Cl A (ACI-N) from The Globe and Mail including charting and trades.
- [HIT] Analysts Offer Insights on Consumer Goods Companies: Albertsons Companies (ACI) and PepsiCo (PEP) | The Globe and Mail | https://www.theglobeandmail.com/investing/markets/stocks/ACI/pressreleases/3232040/analysts-offer-insights-on-consumer-goods-companies-albertsons-companies-aci-and-pepsico-pep/ Detailed price information for Albertsons Companies Inc Cl A (ACI-N) from The Globe and Mail including charting and trades.
- It is anticipated that revenues will amount to $20.49 billion ...
- | MarketWatch | www.marketwatch.com | https://www.marketwatch.com/investing/stock/aci ACI | Complete Albertsons Cos.
- Its food and drug retail stores offer grocery products, general merchandise, health and beauty care products, pharmacy, fuel, and other items and services.
- [HIT] Albertsons Companies (ACI) Stock Forecast and Price Target 2026 | www.marketbeat.com | https://www.marketbeat.com/stocks/NYSE/ACI/forecast/ Albertsons Companies - Analysts' Recommendations and Stock Price Forecast (2026).MarketBeat calculates consensus analyst ratings for stocks using the most recent rating from each Wall Street analyst that has rated a stock within the last twelve months.

### Sources found
- [Albertsons Companies (ACI) Stock Forecast & Price Targets](https://stockanalysis.com/stocks/aci/forecast/)
  - Albertsons Companies, Inc. (ACI) ... According to 19 analysts polled by S&P Global, Albertsons Companies stock has a consensus rating of "Buy" and an average…
- [Albertsons Companies, Inc. (ACI) Stock Forecast, Price Targets and Analysts Predictions - TipRanks.com](https://www.tipranks.com/stocks/aci/forecast)
  - What is ACI’s upside potential, based on the analysts’ average price target? Albertsons Companies, Inc. has 26.84% upside potential, based on the analysts’ a…
- [Albertsons Companies (ACI) Stock Price & Overview](https://stockanalysis.com/stocks/aci/)
  - Earnings were $217.40 million, a decrease of -77.32%. ... According to 19 analysts, the average rating for ACI stock is "Hold." The 12-month stock price targ…
- [Albertsons Companies (NYSE:ACI) - Stock Analysis - Simply Wall St](https://simplywall.st/stocks/us/consumer-retailing/nyse-aci/albertsons-companies)
  - 1 week ago - Analysts have reduced their average price target on Albertsons Companies by $1 to $19. This reflects updated views on sector conditions and comp…
- [Albertsons—Is It the Best Buy in the Grocery Aisle?](https://finance.yahoo.com/markets/stocks/articles/albertsons-best-buy-grocery-aisle-114000781.html)
  - Key Points Albertsons' stock is deeply undervalued due to a lingering market disconnect tied to its failed merger. Cash flow enables robust capital...
- [Analysts Offer Insights on Consumer Goods Companies: Colgate-Palmolive (CL) and Albertsons Companies (ACI)](https://www.theglobeandmail.com/investing/markets/stocks/ACI/pressreleases/3661608/analysts-offer-insights-on-consumer-goods-companies-colgate-palmolive-cl-and-albertsons-companies-aci/)
  - Detailed price information for Albertsons Companies Inc Cl A (ACI-N) from The Globe and Mail including charting and trades.
- [Analysts Offer Insights on Consumer Goods Companies: Albertsons Companies (ACI) and PepsiCo (PEP)](https://www.theglobeandmail.com/investing/markets/stocks/ACI/pressreleases/3232040/analysts-offer-insights-on-consumer-goods-companies-albertsons-companies-aci-and-pepsico-pep/)
  - Detailed price information for Albertsons Companies Inc Cl A (ACI-N) from The Globe and Mail including charting and trades.
- [Unlocking Q4 potential of Albertsons Companies (ACI): Exploring Wall Street estimates for key metrics](https://www.msn.com/en-us/money/other/unlocking-q4-potential-of-albertsons-companies-aci-exploring-wall-street-estimates-for-key-metrics/ar-AA20wfy7)
  - Wall Street analysts forecast that Albertsons Companies, Inc. (ACI) will report quarterly earnings of $0.43 per share in its upcoming release, pointing to a …
- [Albertsons Companies, Inc. (ACI) Stock Price... - Yahoo Finance](https://finance.yahoo.com/quote/ACI/)
  - Find the latest Albertsons Companies, Inc. (ACI) stock quote, history, news and other vital information to help you with your stock trading and investing.Int…
- [ACI Stock Price | Albertsons Cos. Inc. Stock Quote... | MarketWatch](https://www.marketwatch.com/investing/stock/aci)
  - ACI | Complete Albertsons Cos. Inc. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.Rivian upgraded, Ch…
- [Albertsons Companies Stock Price Today (NYSE: ACI) Quote...](https://www.wallstreetzen.com/stocks/us/nyse/aci)
  - ACI Overview. Albertsons Companies, Inc., through its subsidiaries, operates as a food and drug retailer in the United States. Its food and drug retail store…
- [Albertsons Companies (ACI) Stock Forecast and Price Target 2026](https://www.marketbeat.com/stocks/NYSE/ACI/forecast/)
  - Albertsons Companies - Analysts' Recommendations and Stock Price Forecast (2026).MarketBeat calculates consensus analyst ratings for stocks using the most re…

### Search warnings
- news:Albertsons Companies, Inc. (ACI) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:Albertsons Companies, Inc. (ACI) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers analyst view: No results found.
- news:Albertsons Companies, Inc. (ACI) guidance OR investor day OR catalyst: No results found.

## Web research — web_drivers

- Queries: Albertsons Companies, Inc. (ACI) Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers, Albertsons Companies, Inc. (ACI) outlook OR catalyst OR commodity OR demand drivers, Albertsons Companies, Inc. (ACI) sector drivers OR market demand OR competitive position, Albertsons Companies, Inc. (ACI) backlog OR contract OR refinancing OR leverage
- Unique hits: 14
- Pages fetched: 3/3

### Web synthesis — web_drivers (rule-based fallback — LLM unavailable)
**Keyword hits:** uncertainty, litigation, revenue, margin, customer, service, market, operations, network

- (NYSE: ACI) in 2026 | FinancialContent | www.financialcontent.com | https://www.financialcontent.com/article/finterra-2026-4-14-consolidation-and-continuity-a-deep-dive-into-albertsons-companies-inc-nyse-aci-in-2026 April 14, 2026 - 10-Year Context: Compared to the broader S&P 500, ACI has underperformed, hampered by high debt levels early in its public life and the uncertainty of its long-term ownership structure.
- For the fiscal year ended February 28, 2026, Albertsons reported revenue of $83.2 billion, a steady increase from the $79.2 billion seen in FY 2024.
- (NYSE: ACI) in 2026 | markets.financialcontent.com | https://markets.financialcontent.com/stocks/article/finterra-2026-4-14-consolidation-and-continuity-a-deep-dive-into-albertsons-companies-inc-nyse-aci-in-2026 April 14, 2026 - 10-Year Context: Compared to the broader S&P 500, ACI has underperformed, hampered by high debt levels early in its public life and the uncertainty of its long-term ownership structure.
- For the fiscal year ended February 28, 2026, Albertsons reported revenue of $83.2 billion, a steady increase from the $79.2 billion seen in FY 2024.
- [HIT] Albertsons Companies Inc (ACI) Institutional Confidence — TradingKey | www.tradingkey.com | https://www.tradingkey.com/markets/stocks/aci/sentiment 4 days ago - Understand how institutional investors are positioned in Albertsons Companies Inc (ACI).
- TradingKey tracks institutional ownership, hedge fund position changes, large-order flows, and insider activity to help reveal market confidence behind ...
- [HIT] Albertsons cuts 2026 outlook and launches restructuring plan | idahobusinessreview.com | https://idahobusinessreview.com/2026/07/23/albertsons-cuts-outlook-launches-restructuring-boise/ Albertsons cuts its 2026 financial outlook and announces a restructuring plan to address slowing grocery sales and improve operations in Boise.
- (ACI) stock, with detailed revenue and earnings estimates.

### Sources found
- [Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 | FinancialContent](https://www.financialcontent.com/article/finterra-2026-4-14-consolidation-and-continuity-a-deep-dive-into-albertsons-companies-inc-nyse-aci-in-2026)
  - April 14, 2026 - 10-Year Context: Compared to the broader S&P 500, ACI has underperformed, hampered by high debt levels early in its public life and the unce…
- [FinancialContent - Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026](https://markets.financialcontent.com/stocks/article/finterra-2026-4-14-consolidation-and-continuity-a-deep-dive-into-albertsons-companies-inc-nyse-aci-in-2026)
  - April 14, 2026 - 10-Year Context: Compared to the broader S&P 500, ACI has underperformed, hampered by high debt levels early in its public life and the unce…
- [Albertsons Companies Inc (ACI) Institutional Confidence — TradingKey](https://www.tradingkey.com/markets/stocks/aci/sentiment)
  - 4 days ago - Understand how institutional investors are positioned in Albertsons Companies Inc (ACI). TradingKey tracks institutional ownership, hedge fund p…
- [Albertsons Companies, Inc. (ACI): A Bull Case Theory - Insider Monkey](https://www.insidermonkey.com/blog/albertsons-companies-inc-aci-a-bull-case-theory-1622294/)
  - October 23, 2025 - The company’s stock price has depreciated approximately by 5.06% since our coverage. The thesis still stands as Target’s strategic investm…
- [Albertsons Companies, Inc. (ACI) Q4 2025 Earnings Call Transcript](https://seekingalpha.com/article/4890581-albertsons-companies-inc-aci-q4-2025-earnings-call-transcript)
  - Welcome to the Albertsons Companies' Fourth Quarter and Full Year 2025 Earnings Conference Call, and thank you for standing by. [Operator Instructions] This …
- [Albertsons cuts 2026 outlook and launches restructuring plan](https://idahobusinessreview.com/2026/07/23/albertsons-cuts-outlook-launches-restructuring-boise/)
  - Albertsons cuts its 2026 financial outlook and announces a restructuring plan to address slowing grocery sales and improve operations in Boise.
- [Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History ...](https://finance.yahoo.com/quote/ACI/)
  - Find the latest Albertsons Companies, Inc. (ACI) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Albertsons Companies (ACI) Stock Price & Overview](https://stockanalysis.com/stocks/aci/)
  - A detailed overview of Albertsons Companies, Inc. (ACI) stock, including real-time price, chart, key statistics, news, and more.
- [Albertsons Companies (ACI) Stock Forecast & Price Targets](https://stockanalysis.com/stocks/aci/forecast/)
  - Stock forecasts and analyst price target predictions for Albertsons Companies, Inc. (ACI) stock, with detailed revenue and earnings estimates.
- [Albertsons® Companies, Inc. Reports First Quarter Fiscal 2026 ...](https://www.albertsonscompanies.com/newsroom/press-releases/news-details/2026/Albertsons-Companies-Inc--Reports-First-Quarter-Fiscal-2026-Results/default.aspx)
  - Jul 23, 2026 ... Announces ACI Edge to Accelerate Execution and Enhance Performance U pdates Fiscal 2026 Outlook Albertsons® Companies, Inc. (NYSE: ACI) (the…
- [Albertsons Companies (ACI) Stock Price, News & Analysis](https://www.stocktitan.net/overview/ACI/)
  - Albertsons Companies, Inc. (NYSE: ACI) is a U.S. food and drug retailer operating supermarket banners, pharmacies, fuel centers and distribution facilities.
- [Albertsons - Wikipedia](https://en.wikipedia.org/wiki/Albertsons)
  - American supermarket company. Albertsons Companies, Inc. Formerly. Albertson's Inc. (until 2006 sale to Supervalu, Cerberus).

### Search warnings
- news:Albertsons Companies, Inc. (ACI) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Albertsons Companies, Inc. (ACI) sector drivers OR market demand OR competitive position: No results found.
- news:Albertsons Companies, Inc. (ACI) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S27]
- Filing: 10-K dated 2026-04-27 for —
- Accession: 0001646972-26-000032
- Local extraction: succeeded (Item 1: 20,216 chars; Item 1A: 10,891 chars; Item 7: 50,000 chars)

## SEC Qualitative Deep Dive

_Item 1 Business summary mode: rule_based (see Company setup)._

### Item 1A — Risk Factors (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations

- " regarding the potential adverse impact on our results of operations due to the lack of, or reduced availability of, raw materials.
- Environmental  Our operations are subject to regulation under environmental laws, including those relating to waste management, air emissions and underground storage tanks.
- We work hard to maintain the highest standards of environmental stewardship (including procuring and offering sustainably sourced products).
- During fiscal 2025, we recycled approximately 765 million pounds of cardboard and more than 25 million pounds of plastic bags and film from our operations and completed over 500 energy efficiency projects.
- Human Capital  As one of the largest food and drug retailers in the U.S., serving 36.5 million customers per week, we recognize that our success and ability to delight our customers lies in the engagement of our associates.
- A significant number of our associates have long tenure and during fiscal 2025, more than 56,000 of our associates celebrated at least 15 years of service, and more than 43,000 associates celebrated over 20 years of service.
- The health and safety of our associates remains at the forefront of our business, and we remain committed to the prevention of injury and illness through strong health and safety management, employee empowerment and accountability, and strict compliance with health and safety regulations.
- Seasonality  Our business is generally not seasonal in nature, but a larger share of annual revenues may be generated in November and December due to the major holidays.

### Item 7 — MD&A (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, operations, subsidiary

- 's Discussion and Analysis of Financial Condition and Results of Operations  The following discussion and analysis of our financial condition and results of operations should be read in conjunction with our Consolidated Financial Statements and related notes found in "Part II - Item 8.
- Management's Discussion and Analysis of Financial Condition and Results of Operations" included in our Annual Report on Form 10-K for the fiscal year ended February 22, 2025 filed with the SEC  onApril 21, 2025, which provides comparisons of fiscal 2024 and fiscal 2023.
- This discussion contains forward-looking statements based upon current expectations that involve numerous risks and uncertainties.
- "Risk Factors."  Our last three fiscal years consisted of the 53 weeks ended February 28, 2026 ("fiscal 2025"), the 52 weeks ended February 22, 2025 ("fiscal 2024") and the 52 weeks ended February 24, 2024 ("fiscal 2023").
- In this Management's Discussion and Analysis of Financial Condition and Results of Operations of Albertsons Companies, Inc., the words "Albertsons," the "Company," "we," "us," "our" and "ours" refer to Albertsons Companies, Inc., together with its subsidiaries.
- We operate 22 well known banners including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets andBalducci's Food Lovers Market, with approximately 280,000 talented and dedicated employees, as of February 28, 2026, who serve on  average 36.5 million customers each week.
- During fiscal 2025, we continued to execute on our business strategy, which is centered around driving customer growth and engagement through digital connection and loyalty, expanding our Media Collective, enhancing the customer value proposition, modernizing capabilities through technology and AI, and driving transformational productivity.
- This integrated ecosystem is intended to enhance our ability to innovate, improve marketing efficiency, and support revenue growth over time, while strengthening customer engagement and loyalty.

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** ACI fundamentals (yfinance)
  - Albertsons Companies, Inc.: price=12.01, rev=83172500000.0, fcf=527300000.0, shares=485325683.0, rev_cagr=0.023167314193306865, ROIC=0.044689834361805784, FCF yield=0.0904651856…
- **[S2]** ACI EV/EBITDA valuation (multiples)
  - Base implied price=12.617426999015834, multiple=6.24594913500309
- **[S3]** ACI DCF valuation (dcf)
  - Base share price=-6.714427520655341, bull=130.34039309153334, bear=-24.386151154132516
- **[S4]** ACI peer comps (peers)
  - Peers: ; rows=1
- **[S5]** ACI earnings history (earnings)
  - rows=12; next=2026-10-13
- **[S6]** Albertsons Companies (ACI) Stock Forecast & Price Targets (web) — https://stockanalysis.com/stocks/aci/forecast/
  - Albertsons Companies, Inc. (ACI) ... According to 19 analysts polled by S&P Global, Albertsons Companies stock has a consensus rating of "Buy" and an average price target of $20…
- **[S7]** Albertsons Companies, Inc. (ACI) Stock Forecast, Price Targets and Analysts Predictions - TipRanks.com (web) — https://www.tipranks.com/stocks/aci/forecast
  - What is ACI’s upside potential, based on the analysts’ average price target? Albertsons Companies, Inc. has 26.84% upside potential, based on the analysts’ average price target.…
- **[S8]** Albertsons Companies (ACI) Stock Price & Overview (web) — https://stockanalysis.com/stocks/aci/
  - Earnings were $217.40 million, a decrease of -77.32%. ... According to 19 analysts, the average rating for ACI stock is "Hold." The 12-month stock price target is $14.5, which i…
- **[S9]** Albertsons Companies (NYSE:ACI) - Stock Analysis - Simply Wall St (web) — https://simplywall.st/stocks/us/consumer-retailing/nyse-aci/albertsons-companies
  - 1 week ago - Analysts have reduced their average price target on Albertsons Companies by $1 to $19. This reflects updated views on sector conditions and company specific drivers…
- **[S10]** Albertsons—Is It the Best Buy in the Grocery Aisle? (web) — https://finance.yahoo.com/markets/stocks/articles/albertsons-best-buy-grocery-aisle-114000781.html
  - Key Points Albertsons' stock is deeply undervalued due to a lingering market disconnect tied to its failed merger. Cash flow enables robust capital...
- **[S11]** Analysts Offer Insights on Consumer Goods Companies: Colgate-Palmolive (CL) and Albertsons Companies (ACI) (web) — https://www.theglobeandmail.com/investing/markets/stocks/ACI/pressreleases/3661608/analysts-offer-insights-on-consumer-goods-companies-colgate-palmolive-cl-and-albertsons-companies-aci/
  - Detailed price information for Albertsons Companies Inc Cl A (ACI-N) from The Globe and Mail including charting and trades.
- **[S12]** Analysts Offer Insights on Consumer Goods Companies: Albertsons Companies (ACI) and PepsiCo (PEP) (web) — https://www.theglobeandmail.com/investing/markets/stocks/ACI/pressreleases/3232040/analysts-offer-insights-on-consumer-goods-companies-albertsons-companies-aci-and-pepsico-pep/
  - Detailed price information for Albertsons Companies Inc Cl A (ACI-N) from The Globe and Mail including charting and trades.
- **[S13]** Unlocking Q4 potential of Albertsons Companies (ACI): Exploring Wall Street estimates for key metrics (web) — https://www.msn.com/en-us/money/other/unlocking-q4-potential-of-albertsons-companies-aci-exploring-wall-street-estimates-for-key-metrics/ar-AA20wfy7
  - Wall Street analysts forecast that Albertsons Companies, Inc. (ACI) will report quarterly earnings of $0.43 per share in its upcoming release, pointing to a year-over-year decli…
- **[S14]** Albertsons Companies (ACI) Stock Forecast & Price Targets (web_page) — https://stockanalysis.com/stocks/aci/forecast/
  - Albertsons Companies (ACI) Stock Forecast & Price Targets Collapse Albertsons Companies, Inc. (ACI) NYSE: ACI · Real-Time Price · USD Full Chart Watchlist Alerts Compare 12.01 -…
- **[S15]** Albertsons Companies (ACI) Stock Price & Overview (web_page) — https://stockanalysis.com/stocks/aci/
  - Albertsons Companies (ACI) Stock Price & Overview Collapse Albertsons Companies, Inc. (ACI) NYSE: ACI · Real-Time Price · USD Full Chart Watchlist Alerts Compare 12.01 -0.07 (-0…
- **[S16]** Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 | FinancialContent (web) — https://www.financialcontent.com/article/finterra-2026-4-14-consolidation-and-continuity-a-deep-dive-into-albertsons-companies-inc-nyse-aci-in-2026
  - April 14, 2026 - 10-Year Context: Compared to the broader S&P 500, ACI has underperformed, hampered by high debt levels early in its public life and the uncertainty of its long-…
- **[S17]** FinancialContent - Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 (web) — https://markets.financialcontent.com/stocks/article/finterra-2026-4-14-consolidation-and-continuity-a-deep-dive-into-albertsons-companies-inc-nyse-aci-in-2026
  - April 14, 2026 - 10-Year Context: Compared to the broader S&P 500, ACI has underperformed, hampered by high debt levels early in its public life and the uncertainty of its long-…
- **[S18]** Albertsons Companies Inc (ACI) Institutional Confidence — TradingKey (web) — https://www.tradingkey.com/markets/stocks/aci/sentiment
  - 4 days ago - Understand how institutional investors are positioned in Albertsons Companies Inc (ACI). TradingKey tracks institutional ownership, hedge fund position changes, lar…
- **[S19]** Albertsons Companies, Inc. (ACI): A Bull Case Theory - Insider Monkey (web) — https://www.insidermonkey.com/blog/albertsons-companies-inc-aci-a-bull-case-theory-1622294/
  - October 23, 2025 - The company’s stock price has depreciated approximately by 5.06% since our coverage. The thesis still stands as Target’s strategic investments support long-te…
- **[S20]** Albertsons Companies, Inc. (ACI) Q4 2025 Earnings Call Transcript (web) — https://seekingalpha.com/article/4890581-albertsons-companies-inc-aci-q4-2025-earnings-call-transcript
  - Welcome to the Albertsons Companies' Fourth Quarter and Full Year 2025 Earnings Conference Call, and thank you for standing by. [Operator Instructions] This call is being record…
- **[S21]** Albertsons cuts 2026 outlook and launches restructuring plan (web) — https://idahobusinessreview.com/2026/07/23/albertsons-cuts-outlook-launches-restructuring-boise/
  - Albertsons cuts its 2026 financial outlook and announces a restructuring plan to address slowing grocery sales and improve operations in Boise.
- **[S22]** Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History ... (web) — https://finance.yahoo.com/quote/ACI/
  - Find the latest Albertsons Companies, Inc. (ACI) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S23]** Albertsons Companies (ACI) Stock Price & Overview (web) — https://stockanalysis.com/stocks/aci/
  - A detailed overview of Albertsons Companies, Inc. (ACI) stock, including real-time price, chart, key statistics, news, and more.
- **[S24]** Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 | FinancialContent (web_page) — https://www.financialcontent.com/article/finterra-2026-4-14-consolidation-and-continuity-a-deep-dive-into-albertsons-companies-inc-nyse-aci-in-2026
  - Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 | FinancialContent Looking for our Business Solutions? Click here: CloudQuote APIs …
- **[S25]** FinancialContent - Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 (web_page) — https://markets.financialcontent.com/stocks/article/finterra-2026-4-14-consolidation-and-continuity-a-deep-dive-into-albertsons-companies-inc-nyse-aci-in-2026
  - FinancialContent - Consolidation and Continuity: A Deep Dive into Albertsons Companies, Inc. (NYSE: ACI) in 2026 Recent Quotes View Full List My Watchlist Create Watchlist Indic…
- **[S26]** Albertsons Companies Inc (ACI) Shareholder Structure: Major Shareholders & Institutional Holdings — TradingKey (web_page) — https://www.tradingkey.com/markets/stocks/aci/sentiment
  - Albertsons Companies Inc (ACI) Shareholder Structure: Major Shareholders & Institutional Holdings — TradingKey Markets / Stocks / Food & Drug Retailing / Food & Drug Retailing /…
- **[S27]** ACI 10-K (sec)
  - Item 1 chars=20216, Item 1A chars=10891, Item 7 chars=50000, ok=True, source=edgartools
- **[S28]** ACI 10-Q 2026-07-28 (sec) — https://www.sec.gov/Archives/edgar/data/1646972/000164697226000046/aci-20260620.htm
  - 10-Q
- **[S29]** ACI 8-K 2026-07-23 (sec) — https://www.sec.gov/Archives/edgar/data/1646972/000164697226000041/aci-20260723.htm
  - 8-K
- **[S30]** ACI 8-K 2026-07-23 (sec) — https://www.sec.gov/Archives/edgar/data/1646972/000164697226000040/aci-20260723.htm
  - 8-K
- **[S31]** ACI 10-K 2026-04-27 (sec) — https://www.sec.gov/Archives/edgar/data/1646972/000164697226000032/aci-20260228.htm
  - 10-K
- **[S32]** ACI 8-K 2026-04-14 (sec) — https://www.sec.gov/Archives/edgar/data/1646972/000164697226000028/aci-20260414.htm
  - 8-K
- **[S33]** ACI 8-K 2026-02-27 (sec) — https://www.sec.gov/Archives/edgar/data/1646972/000164697226000023/aci-20260225.htm
  - 8-K
- **[S34]** ACI 8-K 2026-02-02 (sec) — https://www.sec.gov/Archives/edgar/data/1646972/000164697226000019/aci-20260202.htm
  - 8-K
- **[S35]** ACI 8-K 2026-01-22 (sec) — https://www.sec.gov/Archives/edgar/data/1646972/000164697226000015/aci-20260122.htm
  - 8-K
- **[S36]** Item 1 Business summary (nlp)
  - ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, o…
- **[S37]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations  - "…
- **[S38]** Item 7 summary (nlp)
  - ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, o…
- **[S39]** ACI scenario price ranges (scenarios)
  - ok=True; base mid=14.366509078894135; headwinds=5; tailwinds=7
- **[S40]** ACI Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=0.16356153928790162; zone=distress
- **[S41]** ACI driver analysis (drivers)
  - ok=False; drivers=7
- **[S42]** ACI memo sections (memo)
  - mode=rules; proxies=4

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Base-case model equity value is negative - treat intrinsic-value output as stress/distress, not a buy signal.
- Base-case implies deep downside vs spot (<-70%); confirm whether near-term FCF normalization is appropriate for this business.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Valuation (DCF + Street + drivers) (`valuation`)

# ACI — Planned Research Report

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
- Company: Albertsons Companies, Inc.
- Sector / industry: Consumer Defensive / Grocery Stores
- Price: 12.01
- 52-week range: $10.86 – $20.00
- Market cap: $5.83B
- Enterprise value: $21.22B
- Shares outstanding: 485.33M
- Beta: 0.188
- Book equity: $1.84B
- Revenue (latest): $83.17B
- EBITDA (latest): $3.40B
- Free cash flow (latest): $527.30M
- Operating income: $715.40M
- Operating margin: 0.9%
- EV / EBITDA: 6.2x
- ROIC: 4.5%
- FCF yield: 9.0%
- Debt / Equity: 8.330737392440911
- FCF / share: $1.09
- Revenue / share: $171.37

### Capital structure
- Cash: $198.60M
- Short-term debt: $485.10M
- Long-term debt: $8.05B
- Total debt: $15.30B
- Net debt: $15.10B
- Net debt / EBITDA: 4.4x
- Working capital: -$1.11B
- Total assets: $26.77B
- Total liabilities: $24.93B
- Retained earnings: $1.38B
- Current ratio: 0.9x

### Growth
- Revenue CAGR: 2.3%
- FCF CAGR: -9.0%
- Latest revenue YoY: 3.5%
- Latest FCF YoY: -29.6%

### Market expectations (yfinance, sparse)
- Mean target: $14.19
- Target range: $10.00 – $24.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | $83.17B | $2.37B | $1.84B | $527.30M | $3.40B | $8.05B | $198.60M | $7.85B | $217.40M |
| 2025 | $80.39B | $2.68B | $1.93B | $749.40M | $4.08B | $7.39B | $293.60M | $7.10B | $958.60M |
| 2024 | $79.24B | $2.66B | $2.03B | $628.20M | $4.53B | $7.39B | $188.70M | $7.20B | $1.30B |
| 2023 | $77.65B | $2.85B | $2.15B | $700.00M | $4.85B | $7.39B | $455.80M | $6.94B | $1.51B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/ACI_valuation_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/ACI_valuation_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/ACI_valuation_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/ACI_valuation_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/ACI_valuation_scenario_ranges.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $12.01
- Base revenue: $83.17B
- Shares: 485.33M
- Net debt (Debt−Cash): $15.10B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.5%</td><td class="num">0.5%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$11.84B</td><td class="num">$-24.39</td><td class="num">-303.0%</td></tr><tr><td>base</td><td class="num">3.5%</td><td class="num">1.0%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">-$3.26B</td><td class="num">$-6.71</td><td class="num">-155.9%</td></tr><tr><td>bull</td><td class="num">10.5%</td><td class="num">4.0%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$63.26B</td><td class="num">$130.34</td><td class="num">985.3%</td></tr></tbody></table></div>

**Valuation Model Anomaly Warning (base):** model equity value is negative after net debt (-3,258,684,122) — likely net-debt overhang vs unadjusted FCF path; showing $-6.71/sh as a stress illustration.

**Valuation Model Anomaly Warning (base):** implied downside -156% is extreme versus spot.

**Valuation Model Anomaly Warning (bull):** implied upside 985% exceeds 300%. Often driven by normalized FCF margins on currently depressed cash flow or aggressive growth — see sensitivity matrix.

**Valuation Model Anomaly Warning (bear):** model equity value is negative after net debt (-11,835,225,465) — likely net-debt overhang vs unadjusted FCF path; showing $-24.39/sh as a stress illustration.

**Valuation Model Anomaly Warning (bear):** implied downside -303% is extreme versus spot.

### Assumption notes
- Base revenue growth seeded from historical rate (3.5%).


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$-14.77</td><td class="num">-223%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$-7.77</td><td class="num">-165%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$-0.76</td><td class="num">-106%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$-14.03</td><td class="num">-217%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$-6.71</td><td class="num">-156%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$0.60</td><td class="num">-95%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$-13.27</td><td class="num">-210%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$-5.62</td><td class="num">-147%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$2.02</td><td class="num">-83%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $86.05B, FCF $860.50M (PV $782.28M)
- Year 2: revenue $89.03B, FCF $890.28M (PV $735.77M)
- Year 3: revenue $92.11B, FCF $921.08M (PV $692.02M)
- Year 4: revenue $95.30B, FCF $952.95M (PV $650.88M)
- Year 5: revenue $98.59B, FCF $985.93M (PV $612.18M)
- Terminal value $13.47B (PV $8.37B)

## Valuation — EV/EBITDA scenarios [S3]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $12.01
- Net debt used: $15.10B
- Operating metric: EBITDA

**Valuation Model Anomaly Warning (bear):** implied equity is negative after net debt — typically a debt overhang vs the chosen operating metric. Treat the share price as a stress illustration, not a target.

**Valuation Model Anomaly Warning (bear):** implied downside -168% is extreme — check metric quality and leverage.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$2.38B</td><td class="num">4.7x</td><td class="num">$11.14B</td><td class="num">-$3.96B</td><td class="num">$-8.15</td></tr>
<tr><td>base</td><td class="num">$3.40B</td><td class="num">6.2x</td><td class="num">$21.22B</td><td class="num">$6.12B</td><td class="num">$12.62</td></tr>
<tr><td>bull</td><td class="num">$4.08B</td><td class="num">7.8x</td><td class="num">$31.83B</td><td class="num">$16.73B</td><td class="num">$34.48</td></tr>
</tbody></table></div>

### Normalized sensitivity matrix

> Cross-check of metric ±15% vs multiple ±25% when the base path looks anomalous.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Metric case</th><th>Multiple case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>metric−15%</td><td>−25% multiple</td><td class="num">$-3.23</td><td class="num">-127%</td></tr>
<tr><td>metric−15%</td><td>base multiple</td><td class="num">$6.06</td><td class="num">-50%</td></tr>
<tr><td>metric−15%</td><td>+25% multiple</td><td class="num">$15.35</td><td class="num">28%</td></tr>
<tr><td>base metric</td><td>−25% multiple</td><td class="num">$1.69</td><td class="num">-86%</td></tr>
<tr><td>base metric</td><td>base multiple</td><td class="num">$12.62</td><td class="num">5%</td></tr>
<tr><td>base metric</td><td>+25% multiple</td><td class="num">$23.55</td><td class="num">96%</td></tr>
<tr><td>metric+15%</td><td>−25% multiple</td><td class="num">$6.60</td><td class="num">-45%</td></tr>
<tr><td>metric+15%</td><td>base multiple</td><td class="num">$19.18</td><td class="num">60%</td></tr>
<tr><td>metric+15%</td><td>+25% multiple</td><td class="num">$31.75</td><td class="num">164%</td></tr>
</tbody></table></div>

### Assumption notes
- Base EBITDA seeded from latest reported/TTM figure (3,397,700,000).
- Base multiple seeded from current EV/EBITDA (6.2x).

## Scenario price ranges (headwinds & tailwinds) [S30]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $12.01
- Sparse Street mean target: $14.19
- Anchor multiple: 6.2x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $3.40B
- Probability-weighted midpoint: **$17.25** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Elevated leverage (ND/EBITDA)** — Net debt / EBITDA ≈ 4.4x — refinancing and equity duration risk _(source: fundamentals)_
- **Balance-sheet / refinancing pressure** — sector=Consumer Defensive industry=Grocery Stores revenue=83172500000.0 ebitda=3397700000.0 fcf=527300000.0 net_debt=15098300000.0 nd_ebitda=4.443682491096919 target=14.1875 rec=ho _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations - " reg _(source: item_1a)_
- **Margin / cost headwind** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations - " reg _(source: item_1a)_
- **Competitive / pricing pressure** — ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, oper _(source: item_1)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $527.30M (yield 9.0%) _(source: fundamentals)_
- **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations - " reg _(source: item_1a)_
- **Product / pricing power** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations - " reg _(source: item_1a)_
- **Growth / execution upside** — ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, oper _(source: item_7)_
- **Contract / backlog wins** — ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, oper _(source: item_7)_
- **Multiple re-rating / Street upgrades** — ACI Stock Price | Albertsons Cos. Inc. Stock Quote... | MarketWatch ACI | Complete Albertsons Cos. Inc. stock news by MarketWatch. View real-time stock prices and stock quotes for  _(source: web)_
- **Capital returns / FCF inflection** — ACI Stock Price Quote | Morningstar See the latest Albertsons Companies Inc Class A stock price (ACI:XNYS), related news, valuation, dividends and more to help you make your invest _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.21 | 0.74x | 4.1x | $-11.89 | $-9.75 | $-7.62 | -181% |
| base | 0.45 | 1.04x | 6.2x | $11.18 | $14.37 | $17.55 | +20% |
| bull | 0.34 | 1.23x | 8.0x | $30.85 | $37.73 | $44.62 | +214% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $-11.89 – $-7.62 (mid $-9.75) · EBITDA $2.51B · multiple 4.1x
- Driver: **Elevated leverage (ND/EBITDA)** — Net debt / EBITDA ≈ 4.4x — refinancing and equity duration risk
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Defensive industry=Grocery Stores revenue=83172500000.0 ebitda=3397700000.0 fcf=527300000.0 net_debt=15098300000.0 nd_ebitda=4.443682491096919 t
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Margin / cost headwind** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Competitive / pricing pressure** — ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, s

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $11.18 – $17.55 (mid $14.37) · EBITDA $3.53B · multiple 6.2x
- Driver: **Positive free cash flow** — FCF $527.30M (yield 9.0%)
- Driver: **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Elevated leverage (ND/EBITDA)** — Net debt / EBITDA ≈ 4.4x — refinancing and equity duration risk
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Defensive industry=Grocery Stores revenue=83172500000.0 ebitda=3397700000.0 fcf=527300000.0 net_debt=15098300000.0 nd_ebitda=4.443682491096919 t

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $30.85 – $44.62 (mid $37.73) · EBITDA $4.18B · multiple 8.0x
- Driver: **Positive free cash flow** — FCF $527.30M (yield 9.0%)
- Driver: **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market
- Driver: **Growth / execution upside** — ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, s
- Driver: **Contract / backlog wins** — ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, s

### Method notes

- Item 1A risks weighted toward headwinds.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S31]

**Ticker:** ACI
**Primary model:** `z_double_prime`
**Z-score:** **0.16** — Distress zone (Z'')

### Medium-term read (18–36 months)

Elevated medium-term bankruptcy risk under the non-manufacturer Altman model.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 3.36 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 0.16 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $26.77B |
| Total liabilities | $24.93B |
| Working capital | $-1.11B |
| Current assets | $6.72B |
| Current liabilities | $7.82B |
| Retained earnings | $1.38B |
| EBIT / operating income | $756.8M |
| Sales / revenue | $83.17B |
| Market value of equity | $5.83B |
| Book equity | $1.84B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | -0.041 |
| X2 | Retained earnings / Total assets | 0.051 |
| X3 | EBIT / Total assets | 0.028 |
| X4 | Market equity / Total liabilities | 0.234 |
| X4b | Book equity / Total liabilities (Z'') | 0.074 |
| X5 | Sales / Total assets | 3.107 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Consumer Defensive / Grocery Stores) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Web research — web_analysts

- Queries: Albertsons Companies, Inc. (ACI) stock analyst price target OR consensus, Albertsons Companies, Inc. (ACI) stock rating OR upgrade OR downgrade OR wall street, Albertsons Companies, Inc. (ACI) Estimate intrinsic value under base / bull / bear scenarios analyst view
- Unique hits: 11
- Pages fetched: 3/3

### Web synthesis — web_analysts (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, revenue, margin, product, service, market

- [HIT] Albertsons Companies (ACI) Stock Forecast & Price Target | www.marketbeat.com | https://www.marketbeat.com/stocks/NYSE/ACI/forecast/ ACI's current price target is $15.31.
- Learn why top analysts are making this stock forecast for Albertsons Companies at MarketBeat.
- (ACI) stock, with detailed revenue and earnings estimates.
- | MarketWatch | www.marketwatch.com | https://www.marketwatch.com/investing/stock/aci ACI | Complete Albertsons Cos.
- Its food and drug retail stores offer grocery products, general merchandise, health and beauty care products, pharmacy, fuel, and other items and services.
- Compare how changes in revenue growth, operating margins, and wacc impact the final intrinsic value estimate and downside risk.
- Revenue, EPS, and margin forecasts FY+1 to FY+4 with Bear/Base/Bull price targets.
- Based on its market price of 11.85 USD and our intrinsic valuation, Albertsons Companies Inc (ACI) is overvalued by 94.4%.

### Sources found
- [Albertsons Companies (ACI) Stock Forecast & Price Target](https://www.marketbeat.com/stocks/NYSE/ACI/forecast/)
  - ACI's current price target is $15.31. Learn why top analysts are making this stock forecast for Albertsons Companies at MarketBeat.
- [Albertsons Companies (ACI) Stock Forecast & Price Targets](https://stockanalysis.com/stocks/aci/forecast/)
  - Stock forecasts and analyst price target predictions for Albertsons Companies, Inc. (ACI) stock, with detailed revenue and earnings estimates.
- [What is the current Price Target and Forecast for Albertsons Companies ...](https://www.zacks.com/stock/research/ACI/price-target-stock-forecast)
  - Price Target Based on short-term price targets offered by 16 analysts, the average price target for Albertsons Companies, Inc. comes to $14.50. The forecasts…
- [Albertsons Companies, Inc. (ACI) Stock Price, Quote, News & Analysis ...](https://seekingalpha.com/symbol/ACI)
  - A high-level overview of Albertsons Companies, Inc. (ACI) stock. View (ACI) real-time stock price, chart, news, analysis, analyst reviews and more.
- [Albertsons Companies, Inc. (ACI) Stock Price... - Yahoo Finance](https://finance.yahoo.com/quote/ACI/)
  - Find the latest Albertsons Companies, Inc. (ACI) stock quote, history, news and other vital information to help you with your stock trading and investing.Int…
- [ACI Stock Price | Albertsons Cos. Inc. Stock Quote... | MarketWatch](https://www.marketwatch.com/investing/stock/aci)
  - ACI | Complete Albertsons Cos. Inc. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.Rivian upgraded, Ch…
- [Albertsons Companies Stock Price Today (NYSE: ACI) Quote...](https://www.wallstreetzen.com/stocks/us/nyse/aci)
  - ACI Overview. Albertsons Companies, Inc., through its subsidiaries, operates as a food and drug retailer in the United States. Its food and drug retail store…
- [Albertsons Companies, Inc. (ACI) Intrinsic Value & DCF Model ...](https://vcpscanner.com/valuation/aci/dcf)
  - Analyze the Bear, Base, and Bull case DCF scenarios. Compare how changes in revenue growth, operating margins, and wacc impact the final intrinsic value esti…
- [Albertsons Companies, Inc. (ACI) Estimates & Forecasts — EPS ...](https://vcpscanner.com/valuation/aci/estimates)
  - Jun 15, 2026 · Free US stock screener and estimates page for Albertsons Companies, Inc. (ACI). Proprietary estimates: EPS FY+1: $2.01, Rev Growth: 3.9%, Targ…
- [Albertsons Companies Inc (ACI) Intrinsic Value Analysis](https://neyman.ai/copilot/ACI/intrinsic-value)
  - Jul 27, 2026 · Given these factors, we believe Albertsons Companies Inc is currently significantly undervalued with the potential for long-term appreciation …
- [Albertsons Intrinsic Value | Albertsons Companies Inc (ACI)Is ACI Stock Undervalued? Albertsons Companies Inc Valuation ...Albertsons Companies, Inc. (ACI) Intrinsic Value Calculator ...ACI Fair Value 2026 — 13 Valuation Models | CirclFi](https://valueinvesting.io/ACI/valuation/intrinsic-value)
  - Is Albertsons undervalued or overvalued? Based on its market price of 11.85 USD and our intrinsic valuation, Albertsons Companies Inc (ACI) is overvalued by …

### Search warnings
- news:Albertsons Companies, Inc. (ACI) stock analyst price target OR consensus: No results found.
- news:Albertsons Companies, Inc. (ACI) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:Albertsons Companies, Inc. (ACI) Estimate intrinsic value under base / bull / bear scenarios analyst view: No results found.

## Web research — web_drivers

- Queries: Albertsons Companies, Inc. (ACI) Estimate intrinsic value under base / bull / bear scenarios, Albertsons Companies, Inc. (ACI) outlook OR catalyst OR commodity OR demand drivers, Albertsons Companies, Inc. (ACI) sector drivers OR market demand OR competitive position
- Unique hits: 16
- Pages fetched: 3/3

### Web synthesis — web_drivers (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, competition, guidance, capex, revenue, margin, market, operations

- Compare how changes in revenue growth, operating margins, and wacc impact the final intrinsic value estimate and downside risk.
- [HIT] Albertsons Companies Inc (ACI) Intrinsic Value Analysis | neyman.ai | https://neyman.ai/copilot/ACI/intrinsic-value Jul 27, 2026 · Intrinsic value represents the "true" worth of a company based on its fundamentals rather than market sentiment.
- Based on its market price of 11.85 USD and our intrinsic valuation, Albertsons Companies Inc (ACI) is overvalued by 94.4%.
- Revenue, EPS, and margin forecasts FY+1 to FY+4 with Bear/Base/Bull price targets.
- Revenue, EPS, and margin forecasts FY+1 to FY+4 with Bear/Base/Bull price targets.
- (ACI) is a top value stock for the long term | MSN | https://www.msn.com/en-us/money/savingandinvesting/why-albertsons-companies-inc-aci-is-a-top-value-stock-for-the-long-term/ar-AA28iPAQ?ocid=BingNewsVerp It doesn't matter your age or experience: taking full advantage of the stock market and investing with confidence are common goals for all investors.
- [HIT] Albertsons cuts 2026 outlook and launches restructuring plan | idahobusinessreview.com | https://idahobusinessreview.com/2026/07/23/albertsons-cuts-outlook-launches-restructuring-boise/ Albertsons cuts its 2026 financial outlook and announces a restructuring plan to address slowing grocery sales and improve operations in Boise.
- [HIT] Albertsons plunges after slashing guidance; Kroger also lower | seekingalpha.com | https://seekingalpha.com/news/4617244-albertsons-plunges-after-slashing-guidance-kroger-also-lower Albertsons (ACI) stock plunges after weaker FQ1 results and a lower full-year EPS outlook.

### Sources found
- [Albertsons Companies, Inc. (ACI) Intrinsic Value & DCF Model ...](https://vcpscanner.com/valuation/aci/dcf)
  - Analyze the Bear, Base, and Bull case DCF scenarios. Compare how changes in revenue growth, operating margins, and wacc impact the final intrinsic value esti…
- [Albertsons Companies Inc (ACI) Intrinsic Value Analysis](https://neyman.ai/copilot/ACI/intrinsic-value)
  - Jul 27, 2026 · Intrinsic value represents the "true" worth of a company based on its fundamentals rather than market sentiment. We've employed multiple metho…
- [Albertsons Intrinsic Value | Albertsons Companies Inc (ACI)Albertsons Companies, Inc. (ACI) Estimates & Forecasts — EPS ...Albertsons Companies, Inc. (ACI) Intrinsic Value 2026 ...ACI Fair Value 2026 — 13 Valuation Models | CirclFiALBERTSONS Intrinsic Value: Projected FCF: $22.41 — 2259%](https://valueinvesting.io/ACI/valuation/intrinsic-value)
  - Is Albertsons undervalued or overvalued? Based on its market price of 11.85 USD and our intrinsic valuation, Albertsons Companies Inc (ACI) is overvalued by …
- [Albertsons Companies, Inc. (ACI) Estimates & Forecasts — EPS ...](https://vcpscanner.com/valuation/aci/estimates)
  - Jun 15, 2026 · Free US stock screener and estimates page for Albertsons Companies, Inc. (ACI). Proprietary estimates: EPS FY+1: $2.01, Rev Growth: 3.9%, Targ…
- [Albertsons Companies (ACI) Q1 earnings preview: What you should know beyond the headline estimates](https://www.msn.com/en-us/money/economy/albertsons-companies-aci-q1-earnings-preview-what-you-should-know-beyond-the-headline-estimates/ar-AA28skep?ocid=BingNewsVerp)
  - The upcoming report from Albertsons Companies, Inc. (ACI) is expected to reveal quarterly earnings of $0.55 per share, indicating no change from the year-ago…
- [Unlocking Q4 potential of Albertsons Companies (ACI): Exploring Wall Street estimates for key metrics](https://www.msn.com/en-us/money/economy/unlocking-q4-potential-of-albertsons-companies-aci-exploring-wall-street-estimates-for-key-metrics/ar-AA20wfy7?ocid=BingNewsVerp)
  - Wall Street analysts forecast that Albertsons Companies, Inc. (ACI) will report quarterly earnings of $0.43 per share in its upcoming release, pointing to a …
- [BofA Maintains a Neutral Rating on Albertsons Companies, Inc. (ACI)](https://www.insidermonkey.com/blog/bofa-maintains-a-neutral-rating-on-albertsons-companies-inc-aci-1674435/)
  - Albertsons Companies, Inc. (NYSE:ACI) is among the 12 Best Food Stocks to Buy in 2026. TheFly reported on January 8, 2026, that BofA dropped its price goal f…
- [Why Albertsons Companies, Inc. (ACI) is a top value stock for the long term](https://www.msn.com/en-us/money/savingandinvesting/why-albertsons-companies-inc-aci-is-a-top-value-stock-for-the-long-term/ar-AA28iPAQ?ocid=BingNewsVerp)
  - It doesn't matter your age or experience: taking full advantage of the stock market and investing with confidence are common goals for all investors. Luckily…
- [Albertsons cuts 2026 outlook and launches restructuring plan](https://idahobusinessreview.com/2026/07/23/albertsons-cuts-outlook-launches-restructuring-boise/)
  - Albertsons cuts its 2026 financial outlook and announces a restructuring plan to address slowing grocery sales and improve operations in Boise.
- [Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History ...](https://finance.yahoo.com/quote/ACI/)
  - Find the latest Albertsons Companies, Inc. (ACI) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Albertsons plunges after slashing guidance; Kroger also lower](https://seekingalpha.com/news/4617244-albertsons-plunges-after-slashing-guidance-kroger-also-lower)
  - Albertsons (ACI) stock plunges after weaker FQ1 results and a lower full-year EPS outlook.
- [ACI Stock Price Quote | Morningstar](https://www.morningstar.com/stocks/xnys/aci/quote)
  - See the latest Albertsons Companies Inc Class A stock price (ACI:XNYS), related news, valuation, dividends and more to help you make your investing decisions.

### Search warnings
- news:Albertsons Companies, Inc. (ACI) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Albertsons Companies, Inc. (ACI) sector drivers OR market demand OR competitive position: No results found.

## SEC filing [S26]
- Filing: 10-K dated — for —
- Accession: —
- Local extraction: succeeded (Item 1: 20,216 chars; Item 1A: 10,891 chars; Item 7: 50,000 chars)

## Company setup & business model

**Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, operations, network

- Retail Operations  Albertsons is one of the largest food and drug retailers in the United States, with both strong local presence and national scale.
- We operate 22 well known banners including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets andBalducci's Food Lovers Market, with approximately 280,000  talented and dedicated employees.
- Our stores operate in premier locations and have leading market share within attractive and growing geographies.
- Our portfolio of well-located, full-service stores provides the foundation of our omnichannel platform, and we have continued to enhance our capabilities, including automated self-checkout options, to meet customer demand for convenience and flexibility.
- We offer delivery services in more than 2,200 of our stores and our Drive Up & Go curbside pickup service is offered in more than  2,100 stores.
- In our delivery service, we engage customers on the platform of their choice, providing customers the ability to place delivery orders from our platform as well as delivery orders placed through our third-party partners.
- Our eCommerce capabilities are integrated with our store network, supporting store‑based fulfillment and allowing customers to engage with our banners seamlessly across digital and in‑store channels.
- Through our loyalty programs and digital platforms, we collect customer transaction and engagement data that supports personalized offers, targeted marketing and enhanced customer experiences across both digital and in-store channels.
- These capabilities also support improved marketing efficiency and inform merchandising, pricing and promotional decisions across our operations.
- Our business strategy is centered around driving customer growth and engagement through digital connection, enhancing the customer value proposition, modernizing capabilities through technology and driving productivity.
- We seek to tailor our offerings to local demographics and preferences of the markets in which we operate.
- OurLocally Great, Nationally Strong operating structure empowers decision making at the local level, which we believe better serves our customers and communities, while also  providing the technology platforms, systems, analytics and buying power afforded by an organization with national scale.
- Improvements in productivity, combined with data-enabled insights and automation, support reinvestment in customer value, digital capabilities and store operations across the business.
- Segments  We are engaged in the operation of food and drug retail stores that offer grocery products, general merchandise, health and beauty care products, pharmacy, fuel and other items and services in our stores or through digital channels.
- Our operating segments and reporting units are made up of our operating divisions, which are reported in one  reportable segment.
- Across all operating segments, we operate primarily one store format.
- Each division offers, through its stores and digital channels, the same general mix of products with similar pricing to similar categories of customers, has similar distribution  methods, operates in similar regulatory environments and purchases merchandise from similar or the same vendors.
- Products  We offer grocery products, general merchandise, health and beauty care products, pharmacy, vaccines, fuel and other items and services through our stores and digital channels, including delivery and curbside pickup.
- Merchandising and Manufacturing  Our Own Brands portfolio provides high-quality products to our customers at an attractive price point, offering more than 14,000 unique items.
- Our Own Brands products resonate well with our customers, as evidenced by Own Brands retail sales of $16.9 billion in fiscal 2025.
- As measured by units for fiscal 2025, 9.9% of our Own Brands products were manufactured in Company-owned facilities, and the remainder was purchased from third parties.
- As of February 28, 2026, we operated 19 food production plants.
- We own numerous registered trademarks and service marks and seek to obtain and preserve intellectual property protection of our marks and to ensure that any third-party uses are properly licensed.
- Marketing and Advertising  Our marketing efforts involve collaboration between our national marketing and merchandising team and local divisions and stores.
- Our corporate teams support divisions by providing strategic guidance in order to drive key areas of our business, including pharmacy, general merchandise and our  Own Brands.
- Our local marketing teams set brand strategy and communicate brand messages through our integrated digital and physical marketing and advertising channels.
- We devote significant resources to differentiating our banners in the local markets where we operate and invest in loyalty programs to drive traffic through our omnichannel approach.
- We also strive to achieve and maintain favorable recognition of our Own Brands offerings by marketing them to consumers and enhancing value for consumers, relative to the cost of  branded products.

_Source: latest 10-K Item 1 (Business), summarized locally._

## SEC Qualitative Deep Dive

### Item 1 — Business (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, operations, network

- Retail Operations  Albertsons is one of the largest food and drug retailers in the United States, with both strong local presence and national scale.
- We operate 22 well known banners including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets andBalducci's Food Lovers Market, with approximately 280,000  talented and dedicated employees.
- Our stores operate in premier locations and have leading market share within attractive and growing geographies.
- Our portfolio of well-located, full-service stores provides the foundation of our omnichannel platform, and we have continued to enhance our capabilities, including automated self-checkout options, to meet customer demand for convenience and flexibility.
- We offer delivery services in more than 2,200 of our stores and our Drive Up & Go curbside pickup service is offered in more than  2,100 stores.
- In our delivery service, we engage customers on the platform of their choice, providing customers the ability to place delivery orders from our platform as well as delivery orders placed through our third-party partners.
- Our eCommerce capabilities are integrated with our store network, supporting store‑based fulfillment and allowing customers to engage with our banners seamlessly across digital and in‑store channels.
- Through our loyalty programs and digital platforms, we collect customer transaction and engagement data that supports personalized offers, targeted marketing and enhanced customer experiences across both digital and in-store channels.
- These capabilities also support improved marketing efficiency and inform merchandising, pricing and promotional decisions across our operations.
- Our business strategy is centered around driving customer growth and engagement through digital connection, enhancing the customer value proposition, modernizing capabilities through technology and driving productivity.
- We seek to tailor our offerings to local demographics and preferences of the markets in which we operate.
- OurLocally Great, Nationally Strong operating structure empowers decision making at the local level, which we believe better serves our customers and communities, while also  providing the technology platforms, systems, analytics and buying power afforded by an organization with national scale.
- Improvements in productivity, combined with data-enabled insights and automation, support reinvestment in customer value, digital capabilities and store operations across the business.
- Segments  We are engaged in the operation of food and drug retail stores that offer grocery products, general merchandise, health and beauty care products, pharmacy, fuel and other items and services in our stores or through digital channels.
- Our operating segments and reporting units are made up of our operating divisions, which are reported in one  reportable segment.
- Across all operating segments, we operate primarily one store format.
- Each division offers, through its stores and digital channels, the same general mix of products with similar pricing to similar categories of customers, has similar distribution  methods, operates in similar regulatory environments and purchases merchandise from similar or the same vendors.
- Products  We offer grocery products, general merchandise, health and beauty care products, pharmacy, vaccines, fuel and other items and services through our stores and digital channels, including delivery and curbside pickup.
- Merchandising and Manufacturing  Our Own Brands portfolio provides high-quality products to our customers at an attractive price point, offering more than 14,000 unique items.
- Our Own Brands products resonate well with our customers, as evidenced by Own Brands retail sales of $16.9 billion in fiscal 2025.
- As measured by units for fiscal 2025, 9.9% of our Own Brands products were manufactured in Company-owned facilities, and the remainder was purchased from third parties.
- As of February 28, 2026, we operated 19 food production plants.
- We own numerous registered trademarks and service marks and seek to obtain and preserve intellectual property protection of our marks and to ensure that any third-party uses are properly licensed.
- Marketing and Advertising  Our marketing efforts involve collaboration between our national marketing and merchandising team and local divisions and stores.
- Our corporate teams support divisions by providing strategic guidance in order to drive key areas of our business, including pharmacy, general merchandise and our  Own Brands.
- Our local marketing teams set brand strategy and communicate brand messages through our integrated digital and physical marketing and advertising channels.
- We devote significant resources to differentiating our banners in the local markets where we operate and invest in loyalty programs to drive traffic through our omnichannel approach.
- We also strive to achieve and maintain favorable recognition of our Own Brands offerings by marketing them to consumers and enhancing value for consumers, relative to the cost of  branded products.

### Item 1A — Risk Factors (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations

- " regarding the potential adverse impact on our results of operations due to the lack of, or reduced availability of, raw materials.
- Environmental  Our operations are subject to regulation under environmental laws, including those relating to waste management, air emissions and underground storage tanks.
- We work hard to maintain the highest standards of environmental stewardship (including procuring and offering sustainably sourced products).
- During fiscal 2025, we recycled approximately 765 million pounds of cardboard and more than 25 million pounds of plastic bags and film from our operations and completed over 500 energy efficiency projects.
- Human Capital  As one of the largest food and drug retailers in the U.S., serving 36.5 million customers per week, we recognize that our success and ability to delight our customers lies in the engagement of our associates.
- A significant number of our associates have long tenure and during fiscal 2025, more than 56,000 of our associates celebrated at least 15 years of service, and more than 43,000 associates celebrated over 20 years of service.
- The health and safety of our associates remains at the forefront of our business, and we remain committed to the prevention of injury and illness through strong health and safety management, employee empowerment and accountability, and strict compliance with health and safety regulations.
- Seasonality  Our business is generally not seasonal in nature, but a larger share of annual revenues may be generated in November and December due to the major holidays.

### Item 7 — MD&A (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, operations, subsidiary

- 's Discussion and Analysis of Financial Condition and Results of Operations  The following discussion and analysis of our financial condition and results of operations should be read in conjunction with our Consolidated Financial Statements and related notes found in "Part II - Item 8.
- Management's Discussion and Analysis of Financial Condition and Results of Operations" included in our Annual Report on Form 10-K for the fiscal year ended February 22, 2025 filed with the SEC  onApril 21, 2025, which provides comparisons of fiscal 2024 and fiscal 2023.
- This discussion contains forward-looking statements based upon current expectations that involve numerous risks and uncertainties.
- "Risk Factors."  Our last three fiscal years consisted of the 53 weeks ended February 28, 2026 ("fiscal 2025"), the 52 weeks ended February 22, 2025 ("fiscal 2024") and the 52 weeks ended February 24, 2024 ("fiscal 2023").
- In this Management's Discussion and Analysis of Financial Condition and Results of Operations of Albertsons Companies, Inc., the words "Albertsons," the "Company," "we," "us," "our" and "ours" refer to Albertsons Companies, Inc., together with its subsidiaries.
- We operate 22 well known banners including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets andBalducci's Food Lovers Market, with approximately 280,000 talented and dedicated employees, as of February 28, 2026, who serve on  average 36.5 million customers each week.
- During fiscal 2025, we continued to execute on our business strategy, which is centered around driving customer growth and engagement through digital connection and loyalty, expanding our Media Collective, enhancing the customer value proposition, modernizing capabilities through technology and AI, and driving transformational productivity.
- This integrated ecosystem is intended to enhance our ability to innovate, improve marketing efficiency, and support revenue growth over time, while strengthening customer engagement and loyalty.

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** ACI fundamentals (yfinance)
  - Albertsons Companies, Inc.: price=12.01, rev=83172500000.0, fcf=527300000.0, shares=485325683.0, rev_cagr=0.023167314193306865, ROIC=0.044689834361805784, FCF yield=0.0904651856…
- **[S2]** ACI DCF valuation (dcf)
  - Base share price=-6.714427520655341, bull=130.34039309153334, bear=-24.386151154132516
- **[S3]** ACI EV/EBITDA valuation (multiples)
  - Base implied price=12.617426999015834, multiple=6.24594913500309
- **[S4]** Albertsons Companies (ACI) Stock Forecast & Price Target (web) — https://www.marketbeat.com/stocks/NYSE/ACI/forecast/
  - ACI's current price target is $15.31. Learn why top analysts are making this stock forecast for Albertsons Companies at MarketBeat.
- **[S5]** Albertsons Companies (ACI) Stock Forecast & Price Targets (web) — https://stockanalysis.com/stocks/aci/forecast/
  - Stock forecasts and analyst price target predictions for Albertsons Companies, Inc. (ACI) stock, with detailed revenue and earnings estimates.
- **[S6]** What is the current Price Target and Forecast for Albertsons Companies ... (web) — https://www.zacks.com/stock/research/ACI/price-target-stock-forecast
  - Price Target Based on short-term price targets offered by 16 analysts, the average price target for Albertsons Companies, Inc. comes to $14.50. The forecasts range from a low of…
- **[S7]** Albertsons Companies, Inc. (ACI) Stock Price, Quote, News & Analysis ... (web) — https://seekingalpha.com/symbol/ACI
  - A high-level overview of Albertsons Companies, Inc. (ACI) stock. View (ACI) real-time stock price, chart, news, analysis, analyst reviews and more.
- **[S8]** Albertsons Companies, Inc. (ACI) Stock Price... - Yahoo Finance (web) — https://finance.yahoo.com/quote/ACI/
  - Find the latest Albertsons Companies, Inc. (ACI) stock quote, history, news and other vital information to help you with your stock trading and investing.Intuit downgrade, Intui…
- **[S9]** ACI Stock Price | Albertsons Cos. Inc. Stock Quote... | MarketWatch (web) — https://www.marketwatch.com/investing/stock/aci
  - ACI | Complete Albertsons Cos. Inc. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.Rivian upgraded, Check Point downgrade:…
- **[S10]** Albertsons Companies Stock Price Today (NYSE: ACI) Quote... (web) — https://www.wallstreetzen.com/stocks/us/nyse/aci
  - ACI Overview. Albertsons Companies, Inc., through its subsidiaries, operates as a food and drug retailer in the United States. Its food and drug retail stores offer grocery prod…
- **[S11]** Albertsons Companies, Inc. (ACI) Intrinsic Value & DCF Model ... (web) — https://vcpscanner.com/valuation/aci/dcf
  - Analyze the Bear, Base, and Bull case DCF scenarios. Compare how changes in revenue growth, operating margins, and wacc impact the final intrinsic value estimate and downside risk.
- **[S12]** Albertsons Companies (ACI) Stock Forecast and Price Target 2026 (web_page) — https://www.marketbeat.com/stocks/NYSE/ACI/forecast/
  - Albertsons Companies (ACI) Stock Forecast and Price Target 2026 Skip to main content → Louis Navellier: My #1 AI stock for 2026 (name & ticker inside) (From InvestorPlace) (Ad) …
- **[S13]** Albertsons Companies (ACI) Stock Forecast & Price Targets (web_page) — https://stockanalysis.com/stocks/aci/forecast/
  - Albertsons Companies (ACI) Stock Forecast & Price Targets Collapse Albertsons Companies, Inc. (ACI) NYSE: ACI · Real-Time Price · USD Full Chart Watchlist Alerts Compare 12.01 -…
- **[S14]** What is the current Price Target and Forecast for Albertsons Companies ... (web_page) — https://www.zacks.com/stock/research/ACI/price-target-stock-forecast
  - Pardon Our Interruption As you were browsing something about your browser made us think you were a bot. There are a few reasons this might happen: You're a power user moving thr…
- **[S15]** Albertsons Companies, Inc. (ACI) Intrinsic Value & DCF Model ... (web) — https://vcpscanner.com/valuation/aci/dcf
  - Analyze the Bear, Base, and Bull case DCF scenarios. Compare how changes in revenue growth, operating margins, and wacc impact the final intrinsic value estimate and downside risk.
- **[S16]** Albertsons Companies Inc (ACI) Intrinsic Value Analysis (web) — https://neyman.ai/copilot/ACI/intrinsic-value
  - Jul 27, 2026 · Intrinsic value represents the "true" worth of a company based on its fundamentals rather than market sentiment. We've employed multiple methodologies to triangul…
- **[S17]** Albertsons Intrinsic Value | Albertsons Companies Inc (ACI)Albertsons Companies, Inc. (ACI) Estimates & Forecasts — EPS ...Albertsons Companies, Inc. (ACI) Intrinsic Value 2026 ...ACI Fair Value 2026 — 13 Valuation Models | CirclFiALBERTSONS Intrinsic Value: Projected FCF: $22.41 — 2259% (web) — https://valueinvesting.io/ACI/valuation/intrinsic-value
  - Is Albertsons undervalued or overvalued? Based on its market price of 11.85 USD and our intrinsic valuation, Albertsons Companies Inc (ACI) is overvalued by 94.4%. Jun 15, 2026 …
- **[S18]** Albertsons Companies, Inc. (ACI) Estimates & Forecasts — EPS ... (web) — https://vcpscanner.com/valuation/aci/estimates
  - Jun 15, 2026 · Free US stock screener and estimates page for Albertsons Companies, Inc. (ACI). Proprietary estimates: EPS FY+1: $2.01, Rev Growth: 3.9%, Target: $21. Revenue, EP…
- **[S19]** Albertsons Companies (ACI) Q1 earnings preview: What you should know beyond the headline estimates (web) — https://www.msn.com/en-us/money/economy/albertsons-companies-aci-q1-earnings-preview-what-you-should-know-beyond-the-headline-estimates/ar-AA28skep?ocid=BingNewsVerp
  - The upcoming report from Albertsons Companies, Inc. (ACI) is expected to reveal quarterly earnings of $0.55 per share, indicating no change from the year-ago quarter. Analysts f…
- **[S20]** Unlocking Q4 potential of Albertsons Companies (ACI): Exploring Wall Street estimates for key metrics (web) — https://www.msn.com/en-us/money/economy/unlocking-q4-potential-of-albertsons-companies-aci-exploring-wall-street-estimates-for-key-metrics/ar-AA20wfy7?ocid=BingNewsVerp
  - Wall Street analysts forecast that Albertsons Companies, Inc. (ACI) will report quarterly earnings of $0.43 per share in its upcoming release, pointing to a year-over-year decli…
- **[S21]** BofA Maintains a Neutral Rating on Albertsons Companies, Inc. (ACI) (web) — https://www.insidermonkey.com/blog/bofa-maintains-a-neutral-rating-on-albertsons-companies-inc-aci-1674435/
  - Albertsons Companies, Inc. (NYSE:ACI) is among the 12 Best Food Stocks to Buy in 2026. TheFly reported on January 8, 2026, that BofA dropped its price goal for Albertsons Compan…
- **[S22]** Why Albertsons Companies, Inc. (ACI) is a top value stock for the long term (web) — https://www.msn.com/en-us/money/savingandinvesting/why-albertsons-companies-inc-aci-is-a-top-value-stock-for-the-long-term/ar-AA28iPAQ?ocid=BingNewsVerp
  - It doesn't matter your age or experience: taking full advantage of the stock market and investing with confidence are common goals for all investors. Luckily, Zacks Premium offe…
- **[S23]** Albertsons Companies, Inc. (ACI) Intrinsic Value & DCF Model 2026 | VCP Scanner (web_page) — https://vcpscanner.com/valuation/aci/dcf
  - Albertsons Companies, Inc. (ACI) Intrinsic Value & DCF Model 2026 | VCP Scanner Albertsons Companies, Inc. ( ACI ) DCF Valuation • Discounted Cash Flow intrinsic value with Bear…
- **[S24]** Albertsons Companies Inc (ACI) Intrinsic Value Analysis (web_page) — https://neyman.ai/copilot/ACI/intrinsic-value
  - Albertsons Companies Inc (ACI) Intrinsic Value Analysis What is ACI's Intrinsic value? Albertsons Companies Inc (ACI) Intrinsic Value Analysis Executive Summary As of August 8, …
- **[S25]** Albertsons Intrinsic Value | Albertsons Companies Inc (ACI) (web_page) — https://valueinvesting.io/ACI/valuation/intrinsic-value
  - Albertsons Intrinsic Value | Albertsons Companies Inc (ACI) ACI Albertsons Companies Inc Price: 12.01 USD Volume: 5,994,887.00 United States | Food & Staples Retailing Valuation…
- **[S26]** ACI 10-K (sec)
  - Item 1 chars=20216, Item 1A chars=10891, Item 7 chars=50000, ok=True, source=cache
- **[S27]** Item 1 Business summary (nlp)
  - ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, o…
- **[S28]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations  - "…
- **[S29]** Item 7 summary (nlp)
  - ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, o…
- **[S30]** ACI scenario price ranges (scenarios)
  - ok=True; base mid=14.366509078894135; headwinds=5; tailwinds=7
- **[S31]** ACI Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=0.16356153928790162; zone=distress

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Base-case model equity value is negative - treat intrinsic-value output as stress/distress, not a buy signal.
- Base-case implies deep downside vs spot (<-70%); confirm whether near-term FCF normalization is appropriate for this business.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Full diligence (`deep`)

# ACI — Planned Research Report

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
- Company: Albertsons Companies, Inc.
- Sector / industry: Consumer Defensive / Grocery Stores
- Price: 12.01
- 52-week range: $10.86 – $20.00
- Market cap: $5.83B
- Enterprise value: $21.22B
- Shares outstanding: 485.33M
- Beta: 0.188
- Book equity: $1.84B
- Revenue (latest): $83.17B
- EBITDA (latest): $3.40B
- Free cash flow (latest): $527.30M
- Operating income: $715.40M
- Operating margin: 0.9%
- EV / EBITDA: 6.2x
- ROIC: 4.5%
- FCF yield: 9.0%
- Debt / Equity: 8.330737392440911
- FCF / share: $1.09
- Revenue / share: $171.37

### Capital structure
- Cash: $198.60M
- Short-term debt: $485.10M
- Long-term debt: $8.05B
- Total debt: $15.30B
- Net debt: $15.10B
- Net debt / EBITDA: 4.4x
- Working capital: -$1.11B
- Total assets: $26.77B
- Total liabilities: $24.93B
- Retained earnings: $1.38B
- Current ratio: 0.9x

### Growth
- Revenue CAGR: 2.3%
- FCF CAGR: -9.0%
- Latest revenue YoY: 3.5%
- Latest FCF YoY: -29.6%

### Market expectations (yfinance, sparse)
- Mean target: $14.19
- Target range: $10.00 – $24.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | $83.17B | $2.37B | $1.84B | $527.30M | $3.40B | $8.05B | $198.60M | $7.85B | $217.40M |
| 2025 | $80.39B | $2.68B | $1.93B | $749.40M | $4.08B | $7.39B | $293.60M | $7.10B | $958.60M |
| 2024 | $79.24B | $2.66B | $2.03B | $628.20M | $4.53B | $7.39B | $188.70M | $7.20B | $1.30B |
| 2023 | $77.65B | $2.85B | $2.15B | $700.00M | $4.85B | $7.39B | $455.80M | $6.94B | $1.51B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/ACI_deep_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/ACI_deep_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/ACI_deep_base_fcf_path.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $12.01
- Base revenue: $83.17B
- Shares: 485.33M
- Net debt (Debt−Cash): $15.10B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.5%</td><td class="num">0.5%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$11.84B</td><td class="num">$-24.39</td><td class="num">-303.0%</td></tr><tr><td>base</td><td class="num">3.5%</td><td class="num">1.0%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">-$3.26B</td><td class="num">$-6.71</td><td class="num">-155.9%</td></tr><tr><td>bull</td><td class="num">10.5%</td><td class="num">4.0%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$63.26B</td><td class="num">$130.34</td><td class="num">985.3%</td></tr></tbody></table></div>

**Valuation Model Anomaly Warning (base):** model equity value is negative after net debt (-3,258,684,122) — likely net-debt overhang vs unadjusted FCF path; showing $-6.71/sh as a stress illustration.

**Valuation Model Anomaly Warning (base):** implied downside -156% is extreme versus spot.

**Valuation Model Anomaly Warning (bull):** implied upside 985% exceeds 300%. Often driven by normalized FCF margins on currently depressed cash flow or aggressive growth — see sensitivity matrix.

**Valuation Model Anomaly Warning (bear):** model equity value is negative after net debt (-11,835,225,465) — likely net-debt overhang vs unadjusted FCF path; showing $-24.39/sh as a stress illustration.

**Valuation Model Anomaly Warning (bear):** implied downside -303% is extreme versus spot.

### Assumption notes
- Base revenue growth seeded from historical rate (3.5%).


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$-14.77</td><td class="num">-223%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$-7.77</td><td class="num">-165%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$-0.76</td><td class="num">-106%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$-14.03</td><td class="num">-217%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$-6.71</td><td class="num">-156%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$0.60</td><td class="num">-95%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$-13.27</td><td class="num">-210%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$-5.62</td><td class="num">-147%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$2.02</td><td class="num">-83%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $86.05B, FCF $860.50M (PV $782.28M)
- Year 2: revenue $89.03B, FCF $890.28M (PV $735.77M)
- Year 3: revenue $92.11B, FCF $921.08M (PV $692.02M)
- Year 4: revenue $95.30B, FCF $952.95M (PV $650.88M)
- Year 5: revenue $98.59B, FCF $985.93M (PV $612.18M)
- Terminal value $13.47B (PV $8.37B)

## Altman Z-score (medium-term bankruptcy risk) [S14]

**Ticker:** ACI
**Primary model:** `z_double_prime`
**Z-score:** **0.16** — Distress zone (Z'')

### Medium-term read (18–36 months)

Elevated medium-term bankruptcy risk under the non-manufacturer Altman model.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 3.36 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 0.16 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $26.77B |
| Total liabilities | $24.93B |
| Working capital | $-1.11B |
| Current assets | $6.72B |
| Current liabilities | $7.82B |
| Retained earnings | $1.38B |
| EBIT / operating income | $756.8M |
| Sales / revenue | $83.17B |
| Market value of equity | $5.83B |
| Book equity | $1.84B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | -0.041 |
| X2 | Retained earnings / Total assets | 0.051 |
| X3 | EBIT / Total assets | 0.028 |
| X4 | Market equity / Total liabilities | 0.234 |
| X4b | Book equity / Total liabilities (Z'') | 0.074 |
| X5 | Sales / Total assets | 3.107 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Consumer Defensive / Grocery Stores) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Web research — web_research

- Queries: Albertsons Companies, Inc. (ACI) Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A
- Unique hits: 5
- Pages fetched: 1/3

### Web synthesis — web_research (rule-based fallback — LLM unavailable)
**Keyword hits:** margin, product, service, market, operations

- [HIT] Albertsons Companies (NYSE:ACI) - Stock Analysis - Simply Wall St | simplywall.st | https://simplywall.st/stocks/us/consumer-retailing/nyse-aci/albertsons-companies 1 week ago - Summary Albertsons plans $2 billion in buybacks over three years, aiming to boost EPS if margins hold steady.
- ACI is enhancing its AI shopping assistant and expanding prepared foods, targeting margin stabilization and market share retention in 2026.
- The report provides a comprehensive overview of the company's financial performance, business operations, strateg…  [HIT] Albertsons Companies, Inc.
- Volume 8,646,880 Market Cap (intraday) 5.829B Beta (5Y Monthly) 0.19 PE Ratio (TTM) 75.06 EPS (TTM) 0.16 Earnings Date (est.) Oct 13, 2026 Forward Dividend & Yield 0.68 (5.63%) Ex-Dividend Date Jul 24, 2026 1y Target Est 14.19 Albertsons Companies, Inc.
- The company's food and drug retail stores offer grocery products, general merchandise, health and beauty care products, pharmacy, vaccines, fuel, and other items and services.
- It also operates stores under various banners, including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets, and Balducci's Food Lovers Market; and in-store pharmacies and branded coffee shops, fuel centers, distribution centers, and manufacturing facilities, as well as various digital platforms.
- All News Earnings Calls Press Releases SEC Filings Albertsons CEO Makes First-Ever Stock Purchase After Earnings Selloff Barrons.com • 9h ago Albertsons Unveils ACI Edge Restructuring, Raises Dividend 13% at Annual Meeting MarketBeat • 1d ago Albertsons CFO Sharon Mccollam Buys 9,000 Shares at $11.48.
- Motley Fool • 2d ago Albertsons® Companies Expands AI-Powered Grocery Shopping with New Safeway Plugin in ChatGPT Business Wire • 2d ago Albertsons CEO Susan Morris Buys $450,000 on the Open Market.

### Sources found
- [Albertsons Companies (NYSE:ACI) - Stock Analysis - Simply Wall St](https://simplywall.st/stocks/us/consumer-retailing/nyse-aci/albertsons-companies)
  - 1 week ago - Summary Albertsons plans $2 billion in buybacks over three years, aiming to boost EPS if margins hold steady. ACI is enhancing its AI shopping a…
- [Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History - Yahoo Finance](https://finance.yahoo.com/quote/ACI/)
  - 3 days ago - What changed in ACI's FY26 EPS guide to $1.75-$1.85? What's behind ACI's recent price weakness? How has ACI's debt-to-equity climbed to 9.3? ...…
- [ACI DCF Valuation - Albertsons Companies Inc - Alpha Spread](https://www.alphaspread.com/security/nyse/aci/dcf-valuation)
  - 1. Present Value Calculation. Utilizing the DCF operating model, Albertsons Companies Inc's future cash flows are projected and then discounted using a chose…
- [Albertsons Companies, Inc. SEC 10-K Report — TradingView News](https://www.tradingview.com/news/tradingview:f9afee7edba7d:0-albertsons-companies-inc-sec-10-k-report/)
  - April 21, 2025 - Albertsons Companies, Inc., a leading food and drug retailer operating under well-known banners such as Albertsons, Safeway, and Vons, has r…
- [Albertsons Companies, Inc. (ACI) Q3 2025 Earnings Call Transcript](https://seekingalpha.com/article/4857769-albertsons-companies-inc-aci-q3-2025-earnings-call-transcript)
  - Welcome to the Albertsons Companies' Third Quarter 2025 Earnings Conference Call, and thank you for standing by. [Operator Instructions] This call is being r…

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-11 (DTE 35)
- Candidates: 0
- ATM IV (est.): 40.4%
- IV rank: — (1 local samples)
- HV rank (20d realized): 98.5%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## SEC filing [S10]
- Filing: 10-K dated — for —
- Accession: —
- Local extraction: succeeded (Item 1: 20,216 chars; Item 1A: 10,891 chars; Item 7: 50,000 chars)

## Company setup & business model

**Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, operations, network

- Retail Operations  Albertsons is one of the largest food and drug retailers in the United States, with both strong local presence and national scale.
- We operate 22 well known banners including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets andBalducci's Food Lovers Market, with approximately 280,000  talented and dedicated employees.
- Our stores operate in premier locations and have leading market share within attractive and growing geographies.
- Our portfolio of well-located, full-service stores provides the foundation of our omnichannel platform, and we have continued to enhance our capabilities, including automated self-checkout options, to meet customer demand for convenience and flexibility.
- We offer delivery services in more than 2,200 of our stores and our Drive Up & Go curbside pickup service is offered in more than  2,100 stores.
- In our delivery service, we engage customers on the platform of their choice, providing customers the ability to place delivery orders from our platform as well as delivery orders placed through our third-party partners.
- Our eCommerce capabilities are integrated with our store network, supporting store‑based fulfillment and allowing customers to engage with our banners seamlessly across digital and in‑store channels.
- Through our loyalty programs and digital platforms, we collect customer transaction and engagement data that supports personalized offers, targeted marketing and enhanced customer experiences across both digital and in-store channels.
- These capabilities also support improved marketing efficiency and inform merchandising, pricing and promotional decisions across our operations.
- Our business strategy is centered around driving customer growth and engagement through digital connection, enhancing the customer value proposition, modernizing capabilities through technology and driving productivity.
- We seek to tailor our offerings to local demographics and preferences of the markets in which we operate.
- OurLocally Great, Nationally Strong operating structure empowers decision making at the local level, which we believe better serves our customers and communities, while also  providing the technology platforms, systems, analytics and buying power afforded by an organization with national scale.
- Improvements in productivity, combined with data-enabled insights and automation, support reinvestment in customer value, digital capabilities and store operations across the business.
- Segments  We are engaged in the operation of food and drug retail stores that offer grocery products, general merchandise, health and beauty care products, pharmacy, fuel and other items and services in our stores or through digital channels.
- Our operating segments and reporting units are made up of our operating divisions, which are reported in one  reportable segment.
- Across all operating segments, we operate primarily one store format.
- Each division offers, through its stores and digital channels, the same general mix of products with similar pricing to similar categories of customers, has similar distribution  methods, operates in similar regulatory environments and purchases merchandise from similar or the same vendors.
- Products  We offer grocery products, general merchandise, health and beauty care products, pharmacy, vaccines, fuel and other items and services through our stores and digital channels, including delivery and curbside pickup.
- Merchandising and Manufacturing  Our Own Brands portfolio provides high-quality products to our customers at an attractive price point, offering more than 14,000 unique items.
- Our Own Brands products resonate well with our customers, as evidenced by Own Brands retail sales of $16.9 billion in fiscal 2025.
- As measured by units for fiscal 2025, 9.9% of our Own Brands products were manufactured in Company-owned facilities, and the remainder was purchased from third parties.
- As of February 28, 2026, we operated 19 food production plants.
- We own numerous registered trademarks and service marks and seek to obtain and preserve intellectual property protection of our marks and to ensure that any third-party uses are properly licensed.
- Marketing and Advertising  Our marketing efforts involve collaboration between our national marketing and merchandising team and local divisions and stores.
- Our corporate teams support divisions by providing strategic guidance in order to drive key areas of our business, including pharmacy, general merchandise and our  Own Brands.
- Our local marketing teams set brand strategy and communicate brand messages through our integrated digital and physical marketing and advertising channels.
- We devote significant resources to differentiating our banners in the local markets where we operate and invest in loyalty programs to drive traffic through our omnichannel approach.
- We also strive to achieve and maintain favorable recognition of our Own Brands offerings by marketing them to consumers and enhancing value for consumers, relative to the cost of  branded products.

_Source: latest 10-K Item 1 (Business), summarized locally._

## SEC Qualitative Deep Dive

### Item 1 — Business (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, operations, network

- Retail Operations  Albertsons is one of the largest food and drug retailers in the United States, with both strong local presence and national scale.
- We operate 22 well known banners including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets andBalducci's Food Lovers Market, with approximately 280,000  talented and dedicated employees.
- Our stores operate in premier locations and have leading market share within attractive and growing geographies.
- Our portfolio of well-located, full-service stores provides the foundation of our omnichannel platform, and we have continued to enhance our capabilities, including automated self-checkout options, to meet customer demand for convenience and flexibility.
- We offer delivery services in more than 2,200 of our stores and our Drive Up & Go curbside pickup service is offered in more than  2,100 stores.
- In our delivery service, we engage customers on the platform of their choice, providing customers the ability to place delivery orders from our platform as well as delivery orders placed through our third-party partners.
- Our eCommerce capabilities are integrated with our store network, supporting store‑based fulfillment and allowing customers to engage with our banners seamlessly across digital and in‑store channels.
- Through our loyalty programs and digital platforms, we collect customer transaction and engagement data that supports personalized offers, targeted marketing and enhanced customer experiences across both digital and in-store channels.
- These capabilities also support improved marketing efficiency and inform merchandising, pricing and promotional decisions across our operations.
- Our business strategy is centered around driving customer growth and engagement through digital connection, enhancing the customer value proposition, modernizing capabilities through technology and driving productivity.
- We seek to tailor our offerings to local demographics and preferences of the markets in which we operate.
- OurLocally Great, Nationally Strong operating structure empowers decision making at the local level, which we believe better serves our customers and communities, while also  providing the technology platforms, systems, analytics and buying power afforded by an organization with national scale.
- Improvements in productivity, combined with data-enabled insights and automation, support reinvestment in customer value, digital capabilities and store operations across the business.
- Segments  We are engaged in the operation of food and drug retail stores that offer grocery products, general merchandise, health and beauty care products, pharmacy, fuel and other items and services in our stores or through digital channels.
- Our operating segments and reporting units are made up of our operating divisions, which are reported in one  reportable segment.
- Across all operating segments, we operate primarily one store format.
- Each division offers, through its stores and digital channels, the same general mix of products with similar pricing to similar categories of customers, has similar distribution  methods, operates in similar regulatory environments and purchases merchandise from similar or the same vendors.
- Products  We offer grocery products, general merchandise, health and beauty care products, pharmacy, vaccines, fuel and other items and services through our stores and digital channels, including delivery and curbside pickup.
- Merchandising and Manufacturing  Our Own Brands portfolio provides high-quality products to our customers at an attractive price point, offering more than 14,000 unique items.
- Our Own Brands products resonate well with our customers, as evidenced by Own Brands retail sales of $16.9 billion in fiscal 2025.
- As measured by units for fiscal 2025, 9.9% of our Own Brands products were manufactured in Company-owned facilities, and the remainder was purchased from third parties.
- As of February 28, 2026, we operated 19 food production plants.
- We own numerous registered trademarks and service marks and seek to obtain and preserve intellectual property protection of our marks and to ensure that any third-party uses are properly licensed.
- Marketing and Advertising  Our marketing efforts involve collaboration between our national marketing and merchandising team and local divisions and stores.
- Our corporate teams support divisions by providing strategic guidance in order to drive key areas of our business, including pharmacy, general merchandise and our  Own Brands.
- Our local marketing teams set brand strategy and communicate brand messages through our integrated digital and physical marketing and advertising channels.
- We devote significant resources to differentiating our banners in the local markets where we operate and invest in loyalty programs to drive traffic through our omnichannel approach.
- We also strive to achieve and maintain favorable recognition of our Own Brands offerings by marketing them to consumers and enhancing value for consumers, relative to the cost of  branded products.

### Item 1A — Risk Factors (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations

- " regarding the potential adverse impact on our results of operations due to the lack of, or reduced availability of, raw materials.
- Environmental  Our operations are subject to regulation under environmental laws, including those relating to waste management, air emissions and underground storage tanks.
- We work hard to maintain the highest standards of environmental stewardship (including procuring and offering sustainably sourced products).
- During fiscal 2025, we recycled approximately 765 million pounds of cardboard and more than 25 million pounds of plastic bags and film from our operations and completed over 500 energy efficiency projects.
- Human Capital  As one of the largest food and drug retailers in the U.S., serving 36.5 million customers per week, we recognize that our success and ability to delight our customers lies in the engagement of our associates.
- A significant number of our associates have long tenure and during fiscal 2025, more than 56,000 of our associates celebrated at least 15 years of service, and more than 43,000 associates celebrated over 20 years of service.
- The health and safety of our associates remains at the forefront of our business, and we remain committed to the prevention of injury and illness through strong health and safety management, employee empowerment and accountability, and strict compliance with health and safety regulations.
- Seasonality  Our business is generally not seasonal in nature, but a larger share of annual revenues may be generated in November and December due to the major holidays.

### Item 7 — MD&A (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, operations, subsidiary

- 's Discussion and Analysis of Financial Condition and Results of Operations  The following discussion and analysis of our financial condition and results of operations should be read in conjunction with our Consolidated Financial Statements and related notes found in "Part II - Item 8.
- Management's Discussion and Analysis of Financial Condition and Results of Operations" included in our Annual Report on Form 10-K for the fiscal year ended February 22, 2025 filed with the SEC  onApril 21, 2025, which provides comparisons of fiscal 2024 and fiscal 2023.
- This discussion contains forward-looking statements based upon current expectations that involve numerous risks and uncertainties.
- "Risk Factors."  Our last three fiscal years consisted of the 53 weeks ended February 28, 2026 ("fiscal 2025"), the 52 weeks ended February 22, 2025 ("fiscal 2024") and the 52 weeks ended February 24, 2024 ("fiscal 2023").
- In this Management's Discussion and Analysis of Financial Condition and Results of Operations of Albertsons Companies, Inc., the words "Albertsons," the "Company," "we," "us," "our" and "ours" refer to Albertsons Companies, Inc., together with its subsidiaries.
- We operate 22 well known banners including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets andBalducci's Food Lovers Market, with approximately 280,000 talented and dedicated employees, as of February 28, 2026, who serve on  average 36.5 million customers each week.
- During fiscal 2025, we continued to execute on our business strategy, which is centered around driving customer growth and engagement through digital connection and loyalty, expanding our Media Collective, enhancing the customer value proposition, modernizing capabilities through technology and AI, and driving transformational productivity.
- This integrated ecosystem is intended to enhance our ability to innovate, improve marketing efficiency, and support revenue growth over time, while strengthening customer engagement and loyalty.

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** ACI fundamentals (yfinance)
  - Albertsons Companies, Inc.: price=12.01, rev=83172500000.0, fcf=527300000.0, shares=485325683.0, rev_cagr=0.023167314193306865, ROIC=0.044689834361805784, FCF yield=0.0904651856…
- **[S2]** ACI DCF valuation (dcf)
  - Base share price=-6.714427520655341, bull=130.34039309153334, bear=-24.386151154132516
- **[S3]** ACI put screen (yfinance_options)
  - Expiration 2026-09-11 (DTE 35): 0 candidates; IV=0.40430283203125, IV rank=None, HV rank=0.9851396058668752. Delta band approximated via % OTM when greeks are unavailable; IV ra…
- **[S4]** Albertsons Companies (NYSE:ACI) - Stock Analysis - Simply Wall St (web) — https://simplywall.st/stocks/us/consumer-retailing/nyse-aci/albertsons-companies
  - 1 week ago - Summary Albertsons plans $2 billion in buybacks over three years, aiming to boost EPS if margins hold steady. ACI is enhancing its AI shopping assistant and expandi…
- **[S5]** Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History - Yahoo Finance (web) — https://finance.yahoo.com/quote/ACI/
  - 3 days ago - What changed in ACI's FY26 EPS guide to $1.75-$1.85? What's behind ACI's recent price weakness? How has ACI's debt-to-equity climbed to 9.3? ... Avg. Volume ... Alb…
- **[S6]** ACI DCF Valuation - Albertsons Companies Inc - Alpha Spread (web) — https://www.alphaspread.com/security/nyse/aci/dcf-valuation
  - 1. Present Value Calculation. Utilizing the DCF operating model, Albertsons Companies Inc's future cash flows are projected and then discounted using a chosen discount rate to d…
- **[S7]** Albertsons Companies, Inc. SEC 10-K Report — TradingView News (web) — https://www.tradingview.com/news/tradingview:f9afee7edba7d:0-albertsons-companies-inc-sec-10-k-report/
  - April 21, 2025 - Albertsons Companies, Inc., a leading food and drug retailer operating under well-known banners such as Albertsons, Safeway, and Vons, has released its Form 10-…
- **[S8]** Albertsons Companies, Inc. (ACI) Q3 2025 Earnings Call Transcript (web) — https://seekingalpha.com/article/4857769-albertsons-companies-inc-aci-q3-2025-earnings-call-transcript
  - Welcome to the Albertsons Companies' Third Quarter 2025 Earnings Conference Call, and thank you for standing by. [Operator Instructions] This call is being recorded. I would now…
- **[S9]** Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/ACI/
  - Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column NYSE …
- **[S10]** ACI 10-K (sec)
  - Item 1 chars=20216, Item 1A chars=10891, Item 7 chars=50000, ok=True, source=cache
- **[S11]** Item 1 Business summary (nlp)
  - ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, guidance, revenue, supply chain, customer, segment, product, service, market, o…
- **[S12]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, revenue, supply chain, customer, product, service, market, operations  - "…
- **[S13]** Item 7 summary (nlp)
  - ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, litigation, revenue, margin, supply chain, interest rate, customer, product, service, market, o…
- **[S14]** ACI Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=0.16356153928790162; zone=distress

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Base-case model equity value is negative - treat intrinsic-value output as stress/distress, not a buy signal.
- Base-case implies deep downside vs spot (<-70%); confirm whether near-term FCF normalization is appropriate for this business.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Options income (`income`)

# ACI — Planned Research Report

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
- Company: Albertsons Companies, Inc.
- Sector / industry: Consumer Defensive / Grocery Stores
- Price: 12.01
- 52-week range: $10.86 – $20.00
- Market cap: $5.83B
- Enterprise value: $21.22B
- Shares outstanding: 485.33M
- Beta: 0.188
- Book equity: $1.84B
- Revenue (latest): $83.17B
- EBITDA (latest): $3.40B
- Free cash flow (latest): $527.30M
- Operating income: $715.40M
- Operating margin: 0.9%
- EV / EBITDA: 6.2x
- ROIC: 4.5%
- FCF yield: 9.0%
- Debt / Equity: 8.330737392440911
- FCF / share: $1.09
- Revenue / share: $171.37

### Capital structure
- Cash: $198.60M
- Short-term debt: $485.10M
- Long-term debt: $8.05B
- Total debt: $15.30B
- Net debt: $15.10B
- Net debt / EBITDA: 4.4x
- Working capital: -$1.11B
- Total assets: $26.77B
- Total liabilities: $24.93B
- Retained earnings: $1.38B
- Current ratio: 0.9x

### Growth
- Revenue CAGR: 2.3%
- FCF CAGR: -9.0%
- Latest revenue YoY: 3.5%
- Latest FCF YoY: -29.6%

### Market expectations (yfinance, sparse)
- Mean target: $14.19
- Target range: $10.00 – $24.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | $83.17B | $2.37B | $1.84B | $527.30M | $3.40B | $8.05B | $198.60M | $7.85B | $217.40M |
| 2025 | $80.39B | $2.68B | $1.93B | $749.40M | $4.08B | $7.39B | $293.60M | $7.10B | $958.60M |
| 2024 | $79.24B | $2.66B | $2.03B | $628.20M | $4.53B | $7.39B | $188.70M | $7.20B | $1.30B |
| 2023 | $77.65B | $2.85B | $2.15B | $700.00M | $4.85B | $7.39B | $455.80M | $6.94B | $1.51B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/ACI_income_revenue_fcf.png)

## Web research — web_research

- Queries: Albertsons Companies, Inc. (ACI) stock news OR headline risk, Albertsons Companies, Inc. (ACI) earnings OR catalyst OR guidance
- Unique hits: 8
- Pages fetched: 2/3

### Web synthesis — web_research (rule-based fallback — LLM unavailable)
**Keyword hits:** revenue, supply chain, customer, product, service, market, operations

- [HIT] Albertsons Companies (ACI) Stock Price, News & Analysis | www.marketbeat.com | https://www.marketbeat.com/stocks/NYSE/ACI/ ACI Stock News Headlines.Albertsons Companies, Inc.
- The Company’s omnichannel approach and commitment to innovation are making it easier and more convenient for customers to shop, paving the way for profitable, sustainable growth.
- (ACI) earnings report: revenue, EPS, surprise, history, news and analysis.
- Volume 8,646,880 Market Cap (intraday) 5.829B Beta (5Y Monthly) 0.19 PE Ratio (TTM) 75.06 EPS (TTM) 0.16 Earnings Date (est.) Oct 13, 2026 Forward Dividend & Yield 0.68 (5.63%) Ex-Dividend Date Jul 24, 2026 1y Target Est 14.19 Albertsons Companies, Inc.
- The company's food and drug retail stores offer grocery products, general merchandise, health and beauty care products, pharmacy, vaccines, fuel, and other items and services.
- It also operates stores under various banners, including Albertsons, Safeway, Vons, Pavilions, Randalls, Tom Thumb, Carrs, Jewel-Osco, ACME, Shaw's, Star Market, United Supermarkets, Market Street, Haggen, Kings Food Markets, and Balducci's Food Lovers Market; and in-store pharmacies and branded coffee shops, fuel centers, distribution centers, and manufacturing facilities, as well as various digital platforms.
- All News Earnings Calls Press Releases SEC Filings Albertsons CEO Makes First-Ever Stock Purchase After Earnings Selloff Barrons.com • 9h ago Albertsons Unveils ACI Edge Restructuring, Raises Dividend 13% at Annual Meeting MarketBeat • 1d ago Albertsons CFO Sharon Mccollam Buys 9,000 Shares at $11.48.
- Motley Fool • 2d ago Albertsons® Companies Expands AI-Powered Grocery Shopping with New Safeway Plugin in ChatGPT Business Wire • 2d ago Albertsons CEO Susan Morris Buys $450,000 on the Open Market.

### Sources found
- [Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History](https://finance.yahoo.com/quote/ACI/)
  - Find the latest Albertsons Companies, Inc. (ACI) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Albertsons Companies (ACI) Stock Price, News & Analysis](https://www.marketbeat.com/stocks/NYSE/ACI/)
  - ACI Stock News Headlines.Albertsons Companies, Inc. (NYSE:ACI) announced its earnings results on Thursday, July, 23rd. The company reported $0.42 EPS for the…
- [Albertsons Companies, Inc. (ACI) Stock Price, Quote, News...](https://seekingalpha.com/symbol/ACI)
  - ACI Albertsons Companies, Inc. Stock Price & Overview.Albertsons Companies, Inc., through its subsidiaries, operates in the food and drug retail industry in …
- [ACI 21.71 2.65% - Stocknear](https://stocknear.com/stocks/ACI)
  - Get a real-time Albertsons Companies Inc. (ACI) stock chart, price quote with breaking news, financials, statistics, charts and more.
- [Albertsons Companies, Inc. - Investors](https://albertsons2021rd.q4web.com/investors/overview/default.aspx)
  - Corporate Overview As one of the largest food and drug retailers in the United States, Albertsons Companies operates stores to be locally great while being n…
- [Albertsons Companies, Inc. (ACI) Earnings Dates & Report - Seeking Alpha](https://seekingalpha.com/symbol/ACI/earnings)
  - Albertsons Companies, Inc. (ACI) earnings report: revenue, EPS, surprise, history, news and analysis.
- [Albertsons Companies, Inc. (ACI) Stock Earnings Call Transcripts ...](https://finance.yahoo.com/quote/ACI/earnings-calls/)
  - Yahoo Finance provides transcripts for the latest Albertsons Companies, Inc. (ACI) earnings call and access historical call transcripts to help inform your i…
- [Albertsons Companies, Inc. (ACI) Earnings Call Transcripts | Seeking Alpha](https://seekingalpha.com/symbol/ACI/earnings/transcripts)
  - All earnings call transcripts on Albertsons Companies, Inc. (ACI) stock. Read or listen to the conference call. Download the investor presentation - earnings…

### Search warnings
- news:Albertsons Companies, Inc. (ACI) stock news OR headline risk: No results found.
- news:Albertsons Companies, Inc. (ACI) earnings OR catalyst OR guidance: No results found.

## Put opportunities (heuristic) [S2]
- Expiration: 2026-09-11 (DTE 35)
- Candidates: 0
- ATM IV (est.): 40.4%
- IV rank: — (1 local samples)
- HV rank (20d realized): 98.5%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** ACI fundamentals (yfinance)
  - Albertsons Companies, Inc.: price=12.01, rev=83172500000.0, fcf=527300000.0, shares=485325683.0, rev_cagr=0.023167314193306865, ROIC=0.044689834361805784, FCF yield=0.0904651856…
- **[S2]** ACI put screen (yfinance_options)
  - Expiration 2026-09-11 (DTE 35): 0 candidates; IV=0.40430283203125, IV rank=None, HV rank=0.9851396058668752. Delta band approximated via % OTM when greeks are unavailable; IV ra…
- **[S3]** Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History (web) — https://finance.yahoo.com/quote/ACI/
  - Find the latest Albertsons Companies, Inc. (ACI) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S4]** Albertsons Companies (ACI) Stock Price, News & Analysis (web) — https://www.marketbeat.com/stocks/NYSE/ACI/
  - ACI Stock News Headlines.Albertsons Companies, Inc. (NYSE:ACI) announced its earnings results on Thursday, July, 23rd. The company reported $0.42 EPS for the quarter, missing th…
- **[S5]** Albertsons Companies, Inc. (ACI) Stock Price, Quote, News... (web) — https://seekingalpha.com/symbol/ACI
  - ACI Albertsons Companies, Inc. Stock Price & Overview.Albertsons Companies, Inc., through its subsidiaries, operates in the food and drug retail industry in the United States.
- **[S6]** ACI 21.71 2.65% - Stocknear (web) — https://stocknear.com/stocks/ACI
  - Get a real-time Albertsons Companies Inc. (ACI) stock chart, price quote with breaking news, financials, statistics, charts and more.
- **[S7]** Albertsons Companies, Inc. - Investors (web) — https://albertsons2021rd.q4web.com/investors/overview/default.aspx
  - Corporate Overview As one of the largest food and drug retailers in the United States, Albertsons Companies operates stores to be locally great while being nationally strong. Th…
- **[S8]** Albertsons Companies, Inc. (ACI) Earnings Dates & Report - Seeking Alpha (web) — https://seekingalpha.com/symbol/ACI/earnings
  - Albertsons Companies, Inc. (ACI) earnings report: revenue, EPS, surprise, history, news and analysis.
- **[S9]** Albertsons Companies, Inc. (ACI) Stock Earnings Call Transcripts ... (web) — https://finance.yahoo.com/quote/ACI/earnings-calls/
  - Yahoo Finance provides transcripts for the latest Albertsons Companies, Inc. (ACI) earnings call and access historical call transcripts to help inform your investment decisions.
- **[S10]** Albertsons Companies, Inc. (ACI) Earnings Call Transcripts | Seeking Alpha (web) — https://seekingalpha.com/symbol/ACI/earnings/transcripts
  - All earnings call transcripts on Albertsons Companies, Inc. (ACI) stock. Read or listen to the conference call. Download the investor presentation - earnings call slides.
- **[S11]** Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/ACI/
  - Albertsons Companies, Inc. (ACI) Stock Price, News, Quote & History - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column NYSE …
- **[S12]** Albertsons Companies (ACI) Stock Price, News & Analysis (web_page) — https://www.marketbeat.com/stocks/NYSE/ACI/
  - Albertsons Companies (ACI) Stock Price, News & Analysis Skip to main content → Iran War Shock: What I Was Told In That Private Meeting (From Banyan Hill Publishing) (Ad) Free AC…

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

# ACI — Planned Research Report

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
- Company: Albertsons Companies, Inc.
- Sector / industry: Consumer Defensive / Grocery Stores
- Price: 12.01
- 52-week range: $10.86 – $20.00
- Market cap: $5.83B
- Enterprise value: $21.22B
- Shares outstanding: 485.33M
- Beta: 0.188
- Book equity: $1.84B
- Revenue (latest): $83.17B
- EBITDA (latest): $3.40B
- Free cash flow (latest): $527.30M
- Operating income: $715.40M
- Operating margin: 0.9%
- EV / EBITDA: 6.2x
- ROIC: 4.5%
- FCF yield: 9.0%
- Debt / Equity: 8.330737392440911
- FCF / share: $1.09
- Revenue / share: $171.37

### Capital structure
- Cash: $198.60M
- Short-term debt: $485.10M
- Long-term debt: $8.05B
- Total debt: $15.30B
- Net debt: $15.10B
- Net debt / EBITDA: 4.4x
- Working capital: -$1.11B
- Total assets: $26.77B
- Total liabilities: $24.93B
- Retained earnings: $1.38B
- Current ratio: 0.9x

### Growth
- Revenue CAGR: 2.3%
- FCF CAGR: -9.0%
- Latest revenue YoY: 3.5%
- Latest FCF YoY: -29.6%

### Market expectations (yfinance, sparse)
- Mean target: $14.19
- Target range: $10.00 – $24.00
- Recommendation: hold

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | $83.17B | $2.37B | $1.84B | $527.30M | $3.40B | $8.05B | $198.60M | $7.85B | $217.40M |
| 2025 | $80.39B | $2.68B | $1.93B | $749.40M | $4.08B | $7.39B | $293.60M | $7.10B | $958.60M |
| 2024 | $79.24B | $2.66B | $2.03B | $628.20M | $4.53B | $7.39B | $188.70M | $7.20B | $1.30B |
| 2023 | $77.65B | $2.85B | $2.15B | $700.00M | $4.85B | $7.39B | $455.80M | $6.94B | $1.51B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/ACI_fast_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/ACI_fast_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/ACI_fast_base_fcf_path.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $12.01
- Base revenue: $83.17B
- Shares: 485.33M
- Net debt (Debt−Cash): $15.10B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-3.5%</td><td class="num">0.5%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$11.84B</td><td class="num">$-24.39</td><td class="num">-303.0%</td></tr><tr><td>base</td><td class="num">3.5%</td><td class="num">1.0%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">-$3.26B</td><td class="num">$-6.71</td><td class="num">-155.9%</td></tr><tr><td>bull</td><td class="num">10.5%</td><td class="num">4.0%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$63.26B</td><td class="num">$130.34</td><td class="num">985.3%</td></tr></tbody></table></div>

**Valuation Model Anomaly Warning (base):** model equity value is negative after net debt (-3,258,684,122) — likely net-debt overhang vs unadjusted FCF path; showing $-6.71/sh as a stress illustration.

**Valuation Model Anomaly Warning (base):** implied downside -156% is extreme versus spot.

**Valuation Model Anomaly Warning (bull):** implied upside 985% exceeds 300%. Often driven by normalized FCF margins on currently depressed cash flow or aggressive growth — see sensitivity matrix.

**Valuation Model Anomaly Warning (bear):** model equity value is negative after net debt (-11,835,225,465) — likely net-debt overhang vs unadjusted FCF path; showing $-24.39/sh as a stress illustration.

**Valuation Model Anomaly Warning (bear):** implied downside -303% is extreme versus spot.

### Assumption notes
- Base revenue growth seeded from historical rate (3.5%).


### Normalized DCF sensitivity matrix

> Growth ±30% crossed with FCF margin ±30% around the base path.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Growth case</th><th>Margin case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>growth−30%</td><td>margin−30%</td><td class="num">$-14.77</td><td class="num">-223%</td></tr>
<tr><td>growth−30%</td><td>base margin</td><td class="num">$-7.77</td><td class="num">-165%</td></tr>
<tr><td>growth−30%</td><td>margin+30%</td><td class="num">$-0.76</td><td class="num">-106%</td></tr>
<tr><td>base growth</td><td>margin−30%</td><td class="num">$-14.03</td><td class="num">-217%</td></tr>
<tr><td>base growth</td><td>base margin</td><td class="num">$-6.71</td><td class="num">-156%</td></tr>
<tr><td>base growth</td><td>margin+30%</td><td class="num">$0.60</td><td class="num">-95%</td></tr>
<tr><td>growth+30%</td><td>margin−30%</td><td class="num">$-13.27</td><td class="num">-210%</td></tr>
<tr><td>growth+30%</td><td>base margin</td><td class="num">$-5.62</td><td class="num">-147%</td></tr>
<tr><td>growth+30%</td><td>margin+30%</td><td class="num">$2.02</td><td class="num">-83%</td></tr>
</tbody></table></div>

### Base-case projected FCF

- Year 1: revenue $86.05B, FCF $860.50M (PV $782.28M)
- Year 2: revenue $89.03B, FCF $890.28M (PV $735.77M)
- Year 3: revenue $92.11B, FCF $921.08M (PV $692.02M)
- Year 4: revenue $95.30B, FCF $952.95M (PV $650.88M)
- Year 5: revenue $98.59B, FCF $985.93M (PV $612.18M)
- Terminal value $13.47B (PV $8.37B)

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-11 (DTE 35)
- Candidates: 0
- ATM IV (est.): 40.4%
- IV rank: — (1 local samples)
- HV rank (20d realized): 98.5%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** ACI fundamentals (yfinance)
  - Albertsons Companies, Inc.: price=12.01, rev=83172500000.0, fcf=527300000.0, shares=485325683.0, rev_cagr=0.023167314193306865, ROIC=0.044689834361805784, FCF yield=0.0904651856…
- **[S2]** ACI DCF valuation (dcf)
  - Base share price=-6.714427520655341, bull=130.34039309153334, bear=-24.386151154132516
- **[S3]** ACI put screen (yfinance_options)
  - Expiration 2026-09-11 (DTE 35): 0 candidates; IV=0.40430283203125, IV rank=None, HV rank=0.985139598428931. Delta band approximated via % OTM when greeks are unavailable; IV ran…

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Base-case model equity value is negative - treat intrinsic-value output as stress/distress, not a buy signal.
- Base-case implies deep downside vs spot (<-70%); confirm whether near-term FCF normalization is appropriate for this business.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.
