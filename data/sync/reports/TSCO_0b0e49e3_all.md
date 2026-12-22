# TSCO — Full research pack

> Not investment advice. Local research draft only.

**Templates:** memo, valuation, deep, income, fast
**Generated:** 2026-08-07T19:29:11.200754+00:00



---

# Template: Institutional deep dive (memo) (`memo`)

# TSCO — Planned Research Report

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
- Company: Tractor Supply Company
- Sector / industry: Consumer Cyclical / Specialty Retail
- Price: 34.27
- 52-week range: $28.36 – $62.89
- Market cap: $17.98B
- Enterprise value: $24.17B
- Shares outstanding: 524.45M
- Beta: 0.452
- Book equity: $2.58B
- Revenue (latest): $15.52B
- EBITDA (latest): $1.96B
- Free cash flow (latest): $740.49M
- Operating income: $1.47B
- Operating margin: 9.5%
- EV / EBITDA: 12.3x
- ROIC: 17.6%
- FCF yield: 4.1%
- Debt / Equity: 2.3022938504075285
- FCF / share: $1.41
- Revenue / share: $29.60

### Capital structure
- Cash: $194.11M
- Short-term debt: $455.29M
- Long-term debt: $1.76B
- Total debt: $5.94B
- Net debt: $5.75B
- Net debt / EBITDA: 2.9x
- Working capital: $893.35M
- Total assets: $10.93B
- Total liabilities: $8.35B
- Retained earnings: $7.52B
- Current ratio: 1.3x

### Growth
- Revenue CAGR: 3.0%
- FCF CAGR: 8.3%
- Latest revenue YoY: 4.3%
- Latest FCF YoY: 16.3%

### Market expectations (yfinance, sparse)
- Mean target: $35.52
- Target range: $28.00 – $46.00
- Recommendation: buy

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $15.52B | $1.64B | $894.77M | $740.49M | $1.96B | $1.76B | $194.11M | $1.57B | $1.10B |
| 2024 | $14.88B | $1.42B | $784.05M | $636.79M | $1.91B | $1.83B | $251.49M | $1.58B | $1.10B |
| 2023 | $14.56B | $1.33B | $753.88M | $580.15M | $1.87B | $1.73B | $397.07M | $1.33B | $1.11B |
| 2022 | $14.20B | $1.36B | $773.37M | $583.61M | $1.78B | $1.16B | $202.50M | $961.60M | $1.09B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/TSCO_memo_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/TSCO_memo_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/TSCO_memo_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/TSCO_memo_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/TSCO_memo_scenario_ranges.png)

### Normalized price vs peers
![Normalized price vs peers](/charts/TSCO_memo_peers_normalized.png)

## DCF valuation (base / bull / bear) [S3]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $34.27
- Base revenue: $15.52B
- Shares: 524.45M
- Net debt (Debt−Cash): $5.75B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-2.7%</td><td class="num">2.8%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$2.25B</td><td class="num">$-4.30</td><td class="num">-112.5%</td></tr><tr><td>base</td><td class="num">4.3%</td><td class="num">4.8%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$5.17B</td><td class="num">$9.87</td><td class="num">-71.2%</td></tr><tr><td>bull</td><td class="num">11.3%</td><td class="num">7.8%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$23.67B</td><td class="num">$45.13</td><td class="num">31.7%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (4.3%).

- _bear: model equity value is negative after net debt (-2,253,220,213); showing $-4.30/sh._

### Base-case projected FCF

- Year 1: revenue $16.19B, FCF $772.37M (PV $702.16M)
- Year 2: revenue $16.89B, FCF $805.63M (PV $665.81M)
- Year 3: revenue $17.62B, FCF $840.31M (PV $631.34M)
- Year 4: revenue $18.38B, FCF $876.49M (PV $598.66M)
- Year 5: revenue $19.17B, FCF $914.23M (PV $567.67M)
- Terminal value $12.49B (PV $7.76B)

## Valuation — EV/EBITDA scenarios [S2]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $34.27
- Net debt used: $5.75B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$1.37B</td><td class="num">9.2x</td><td class="num">$12.69B</td><td class="num">$6.94B</td><td class="num">$13.23</td></tr>
<tr><td>base</td><td class="num">$1.96B</td><td class="num">12.3x</td><td class="num">$24.17B</td><td class="num">$18.42B</td><td class="num">$35.12</td></tr>
<tr><td>bull</td><td class="num">$2.35B</td><td class="num">15.4x</td><td class="num">$36.25B</td><td class="num">$30.50B</td><td class="num">$58.16</td></tr>
</tbody></table></div>

- Base EBITDA seeded from latest reported/TTM figure (1,961,400,000).
- Base multiple seeded from current EV/EBITDA (12.3x).

## Scenario price ranges (headwinds & tailwinds) [S39]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $34.27
- Sparse Street mean target: $35.52
- Anchor multiple: 12.3x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $1.96B
- Probability-weighted midpoint: **$60.50** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 target=35.51852 rec= _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Competitive / pricing pressure** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Margin / cost headwind** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Operational / cyber risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $740.49M (yield 4.1%) _(source: fundamentals)_
- **Product / pricing power** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 target=35.51852 rec= _(source: fundamentals)_
- **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Contract / backlog wins** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Growth / execution upside** — ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market, op _(source: item_1)_
- **Capital returns / FCF inflection** — Tractor Supply (TSCO) Wins Analyst Confidence; Baird Raises Price Target to $67 Tractor Supply Company (NASDAQ:TSCO) is included among the 15 Dividend Growth Stocks with the Highes _(source: web)_
- **Multiple re-rating / Street upgrades** — Evercore ISI Upgrades Tractor Supply (TSCO) to Outperform, Raises Price Target... Tractor Supply Company (NASDAQ:TSCO) is included among the 15 Best Stocks to Buy for Medium Term.. _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.21 | 0.74x | 8.1x | $9.29 | $11.54 | $13.80 | -66% |
| base | 0.45 | 1.04x | 12.3x | $33.61 | $36.96 | $40.32 | +8% |
| bull | 0.34 | 1.23x | 28.9x | $108.61 | $121.90 | $135.19 | +256% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $9.29 – $13.80 (mid $11.54) · EBITDA $1.45B · multiple 8.1x
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Competitive / pricing pressure** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Margin / cost headwind** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Operational / cyber risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $33.61 – $40.32 (mid $36.96) · EBITDA $2.04B · multiple 12.3x
- Driver: **Positive free cash flow** — FCF $740.49M (yield 4.1%)
- Driver: **Product / pricing power** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $108.61 – $135.19 (mid $121.90) · EBITDA $2.41B · multiple 28.9x
- Driver: **Positive free cash flow** — FCF $740.49M (yield 4.1%)
- Driver: **Product / pricing power** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 
- Driver: **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Contract / backlog wins** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Growth / execution upside** — ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product,

### Method notes

- Item 1A risks weighted toward headwinds.
- Peer EV/EBITDA band 9.9x–30.4x (median 18.1x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S40]

**Ticker:** TSCO
**Primary model:** `z_double_prime`
**Z-score:** **4.00** — Safe zone (Z'')

### Medium-term read (18–36 months)

Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 4.21 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 4.00 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $10.93B |
| Total liabilities | $8.35B |
| Working capital | $893.3M |
| Current assets | $3.51B |
| Current liabilities | $2.61B |
| Retained earnings | $7.52B |
| EBIT / operating income | $1.47B |
| Sales / revenue | $15.52B |
| Market value of equity | $17.98B |
| Book equity | $2.58B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.082 |
| X2 | Retained earnings / Total assets | 0.688 |
| X3 | EBIT / Total assets | 0.134 |
| X4 | Market equity / Total liabilities | 2.152 |
| X4b | Book equity / Total liabilities (Z'') | 0.309 |
| X5 | Sales / Total assets | 1.420 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Consumer Cyclical / Specialty Retail) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Peer & factor comps

- Sector / industry: Consumer Cyclical / Specialty Retail
- Peers: AMZN, WMT, TGT, COST, HD

| Ticker | Mkt cap | EV/EBITDA | ND/EBITDA | Beta | 1y | 5y | Vol |
|---|---:|---:|---:|---:|---:|---:|---:|
| TSCO | $18.0B | 12.5x | 3.3x | 0.45 | -41.7% | -0.2% | 29.1% |
| AMZN | $2961.2B | 18.1x | 0.8x | 1.45 | 23.0% | 64.3% | 36.4% |
| WMT | $889.1B | 21.5x | 1.4x | 0.60 | 9.2% | 145.4% | 21.9% |
| TGT | — | 9.9x | 1.9x | 0.97 | 47.0% | -34.0% | 35.9% |
| COST | $419.7B | 30.4x | -0.1x | 0.86 | -2.6% | 126.7% | 22.9% |
| HD | — | 16.5x | 2.5x | 0.96 | -5.6% | 22.3% | 24.5% |

- Peer set (heuristic by sector/industry): AMZN, WMT, TGT, COST, HD
- Beta vs AMZN (daily, ~5y overlap): 0.20

_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._

## Earnings, guidance & revision catalysts

- Next earnings (calendar): 2026-10-22

| Date | EPS est | EPS actual | Surprise | 1-day move |
|---|---:|---:|---:|---:|
| 2026-10-22 | 0.41 | — | — | — |
| 2026-07-23 | 0.82 | 0.69 | -0.13 | 2.3% |
| 2026-04-21 | 0.34 | 0.31 | -0.03 | -1.5% |
| 2026-01-29 | 0.46 | 0.43 | -0.03 | -0.2% |
| 2025-10-23 | 0.48 | 0.49 | 0.01 | -0.1% |
| 2025-07-24 | 0.80 | 0.81 | 0.01 | -0.0% |
| 2025-04-24 | 0.37 | 0.34 | -0.03 | 1.9% |
| 2025-01-30 | 0.46 | 0.44 | -0.02 | 0.1% |
| 2024-10-24 | 0.45 | 0.45 | 0.00 | -0.6% |
| 2024-07-25 | 0.78 | 0.79 | 0.01 | 2.0% |
| 2024-04-25 | 0.34 | 0.37 | 0.03 | 3.3% |
| 2024-02-01 | 0.44 | 0.46 | 0.02 | -0.8% |

_EPS surprise vs 1-day move Pearson r=-0.175 (n=11, p≈0.594); treat as suggestive only._

_Guidance vs Street and adjusted EBITDA are often missing from free feeds; use web/SEC sections for narrative guidance._

## Recent SEC filings (10-Q / 8-K)

| Date | Form | Description |
|---|---|---|
| 2026-08-06 | 10-Q | [10-Q TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000059/tsco-20260627.htm) |
| 2026-08-06 | 8-K | [8-K TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000055/tsco-20260805.htm) |
| 2026-07-23 | 8-K | [8-K TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000052/tsco-20260723.htm) |
| 2026-05-28 | 8-K | [8-K TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000046/tsco-20260528.htm) |
| 2026-05-21 | 8-K | [8-K TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000039/tsco-20260519.htm) |
| 2026-05-15 | 8-K | [8-K TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000033/tsco-20260514.htm) |
| 2026-05-14 | 8-K | [8-K TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000028/tsco-20260513.htm) |
| 2026-05-07 | 10-Q | [10-Q TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000024/tsco-20260328.htm) |
| 2026-04-21 | 8-K | [8-K TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000020/tsco-20260421.htm) |
| 2026-02-19 | 10-K | [10-K](https://www.sec.gov/Archives/edgar/data/916365/000091636526000014/tsco-20251227.htm) |
| 2026-02-11 | 8-K | [8-K TRACTOR SUPPLY COMPANY](https://www.sec.gov/Archives/edgar/data/916365/000091636526000009/tsco-20260210.htm) |
| 2026-01-29 | 8-K | [8-K](https://www.sec.gov/Archives/edgar/data/916365/000091636526000005/tsco-20260129.htm) |

_Headlines/meta only — documents not fully parsed in this pass._

## Key driver analysis (quarterly)

Pearson / Spearman correlations of quarterly stock returns with fundamentals.

| Driver | Pearson r | p | n | Spearman ρ | p |
|---|---:|---:|---:|---:|---:|
| Revenue growth (YoY) | — | — | 1 | — | — |
| Free cash flow | 0.024 | 0.966 | 5 | 0.100 | 0.862 |
| FCF margin | 0.057 | 0.921 | 5 | 0.100 | 0.862 |
| Operating cash flow | 0.001 | 0.999 | 5 | -0.100 | 0.862 |
| Long-term debt level | -0.050 | 0.931 | 5 | -0.300 | 0.586 |
| EBITDA | 0.024 | 0.966 | 5 | 0.300 | 0.586 |
| Capex (abs) | -0.113 | 0.844 | 5 | 0.100 | 0.862 |

### Regime check (FCF)

- later: r=0.024 (n=5, p≈0.966)

- Correlations describe association, not causation.
- Small samples (especially regime splits) are directional only.
- Regime split at 2023-12-31 (sample midpoint); directional only.

## Executive summary

Tractor Supply Company (TSCO) trades near $34.27 with market cap $17.98B and EV $24.17B. Net debt is $5.75B (ND/EBITDA 2.93x). Latest revenue $15.52B, EBITDA $1.96B, FCF $740.49M; operating margin 9.5%.

**Goal focus:** Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers.

- **Moat / value prop:** Infer only from Item 1 Business below; do not invent switching costs or network effects.
- **Bull:** cash generation and strategic optionality re-rate equity as leverage falls and growth/mix improves.
- **Bear:** leverage and execution risk dominate; FCF fails to cover refinancing / reinvestment; equity stays debt-constrained.
- **12–18m focus:** balance-sheet trajectory, FCF vs leverage, and whether sparse street targets already price execution risk.

EV/EBITDA implied prices — bear $13.23 / base $35.12 / bull $58.16.

## Company setup & business model

**Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market, operations, network, subsidiary

- Our stores are located primarily in towns outlying major  metropolitan markets and in rural communities.
- We also offer an expanded assortment of products through the Tractor Supply mobile application and online atTractorSupply.com, Petsense.com, and Allivet.com.
- The Company has one reportable industry segment which is the retail sale of products that support the rural lifestyle.
- Our online selling websites and our mobile application offer an extended assortment of products beyond those offered in-store and drive traffic into our stores through our buy online and pickup in-store and ship to store programs.
- Our retail store locations and digital capabilities provide the convenience to allow our customers to engage with us anytime, anywhere, and in any way they choose.
- Business Strategy for Tractor Supply Company  We believe our sales and earnings growth is the result of executing our multi-year strategy, which includes the following key components:  Target Market  We are dedicated to fulfilling the lifestyle needs of recreational farmers, ranchers, homesteaders, animal and pet owners, and all those who enjoy living the rural lifestyle.
- Our distinct approach differentiates us from other retailers by concentrating our product assortment and services on these core customers.
- We provide a convenient shopping experience both in-store and online, focusing on needs-based, demand-driven product categories.
- Serving the rural lifestyle market, we act as a trip  consolidator for numerous needs-based requirements of farm, ranch, and rural customers.
- Additionally, we extend our legendary customer service to address the “Out Here” business-to-business market including larger farms, small to medium businesses and event spaces through our direct sales program.
- Customers  Our target customers are home, land, pet, animal and livestock owners who generally have above average income and below average cost of living.
- We seek to serve a customer base that primarily lives in towns outlying major metropolitan markets and in rural communities.
- This customer base includes recreational farmers, ranchers, and all those who enjoy living a rural inspired lifestyle.
- Customer Service  We are committed to providing our customers reliable product availability and a convenient, customer-centric experience across shopping channels.
- In our stores, we believe the ability of our motivated, well-trained team members to provide friendly, responsive and seasoned advice helps our customers find the right products to satisfy their everyday needs, as well as the specialty items needed to complete their rural lifestyle projects.
- We also engage with our customers through our e-commerce  websites and mobile application, which provide the opportunity to allow customers to shop anytime, anywhere, and in any way they choose, while delivering enhanced product information, research, and decision tools that support product selection and informational needs in specific subject areas.
- Additionally, we maintain a Customer Solutions Center at our Store Support Center located in Brentwood, Tennessee, to support our in-store and online customers, as well as our store team members.
- We  believe this commitment to customer service promotes strong customer loyalty through personalized experiences and provides convenience that our customers expect, which drives repeat shopping experiences.
- We use a third-party provider to survey and measure our level of customer service.
- This process allows customers to provide feedback on their shopping experience.
- Based on the third-party provider’s data, we believe our customer satisfaction scores are among the best-in-class.
- We carefully evaluate the feedback we receive from our customers and implement improvements at both the Company and the individual store level based on that feedback.
- Stores are strategically arranged to provide an open environment for optimal product placement and visual display.
- In addition, these layouts allow for departmental space to be easily reallocated and visual displays to be changed for seasonal products and promotions.
- Display and product placement information is routinely sent to stores to ensure quality and uniformity  among the stores, and our Field Activity Support Teams (“FAST”) are dedicated to support the stores in creating an enhanced in-store experience for our customers through best-in-class merchandising execution.
- Our store layouts and visual displays are designed to provide our customers a feeling of familiarity and convenience to enhance the shopping experience.
- Informative signs are located in key product categories to conveniently assist customers with purchasing decisions and merchandise  location.
- These signs provide customers with a comparison of product qualities, clear pricing, useful information regarding product benefits, and suggestions for appropriate accessories.

_Source: latest 10-K Item 1 (Business), summarized locally._

## Quality of earnings

- Revenue: $15.52B; Rev YoY 4.3%; Rev CAGR 3.0%. Organic vs inorganic / customer concentration: not quantified in free-data pack — check Item 1 / MD&A.
- Margins: operating 9.5%; FCF $740.49M (FCF YoY 16.3%, FCF CAGR 8.3%); FCF yield 4.1%; ROIC 17.6%.
- Net income vs FCF (newest first):
  - 2025-12-31: NI $1.10B vs FCF $740.49M
  - 2024-12-31: NI $1.10B vs FCF $636.79M
  - 2023-12-31: NI $1.11B vs FCF $580.15M
  - 2022-12-31: NI $1.09B vs FCF $583.61M
- Latest FCF − NI = -$355.60M. Persistent FCF >> NI can reflect non-cash charges / WC; FCF << NI warrants working-capital or capitalization scrutiny in filings.
- Aggressive revenue recognition / capitalized costs: not evidenced in structured data — mark unknown unless MD&A / notes flag it.

## Financial health

- Capital structure: total debt $5.94B, cash $194.11M, net debt $5.75B, ND/EBITDA 2.93x, D/E 2.3022938504075285, book equity $2.58B.
- Liquidity / WC: working capital $893.35M, current ratio 1.3416964721820928; total assets $10.93B, total liabilities $8.35B.
- Interest coverage (EBIT / interest): interest expense not systematically in free pack — mark unavailable.
- Altman Z: 4.004283853801149 (safe; model=z_double_prime). Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

## Valuation assumptions

- DCF framing: spot $34.27, base revenue $15.52B, shares 524449616.0, net debt $5.75B.
- DCF bear: revenue growth -2.7%, FCF margin 2.8%, WACC 12.0%, terminal g 1.5% → share $-4.30.
- DCF base: revenue growth 4.3%, FCF margin 4.8%, WACC 10.0%, terminal g 2.5% → share $9.87.
- DCF bull: revenue growth 11.3%, FCF margin 7.8%, WACC 9.0%, terminal g 3.0% → share $45.13.
- EV/EBITDA bear: EBITDA $1.37B × 9.2410948914041 → equity $6.94B, share $13.23.
- EV/EBITDA base: EBITDA $1.96B × 12.321459855205465 → equity $18.42B, share $35.12.
- EV/EBITDA bull: EBITDA $2.35B × 15.40182481900683 → equity $30.50B, share $58.16.
- Peer multiples (heuristic set AMZN, WMT, TGT, COST, HD): TSCO EV/EBITDA=12.512301918942294; AMZN EV/EBITDA=18.147489759514702; WMT EV/EBITDA=21.48452060364434; TGT EV/EBITDA=9.892189514860977; COST EV/EBITDA=30.40262060830055.
- P/E and P/S vs history: often sparse in free data — do not invent multiples.

## Variant perception

- **Consensus frame (sparse):** recommendation=buy, mean target=35.51852.
- **Bear:** leverage and execution risk dominate; cash generation fails to cover refinancing / reinvestment; equity remains constrained by net debt.
- **Bull:** cash-flow and strategic optionality re-rate the equity as leverage falls and growth/mix improves.
- **Middle:** returns may track free-cash-flow more than headline revenue — verify with driver analysis tab.

## Catalysts & monitoring

- Next earnings window (calendar): 2026-10-22
- Peer tape to watch: AMZN, WMT, TGT, COST, HD
- Monitor: FCF vs net debt, leverage (ND/EBITDA), refinancing headlines, material 8-K strategy updates, and margin / WC trends next print.
- Recent filing: 10-Q on 2026-08-06 — 10-Q TRACTOR SUPPLY COMPANY
- Recent filing: 8-K on 2026-08-06 — 8-K TRACTOR SUPPLY COMPANY
- Recent filing: 8-K on 2026-07-23 — 8-K TRACTOR SUPPLY COMPANY
- Recent filing: 8-K on 2026-05-28 — 8-K TRACTOR SUPPLY COMPANY
- Recent filing: 8-K on 2026-05-21 — 8-K TRACTOR SUPPLY COMPANY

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
| Guidance / outlook | Forward cash/earnings path | Tractor Supply (TSCO) Stock Forecast & Price Target TSCO's current price target is $39.31. Learn why top analysts are making this stock forecast for Tractor Supply at MarketBeat. | Tractor Supply (TSCO) Stock Forecast & Price Target |
| Margin / EBITDA | Mix and operating leverage | TSCO Q4 Deep Dive: Discretionary Weakness, Weather Impacts, and Strategic Initiatives Shape Results - The Globe and Mail January 29, 2026 - Looking ahead, our analyst team will be | TSCO Q4 Deep Dive: Discretionary Weakness, Weather Impacts, and Strategic Initiatives Shape Results - The Globe and Mail |

_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._

## Catalyst calendar

| Window | Catalyst | Notes |
|---|---|---|
| 2026-10-22 | Earnings | Next report date from yfinance calendar |
| 2026-08-06 | 10-Q | 10-Q TRACTOR SUPPLY COMPANY |
| 2026-08-06 | 8-K | 8-K TRACTOR SUPPLY COMPANY |
| 2026-07-23 | 8-K | 8-K TRACTOR SUPPLY COMPANY |
| 2026-05-28 | 8-K | 8-K TRACTOR SUPPLY COMPANY |
| 2026-05-21 | 8-K | 8-K TRACTOR SUPPLY COMPANY |
| 2026-05-15 | 8-K | 8-K TRACTOR SUPPLY COMPANY |
| 2026-05-14 | 8-K | 8-K TRACTOR SUPPLY COMPANY |
| 2026-05-07 | 10-Q | 10-Q TRACTOR SUPPLY COMPANY |
| 2026-04-21 | 8-K | 8-K TRACTOR SUPPLY COMPANY |
| 2026-02-19 | 10-K | 10-K |
| 2026-02-11 | 8-K | 8-K TRACTOR SUPPLY COMPANY |
| 2026-01-29 | 8-K | 8-K |
| January 29, 2026 | Web event | TSCO Q4 Deep Dive: Discretionary Weakness, Weather Impacts, and Strategic Initiatives Shape Results - The Globe and Mail |
| January 31, 2026 | Web event | TSCO Q4 Deep Dive: Discretionary Weakness, Weather Impacts, and Strategic Initiatives Shape Results |
| January 31, 2026 | Web event | TSCO Q4 Deep Dive: Discretionary Weakness, Weather Impacts, and Strategic Initiatives Shape Results |
| April 21, 2026 | Web event | Tractor Supply Stock Guidance | NASDAQ:TSCO | Benzinga |
| June 27, 2026 | Web event | Tractor Supply Company - Tractor Supply Company Reports Second Quarter ... |
| Feb 17, 2026 | Web event | Tractor Supply Company (TSCO) Down 4.8% - Weiss Ratings |
| Mar 25, 2026 | Web event | 3 Reasons to Sell TSCO and 1 Stock to Buy Instead - StockStory |
| Jul 24, 2026 | Web event | Tractor Supply's Removal of Long-Term Targets Resets Bar, Morgan ... |
| June 27, 2026 | Web event | Tractor Supply Q2 profit hit by Petsense charges - TSCO - Stock Titan |
| May 21, 2026 | Web event | tsco-20260519 - SEC.gov |

## Web research — web_analysts

- Queries: TSCO analyst price target, Tractor Supply Company stock rating OR consensus OR upgrade OR downgrade, TSCO Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers analyst, TSCO guidance OR investor day OR catalyst
- Unique hits: 22
- Pages fetched: 3/3

### Web synthesis — web_analysts (rule-based fallback — LLM unavailable)
**Keyword hits:** guidance, revenue, margin, supply chain, customer, product, service, market

- [HIT] Tractor Supply (TSCO) Stock Forecast & Price Target | www.marketbeat.com | https://www.marketbeat.com/stocks/NASDAQ/TSCO/forecast/ TSCO's current price target is $39.31.
- Learn why top analysts are making this stock forecast for Tractor Supply at MarketBeat.
- [HIT] Tractor Supply Company (TSCO) Stock Forecast & Price Targets | stockanalysis.com | https://stockanalysis.com/stocks/tsco/forecast/ Stock forecasts and analyst price target predictions for Tractor Supply Company (TSCO) stock, with detailed revenue and earnings estimates.
- | www.marketbeat.com | https://www.marketbeat.com/articles/3-discounted-stocks-with-strong-rebound-potential/ Tractor Supply Company NASDAQ: TSCO is a specialty retailer that caters to farmers and other hobbyists who are part of the rural lifestyle market.
- [HIT] Yahoo Finance - Stock Market Live, Quotes, Business & Finance News | finance.yahoo.com | https://finance.yahoo.com/ At Yahoo Finance, you get free stock quotes, up-to-date news, portfolio management resources, international market data, social interaction and mortgage rates that help you manage your financial life.Most active penny stocks.
- [HIT] Tractor Supply: The Market Got It Wrong Twice (Rating Upgrade) | Seeking Alpha | https://seekingalpha.com/article/4916402-tractor-supply-the-market-got-it-wrong-twice-rating-upgrade Tractor Supply Co.
- TSCO's Q1 saw modest 3.6% revenue growth, with comp sales up just 0.5% and operating income down 6%, driven by external consumer pressures.
- [HIT] TSCO Q4 Deep Dive: Discretionary Weakness, Weather Impacts, and Strategic Initiatives Shape Results - The Globe and Mail | www.theglobeandmail.com | https://www.theglobeandmail.com/investing/markets/stocks/TSCO/pressreleases/37329739/tsco-q4-deep-dive-discretionary-weakness-weather-impacts-and-strategic-initiatives-shape-results/ January 29, 2026 - Looking ahead, our analyst team will be closely monitoring (1) the pace and productivity of new store openings, (2) the ramp-up of direct sales and final mile delivery initiatives, and (3) gross margin performance as cost management and supply chain efficiencies are tested against ongoing tariff and promotional pressures.

### Sources found
- [Tractor Supply (TSCO) Stock Forecast & Price Target](https://www.marketbeat.com/stocks/NASDAQ/TSCO/forecast/)
  - TSCO's current price target is $39.31. Learn why top analysts are making this stock forecast for Tractor Supply at MarketBeat.
- [What is the current Price Target and Forecast for Tractor Supply Co. (TSCO)](https://www.zacks.com/stock/research/TSCO/price-target-stock-forecast)
  - Price Target Based on short-term price targets offered by 27 analysts, the average price target for Tractor Supply comes to $36.56. The forecasts range from …
- [Tractor Supply Company (TSCO) Stock Forecast & Price Targets](https://stockanalysis.com/stocks/tsco/forecast/)
  - Stock forecasts and analyst price target predictions for Tractor Supply Company (TSCO) stock, with detailed revenue and earnings estimates.
- [Tractor Supply Company (TSCO) Analyst Insights, Price Targets ...](https://finance.yahoo.com/quote/TSCO/analyst-insights/)
  - Yahoo Finance provides the latest analyst insights, price targets, and recommendations on Tractor Supply Company (TSCO) to help inform your investment strategy.
- [Tractor Supply (TSCO) Wins Analyst Confidence; Baird Raises Price Target to $67](https://finance.yahoo.com/news/tractor-supply-tsco-wins-analyst-231843698.html)
  - Tractor Supply Company (NASDAQ:TSCO) is included among the 15 Dividend Growth Stocks with the Highes...
- [Why Analysts See Tesco (LSE:TSCO) Differently After The Latest Price Target...](https://finance.yahoo.com/news/why-analysts-see-tesco-lse-210641702.html)
  - Tesco is back in focus after analysts revised their price target, reflecting a fresh take on what...
- [How The Story Behind Tesco (LSE:TSCO) Is Shifting As Analysts Rework Their...](https://finance.yahoo.com/news/story-behind-tesco-lse-tsco-050741241.html)
  - Tesco’s latest price target reset is more of a fine tune than a rewrite, with the modelled fair valu...
- [Evercore ISI Upgrades Tractor Supply (TSCO) to Outperform, Raises Price Target...](https://finance.yahoo.com/news/evercore-isi-upgrades-tractor-supply-053522985.html)
  - Tractor Supply Company (NASDAQ:TSCO) is included among the 15 Best Stocks to Buy for Medium Term....
- [TSCO, LEN, HD Stocks Near 52-Week Lows: Time to Buy the Dip?](https://www.marketbeat.com/articles/3-discounted-stocks-with-strong-rebound-potential/)
  - Tractor Supply Company NASDAQ: TSCO is a specialty retailer that caters to farmers and other hobbyists who are part of the rural lifestyle market. That TSCO …
- [Tractor Supply Company Stock 12‑Month... — TradingView News](https://www.tradingview.com/news/tradingview:9ce8a3cfbb22f:0-tractor-supply-company-stock-12-month-price-target-cut-to-37-92-implies-29-upside/)
  - According to estimates from 26 analysts, Tractor Supply Company stock's average price target has fallen from $38.12 to $37.92, with forecasts ranging from $3…
- [Yahoo Finance - Stock Market Live, Quotes, Business & Finance News](https://finance.yahoo.com/)
  - At Yahoo Finance, you get free stock quotes, up-to-date news, portfolio management resources, international market data, social interaction and mortgage rate…
- [tractorupply.com](https://www.tractorupply.com/)
  - Tractor Supply Co.

### Search warnings
- news:TSCO Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers analyst: No results found.

## Web research — web_drivers

- Queries: TSCO Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers, Tractor Supply Company TSCO outlook OR catalyst OR commodity OR uranium OR rare earth OR vanadium, TSCO sector drivers OR market demand, Tractor Supply Company TSCO backlog OR contract OR refinancing OR leverage
- Unique hits: 15
- Pages fetched: 2/3

### Web synthesis — web_drivers (rule-based fallback — LLM unavailable)
**Keyword hits:** revenue, customer, service, market

- [HIT] Tractor Supply (TSCO) Institutional Ownership 2026 | www.marketbeat.com | https://www.marketbeat.com/stocks/NASDAQ/TSCO/institutional-ownership/ View TSCO institutional ownership (13F) transactions at MarketBeat.Institutional investors have sold a total of 59,092,366 shares in the last 24 months.
- [HIT] Tractor Supply Company Common Stock (TSCO) Institutional Holdings | www.nasdaq.com | https://www.nasdaq.com/market-activity/stocks/tsco/institutional-holdings About Institutional Holdings.
- [HIT] Tractor Supply Company (TSCO) Stock Forecast & Price Targets | stockanalysis.com | https://stockanalysis.com/stocks/tsco/forecast/ Stock forecasts and analyst price target predictions for Tractor Supply Company (TSCO) stock, with detailed revenue and earnings estimates.
- [HIT] Tractor Supply Company (TSCO) - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/TSCO/analysis/ See Tractor Supply Company (TSCO) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- Market cap is $29.08B with a dividend yield ...
- Low High TSCO Average Market Volatility Industry.
- | finance.yahoo.com | https://finance.yahoo.com/markets/stocks/articles/tsco-cuts-2026-outlook-demand-170600599.html 2 hours ago ...
- | finance.yahoo.com | https://finance.yahoo.com/markets/stocks/articles/tractor-supply-apos-removal-long-135240821.html Jul 24, 2026 ...

### Sources found
- [Tractor Supply (TSCO) Institutional Ownership 2026](https://www.marketbeat.com/stocks/NASDAQ/TSCO/institutional-ownership/)
  - View TSCO institutional ownership (13F) transactions at MarketBeat.Institutional investors have sold a total of 59,092,366 shares in the last 24 months. This…
- [TSCO Institutional Ownership](https://www.quiverquant.com/stock/TSCO/institutions/)
  - View the latest changes in ownership of Tractor Supply Co (TSCO) by institutional investors.Recent picks made for TSCO stock on CNBC. Top ETF Holders. ETFs w…
- [Tractor Supply Company Common Stock (TSCO) Institutional Holdings](https://www.nasdaq.com/market-activity/stocks/tsco/institutional-holdings)
  - About Institutional Holdings. Nasdaq provides the ownership stake information in a company, including the number of shares held by those institutions in a fi…
- [TRACTOR SUPPLY CO (TSCO) Institutional Ownership and...](https://www.secform4.com/institution-holders/916365.html)
  - TRACTOR SUPPLY CO (TSCO) Sec Form 13F Institutional Ownership and Shareholders, Stock Holders.Institutional investors with $100 million or more in holdings a…
- [Tractor Supply Company (TSCO) Stock Price, News, Quote & History ...](https://finance.yahoo.com/quote/TSCO/)
  - Find the latest Tractor Supply Company (TSCO) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Tractor Supply Company - Tractor Supply Company Reports Second Quarter ...](https://corporate.tractorsupply.com/newsroom/news-releases/news-releases-details/2026/Tractor-Supply-Company-Reports-Second-Quarter-2026-Financial-Results-Updates-Fiscal-Year-2026-Outlook/default.aspx)
  - Tractor Supply Company (NASDAQ: TSCO) , the largest rural lifestyle retailer in the United States (the “Company”), today reported financial results for its s…
- [Tractor Supply Company (TSCO) Stock Forecast & Price Targets](https://stockanalysis.com/stocks/tsco/forecast/)
  - Stock forecasts and analyst price target predictions for Tractor Supply Company (TSCO) stock, with detailed revenue and earnings estimates.
- [Tractor Supply Company (TSCO) - Yahoo Finance](https://finance.yahoo.com/quote/TSCO/analysis/)
  - See Tractor Supply Company (TSCO) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- [Tractor Supply Company (TSCO) Down 4.8% - Weiss Ratings](https://weissratings.com/en/instant-news-alerts/tractor-supply-company-tsco-down-4-8-time-to-get-out-while-ahead)
  - Feb 17, 2026 ... ... Market cap is $29.08B with a dividend yield ... sector, specifically serving the Consumer Discretionary Distribution and Retail industry.
- [3 Reasons to Sell TSCO and 1 Stock to Buy Instead - StockStory](https://stockstory.org/us/stocks/nasdaq/tsco/news/buy-or-sell/3-reasons-to-sell-tsco-and-1-stock-to-buy-instead)
  - Mar 25, 2026 ... This fell short of our benchmark for the consumer retail sector. Tractor Supply Quarterly Revenue. 2. Flat Same-Store Sales Indicate Weak De…
- [Tractor Supply (Nasdaq:TSCO) - Stock Analysis - Simply Wall St](https://simplywall.st/stocks/us/retail/nasdaq-tsco/tractor-supply)
  - ... demand despite broader sales pressure from high fuel costs and weak sentiment. ... Price Volatility. Low High TSCO Average Market Volatility Industry. Data.
- [TSCO Cuts 2026 Outlook as Demand Weakens and Higher Costs ...](https://finance.yahoo.com/markets/stocks/articles/tsco-cuts-2026-outlook-demand-170600599.html)
  - 2 hours ago ... Tractor Supply Company TSCO followed a second-quarter earnings miss with a sizable cut to its 2026 outlook and the withdrawal of its ...

### Search warnings
- news:TSCO Institutional deep dive: thesis, priced-in scenarios, catalysts, falsifiers: No results found.
- news:Tractor Supply Company TSCO outlook OR catalyst OR commodity OR uranium OR rare earth OR vanadium: No results found.
- news:TSCO sector drivers OR market demand: No results found.
- news:Tractor Supply Company TSCO backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S27]
- Extraction OK: True
- Item 1 chars: 46545
- Item 1A chars: 50000
- Item 7 chars: 43587
- Meta: {'accession_number': '0000916365-26-000014', 'filing_date': '2026-02-19', 'source': 'edgartools', 'path': 'C:\\DevWork\\equity_research_agent\\data\\filings\\TSCO_10k.txt'}

## Qualitative analysis (local LLM)

_Item 1 Business summary mode: rule_based (see Company setup & business model)._

### Item 1A — Risk Factors (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, interest rate, customer, product, service, market, operations, network

- Certain risks of which we are currently aware and deem to be material are described below.
- If any of the events or circumstances described in the following risk factors occur, our business, financial condition or results of operations may significantly suffer, and the trading price of our common stock could decline.
- These risk factors should be read in conjunction with the other information in this Annual Report on Form 10-K.
- Strategic and Competitive Risks  We may be unable to increase sales at our existing stores.
- “Management's Discussion and Analysis of Financial Condition and Results of Operations” for a further discussion of comparable store sales.
- Various factors affect the comparable store sales at our existing stores, including, among others, the general retail sales environment, our ability to efficiently source and distribute  products, global supply chain disruptions, changes in our merchandise assortment, competition, proximity of our locations to one another or to the locations of other competing retailers, increased presence of online retailers, current economic conditions, customer satisfaction with our products, retail pricing, the timing of promotional events, the release of new merchandise, the success of marketing programs, weather conditions, and our ability to attract and retain qualified team members.
- Our merchandising and marketing initiatives may not provide expected results.
- We believe our past performance has been based upon, and future success will depend in part upon, the ability to develop and execute merchandising initiatives with effective marketing programs.


### Item 7 — MD&A (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, uncertainty, regulation, revenue, margin, supply chain, customer, product, service, market, operations, network

- and Analysis of Financial Condition and Results of Operations  The following discussion and analysis is intended to provide the reader with information that will assist in understanding the significant factors affecting our consolidated operating results, financial condition, liquidity, and capital resources during the two-year period ended December 27, 2025 (our fiscal years 2025 and 2024).
- For a comparison of our results of operations for fiscal year December 28, 2024 and December 30, 2023, see “Part II, Item 7.
- Management’s Discussion and Analysis of  Financial Condition and Results of Operations” of our Annual Report on Form 10-K for the fiscal year ended December 28, 2024, filed with the SEC on February 20, 2025.
- See “Forward-Looking Statements and Information” and “Risk Factors” included elsewhere in this report.
- Tractor Supply also uses certain non-GAAP measures that fall within the meaning of Securities and Exchange Commission Regulation G and Regulation S-K Item 10(e), which may provide users of the financial information with additional meaningful comparison to prior reported results.
- We believe this information is useful in providing period-to-period comparisons of the results of our continuing operations.
- Our  stores are located primarily in towns outlying major metropolitan markets and in rural communities.
- Through our stores and e-commerce channels, we offer the following comprehensive selection of merchandise:  • Livestock, Equine & Agriculture: livestock and equine feed & equipment, poultry, fencing, and sprayers & chemicals;  • Companion Animal: food, treats and equipment for dogs, cats, and other small animals as well as dog wellness;  • Seasonal & Recreation: tractor & rider, lawn & garden, bird feeding, power equipment, and other recreational products;  •Truck, Tool, & Hardware: truck accessories, trailers, generators, lubricants, batteries, and hardware and tools; and  • Clothing, Gift, & Décor: clothing, footwear, toys, snacks, and decorative merchandise.


## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** TSCO fundamentals (yfinance)
  - Tractor Supply Company: price=34.27, rev=15524046000.0, fcf=740489000.0, shares=524449616.0, rev_cagr=0.030047957019021077, ROIC=0.1761554722350172, FCF yield=0.04119432256208055
- **[S2]** TSCO EV/EBITDA valuation (multiples)
  - Base implied price=35.1197232261869, multiple=12.321459855205465
- **[S3]** TSCO DCF valuation (dcf)
  - Base share price=9.867409313315937, bull=45.12762228850141, bear=-4.296352108010068
- **[S4]** TSCO peer comps (peers)
  - Peers: AMZN, WMT, TGT, COST, HD; rows=6
- **[S5]** TSCO earnings history (earnings)
  - rows=12; next=2026-10-22
- **[S6]** Tractor Supply (TSCO) Stock Forecast & Price Target (web) — https://www.marketbeat.com/stocks/NASDAQ/TSCO/forecast/
  - TSCO's current price target is $39.31. Learn why top analysts are making this stock forecast for Tractor Supply at MarketBeat.
- **[S7]** What is the current Price Target and Forecast for Tractor Supply Co. (TSCO) (web) — https://www.zacks.com/stock/research/TSCO/price-target-stock-forecast
  - Price Target Based on short-term price targets offered by 27 analysts, the average price target for Tractor Supply comes to $36.56. The forecasts range from a low of $28.00 to a…
- **[S8]** Tractor Supply Company (TSCO) Stock Forecast & Price Targets (web) — https://stockanalysis.com/stocks/tsco/forecast/
  - Stock forecasts and analyst price target predictions for Tractor Supply Company (TSCO) stock, with detailed revenue and earnings estimates.
- **[S9]** Tractor Supply Company (TSCO) Analyst Insights, Price Targets ... (web) — https://finance.yahoo.com/quote/TSCO/analyst-insights/
  - Yahoo Finance provides the latest analyst insights, price targets, and recommendations on Tractor Supply Company (TSCO) to help inform your investment strategy.
- **[S10]** Tractor Supply (TSCO) Wins Analyst Confidence; Baird Raises Price Target to $67 (web) — https://finance.yahoo.com/news/tractor-supply-tsco-wins-analyst-231843698.html
  - Tractor Supply Company (NASDAQ:TSCO) is included among the 15 Dividend Growth Stocks with the Highes...
- **[S11]** Why Analysts See Tesco (LSE:TSCO) Differently After The Latest Price Target... (web) — https://finance.yahoo.com/news/why-analysts-see-tesco-lse-210641702.html
  - Tesco is back in focus after analysts revised their price target, reflecting a fresh take on what...
- **[S12]** How The Story Behind Tesco (LSE:TSCO) Is Shifting As Analysts Rework Their... (web) — https://finance.yahoo.com/news/story-behind-tesco-lse-tsco-050741241.html
  - Tesco’s latest price target reset is more of a fine tune than a rewrite, with the modelled fair valu...
- **[S13]** Evercore ISI Upgrades Tractor Supply (TSCO) to Outperform, Raises Price Target... (web) — https://finance.yahoo.com/news/evercore-isi-upgrades-tractor-supply-053522985.html
  - Tractor Supply Company (NASDAQ:TSCO) is included among the 15 Best Stocks to Buy for Medium Term....
- **[S14]** Tractor Supply (TSCO) Stock Forecast and Price Target 2026 (web_page) — https://www.marketbeat.com/stocks/NASDAQ/TSCO/forecast/
  - Tractor Supply (TSCO) Stock Forecast and Price Target 2026 Skip to main content → Trump Takes Emergency Action - Plus Elon Musk's New Venture (From Altimetry) (Ad) Free TSCO Sto…
- **[S15]** What is the current Price Target and Forecast for Tractor Supply Co. (TSCO) (web_page) — https://www.zacks.com/stock/research/TSCO/price-target-stock-forecast
  - Pardon Our Interruption As you were browsing something about your browser made us think you were a bot. There are a few reasons this might happen: You're a power user moving thr…
- **[S16]** Tractor Supply Company (TSCO) Stock Forecast & Price Targets (web_page) — https://stockanalysis.com/stocks/tsco/forecast/
  - Tractor Supply Company (TSCO) Stock Forecast & Price Targets Collapse Tractor Supply Company (TSCO) NASDAQ: TSCO · Real-Time Price · USD Full Chart Watchlist Alerts Compare 34.2…
- **[S17]** Tractor Supply (TSCO) Institutional Ownership 2026 (web) — https://www.marketbeat.com/stocks/NASDAQ/TSCO/institutional-ownership/
  - View TSCO institutional ownership (13F) transactions at MarketBeat.Institutional investors have sold a total of 59,092,366 shares in the last 24 months. This volume of shares so…
- **[S18]** TSCO Institutional Ownership (web) — https://www.quiverquant.com/stock/TSCO/institutions/
  - View the latest changes in ownership of Tractor Supply Co (TSCO) by institutional investors.Recent picks made for TSCO stock on CNBC. Top ETF Holders. ETFs with the largest esti…
- **[S19]** Tractor Supply Company Common Stock (TSCO) Institutional Holdings (web) — https://www.nasdaq.com/market-activity/stocks/tsco/institutional-holdings
  - About Institutional Holdings. Nasdaq provides the ownership stake information in a company, including the number of shares held by those institutions in a firm, along with recen…
- **[S20]** TRACTOR SUPPLY CO (TSCO) Institutional Ownership and... (web) — https://www.secform4.com/institution-holders/916365.html
  - TRACTOR SUPPLY CO (TSCO) Sec Form 13F Institutional Ownership and Shareholders, Stock Holders.Institutional investors with $100 million or more in holdings are required to repor…
- **[S21]** Tractor Supply Company (TSCO) Stock Price, News, Quote & History ... (web) — https://finance.yahoo.com/quote/TSCO/
  - Find the latest Tractor Supply Company (TSCO) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S22]** Tractor Supply Company - Tractor Supply Company Reports Second Quarter ... (web) — https://corporate.tractorsupply.com/newsroom/news-releases/news-releases-details/2026/Tractor-Supply-Company-Reports-Second-Quarter-2026-Financial-Results-Updates-Fiscal-Year-2026-Outlook/default.aspx
  - Tractor Supply Company (NASDAQ: TSCO) , the largest rural lifestyle retailer in the United States (the “Company”), today reported financial results for its second quarter ended …
- **[S23]** Tractor Supply Company (TSCO) Stock Forecast & Price Targets (web) — https://stockanalysis.com/stocks/tsco/forecast/
  - Stock forecasts and analyst price target predictions for Tractor Supply Company (TSCO) stock, with detailed revenue and earnings estimates.
- **[S24]** Tractor Supply Company (TSCO) - Yahoo Finance (web) — https://finance.yahoo.com/quote/TSCO/analysis/
  - See Tractor Supply Company (TSCO) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- **[S25]** Tractor Supply (TSCO) Institutional Ownership 2026 (web_page) — https://www.marketbeat.com/stocks/NASDAQ/TSCO/institutional-ownership/
  - Tractor Supply (TSCO) Institutional Ownership 2026 Skip to main content → Louis Navellier: My #1 AI stock for 2026 (name & ticker inside) (From InvestorPlace) (Ad) Free TSCO Sto…
- **[S26]** TSCO | Tractor Supply Co Institutional Ownership (web_page) — https://www.quiverquant.com/stock/TSCO/institutions/
  - TSCO | Tractor Supply Co Institutional Ownership Skip to Main Content Tractor Supply Co TSCO Real Time Price USD N/A N/A N/A ... Trade TSCO ... Overview Financials Forecast Insi…
- **[S27]** TSCO 10-K (sec)
  - Item 1 chars=46545, Item 1A chars=50000, Item 7 chars=43587, ok=True, source=edgartools
- **[S28]** TSCO 10-Q 2026-08-06 (sec) — https://www.sec.gov/Archives/edgar/data/916365/000091636526000059/tsco-20260627.htm
  - 10-Q TRACTOR SUPPLY COMPANY
- **[S29]** TSCO 8-K 2026-08-06 (sec) — https://www.sec.gov/Archives/edgar/data/916365/000091636526000055/tsco-20260805.htm
  - 8-K TRACTOR SUPPLY COMPANY
- **[S30]** TSCO 8-K 2026-07-23 (sec) — https://www.sec.gov/Archives/edgar/data/916365/000091636526000052/tsco-20260723.htm
  - 8-K TRACTOR SUPPLY COMPANY
- **[S31]** TSCO 8-K 2026-05-28 (sec) — https://www.sec.gov/Archives/edgar/data/916365/000091636526000046/tsco-20260528.htm
  - 8-K TRACTOR SUPPLY COMPANY
- **[S32]** TSCO 8-K 2026-05-21 (sec) — https://www.sec.gov/Archives/edgar/data/916365/000091636526000039/tsco-20260519.htm
  - 8-K TRACTOR SUPPLY COMPANY
- **[S33]** TSCO 8-K 2026-05-15 (sec) — https://www.sec.gov/Archives/edgar/data/916365/000091636526000033/tsco-20260514.htm
  - 8-K TRACTOR SUPPLY COMPANY
- **[S34]** TSCO 8-K 2026-05-14 (sec) — https://www.sec.gov/Archives/edgar/data/916365/000091636526000028/tsco-20260513.htm
  - 8-K TRACTOR SUPPLY COMPANY
- **[S35]** TSCO 10-Q 2026-05-07 (sec) — https://www.sec.gov/Archives/edgar/data/916365/000091636526000024/tsco-20260328.htm
  - 10-Q TRACTOR SUPPLY COMPANY
- **[S36]** Item 1 Business summary (nlp)
  - ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market,…
- **[S37]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber…
- **[S38]** Item 7 summary (nlp)
  - ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, regulation, revenue, margin, supply chain, customer, product, service, market, ope…
- **[S39]** TSCO scenario price ranges (scenarios)
  - ok=True; base mid=36.962974560362724; headwinds=5; tailwinds=7
- **[S40]** TSCO Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=4.004283853801149; zone=safe
- **[S41]** TSCO driver analysis (drivers)
  - ok=True; drivers=7
- **[S42]** TSCO memo sections (memo)
  - mode=rules; proxies=2

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Base-case implies deep downside vs spot (<-70%); confirm whether near-term FCF normalization is appropriate for this business.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Valuation (DCF + Street + drivers) (`valuation`)

# TSCO — Planned Research Report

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
- Company: Tractor Supply Company
- Sector / industry: Consumer Cyclical / Specialty Retail
- Price: 34.275
- 52-week range: $28.36 – $62.89
- Market cap: $17.98B
- Enterprise value: $24.17B
- Shares outstanding: 524.45M
- Beta: 0.452
- Book equity: $2.58B
- Revenue (latest): $15.52B
- EBITDA (latest): $1.96B
- Free cash flow (latest): $740.49M
- Operating income: $1.47B
- Operating margin: 9.5%
- EV / EBITDA: 12.3x
- ROIC: 17.6%
- FCF yield: 4.1%
- Debt / Equity: 2.3022938504075285
- FCF / share: $1.41
- Revenue / share: $29.60

### Capital structure
- Cash: $194.11M
- Short-term debt: $455.29M
- Long-term debt: $1.76B
- Total debt: $5.94B
- Net debt: $5.75B
- Net debt / EBITDA: 2.9x
- Working capital: $893.35M
- Total assets: $10.93B
- Total liabilities: $8.35B
- Retained earnings: $7.52B
- Current ratio: 1.3x

### Growth
- Revenue CAGR: 3.0%
- FCF CAGR: 8.3%
- Latest revenue YoY: 4.3%
- Latest FCF YoY: 16.3%

### Market expectations (yfinance, sparse)
- Mean target: $35.52
- Target range: $28.00 – $46.00
- Recommendation: buy

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $15.52B | $1.64B | $894.77M | $740.49M | $1.96B | $1.76B | $194.11M | $1.57B | $1.10B |
| 2024 | $14.88B | $1.42B | $784.05M | $636.79M | $1.91B | $1.83B | $251.49M | $1.58B | $1.10B |
| 2023 | $14.56B | $1.33B | $753.88M | $580.15M | $1.87B | $1.73B | $397.07M | $1.33B | $1.11B |
| 2022 | $14.20B | $1.36B | $773.37M | $583.61M | $1.78B | $1.16B | $202.50M | $961.60M | $1.09B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/TSCO_valuation_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/TSCO_valuation_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/TSCO_valuation_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/TSCO_valuation_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/TSCO_valuation_scenario_ranges.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $34.27
- Base revenue: $15.52B
- Shares: 524.45M
- Net debt (Debt−Cash): $5.75B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-2.7%</td><td class="num">2.8%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$2.25B</td><td class="num">$-4.30</td><td class="num">-112.5%</td></tr><tr><td>base</td><td class="num">4.3%</td><td class="num">4.8%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$5.17B</td><td class="num">$9.87</td><td class="num">-71.2%</td></tr><tr><td>bull</td><td class="num">11.3%</td><td class="num">7.8%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$23.67B</td><td class="num">$45.13</td><td class="num">31.7%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (4.3%).

- _bear: model equity value is negative after net debt (-2,253,220,213); showing $-4.30/sh._

### Base-case projected FCF

- Year 1: revenue $16.19B, FCF $772.37M (PV $702.16M)
- Year 2: revenue $16.89B, FCF $805.63M (PV $665.81M)
- Year 3: revenue $17.62B, FCF $840.31M (PV $631.34M)
- Year 4: revenue $18.38B, FCF $876.49M (PV $598.66M)
- Year 5: revenue $19.17B, FCF $914.23M (PV $567.67M)
- Terminal value $12.49B (PV $7.76B)

## Valuation — EV/EBITDA scenarios [S3]

> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast.

- Spot: $34.27
- Net debt used: $5.75B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">EBITDA</th><th class="num">EV/EBITDA</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$1.37B</td><td class="num">9.2x</td><td class="num">$12.69B</td><td class="num">$6.94B</td><td class="num">$13.23</td></tr>
<tr><td>base</td><td class="num">$1.96B</td><td class="num">12.3x</td><td class="num">$24.17B</td><td class="num">$18.42B</td><td class="num">$35.12</td></tr>
<tr><td>bull</td><td class="num">$2.35B</td><td class="num">15.4x</td><td class="num">$36.25B</td><td class="num">$30.50B</td><td class="num">$58.16</td></tr>
</tbody></table></div>

- Base EBITDA seeded from latest reported/TTM figure (1,961,400,000).
- Base multiple seeded from current EV/EBITDA (12.3x).

## Scenario price ranges (headwinds & tailwinds) [S28]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $34.27
- Sparse Street mean target: $35.52
- Anchor multiple: 12.3x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $1.96B
- Probability-weighted midpoint: **$40.00** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 target=35.51852 rec= _(source: fundamentals)_
- **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Competitive / pricing pressure** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Margin / cost headwind** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Operational / cyber risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_

### Tailwinds (bull-case fuel)

- **Positive free cash flow** — FCF $740.49M (yield 4.1%) _(source: fundamentals)_
- **Product / pricing power** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 target=35.51852 rec= _(source: fundamentals)_
- **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Contract / backlog wins** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, i _(source: item_1a)_
- **Growth / execution upside** — ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market, op _(source: item_1)_
- **Capital returns / FCF inflection** — DA Davidson Lowers Price Target on Tractor Supply (TSCO). Here is Why With an annual dividend yield of 3.12%, Tractor Supply Company (NASDAQ:TSCO) is included among the 12 Best NAS _(source: web)_
- **Multiple re-rating / Street upgrades** — Wolfe Research Stock Recommendations & Analyst Ratings 2026 View the latest stock recommendations issued by analysts at Wolfe Research. This page tracks publicly reported analyst u _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.21 | 0.74x | 8.1x | $9.29 | $11.54 | $13.80 | -66% |
| base | 0.45 | 1.04x | 12.3x | $33.61 | $36.96 | $40.32 | +8% |
| bull | 0.34 | 1.23x | 15.8x | $54.33 | $61.59 | $68.84 | +80% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $9.29 – $13.80 (mid $11.54) · EBITDA $1.45B · multiple 8.1x
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Competitive / pricing pressure** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Margin / cost headwind** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Operational / cyber risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $33.61 – $40.32 (mid $36.96) · EBITDA $2.04B · multiple 12.3x
- Driver: **Positive free cash flow** — FCF $740.49M (yield 4.1%)
- Driver: **Product / pricing power** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 
- Driver: **Regulatory / legal risk** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $54.33 – $68.84 (mid $61.59) · EBITDA $2.41B · multiple 15.8x
- Driver: **Positive free cash flow** — FCF $740.49M (yield 4.1%)
- Driver: **Product / pricing power** — sector=Consumer Cyclical industry=Specialty Retail revenue=15524046000.0 ebitda=1961400000.0 fcf=740489000.0 net_debt=5748786000.0 nd_ebitda=2.9309605383909454 
- Driver: **Margin expansion / cost takeout** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Contract / backlog wins** — ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, su
- Driver: **Growth / execution upside** — ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product,

### Method notes

- Item 1A risks weighted toward headwinds.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S29]

**Ticker:** TSCO
**Primary model:** `z_double_prime`
**Z-score:** **4.00** — Safe zone (Z'')

### Medium-term read (18–36 months)

Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 4.21 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 4.00 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $10.93B |
| Total liabilities | $8.35B |
| Working capital | $893.3M |
| Current assets | $3.51B |
| Current liabilities | $2.61B |
| Retained earnings | $7.52B |
| EBIT / operating income | $1.47B |
| Sales / revenue | $15.52B |
| Market value of equity | $17.98B |
| Book equity | $2.58B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.082 |
| X2 | Retained earnings / Total assets | 0.688 |
| X3 | EBIT / Total assets | 0.134 |
| X4 | Market equity / Total liabilities | 2.152 |
| X4b | Book equity / Total liabilities (Z'') | 0.309 |
| X5 | Sales / Total assets | 1.420 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Consumer Cyclical / Specialty Retail) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Web research — web_analysts

- Queries: TSCO analyst price target, Tractor Supply Company stock rating OR consensus OR upgrade OR downgrade, TSCO Estimate intrinsic value under base / bull / bear scenarios analyst
- Unique hits: 19
- Pages fetched: 1/3

### Web synthesis — web_analysts (rule-based fallback — LLM unavailable)
**Keyword hits:** revenue, customer, product, service, market

- [HIT] Tractor Supply (TSCO) Stock Forecast and Price Target 2026 | www.marketbeat.com | https://www.marketbeat.com/stocks/NASDAQ/TSCO/forecast/ TSCO's current price target is $47.19.
- Learn why top analysts are making this stock forecast for Tractor Supply at MarketBeat.Tractor Supply - Analysts' Recommendations and Stock Price Forecast (2026).
- How MarketBeat Calculates Price Target and Consensus Rating.
- [HIT] Analysts Offer Insights on Consumer Cyclical Companies: Booking Holdings (BKNG), Tractor Supply (TSCO) and Modine (MOD) | The Globe and Mail | https://www.theglobeandmail.com/investing/markets/stocks/TSCO/pressreleases/3693023/analysts-offer-insights-on-consumer-cyclical-companies-booking-holdings-bkng-tractor-supply-tsco-and-modine-mod/ Detailed price information for Tractor Supply Company (TSCO-Q) from The Globe and Mail including charting and trades.
- [HIT] Analysts Are Neutral on Top Consumer Cyclical Stocks: Sonoco Products (SON), Tractor Supply (TSCO) | The Globe and Mail | https://www.theglobeandmail.com/investing/markets/stocks/TSCO/pressreleases/3461093/analysts-are-neutral-on-top-consumer-cyclical-stocks-sonoco-products-son-tractor-supply-tsco/ Detailed price information for Tractor Supply Company (TSCO-Q) from The Globe and Mail including charting and trades.
- [HIT] Tractor Supply: The Future Remains Unclear | Seeking Alpha | https://seekingalpha.com/article/4926247-tractor-supply-the-future-remains-unclear Tractor Supply Company continues to face short-term headwinds, with disappointing earnings and revenue misses.
- [HIT] Wolfe Research Stock Recommendations & Analyst Ratings 2026 | www.marketbeat.com | https://www.marketbeat.com/ratings/by-issuer/wolfe-research-stock-recommendations/ View the latest stock recommendations issued by analysts at Wolfe Research.
- [HIT] Yahoo Finance - Stock Market Live, Quotes, Business & Finance News | finance.yahoo.com | https://finance.yahoo.com/ At Yahoo Finance, you get free stock quotes, up-to-date news, portfolio management resources, international market data, social interaction and mortgage rates that help you manage your financial life.Most active penny stocks.

### Sources found
- [Tractor Supply (TSCO) Stock Forecast, Price Targets and Analysts...](https://www.tipranks.com/stocks/tsco/forecast)
  - Analyze Forecast. Average Price Target. $37.00.The highest, average, and lowest price target of all analysts. Click on ‘Top Analysts’ to focus on the best pe…
- [Tractor Supply Analyst Ratings and Price Targets | NASDAQ:TSCO](https://www.benzinga.com/quote/tsco/analyst-ratings)
  - The latest price target for Tractor Supply (NASDAQ:TSCO) was reported by Mizuho on July 9, 2026. The analyst firm set a price target for $32.00 expecting TSC…
- [Tractor Supply (TSCO) Stock Forecast and Price Target 2026](https://www.marketbeat.com/stocks/NASDAQ/TSCO/forecast/)
  - TSCO's current price target is $47.19. Learn why top analysts are making this stock forecast for Tractor Supply at MarketBeat.Tractor Supply - Analysts' Reco…
- [Tractor Supply Company (TSCO) Analyst Insights, Price Targets...](https://finance.yahoo.com/quote/TSCO/analyst-insights/)
  - Price Action Lowers. Price Target 45 -> 40. Top Analysts. Yahoo Finance’s Top Analysts section provides an objective scorecard to evaluate the accuracy of Wa…
- [Analysts Offer Insights on Consumer Cyclical Companies: Booking Holdings (BKNG), Tractor Supply (TSCO) and Modine (MOD)](https://www.theglobeandmail.com/investing/markets/stocks/TSCO/pressreleases/3693023/analysts-offer-insights-on-consumer-cyclical-companies-booking-holdings-bkng-tractor-supply-tsco-and-modine-mod/)
  - Detailed price information for Tractor Supply Company (TSCO-Q) from The Globe and Mail including charting and trades.
- [Analysts Are Neutral on Top Consumer Cyclical Stocks: Sonoco Products (SON), Tractor Supply (TSCO)](https://www.theglobeandmail.com/investing/markets/stocks/TSCO/pressreleases/3461093/analysts-are-neutral-on-top-consumer-cyclical-stocks-sonoco-products-son-tractor-supply-tsco/)
  - Detailed price information for Tractor Supply Company (TSCO-Q) from The Globe and Mail including charting and trades.
- [DA Davidson Lowers Price Target on Tractor Supply (TSCO). Here is Why](https://www.insidermonkey.com/blog/da-davidson-lowers-price-target-on-tractor-supply-tsco-here-is-why-1790095/)
  - With an annual dividend yield of 3.12%, Tractor Supply Company (NASDAQ:TSCO) is included among the 12 Best NASDAQ Stocks to Buy for Dividends. Tractor Supply…
- [Tractor Supply: The Future Remains Unclear](https://seekingalpha.com/article/4926247-tractor-supply-the-future-remains-unclear)
  - Tractor Supply Company continues to face short-term headwinds, with disappointing earnings and revenue misses. Learn why TSCO stock is a hold.
- [Tractor Supply Company Stock 12‑Month... — TradingView News](https://www.tradingview.com/news/tradingview:9ce8a3cfbb22f:0-tractor-supply-company-stock-12-month-price-target-cut-to-37-92-implies-29-upside/)
  - According to estimates from 26 analysts, Tractor Supply Company stock's average price target has fallen from $38.12 to $37.92, with forecasts ranging from $3…
- [Wolfe Research Stock Recommendations & Analyst Ratings 2026](https://www.marketbeat.com/ratings/by-issuer/wolfe-research-stock-recommendations/)
  - View the latest stock recommendations issued by analysts at Wolfe Research. This page tracks publicly reported analyst upgrades and downgrades, buy/hold/sell…
- [Yahoo Finance - Stock Market Live, Quotes, Business & Finance News](https://finance.yahoo.com/)
  - At Yahoo Finance, you get free stock quotes, up-to-date news, portfolio management resources, international market data, social interaction and mortgage rate…
- [Tractor Supply Stock Forecast Shows... | DividendStocks.com](https://www.dividendstocks.com/articles/tractor-supply-stock-forecast-shows-deepening-moat/)
  - Tractor Supply Stock Rating. Nineteen analysts with current ratings or ratings less than one year old (many are less than six months old) have the stock pegg…

### Search warnings
- news:TSCO Estimate intrinsic value under base / bull / bear scenarios analyst: No results found.

## Web research — web_drivers

- Queries: TSCO Estimate intrinsic value under base / bull / bear scenarios, Tractor Supply Company TSCO outlook OR catalyst OR commodity OR uranium OR rare earth OR vanadium, TSCO sector drivers OR market demand
- Unique hits: 16
- Pages fetched: 3/3

### Web synthesis — web_drivers (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, guidance, capex, revenue, margin, product, market

- | vcpscanner.com | https://vcpscanner.com/valuation/tsco/dcf Tractor Supply Company (TSCO) appears fair — DCF Model intrinsic value $34.27 vs market price $29.36 (12% upside).
- Is TSCO a long-term buy?Tractor Supply Company (TSCO) reported disappointing Q2 earnings, missing revenue and EPS estimates, which led to a revised outlook and further stock declines.
- [HIT] Tractor Supply Co's (TSCO) Outlook - CSIMarket | csimarket.com | https://csimarket.com/stocks/TSCO-Outlook.html Tractor Supply Co News.
- View the TSCO premarket stock price ahead of the market session or assess the after hours quote.
- [HIT] Tractor Supply's (TSCO) Life Out Here Strategy Steals the Show | Nasdaq | www.nasdaq.com | https://www.nasdaq.com/articles/tractor-supplys-tsco-life-out-here-strategy-steals-the-show Sturdy demand for everyday merchandise, including consumable, usable and edible products as well as robust summer seasonal categories have been the key drivers.
- The Zacks Rank #2 (Buy) company has a market capitalization of $25.3 billion.
- [HIT] Tractor Supply (TSCO) Still Looks Like a Market-Share Retailer, Not a Rural Consumer Trade - Alphastreet | news.alphastreet.com | https://news.alphastreet.com/tractor-supply-tsco-still-looks-like-a-market-share-retailer-not-a-rural-consumer-trade/ June 5, 2026 - Companion animal deserves attention because management called out softer demand trends, category shifts, and an unfavorable product mix there.
- If that category stabilizes while the other four major categories keep growing, the broader market-share ...

### Sources found
- [Tractor Supply Company (TSCO) DCF Valuation — Intrinsic Value & Fair ...](https://vcpscanner.com/valuation/tsco/dcf)
  - Tractor Supply Company (TSCO) appears fair — DCF Model intrinsic value $34.27 vs market price $29.36 (12% upside). Bear/base/bull scenarios, reverse model, a…
- [Bull Base Bear Valuation for One Stock | Model Reef](https://modelreef.io/resources/articles/stock-valuation/how-to-create-a-bull-base-bear-valuation-for-one-stock-scenario-driven-intrinsic-value)
  - Build a bull, base, and bear valuation for one stock with clear drivers, scenario ranges, implied multiples, and decision rules you can defend.
- [Free Intrinsic Value Calculator – DCF for US Stocks](https://vcpscanner.com/valuation)
  - Free US stock screener and valuation tool for 5,800+ stocks. Calculate intrinsic value with a DCF model, adjustable growth and discount rates, and Bear, Base…
- [TSCO Intrinsic Value: Is it Undervalued? Fair Value Calculation (2026)](https://tradestie.com/stocks/TSCO/intrinsic-value/)
  - Is TSCO undervalued? Our Intrinsic Value model calculates a Fair Value of $35.82 (Implied Upside: 21.1%). See the full DCF analysis.
- [Tractor Supply Company (TSCO) Stock Price, News... - Yahoo Finance](https://finance.yahoo.com/quote/TSCO/)
  - Tractor Supply Company (TSCO). Is TSCO a long-term buy?Tractor Supply Company (TSCO) reported disappointing Q2 earnings, missing revenue and EPS estimates, w…
- [Tractor Supply Co's (TSCO) Outlook - CSIMarket](https://csimarket.com/stocks/TSCO-Outlook.html)
  - Tractor Supply Co News. TSCO's Outlook.Tractor Supply Company, Nasdaq: TSCO, a leading retailer catering to rural lifestyles in the US, has released its fina…
- [TSCO - Tractor Supply Company Stock Price - Barchart.com](https://www.barchart.com/stocks/quotes/TSCO)
  - Tractor Supply Company stocks price quote with latest real-time prices, charts, financials, latest news, technical analysis and opinions.
- [Tractor Supply Stock Price Today | NASDAQ: TSCO... - Investing.com](https://www.investing.com/equities/tractor-supply-company)
  - Tractor Supply Company (TSCO). Tractor Supply Company stock price live, this page displays NASDAQ TSCO stock exchange data. View the TSCO premarket stock pri…
- [Tractor Supply's (TSCO) Life Out Here Strategy Steals the Show | Nasdaq](https://www.nasdaq.com/articles/tractor-supplys-tsco-life-out-here-strategy-steals-the-show)
  - Sturdy demand for everyday merchandise, including consumable, usable and edible products as well as robust summer seasonal categories have been the key drive…
- [Tractor Supply (TSCO) Still Looks Like a Market-Share Retailer, Not a Rural Consumer Trade - Alphastreet](https://news.alphastreet.com/tractor-supply-tsco-still-looks-like-a-market-share-retailer-not-a-rural-consumer-trade/)
  - June 5, 2026 - Companion animal deserves attention because management called out softer demand trends, category shifts, and an unfavorable product mix there.…
- [Tractor Supply (TSCO) Research Report - StockStory](https://stockstory.org/us/stocks/nasdaq/tsco)
  - August 21, 2023 - Its weak sales growth and declining returns on capital show its demand and profits are shrinking.― StockStory Analyst Team ... Tractor Supp…
- [Tractor Supply Stock: Is TSCO Underperforming the Consumer Discretionary Sector?](https://www.barchart.com/story/news/2419735/tractor-supply-stock-is-tsco-underperforming-the-consumer-discretionary-sector)
  - June 11, 2026 - Tractor Supply has considerably underperformed the Consumer Discretionary sector over the past year, but analysts are cautiously optimistic a…

### Search warnings
- news:TSCO Estimate intrinsic value under base / bull / bear scenarios: No results found.
- news:Tractor Supply Company TSCO outlook OR catalyst OR commodity OR uranium OR rare earth OR vanadium: No results found.

## SEC filing [S24]
- Extraction OK: True
- Item 1 chars: 46545
- Item 1A chars: 50000
- Item 7 chars: 43587
- Meta: {'source': 'cache', 'path': 'C:\\DevWork\\equity_research_agent\\data\\filings\\TSCO_10k.txt'}

## Company setup & business model

**Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market, operations, network, subsidiary

- Our stores are located primarily in towns outlying major  metropolitan markets and in rural communities.
- We also offer an expanded assortment of products through the Tractor Supply mobile application and online atTractorSupply.com, Petsense.com, and Allivet.com.
- The Company has one reportable industry segment which is the retail sale of products that support the rural lifestyle.
- Our online selling websites and our mobile application offer an extended assortment of products beyond those offered in-store and drive traffic into our stores through our buy online and pickup in-store and ship to store programs.
- Our retail store locations and digital capabilities provide the convenience to allow our customers to engage with us anytime, anywhere, and in any way they choose.
- Business Strategy for Tractor Supply Company  We believe our sales and earnings growth is the result of executing our multi-year strategy, which includes the following key components:  Target Market  We are dedicated to fulfilling the lifestyle needs of recreational farmers, ranchers, homesteaders, animal and pet owners, and all those who enjoy living the rural lifestyle.
- Our distinct approach differentiates us from other retailers by concentrating our product assortment and services on these core customers.
- We provide a convenient shopping experience both in-store and online, focusing on needs-based, demand-driven product categories.
- Serving the rural lifestyle market, we act as a trip  consolidator for numerous needs-based requirements of farm, ranch, and rural customers.
- Additionally, we extend our legendary customer service to address the “Out Here” business-to-business market including larger farms, small to medium businesses and event spaces through our direct sales program.
- Customers  Our target customers are home, land, pet, animal and livestock owners who generally have above average income and below average cost of living.
- We seek to serve a customer base that primarily lives in towns outlying major metropolitan markets and in rural communities.
- This customer base includes recreational farmers, ranchers, and all those who enjoy living a rural inspired lifestyle.
- Customer Service  We are committed to providing our customers reliable product availability and a convenient, customer-centric experience across shopping channels.
- In our stores, we believe the ability of our motivated, well-trained team members to provide friendly, responsive and seasoned advice helps our customers find the right products to satisfy their everyday needs, as well as the specialty items needed to complete their rural lifestyle projects.
- We also engage with our customers through our e-commerce  websites and mobile application, which provide the opportunity to allow customers to shop anytime, anywhere, and in any way they choose, while delivering enhanced product information, research, and decision tools that support product selection and informational needs in specific subject areas.
- Additionally, we maintain a Customer Solutions Center at our Store Support Center located in Brentwood, Tennessee, to support our in-store and online customers, as well as our store team members.
- We  believe this commitment to customer service promotes strong customer loyalty through personalized experiences and provides convenience that our customers expect, which drives repeat shopping experiences.
- We use a third-party provider to survey and measure our level of customer service.
- This process allows customers to provide feedback on their shopping experience.
- Based on the third-party provider’s data, we believe our customer satisfaction scores are among the best-in-class.
- We carefully evaluate the feedback we receive from our customers and implement improvements at both the Company and the individual store level based on that feedback.
- Stores are strategically arranged to provide an open environment for optimal product placement and visual display.
- In addition, these layouts allow for departmental space to be easily reallocated and visual displays to be changed for seasonal products and promotions.
- Display and product placement information is routinely sent to stores to ensure quality and uniformity  among the stores, and our Field Activity Support Teams (“FAST”) are dedicated to support the stores in creating an enhanced in-store experience for our customers through best-in-class merchandising execution.
- Our store layouts and visual displays are designed to provide our customers a feeling of familiarity and convenience to enhance the shopping experience.
- Informative signs are located in key product categories to conveniently assist customers with purchasing decisions and merchandise  location.
- These signs provide customers with a comparison of product qualities, clear pricing, useful information regarding product benefits, and suggestions for appropriate accessories.

_Source: latest 10-K Item 1 (Business), summarized locally._

## Qualitative analysis (local LLM)

### Item 1 — Business (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market, operations, network, subsidiary

- Our stores are located primarily in towns outlying major  metropolitan markets and in rural communities.
- We also offer an expanded assortment of products through the Tractor Supply mobile application and online atTractorSupply.com, Petsense.com, and Allivet.com.
- The Company has one reportable industry segment which is the retail sale of products that support the rural lifestyle.
- Our online selling websites and our mobile application offer an extended assortment of products beyond those offered in-store and drive traffic into our stores through our buy online and pickup in-store and ship to store programs.
- Our retail store locations and digital capabilities provide the convenience to allow our customers to engage with us anytime, anywhere, and in any way they choose.
- Business Strategy for Tractor Supply Company  We believe our sales and earnings growth is the result of executing our multi-year strategy, which includes the following key components:  Target Market  We are dedicated to fulfilling the lifestyle needs of recreational farmers, ranchers, homesteaders, animal and pet owners, and all those who enjoy living the rural lifestyle.
- Our distinct approach differentiates us from other retailers by concentrating our product assortment and services on these core customers.
- We provide a convenient shopping experience both in-store and online, focusing on needs-based, demand-driven product categories.
- Serving the rural lifestyle market, we act as a trip  consolidator for numerous needs-based requirements of farm, ranch, and rural customers.
- Additionally, we extend our legendary customer service to address the “Out Here” business-to-business market including larger farms, small to medium businesses and event spaces through our direct sales program.
- Customers  Our target customers are home, land, pet, animal and livestock owners who generally have above average income and below average cost of living.
- We seek to serve a customer base that primarily lives in towns outlying major metropolitan markets and in rural communities.
- This customer base includes recreational farmers, ranchers, and all those who enjoy living a rural inspired lifestyle.
- Customer Service  We are committed to providing our customers reliable product availability and a convenient, customer-centric experience across shopping channels.
- In our stores, we believe the ability of our motivated, well-trained team members to provide friendly, responsive and seasoned advice helps our customers find the right products to satisfy their everyday needs, as well as the specialty items needed to complete their rural lifestyle projects.
- We also engage with our customers through our e-commerce  websites and mobile application, which provide the opportunity to allow customers to shop anytime, anywhere, and in any way they choose, while delivering enhanced product information, research, and decision tools that support product selection and informational needs in specific subject areas.
- Additionally, we maintain a Customer Solutions Center at our Store Support Center located in Brentwood, Tennessee, to support our in-store and online customers, as well as our store team members.
- We  believe this commitment to customer service promotes strong customer loyalty through personalized experiences and provides convenience that our customers expect, which drives repeat shopping experiences.
- We use a third-party provider to survey and measure our level of customer service.
- This process allows customers to provide feedback on their shopping experience.
- Based on the third-party provider’s data, we believe our customer satisfaction scores are among the best-in-class.
- We carefully evaluate the feedback we receive from our customers and implement improvements at both the Company and the individual store level based on that feedback.
- Stores are strategically arranged to provide an open environment for optimal product placement and visual display.
- In addition, these layouts allow for departmental space to be easily reallocated and visual displays to be changed for seasonal products and promotions.
- Display and product placement information is routinely sent to stores to ensure quality and uniformity  among the stores, and our Field Activity Support Teams (“FAST”) are dedicated to support the stores in creating an enhanced in-store experience for our customers through best-in-class merchandising execution.
- Our store layouts and visual displays are designed to provide our customers a feeling of familiarity and convenience to enhance the shopping experience.
- Informative signs are located in key product categories to conveniently assist customers with purchasing decisions and merchandise  location.
- These signs provide customers with a comparison of product qualities, clear pricing, useful information regarding product benefits, and suggestions for appropriate accessories.


### Item 1A — Risk Factors (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, interest rate, customer, product, service, market, operations, network

- Certain risks of which we are currently aware and deem to be material are described below.
- If any of the events or circumstances described in the following risk factors occur, our business, financial condition or results of operations may significantly suffer, and the trading price of our common stock could decline.
- These risk factors should be read in conjunction with the other information in this Annual Report on Form 10-K.
- Strategic and Competitive Risks  We may be unable to increase sales at our existing stores.
- “Management's Discussion and Analysis of Financial Condition and Results of Operations” for a further discussion of comparable store sales.
- Various factors affect the comparable store sales at our existing stores, including, among others, the general retail sales environment, our ability to efficiently source and distribute  products, global supply chain disruptions, changes in our merchandise assortment, competition, proximity of our locations to one another or to the locations of other competing retailers, increased presence of online retailers, current economic conditions, customer satisfaction with our products, retail pricing, the timing of promotional events, the release of new merchandise, the success of marketing programs, weather conditions, and our ability to attract and retain qualified team members.
- Our merchandising and marketing initiatives may not provide expected results.
- We believe our past performance has been based upon, and future success will depend in part upon, the ability to develop and execute merchandising initiatives with effective marketing programs.


### Item 7 — MD&A (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, uncertainty, regulation, revenue, margin, supply chain, customer, product, service, market, operations, network

- and Analysis of Financial Condition and Results of Operations  The following discussion and analysis is intended to provide the reader with information that will assist in understanding the significant factors affecting our consolidated operating results, financial condition, liquidity, and capital resources during the two-year period ended December 27, 2025 (our fiscal years 2025 and 2024).
- For a comparison of our results of operations for fiscal year December 28, 2024 and December 30, 2023, see “Part II, Item 7.
- Management’s Discussion and Analysis of  Financial Condition and Results of Operations” of our Annual Report on Form 10-K for the fiscal year ended December 28, 2024, filed with the SEC on February 20, 2025.
- See “Forward-Looking Statements and Information” and “Risk Factors” included elsewhere in this report.
- Tractor Supply also uses certain non-GAAP measures that fall within the meaning of Securities and Exchange Commission Regulation G and Regulation S-K Item 10(e), which may provide users of the financial information with additional meaningful comparison to prior reported results.
- We believe this information is useful in providing period-to-period comparisons of the results of our continuing operations.
- Our  stores are located primarily in towns outlying major metropolitan markets and in rural communities.
- Through our stores and e-commerce channels, we offer the following comprehensive selection of merchandise:  • Livestock, Equine & Agriculture: livestock and equine feed & equipment, poultry, fencing, and sprayers & chemicals;  • Companion Animal: food, treats and equipment for dogs, cats, and other small animals as well as dog wellness;  • Seasonal & Recreation: tractor & rider, lawn & garden, bird feeding, power equipment, and other recreational products;  •Truck, Tool, & Hardware: truck accessories, trailers, generators, lubricants, batteries, and hardware and tools; and  • Clothing, Gift, & Décor: clothing, footwear, toys, snacks, and decorative merchandise.


## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** TSCO fundamentals (yfinance)
  - Tractor Supply Company: price=34.275, rev=15524046000.0, fcf=740489000.0, shares=524449616.0, rev_cagr=0.030047957019021077, ROIC=0.1761554722350172, FCF yield=0.04119432256208055
- **[S2]** TSCO DCF valuation (dcf)
  - Base share price=9.867409313315937, bull=45.12762228850141, bear=-4.296352108010068
- **[S3]** TSCO EV/EBITDA valuation (multiples)
  - Base implied price=35.1197232261869, multiple=12.321459855205465
- **[S4]** Tractor Supply (TSCO) Stock Forecast, Price Targets and Analysts... (web) — https://www.tipranks.com/stocks/tsco/forecast
  - Analyze Forecast. Average Price Target. $37.00.The highest, average, and lowest price target of all analysts. Click on ‘Top Analysts’ to focus on the best performers.
- **[S5]** Tractor Supply Analyst Ratings and Price Targets | NASDAQ:TSCO (web) — https://www.benzinga.com/quote/tsco/analyst-ratings
  - The latest price target for Tractor Supply (NASDAQ:TSCO) was reported by Mizuho on July 9, 2026. The analyst firm set a price target for $32.00 expecting TSCO to rise to within …
- **[S6]** Tractor Supply (TSCO) Stock Forecast and Price Target 2026 (web) — https://www.marketbeat.com/stocks/NASDAQ/TSCO/forecast/
  - TSCO's current price target is $47.19. Learn why top analysts are making this stock forecast for Tractor Supply at MarketBeat.Tractor Supply - Analysts' Recommendations and Stoc…
- **[S7]** Tractor Supply Company (TSCO) Analyst Insights, Price Targets... (web) — https://finance.yahoo.com/quote/TSCO/analyst-insights/
  - Price Action Lowers. Price Target 45 -> 40. Top Analysts. Yahoo Finance’s Top Analysts section provides an objective scorecard to evaluate the accuracy of Wall Street analyst ra…
- **[S8]** Analysts Offer Insights on Consumer Cyclical Companies: Booking Holdings (BKNG), Tractor Supply (TSCO) and Modine (MOD) (web) — https://www.theglobeandmail.com/investing/markets/stocks/TSCO/pressreleases/3693023/analysts-offer-insights-on-consumer-cyclical-companies-booking-holdings-bkng-tractor-supply-tsco-and-modine-mod/
  - Detailed price information for Tractor Supply Company (TSCO-Q) from The Globe and Mail including charting and trades.
- **[S9]** Analysts Are Neutral on Top Consumer Cyclical Stocks: Sonoco Products (SON), Tractor Supply (TSCO) (web) — https://www.theglobeandmail.com/investing/markets/stocks/TSCO/pressreleases/3461093/analysts-are-neutral-on-top-consumer-cyclical-stocks-sonoco-products-son-tractor-supply-tsco/
  - Detailed price information for Tractor Supply Company (TSCO-Q) from The Globe and Mail including charting and trades.
- **[S10]** DA Davidson Lowers Price Target on Tractor Supply (TSCO). Here is Why (web) — https://www.insidermonkey.com/blog/da-davidson-lowers-price-target-on-tractor-supply-tsco-here-is-why-1790095/
  - With an annual dividend yield of 3.12%, Tractor Supply Company (NASDAQ:TSCO) is included among the 12 Best NASDAQ Stocks to Buy for Dividends. Tractor Supply Company (NASDAQ:TSC…
- **[S11]** Tractor Supply: The Future Remains Unclear (web) — https://seekingalpha.com/article/4926247-tractor-supply-the-future-remains-unclear
  - Tractor Supply Company continues to face short-term headwinds, with disappointing earnings and revenue misses. Learn why TSCO stock is a hold.
- **[S12]** Tractor Supply (TSCO) Stock Forecast and Price Target 2026 (web_page) — https://www.marketbeat.com/stocks/NASDAQ/TSCO/forecast/
  - Tractor Supply (TSCO) Stock Forecast and Price Target 2026 Skip to main content → Trump Takes Emergency Action - Plus Elon Musk's New Venture (From Altimetry) (Ad) Free TSCO Sto…
- **[S13]** Tractor Supply Company (TSCO) DCF Valuation — Intrinsic Value & Fair ... (web) — https://vcpscanner.com/valuation/tsco/dcf
  - Tractor Supply Company (TSCO) appears fair — DCF Model intrinsic value $34.27 vs market price $29.36 (12% upside). Bear/base/bull scenarios, reverse model, and full assumptions.…
- **[S14]** Bull Base Bear Valuation for One Stock | Model Reef (web) — https://modelreef.io/resources/articles/stock-valuation/how-to-create-a-bull-base-bear-valuation-for-one-stock-scenario-driven-intrinsic-value
  - Build a bull, base, and bear valuation for one stock with clear drivers, scenario ranges, implied multiples, and decision rules you can defend.
- **[S15]** Free Intrinsic Value Calculator – DCF for US Stocks (web) — https://vcpscanner.com/valuation
  - Free US stock screener and valuation tool for 5,800+ stocks. Calculate intrinsic value with a DCF model, adjustable growth and discount rates, and Bear, Base, and Bull scenarios.
- **[S16]** TSCO Intrinsic Value: Is it Undervalued? Fair Value Calculation (2026) (web) — https://tradestie.com/stocks/TSCO/intrinsic-value/
  - Is TSCO undervalued? Our Intrinsic Value model calculates a Fair Value of $35.82 (Implied Upside: 21.1%). See the full DCF analysis.
- **[S17]** Tractor Supply Company (TSCO) Stock Price, News... - Yahoo Finance (web) — https://finance.yahoo.com/quote/TSCO/
  - Tractor Supply Company (TSCO). Is TSCO a long-term buy?Tractor Supply Company (TSCO) reported disappointing Q2 earnings, missing revenue and EPS estimates, which led to a revise…
- **[S18]** Tractor Supply Co's (TSCO) Outlook - CSIMarket (web) — https://csimarket.com/stocks/TSCO-Outlook.html
  - Tractor Supply Co News. TSCO's Outlook.Tractor Supply Company, Nasdaq: TSCO, a leading retailer catering to rural lifestyles in the US, has released its financial results for th…
- **[S19]** TSCO - Tractor Supply Company Stock Price - Barchart.com (web) — https://www.barchart.com/stocks/quotes/TSCO
  - Tractor Supply Company stocks price quote with latest real-time prices, charts, financials, latest news, technical analysis and opinions.
- **[S20]** Tractor Supply Stock Price Today | NASDAQ: TSCO... - Investing.com (web) — https://www.investing.com/equities/tractor-supply-company
  - Tractor Supply Company (TSCO). Tractor Supply Company stock price live, this page displays NASDAQ TSCO stock exchange data. View the TSCO premarket stock price ahead of the mark…
- **[S21]** Tractor Supply Company (TSCO) Intrinsic Value & DCF Model 2026 | VCP Scanner (web_page) — https://vcpscanner.com/valuation/tsco/dcf
  - Tractor Supply Company (TSCO) Intrinsic Value & DCF Model 2026 | VCP Scanner Tractor Supply Company ( TSCO ) DCF Valuation • Discounted Cash Flow intrinsic value with Bear, Base…
- **[S22]** Bull Base Bear Valuation for One Stock | Model Reef (web_page) — https://modelreef.io/resources/articles/stock-valuation/how-to-create-a-bull-base-bear-valuation-for-one-stock-scenario-driven-intrinsic-value
  - Bull Base Bear Valuation for One Stock | Model Reef Back Published February 13, 2026 in For Teams Table of Contents Bull/Base/Bear Valuation Before You Begin Step-by-Step Implem…
- **[S23]** Free Intrinsic Value Calculator – DCF for US Stocks | VCP Scanner (web_page) — https://vcpscanner.com/valuation
  - Free Intrinsic Value Calculator – DCF for US Stocks | VCP Scanner Intrinsic Value Calculator Free US stock valuation tool for 5,800+ stocks using a Discounted Cash Flow (DCF) mo…
- **[S24]** TSCO 10-K (sec)
  - Item 1 chars=46545, Item 1A chars=50000, Item 7 chars=43587, ok=True, source=cache
- **[S25]** Item 1 Business summary (nlp)
  - ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market,…
- **[S26]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber…
- **[S27]** Item 7 summary (nlp)
  - ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, regulation, revenue, margin, supply chain, customer, product, service, market, ope…
- **[S28]** TSCO scenario price ranges (scenarios)
  - ok=True; base mid=36.962974560362724; headwinds=5; tailwinds=7
- **[S29]** TSCO Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=4.004283853801149; zone=safe

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Base-case implies deep downside vs spot (<-70%); confirm whether near-term FCF normalization is appropriate for this business.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Full diligence (`deep`)

# TSCO — Planned Research Report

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
- Company: Tractor Supply Company
- Sector / industry: Consumer Cyclical / Specialty Retail
- Price: 34.25
- 52-week range: $28.36 – $62.89
- Market cap: $17.96B
- Enterprise value: $24.17B
- Shares outstanding: 524.45M
- Beta: 0.452
- Book equity: $2.58B
- Revenue (latest): $15.52B
- EBITDA (latest): $1.96B
- Free cash flow (latest): $740.49M
- Operating income: $1.47B
- Operating margin: 9.5%
- EV / EBITDA: 12.3x
- ROIC: 17.6%
- FCF yield: 4.1%
- Debt / Equity: 2.3022938504075285
- FCF / share: $1.41
- Revenue / share: $29.60

### Capital structure
- Cash: $194.11M
- Short-term debt: $455.29M
- Long-term debt: $1.76B
- Total debt: $5.94B
- Net debt: $5.75B
- Net debt / EBITDA: 2.9x
- Working capital: $893.35M
- Total assets: $10.93B
- Total liabilities: $8.35B
- Retained earnings: $7.52B
- Current ratio: 1.3x

### Growth
- Revenue CAGR: 3.0%
- FCF CAGR: 8.3%
- Latest revenue YoY: 4.3%
- Latest FCF YoY: 16.3%

### Market expectations (yfinance, sparse)
- Mean target: $35.52
- Target range: $28.00 – $46.00
- Recommendation: buy

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $15.52B | $1.64B | $894.77M | $740.49M | $1.96B | $1.76B | $194.11M | $1.57B | $1.10B |
| 2024 | $14.88B | $1.42B | $784.05M | $636.79M | $1.91B | $1.83B | $251.49M | $1.58B | $1.10B |
| 2023 | $14.56B | $1.33B | $753.88M | $580.15M | $1.87B | $1.73B | $397.07M | $1.33B | $1.11B |
| 2022 | $14.20B | $1.36B | $773.37M | $583.61M | $1.78B | $1.16B | $202.50M | $961.60M | $1.09B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/TSCO_deep_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/TSCO_deep_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/TSCO_deep_base_fcf_path.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $34.25
- Base revenue: $15.52B
- Shares: 524.45M
- Net debt (Debt−Cash): $5.75B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-2.7%</td><td class="num">2.8%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$2.25B</td><td class="num">$-4.30</td><td class="num">-112.5%</td></tr><tr><td>base</td><td class="num">4.3%</td><td class="num">4.8%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$5.17B</td><td class="num">$9.87</td><td class="num">-71.2%</td></tr><tr><td>bull</td><td class="num">11.3%</td><td class="num">7.8%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$23.67B</td><td class="num">$45.13</td><td class="num">31.8%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (4.3%).

- _bear: model equity value is negative after net debt (-2,253,220,213); showing $-4.30/sh._

### Base-case projected FCF

- Year 1: revenue $16.19B, FCF $772.37M (PV $702.16M)
- Year 2: revenue $16.89B, FCF $805.63M (PV $665.81M)
- Year 3: revenue $17.62B, FCF $840.31M (PV $631.34M)
- Year 4: revenue $18.38B, FCF $876.49M (PV $598.66M)
- Year 5: revenue $19.17B, FCF $914.23M (PV $567.67M)
- Terminal value $12.49B (PV $7.76B)

## Altman Z-score (medium-term bankruptcy risk) [S15]

**Ticker:** TSCO
**Primary model:** `z_double_prime`
**Z-score:** **4.00** — Safe zone (Z'')

### Medium-term read (18–36 months)

Non-manufacturer model implies low medium-term insolvency risk; verify liquidity and covenants separately.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | 4.21 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | 4.00 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $10.93B |
| Total liabilities | $8.35B |
| Working capital | $893.3M |
| Current assets | $3.51B |
| Current liabilities | $2.61B |
| Retained earnings | $7.52B |
| EBIT / operating income | $1.47B |
| Sales / revenue | $15.52B |
| Market value of equity | $17.96B |
| Book equity | $2.58B |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | 0.082 |
| X2 | Retained earnings / Total assets | 0.688 |
| X3 | EBIT / Total assets | 0.134 |
| X4 | Market equity / Total liabilities | 2.151 |
| X4b | Book equity / Total liabilities (Z'') | 0.309 |
| X5 | Sales / Total assets | 1.420 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Sector/industry (Consumer Cyclical / Specialty Retail) leans non-manufacturing; primary screen uses Z'' when available._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Web research — web_research

- Queries: Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A
- Unique hits: 4
- Pages fetched: 3/3

### Web synthesis — web_research (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, revenue, margin, customer, segment, product, service, market, network

- Where are the main threats and risks to the business?
- 10-Ks and 10-Qs provide the raw data to assess investment viability, scrutinize risks, and evaluate a company's genuine growth potential against ...
- What are the company’s products and services?
- Who are its main customers and competitors?
- Does it generate good margins and returns?
- Where are the main threats and risks to the business?
- Assessing the business 10k /Annual Report: Almost always the best place to start Company overview section Products/services Differentiation and strategy End markets Competitors Customers Risk Factors: mostly legalese but look for outliers Management Discussion and Analysis (MD&A): how has the business performed recently Financial Statements Cash flow statement is king Notes Don't worry about things such as revenue recognition or goodwill accounting Chairman or CEO Letter: Always worth reading for context (for a few years and look at the consistency and promises of the management) Company conference presentations: transcripts and PowerPoints Company Website: can have a treasure trove of information Sell-side initiation report available?
- Can offer a very helpful overview Beware of inherent bias and of "price targets" Recently quarterly conference call transcripts Other web-based content: Industry primers Write-ups from other investors (Seeking Alpha or Value Investors Club) Proceed with caution Industry blogs and trade magazines Fundamentals  and quality of business Business quality Margin and return analysis: ROIC > WACC?

### Sources found
- [How do you actually do due diligence on a stock? - Reddit](https://www.reddit.com/r/stocks/comments/1m56g5u/how_do_you_actually_do_due_diligence_on_a_stock/)
  - Jul 21, 2025 ... The company should have an investors section on their website where you can find their SEC filings. You want to look at the latest 10-K annu…
- [How to: Due diligence in 48 hours - Roiss' Conclusions - Substack](https://roiss.substack.com/p/how-to-due-diligence-in-48-hours)
  - Apr 22, 2021 ... Where are the main threats and risks to the business? Assessing the business. 10k /Annual Report: Almost ...
- [Due Diligence Checklist for Stock Research 2026 | Minalyst Blog](https://minalyst.com/blog/research-guides/due-diligence-checklist)
  - Mar 18, 2026 ... A 10-K runs 150–300 pages. An earnings call transcript adds 30 more. MD&A, footnotes, proxy statements, prior-year comparisons — the materia…
- [How to Read a 10-K Report with AI | Complete SEC Analysis Guide](https://www.v7labs.com/blog/how-to-read-a-10k-report-ai-sec-filings-guide)
  - Jun 11, 2025 ... 10-Ks and 10-Qs provide the raw data to assess investment viability, scrutinize risks, and evaluate a company's genuine growth potential aga…

### Search warnings
- news:Deep diligence: fundamentals, DCF, web, 10-K risks & MD&A: No results found.

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-11 (DTE 35)
- Candidates: 0
- ATM IV (est.): 73.6%
- IV rank: — (1 local samples)
- HV rank (20d realized): 44.8%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## SEC filing [S11]
- Extraction OK: True
- Item 1 chars: 46545
- Item 1A chars: 50000
- Item 7 chars: 43587
- Meta: {'source': 'cache', 'path': 'C:\\DevWork\\equity_research_agent\\data\\filings\\TSCO_10k.txt'}

## Company setup & business model

**Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market, operations, network, subsidiary

- Our stores are located primarily in towns outlying major  metropolitan markets and in rural communities.
- We also offer an expanded assortment of products through the Tractor Supply mobile application and online atTractorSupply.com, Petsense.com, and Allivet.com.
- The Company has one reportable industry segment which is the retail sale of products that support the rural lifestyle.
- Our online selling websites and our mobile application offer an extended assortment of products beyond those offered in-store and drive traffic into our stores through our buy online and pickup in-store and ship to store programs.
- Our retail store locations and digital capabilities provide the convenience to allow our customers to engage with us anytime, anywhere, and in any way they choose.
- Business Strategy for Tractor Supply Company  We believe our sales and earnings growth is the result of executing our multi-year strategy, which includes the following key components:  Target Market  We are dedicated to fulfilling the lifestyle needs of recreational farmers, ranchers, homesteaders, animal and pet owners, and all those who enjoy living the rural lifestyle.
- Our distinct approach differentiates us from other retailers by concentrating our product assortment and services on these core customers.
- We provide a convenient shopping experience both in-store and online, focusing on needs-based, demand-driven product categories.
- Serving the rural lifestyle market, we act as a trip  consolidator for numerous needs-based requirements of farm, ranch, and rural customers.
- Additionally, we extend our legendary customer service to address the “Out Here” business-to-business market including larger farms, small to medium businesses and event spaces through our direct sales program.
- Customers  Our target customers are home, land, pet, animal and livestock owners who generally have above average income and below average cost of living.
- We seek to serve a customer base that primarily lives in towns outlying major metropolitan markets and in rural communities.
- This customer base includes recreational farmers, ranchers, and all those who enjoy living a rural inspired lifestyle.
- Customer Service  We are committed to providing our customers reliable product availability and a convenient, customer-centric experience across shopping channels.
- In our stores, we believe the ability of our motivated, well-trained team members to provide friendly, responsive and seasoned advice helps our customers find the right products to satisfy their everyday needs, as well as the specialty items needed to complete their rural lifestyle projects.
- We also engage with our customers through our e-commerce  websites and mobile application, which provide the opportunity to allow customers to shop anytime, anywhere, and in any way they choose, while delivering enhanced product information, research, and decision tools that support product selection and informational needs in specific subject areas.
- Additionally, we maintain a Customer Solutions Center at our Store Support Center located in Brentwood, Tennessee, to support our in-store and online customers, as well as our store team members.
- We  believe this commitment to customer service promotes strong customer loyalty through personalized experiences and provides convenience that our customers expect, which drives repeat shopping experiences.
- We use a third-party provider to survey and measure our level of customer service.
- This process allows customers to provide feedback on their shopping experience.
- Based on the third-party provider’s data, we believe our customer satisfaction scores are among the best-in-class.
- We carefully evaluate the feedback we receive from our customers and implement improvements at both the Company and the individual store level based on that feedback.
- Stores are strategically arranged to provide an open environment for optimal product placement and visual display.
- In addition, these layouts allow for departmental space to be easily reallocated and visual displays to be changed for seasonal products and promotions.
- Display and product placement information is routinely sent to stores to ensure quality and uniformity  among the stores, and our Field Activity Support Teams (“FAST”) are dedicated to support the stores in creating an enhanced in-store experience for our customers through best-in-class merchandising execution.
- Our store layouts and visual displays are designed to provide our customers a feeling of familiarity and convenience to enhance the shopping experience.
- Informative signs are located in key product categories to conveniently assist customers with purchasing decisions and merchandise  location.
- These signs provide customers with a comparison of product qualities, clear pricing, useful information regarding product benefits, and suggestions for appropriate accessories.

_Source: latest 10-K Item 1 (Business), summarized locally._

## Qualitative analysis (local LLM)

### Item 1 — Business (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market, operations, network, subsidiary

- Our stores are located primarily in towns outlying major  metropolitan markets and in rural communities.
- We also offer an expanded assortment of products through the Tractor Supply mobile application and online atTractorSupply.com, Petsense.com, and Allivet.com.
- The Company has one reportable industry segment which is the retail sale of products that support the rural lifestyle.
- Our online selling websites and our mobile application offer an extended assortment of products beyond those offered in-store and drive traffic into our stores through our buy online and pickup in-store and ship to store programs.
- Our retail store locations and digital capabilities provide the convenience to allow our customers to engage with us anytime, anywhere, and in any way they choose.
- Business Strategy for Tractor Supply Company  We believe our sales and earnings growth is the result of executing our multi-year strategy, which includes the following key components:  Target Market  We are dedicated to fulfilling the lifestyle needs of recreational farmers, ranchers, homesteaders, animal and pet owners, and all those who enjoy living the rural lifestyle.
- Our distinct approach differentiates us from other retailers by concentrating our product assortment and services on these core customers.
- We provide a convenient shopping experience both in-store and online, focusing on needs-based, demand-driven product categories.
- Serving the rural lifestyle market, we act as a trip  consolidator for numerous needs-based requirements of farm, ranch, and rural customers.
- Additionally, we extend our legendary customer service to address the “Out Here” business-to-business market including larger farms, small to medium businesses and event spaces through our direct sales program.
- Customers  Our target customers are home, land, pet, animal and livestock owners who generally have above average income and below average cost of living.
- We seek to serve a customer base that primarily lives in towns outlying major metropolitan markets and in rural communities.
- This customer base includes recreational farmers, ranchers, and all those who enjoy living a rural inspired lifestyle.
- Customer Service  We are committed to providing our customers reliable product availability and a convenient, customer-centric experience across shopping channels.
- In our stores, we believe the ability of our motivated, well-trained team members to provide friendly, responsive and seasoned advice helps our customers find the right products to satisfy their everyday needs, as well as the specialty items needed to complete their rural lifestyle projects.
- We also engage with our customers through our e-commerce  websites and mobile application, which provide the opportunity to allow customers to shop anytime, anywhere, and in any way they choose, while delivering enhanced product information, research, and decision tools that support product selection and informational needs in specific subject areas.
- Additionally, we maintain a Customer Solutions Center at our Store Support Center located in Brentwood, Tennessee, to support our in-store and online customers, as well as our store team members.
- We  believe this commitment to customer service promotes strong customer loyalty through personalized experiences and provides convenience that our customers expect, which drives repeat shopping experiences.
- We use a third-party provider to survey and measure our level of customer service.
- This process allows customers to provide feedback on their shopping experience.
- Based on the third-party provider’s data, we believe our customer satisfaction scores are among the best-in-class.
- We carefully evaluate the feedback we receive from our customers and implement improvements at both the Company and the individual store level based on that feedback.
- Stores are strategically arranged to provide an open environment for optimal product placement and visual display.
- In addition, these layouts allow for departmental space to be easily reallocated and visual displays to be changed for seasonal products and promotions.
- Display and product placement information is routinely sent to stores to ensure quality and uniformity  among the stores, and our Field Activity Support Teams (“FAST”) are dedicated to support the stores in creating an enhanced in-store experience for our customers through best-in-class merchandising execution.
- Our store layouts and visual displays are designed to provide our customers a feeling of familiarity and convenience to enhance the shopping experience.
- Informative signs are located in key product categories to conveniently assist customers with purchasing decisions and merchandise  location.
- These signs provide customers with a comparison of product qualities, clear pricing, useful information regarding product benefits, and suggestions for appropriate accessories.


### Item 1A — Risk Factors (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber, interest rate, customer, product, service, market, operations, network

- Certain risks of which we are currently aware and deem to be material are described below.
- If any of the events or circumstances described in the following risk factors occur, our business, financial condition or results of operations may significantly suffer, and the trading price of our common stock could decline.
- These risk factors should be read in conjunction with the other information in this Annual Report on Form 10-K.
- Strategic and Competitive Risks  We may be unable to increase sales at our existing stores.
- “Management's Discussion and Analysis of Financial Condition and Results of Operations” for a further discussion of comparable store sales.
- Various factors affect the comparable store sales at our existing stores, including, among others, the general retail sales environment, our ability to efficiently source and distribute  products, global supply chain disruptions, changes in our merchandise assortment, competition, proximity of our locations to one another or to the locations of other competing retailers, increased presence of online retailers, current economic conditions, customer satisfaction with our products, retail pricing, the timing of promotional events, the release of new merchandise, the success of marketing programs, weather conditions, and our ability to attract and retain qualified team members.
- Our merchandising and marketing initiatives may not provide expected results.
- We believe our past performance has been based upon, and future success will depend in part upon, the ability to develop and execute merchandising initiatives with effective marketing programs.


### Item 7 — MD&A (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, uncertainty, regulation, revenue, margin, supply chain, customer, product, service, market, operations, network

- and Analysis of Financial Condition and Results of Operations  The following discussion and analysis is intended to provide the reader with information that will assist in understanding the significant factors affecting our consolidated operating results, financial condition, liquidity, and capital resources during the two-year period ended December 27, 2025 (our fiscal years 2025 and 2024).
- For a comparison of our results of operations for fiscal year December 28, 2024 and December 30, 2023, see “Part II, Item 7.
- Management’s Discussion and Analysis of  Financial Condition and Results of Operations” of our Annual Report on Form 10-K for the fiscal year ended December 28, 2024, filed with the SEC on February 20, 2025.
- See “Forward-Looking Statements and Information” and “Risk Factors” included elsewhere in this report.
- Tractor Supply also uses certain non-GAAP measures that fall within the meaning of Securities and Exchange Commission Regulation G and Regulation S-K Item 10(e), which may provide users of the financial information with additional meaningful comparison to prior reported results.
- We believe this information is useful in providing period-to-period comparisons of the results of our continuing operations.
- Our  stores are located primarily in towns outlying major metropolitan markets and in rural communities.
- Through our stores and e-commerce channels, we offer the following comprehensive selection of merchandise:  • Livestock, Equine & Agriculture: livestock and equine feed & equipment, poultry, fencing, and sprayers & chemicals;  • Companion Animal: food, treats and equipment for dogs, cats, and other small animals as well as dog wellness;  • Seasonal & Recreation: tractor & rider, lawn & garden, bird feeding, power equipment, and other recreational products;  •Truck, Tool, & Hardware: truck accessories, trailers, generators, lubricants, batteries, and hardware and tools; and  • Clothing, Gift, & Décor: clothing, footwear, toys, snacks, and decorative merchandise.


## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** TSCO fundamentals (yfinance)
  - Tractor Supply Company: price=34.25, rev=15524046000.0, fcf=740489000.0, shares=524449616.0, rev_cagr=0.030047957019021077, ROIC=0.1761554722350172, FCF yield=0.04122439153751415
- **[S2]** TSCO DCF valuation (dcf)
  - Base share price=9.867409313315937, bull=45.12762228850141, bear=-4.296352108010068
- **[S3]** TSCO put screen (yfinance_options)
  - Expiration 2026-09-11 (DTE 35): 0 candidates; IV=0.73633076171875, IV rank=None, HV rank=0.4478292559179721. Delta band approximated via % OTM when greeks are unavailable; IV ra…
- **[S4]** How do you actually do due diligence on a stock? - Reddit (web) — https://www.reddit.com/r/stocks/comments/1m56g5u/how_do_you_actually_do_due_diligence_on_a_stock/
  - Jul 21, 2025 ... The company should have an investors section on their website where you can find their SEC filings. You want to look at the latest 10-K annual ...
- **[S5]** How to: Due diligence in 48 hours - Roiss' Conclusions - Substack (web) — https://roiss.substack.com/p/how-to-due-diligence-in-48-hours
  - Apr 22, 2021 ... Where are the main threats and risks to the business? Assessing the business. 10k /Annual Report: Almost ...
- **[S6]** Due Diligence Checklist for Stock Research 2026 | Minalyst Blog (web) — https://minalyst.com/blog/research-guides/due-diligence-checklist
  - Mar 18, 2026 ... A 10-K runs 150–300 pages. An earnings call transcript adds 30 more. MD&A, footnotes, proxy statements, prior-year comparisons — the material is ...
- **[S7]** How to Read a 10-K Report with AI | Complete SEC Analysis Guide (web) — https://www.v7labs.com/blog/how-to-read-a-10k-report-ai-sec-filings-guide
  - Jun 11, 2025 ... 10-Ks and 10-Qs provide the raw data to assess investment viability, scrutinize risks, and evaluate a company's genuine growth potential against ...
- **[S8]** Reddit (web_page) — https://www.reddit.com/r/stocks/comments/1m56g5u/how_do_you_actually_do_due_diligence_on_a_stock/
  - Reddit
- **[S9]** How to: Due diligence in 48 hours - Roiss' Conclusions (web_page) — https://roiss.substack.com/p/how-to-due-diligence-in-48-hours
  - How to: Due diligence in 48 hours - Roiss' Conclusions Roiss' Conclusions Subscribe Sign in How to: Due diligence in 48 hours Transcription from Cove Street's portfolio manager …
- **[S10]** Due Diligence Checklist for Stock Research 2026 | Minalyst Blog (web_page) — https://minalyst.com/blog/research-guides/due-diligence-checklist
  - Due Diligence Checklist for Stock Research 2026 | Minalyst Blog Own a production AI investment-research platform. Minalyst is available for acquisition — get in touch to make it…
- **[S11]** TSCO 10-K (sec)
  - Item 1 chars=46545, Item 1A chars=50000, Item 7 chars=43587, ok=True, source=cache
- **[S12]** Item 1 Business summary (nlp)
  - ### Item 1 — Business (rule-based fallback — LLM unavailable) **Keyword hits:** risk, regulation, competition, margin, supply chain, customer, segment, product, service, market,…
- **[S13]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, litigation, regulation, competition, revenue, margin, supply chain, cyber…
- **[S14]** Item 7 summary (nlp)
  - ### Item 7 — MD&A (rule-based fallback — LLM unavailable) **Keyword hits:** risk, uncertainty, regulation, revenue, margin, supply chain, customer, product, service, market, ope…
- **[S15]** TSCO Altman Z-score (altman)
  - ok=True; model=z_double_prime; Z=4.004283853801149; zone=safe

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Base-case implies deep downside vs spot (<-70%); confirm whether near-term FCF normalization is appropriate for this business.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.



---

# Template: Options income (`income`)

# TSCO — Planned Research Report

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
- Company: Tractor Supply Company
- Sector / industry: Consumer Cyclical / Specialty Retail
- Price: 34.255
- 52-week range: $28.36 – $62.89
- Market cap: $17.97B
- Enterprise value: $24.17B
- Shares outstanding: 524.45M
- Beta: 0.452
- Book equity: $2.58B
- Revenue (latest): $15.52B
- EBITDA (latest): $1.96B
- Free cash flow (latest): $740.49M
- Operating income: $1.47B
- Operating margin: 9.5%
- EV / EBITDA: 12.3x
- ROIC: 17.6%
- FCF yield: 4.1%
- Debt / Equity: 2.3022938504075285
- FCF / share: $1.41
- Revenue / share: $29.60

### Capital structure
- Cash: $194.11M
- Short-term debt: $455.29M
- Long-term debt: $1.76B
- Total debt: $5.94B
- Net debt: $5.75B
- Net debt / EBITDA: 2.9x
- Working capital: $893.35M
- Total assets: $10.93B
- Total liabilities: $8.35B
- Retained earnings: $7.52B
- Current ratio: 1.3x

### Growth
- Revenue CAGR: 3.0%
- FCF CAGR: 8.3%
- Latest revenue YoY: 4.3%
- Latest FCF YoY: 16.3%

### Market expectations (yfinance, sparse)
- Mean target: $35.52
- Target range: $28.00 – $46.00
- Recommendation: buy

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $15.52B | $1.64B | $894.77M | $740.49M | $1.96B | $1.76B | $194.11M | $1.57B | $1.10B |
| 2024 | $14.88B | $1.42B | $784.05M | $636.79M | $1.91B | $1.83B | $251.49M | $1.58B | $1.10B |
| 2023 | $14.56B | $1.33B | $753.88M | $580.15M | $1.87B | $1.73B | $397.07M | $1.33B | $1.11B |
| 2022 | $14.20B | $1.36B | $773.37M | $583.61M | $1.78B | $1.16B | $202.50M | $961.60M | $1.09B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/TSCO_income_revenue_fcf.png)

## Web research — web_research

- Queries: TSCO news, Tractor Supply Company earnings OR catalyst
- Unique hits: 12
- Pages fetched: 2/3

### Web synthesis — web_research (rule-based fallback — LLM unavailable)
**Keyword hits:** risk, guidance, revenue, margin, supply chain, product, market

- | www.marketbeat.com | https://www.marketbeat.com/stocks/NASDAQ/TSCO/news/ 19 hours ago · Tractor Supply Company (NASDAQ: TSCO) shares have decreased as investors digest a broad round of downward earnings revisions from Zacks Research.
- | Yahoo Finance | https://finance.yahoo.com/markets/stocks/articles/tractor-supply-co-tsco-q2-210404764.html Despite a decline in comparable store sales, Tractor Supply Co (TSCO) leverages digital sales growth and strategic store closures to enhance profitability and market position.
- [HIT] Tractor Supply Company Earnings 2026 Date, Time & Stock Market Impact | Catacal | www.catacal.com | https://www.catacal.com/catalyst/tractor-supply-company-earnings April 2, 2026 - View the date, time, and context for Tractor Supply Company Earnings (Apr 21, 2026, Earnings).
- [HIT] Tractor Supply Company Q1 2026 Earnings Call Summary | finance.yahoo.com | https://finance.yahoo.com/markets/stocks/articles/tractor-supply-company-q1-2026-164754291.html April 21, 2026 - The company plans to convert approximately 700 stores to include dedicated wildlife and recreation departments by year-end, up from the previous target of 500.
- Gross margin remains pressured by tariff costs, freight inflation, and a higher mix of digital and delivery-related sales, though management believes these impacts are currently being mitigated through cost management and supply chain efficiencies.
- [HIT] Tractor Supply (TSCO) Is Up 7.2% After Cutting 2026 Outlook And Shuttering Petsense Stores - Simply Wall St News | simplywall.st | https://simplywall.st/stocks/us/retail/nasdaq-tsco/tractor-supply/news/tractor-supply-tsco-is-up-72-after-cutting-2026-outlook-and 1 week ago - The cut to 2026 sales and comp guidance, coupled with weaker earnings, makes near term comparable store sales the key catalyst and also the biggest risk, as margins are already under pressure.
- | https://www.marketbeat.com/stocks/NASDAQ/TSCO/news/ TSCO News Today | Why did Tractor Supply stock go up today?
- Skip to main content → Trump Takes Emergency Action - Plus Elon Musk's New Venture (From Altimetry) (Ad) Free TSCO Stock Alerts Tractor Supply (TSCO) News Today $34.26 +0.17 (+0.50%) As of 03:31 PM Eastern This is a fair market value price provided by Massive.

### Sources found
- [TOLOnews](https://en.wikipedia.org/wiki/TOLOnews)
  - Tolo News (Dari and Pashto: طلوعنیوز), stylized TOLOnews, is an Afghan news channel and website broadcasting from Kabul. Owned by the Moby Media Group, it wa…
- [TSCO News Today | Why did Tractor Supply stock go up today?](https://www.marketbeat.com/stocks/NASDAQ/TSCO/news/)
  - 19 hours ago · Tractor Supply Company (NASDAQ: TSCO) shares have decreased as investors digest a broad round of downward earnings revisions from Zacks Resear…
- [Tractor Supply Company (TSCO) Latest Stock News & Headlines ...](https://finance.yahoo.com/quote/TSCO/news/?fr=sycsrp_catchall)
  - Get the latest Tractor Supply Company (TSCO) stock news and headlines to help you in your trading and investing decisions.
- [TSCO - Tractor Supply Co News | Morningstar](https://www.morningstar.com/stocks/xnas/tsco/news)
  - Jul 31, 2026 · Read about Tractor Supply Co (TSCO:XNAS) stock and today's latest news and financial updates.
- [Tractor Supply (NASDAQ:TSCO) misses Q2 CY2026 sales expectations](https://www.msn.com/en-us/money/other/tractor-supply-nasdaq-tsco-misses-q2-cy2026-sales-expectations/ar-AA28x7zt?ocid=BingNewsVerp)
  - Rural goods retailer Tractor Supply (NASDAQ:TSCO) in Q2 CY2026 as sales rose 2.3% year on year to $4.54 billion. Its GAAP profit of $0.69 per share was 15.9%…
- [Bear of the day: Tractor Supply Company (TSCO)](https://www.msn.com/en-us/money/topstocks/bear-of-the-day-tractor-supply-company-tsco/ar-AA297zk1?ocid=BingNewsVerp)
  - Rural retail powerhouse Tractor Supply Company’s TSCO earnings outlook fell again after its Q2 earnings release on July 23.
- [Tractor Supply Co (TSCO) Q2 2026 Earnings Call Highlights: Navigating Challenges with Strategic ...](https://finance.yahoo.com/markets/stocks/articles/tractor-supply-co-tsco-q2-210404764.html)
  - Despite a decline in comparable store sales, Tractor Supply Co (TSCO) leverages digital sales growth and strategic store closures to enhance profitability an…
- [Tractor Supply (TSCO) Reports Q2 Earnings: What Key Metrics Have to Say](https://uk.finance.yahoo.com/news/tractor-supply-tsco-reports-q2-133009157.html)
  - While the top- and bottom-line numbers for Tractor Supply (TSCO) give a sense of how the business performed in the quarter ended June 2026, it could be worth…
- [Tractor Supply Company Earnings 2026 Date, Time & Stock Market Impact | Catacal](https://www.catacal.com/catalyst/tractor-supply-company-earnings)
  - April 2, 2026 - View the date, time, and context for Tractor Supply Company Earnings (Apr 21, 2026, Earnings). Track tickers such as TSCO on Catacal. Explore…
- [Tractor Supply Company - Tractor Supply Company Reports First Quarter 2026 Financial Results; Reaffirms Fiscal Year 2026 Outlook](https://corporate.tractorsupply.com/newsroom/news-releases/news-releases-details/2026/Tractor-Supply-Company-Reports-First-Quarter-2026-Financial-Results-Reaffirms-Fiscal-Year-2026-Outlook/default.aspx)
  - April 21, 2026 - Net Sales Increased 3.6% to $3.59 Billion Comparable Store Sales Increased 0.5% Diluted Earnings per Share (“EPS”) of $0.31 Company Reaffirm…
- [Tractor Supply Company Q1 2026 Earnings Call Summary](https://finance.yahoo.com/markets/stocks/articles/tractor-supply-company-q1-2026-164754291.html)
  - April 21, 2026 - The company plans to convert approximately 700 stores to include dedicated wildlife and recreation departments by year-end, up from the prev…
- [Tractor Supply (TSCO) Is Up 7.2% After Cutting 2026 Outlook And Shuttering Petsense Stores - Simply Wall St News](https://simplywall.st/stocks/us/retail/nasdaq-tsco/tractor-supply/news/tractor-supply-tsco-is-up-72-after-cutting-2026-outlook-and)
  - 1 week ago - The cut to 2026 sales and comp guidance, coupled with weaker earnings, makes near term comparable store sales the key catalyst and also the bigg…

### Search warnings
- news:Tractor Supply Company earnings OR catalyst: No results found.

## Put opportunities (heuristic) [S2]
- Expiration: 2026-09-11 (DTE 35)
- Candidates: 0
- ATM IV (est.): 73.6%
- IV rank: — (1 local samples)
- HV rank (20d realized): 44.8%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** TSCO fundamentals (yfinance)
  - Tractor Supply Company: price=34.255, rev=15524046000.0, fcf=740489000.0, shares=524449616.0, rev_cagr=0.030047957019021077, ROIC=0.1761554722350172, FCF yield=0.041218376110766515
- **[S2]** TSCO put screen (yfinance_options)
  - Expiration 2026-09-11 (DTE 35): 0 candidates; IV=0.73633076171875, IV rank=None, HV rank=0.44784564426172413. Delta band approximated via % OTM when greeks are unavailable; IV r…
- **[S3]** TOLOnews (web) — https://en.wikipedia.org/wiki/TOLOnews
  - Tolo News (Dari and Pashto: طلوعنیوز), stylized TOLOnews, is an Afghan news channel and website broadcasting from Kabul. Owned by the Moby Media Group, it was launched in August…
- **[S4]** TSCO News Today | Why did Tractor Supply stock go up today? (web) — https://www.marketbeat.com/stocks/NASDAQ/TSCO/news/
  - 19 hours ago · Tractor Supply Company (NASDAQ: TSCO) shares have decreased as investors digest a broad round of downward earnings revisions from Zacks Research. The analyst firm…
- **[S5]** Tractor Supply Company (TSCO) Latest Stock News & Headlines ... (web) — https://finance.yahoo.com/quote/TSCO/news/?fr=sycsrp_catchall
  - Get the latest Tractor Supply Company (TSCO) stock news and headlines to help you in your trading and investing decisions.
- **[S6]** TSCO - Tractor Supply Co News | Morningstar (web) — https://www.morningstar.com/stocks/xnas/tsco/news
  - Jul 31, 2026 · Read about Tractor Supply Co (TSCO:XNAS) stock and today's latest news and financial updates.
- **[S7]** Tractor Supply (NASDAQ:TSCO) misses Q2 CY2026 sales expectations (web) — https://www.msn.com/en-us/money/other/tractor-supply-nasdaq-tsco-misses-q2-cy2026-sales-expectations/ar-AA28x7zt?ocid=BingNewsVerp
  - Rural goods retailer Tractor Supply (NASDAQ:TSCO) in Q2 CY2026 as sales rose 2.3% year on year to $4.54 billion. Its GAAP profit of $0.69 per share was 15.9% below analysts’ con…
- **[S8]** Bear of the day: Tractor Supply Company (TSCO) (web) — https://www.msn.com/en-us/money/topstocks/bear-of-the-day-tractor-supply-company-tsco/ar-AA297zk1?ocid=BingNewsVerp
  - Rural retail powerhouse Tractor Supply Company’s TSCO earnings outlook fell again after its Q2 earnings release on July 23.
- **[S9]** Tractor Supply Co (TSCO) Q2 2026 Earnings Call Highlights: Navigating Challenges with Strategic ... (web) — https://finance.yahoo.com/markets/stocks/articles/tractor-supply-co-tsco-q2-210404764.html
  - Despite a decline in comparable store sales, Tractor Supply Co (TSCO) leverages digital sales growth and strategic store closures to enhance profitability and market position.
- **[S10]** Tractor Supply (TSCO) Reports Q2 Earnings: What Key Metrics Have to Say (web) — https://uk.finance.yahoo.com/news/tractor-supply-tsco-reports-q2-133009157.html
  - While the top- and bottom-line numbers for Tractor Supply (TSCO) give a sense of how the business performed in the quarter ended June 2026, it could be worth looking at how some…
- **[S11]** TSCO News Today | Why did Tractor Supply stock go up today? (web_page) — https://www.marketbeat.com/stocks/NASDAQ/TSCO/news/
  - TSCO News Today | Why did Tractor Supply stock go up today? Skip to main content → Trump Takes Emergency Action - Plus Elon Musk's New Venture (From Altimetry) (Ad) Free TSCO St…
- **[S12]** Tractor Supply Company (TSCO) Latest Stock News & Headlines - Yahoo Finance (web_page) — https://finance.yahoo.com/quote/TSCO/news/?fr=sycsrp_catchall
  - Tractor Supply Company (TSCO) Latest Stock News & Headlines - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column NasdaqGS - Na…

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

# TSCO — Planned Research Report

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
- Company: Tractor Supply Company
- Sector / industry: Consumer Cyclical / Specialty Retail
- Price: 34.265
- 52-week range: $28.36 – $62.89
- Market cap: $17.97B
- Enterprise value: $24.17B
- Shares outstanding: 524.45M
- Beta: 0.452
- Book equity: $2.58B
- Revenue (latest): $15.52B
- EBITDA (latest): $1.96B
- Free cash flow (latest): $740.49M
- Operating income: $1.47B
- Operating margin: 9.5%
- EV / EBITDA: 12.3x
- ROIC: 17.6%
- FCF yield: 4.1%
- Debt / Equity: 2.3022938504075285
- FCF / share: $1.41
- Revenue / share: $29.60

### Capital structure
- Cash: $194.11M
- Short-term debt: $455.29M
- Long-term debt: $1.76B
- Total debt: $5.94B
- Net debt: $5.75B
- Net debt / EBITDA: 2.9x
- Working capital: $893.35M
- Total assets: $10.93B
- Total liabilities: $8.35B
- Retained earnings: $7.52B
- Current ratio: 1.3x

### Growth
- Revenue CAGR: 3.0%
- FCF CAGR: 8.3%
- Latest revenue YoY: 4.3%
- Latest FCF YoY: 16.3%

### Market expectations (yfinance, sparse)
- Mean target: $35.52
- Target range: $28.00 – $46.00
- Recommendation: buy

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $15.52B | $1.64B | $894.77M | $740.49M | $1.96B | $1.76B | $194.11M | $1.57B | $1.10B |
| 2024 | $14.88B | $1.42B | $784.05M | $636.79M | $1.91B | $1.83B | $251.49M | $1.58B | $1.10B |
| 2023 | $14.56B | $1.33B | $753.88M | $580.15M | $1.87B | $1.73B | $397.07M | $1.33B | $1.11B |
| 2022 | $14.20B | $1.36B | $773.37M | $583.61M | $1.78B | $1.16B | $202.50M | $961.60M | $1.09B |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/TSCO_fast_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/TSCO_fast_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/TSCO_fast_base_fcf_path.png)

## DCF valuation (base / bull / bear) [S2]

> Simplified revenue->FCF DCF. Not investment advice; assumptions are editable heuristics.

- Spot price: $34.27
- Base revenue: $15.52B
- Shares: 524.45M
- Net debt (Debt−Cash): $5.75B

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Growth</th><th class="num">FCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">Equity value</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-2.7%</td><td class="num">2.8%</td><td class="num">12.0%</td><td class="num">1.5%</td><td class="num">-$2.25B</td><td class="num">$-4.30</td><td class="num">-112.5%</td></tr><tr><td>base</td><td class="num">4.3%</td><td class="num">4.8%</td><td class="num">10.0%</td><td class="num">2.5%</td><td class="num">$5.17B</td><td class="num">$9.87</td><td class="num">-71.2%</td></tr><tr><td>bull</td><td class="num">11.3%</td><td class="num">7.8%</td><td class="num">9.0%</td><td class="num">3.0%</td><td class="num">$23.67B</td><td class="num">$45.13</td><td class="num">31.7%</td></tr></tbody></table></div>

### Assumption notes
- Base revenue growth seeded from historical rate (4.3%).

- _bear: model equity value is negative after net debt (-2,253,220,213); showing $-4.30/sh._

### Base-case projected FCF

- Year 1: revenue $16.19B, FCF $772.37M (PV $702.16M)
- Year 2: revenue $16.89B, FCF $805.63M (PV $665.81M)
- Year 3: revenue $17.62B, FCF $840.31M (PV $631.34M)
- Year 4: revenue $18.38B, FCF $876.49M (PV $598.66M)
- Year 5: revenue $19.17B, FCF $914.23M (PV $567.67M)
- Terminal value $12.49B (PV $7.76B)

## Put opportunities (heuristic) [S3]
- Expiration: 2026-09-11 (DTE 35)
- Candidates: 0
- ATM IV (est.): 73.6%
- IV rank: — (1 local samples)
- HV rank (20d realized): 44.8%


_Note: Delta band approximated via % OTM when greeks are unavailable; IV rank needs ~20+ local daily IV samples (have 1); run the options screen over time to build history.; HV rank is realized-vol rank (20d HV vs ~1y); useful when IV history is thin._

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** TSCO fundamentals (yfinance)
  - Tractor Supply Company: price=34.265, rev=15524046000.0, fcf=740489000.0, shares=524449616.0, rev_cagr=0.030047957019021077, ROIC=0.1761554722350172, FCF yield=0.041206345826204756
- **[S2]** TSCO DCF valuation (dcf)
  - Base share price=9.867409313315937, bull=45.12762228850141, bear=-4.296352108010068
- **[S3]** TSCO put screen (yfinance_options)
  - Expiration 2026-09-11 (DTE 35): 0 candidates; IV=0.73633076171875, IV rank=None, HV rank=0.4478160677610923. Delta band approximated via % OTM when greeks are unavailable; IV ra…

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- Base-case implies deep downside vs spot (<-70%); confirm whether near-term FCF normalization is appropriate for this business.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.
