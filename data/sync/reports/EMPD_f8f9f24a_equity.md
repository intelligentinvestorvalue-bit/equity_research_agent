# EMPD — Planned Research Report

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
- Company: Empery Digital Inc.
- Sector / industry: Consumer Cyclical / Auto Manufacturers
- Price: 2.89
- 52-week range: $2.48 – $8.17
- Market cap: $81.24M
- Enterprise value: $133.21M
- Shares outstanding: 28.11M
- Beta: -0.376
- Book equity: $269.21M
- Revenue (latest): $974.98K
- EBITDA (latest): -$150.99M
- Free cash flow (latest): -$469.69M
- Operating income: -$30.82M
- Operating margin: -3161.2%
- EV / EBITDA: -0.9x
- ROIC: -42.0%
- FCF yield: -578.2%
- Debt / Equity: 0.37389680649740725
- FCF / share: -$16.71
- Revenue / share: $0.03

### Capital structure
- Cash: $8.96M
- Short-term debt: $49.90M
- Long-term debt: $49.97M
- Total debt (reported, may include leases): $100.66M
- Funded financial debt (bonds/bank): $99.86M
- Lease liabilities (ASC 842 / capital leases): $793.79K
- Net debt (total − cash): $91.69M
- Funded net debt (funded − cash): $90.90M
- Net debt / EBITDA (reported): -0.6x
- Funded net debt / EBITDA: -0.6x
- Working capital: -$38.53M
- Total assets: $372.44M
- Total liabilities: $103.22M
- Retained earnings: -$316.37M
- Current ratio: 0.3x

### Growth
- Revenue CAGR: -40.1%
- FCF CAGR: —
- Latest revenue YoY: -75.5%
- Latest FCF YoY: -2772.8%

### Market expectations (yfinance, sparse)
- Mean target: $6.00
- Target range: $6.00 – $6.00
- Recommendation: none

_Consensus revenue/EBITDA forecasts are often unavailable via free feeds; treat targets as point-in-time only._

### Historical KPIs (multi-year)

| Year | Revenue | OCF | Capex | FCF | EBITDA | LT debt | Cash | Net debt | Net income |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025 | $974.98K | -$17.85M | $451.84M | -$469.69M | -$150.99M | $49.97M | $8.96M | $41.00M | -$150.05M |
| 2024 | $3.98M | -$16.04M | $312.09K | -$16.35M | -$42.75M | $28.53K | $2.19M | -$2.17M | -$45.51M |
| 2023 | $3.26M | -$29.57M | $949.72K | -$30.52M | -$39.48M | $69.14K | $7.98M | -$7.91M | -$45.07M |
| 2022 | $4.55M | -$33.65M | $799.41K | -$34.45M | -$30.78M | $50.12K | $10.99M | -$10.94M | -$34.24M |

## Charts

### Revenue & FCF history
![Revenue & FCF history](/charts/EMPD_equity_revenue_fcf.png)

### DCF scenario prices
![DCF scenario prices](/charts/EMPD_equity_dcf_scenarios.png)

### Base-case FCF path
![Base-case FCF path](/charts/EMPD_equity_base_fcf_path.png)

### EV/EBITDA scenario prices
![EV/EBITDA scenario prices](/charts/EMPD_equity_ev_ebitda_scenarios.png)

### Headwind/tailwind price ranges
![Headwind/tailwind price ranges](/charts/EMPD_equity_scenario_ranges.png)

### Normalized price vs peers
![Normalized price vs peers](/charts/EMPD_equity_peers_normalized.png)

## DCF valuation (base / bull / bear) [S3]

> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). EV → equity bridge is explicit. Impaired equity uses a $0 option floor. Not investment advice; assumptions are editable heuristics.

- Spot price: $2.89
- Base revenue: $974,977
- Shares: 28.11M
- Funded net debt (ex-leases): $90.90M

- Lease liabilities (not in funded DCF bridge): $793,786
- Reported net debt (incl. leases): $91.69M


### EV → equity bridge (base)

- PV of explicit UFCF: $141,512
- PV of terminal value: $424,537
- **Enterprise value:** $566,050
- Less net debt (Funded net debt (ex-leases)): $90.90M
- Equity value (raw): -$90.33M
- Equity value (published): $0 — **option floor $0.00/sh applied**
- Diluted shares: 28.11M
- Implied debt recovery (EV / net debt): 0.6%
- **Share price:** $0.00

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Yr1 g → term. g</th><th class="num">UFCF margin</th><th class="num">WACC</th><th class="num">Term. g</th><th class="num">EV</th><th class="num">Equity (pub.)</th><th class="num">Share price</th><th class="num">Upside</th></tr></thead><tbody><tr><td>bear</td><td class="num">-25.0% → 1.5%</td><td class="num">1.0%</td><td class="num">8.0%</td><td class="num">1.5%</td><td class="num">$77,102</td><td class="num">$0</td><td class="num">$0.00</td><td class="num">-100.0%</td></tr><tr><td>base</td><td class="num">6.0% → 2.5%</td><td class="num">3.0%</td><td class="num">6.0%</td><td class="num">2.5%</td><td class="num">$566,050</td><td class="num">$0</td><td class="num">$0.00</td><td class="num">-100.0%</td></tr><tr><td>bull</td><td class="num">15.0% → 3.0%</td><td class="num">8.0%</td><td class="num">5.5%</td><td class="num">3.0%</td><td class="num">$1.81M</td><td class="num">$0</td><td class="num">$0.00</td><td class="num">-100.0%</td></tr></tbody></table></div>

**Terminal-value cap (base):** PV(TV) reduced so it does not exceed 75% of enterprise value (explicit UFCF remains at least 25% of EV).

**Equity option floor (base):** unlevered DCF enterprise value ($566,050) does not cover net debt ($90.90M); implied debt recovery ≈ 1% of par. Residual equity is impaired — published share price is **$0.00** (call-option floor), not a negative print.

**Terminal-value cap (bull):** PV(TV) reduced so it does not exceed 75% of enterprise value (explicit UFCF remains at least 25% of EV).

**Equity option floor (bull):** unlevered DCF enterprise value ($1.81M) does not cover net debt ($90.90M); implied debt recovery ≈ 2% of par. Residual equity is impaired — published share price is **$0.00** (call-option floor), not a negative print.

**Equity option floor (bear):** unlevered DCF enterprise value ($77,102) does not cover net debt ($90.90M); implied debt recovery ≈ 0% of par. Residual equity is impaired — published share price is **$0.00** (call-option floor), not a negative print.

### Assumption notes
- Retail/lease-heavy issuer: DCF equity bridge uses Funded Net Debt (bonds + bank debt − cash), excluding ASC 842 / capital lease liabilities.
- Base revenue growth seeded from historical rate (-75.5%).
- Explicit-period revenue growth fades linearly toward terminal g (year-1 positive growth capped at 15% to avoid terminal over-inflation).
- Recent revenue declined (-75.5% YoY); base/bull use normalized mid-cycle growth instead of extrapolating the decline.
- UFCF margin approximated from reported FCF / revenue (OCF − |capex|); interest in OCF means this is a levered-FCF proxy.
- Latest FCF margin was -48174.3%; scenarios use normalized positive margins for a going-concern DCF.
- Rf 4.25% (10y heuristic) + beta -0.38 × ERP 5.0% → r_e 2.37%.
- r_d 2.26% pretax, tax 3.5% → after-tax 2.18%.
- Weights E/V 44.9% / D/V 55.1% → WACC 2.26%.
- DCF uses clamped WACC 6.00% (raw 2.26%) for terminal-value stability.
- DCF net debt basis: Funded Net Debt (ex-leases).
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

- Year 1: revenue $1.03M, FCF $31,004 (PV $29,249), growth 6.0%
- Year 2: revenue $1.09M, FCF $32,593 (PV $29,008), growth 5.1%
- Year 3: revenue $1.13M, FCF $33,978 (PV $28,529), growth 4.2%
- Year 4: revenue $1.17M, FCF $35,125 (PV $27,822), growth 3.4%
- Year 5: revenue $1.20M, FCF $36,003 (PV $26,904), growth 2.5%
- Terminal value $568,127 (PV $424,537)

## Valuation — EV/Sales scenarios

> Priced-in model: implied price = (Revenue × EV/Sales − net debt) ÷ shares. Not a forecast.

- Spot: $2.89
- Net debt used: $91.69M
- Operating metric: Revenue (EV/Sales)

**Equity option floor (bear):** EV does not cover net debt (implied recovery 15%). Published share price is $0.00, not a negative print.

**Equity option floor (base):** EV does not cover net debt (implied recovery 27%). Published share price is $0.00, not a negative print.

**Equity option floor (bull):** EV does not cover net debt (implied recovery 37%). Published share price is $0.00, not a negative print.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Scenario</th><th class="num">Revenue (EV/Sales)</th><th class="num">EV/Sales</th><th class="num">Implied EV</th><th class="num">Equity value</th><th class="num">Implied price</th></tr></thead><tbody>
<tr><td>bear</td><td class="num">$828,730</td><td class="num">16.2x</td><td class="num">$13.47M</td><td class="num">$0</td><td class="num">$0.00</td></tr>
<tr><td>base</td><td class="num">$974,977</td><td class="num">25.0x</td><td class="num">$24.37M</td><td class="num">$0</td><td class="num">$0.00</td></tr>
<tr><td>bull</td><td class="num">$1.12M</td><td class="num">30.0x</td><td class="num">$33.64M</td><td class="num">$0</td><td class="num">$0.00</td></tr>
</tbody></table></div>

### Normalized sensitivity matrix

> Cross-check of metric ±15% vs multiple ±25% when the base path looks anomalous.

<div class="table-scroll"><table class="fin-table"><thead><tr><th>Metric case</th><th>Multiple case</th><th class="num">Share price</th><th class="num">Upside vs spot</th></tr></thead><tbody>
<tr><td>metric−15%</td><td>−25% multiple</td><td class="num">$-2.71</td><td class="num">-194%</td></tr>
<tr><td>metric−15%</td><td>base multiple</td><td class="num">$-2.52</td><td class="num">-187%</td></tr>
<tr><td>metric−15%</td><td>+25% multiple</td><td class="num">$-2.34</td><td class="num">-181%</td></tr>
<tr><td>base metric</td><td>−25% multiple</td><td class="num">$-2.61</td><td class="num">-190%</td></tr>
<tr><td>base metric</td><td>base multiple</td><td class="num">$-2.39</td><td class="num">-183%</td></tr>
<tr><td>base metric</td><td>+25% multiple</td><td class="num">$-2.18</td><td class="num">-175%</td></tr>
<tr><td>metric+15%</td><td>−25% multiple</td><td class="num">$-2.51</td><td class="num">-187%</td></tr>
<tr><td>metric+15%</td><td>base multiple</td><td class="num">$-2.26</td><td class="num">-178%</td></tr>
<tr><td>metric+15%</td><td>+25% multiple</td><td class="num">$-2.02</td><td class="num">-170%</td></tr>
</tbody></table></div>

### Assumption notes
- EBITDA missing or non-positive — switched priced-in model to EV/Sales (no placeholder EBITDA).
- Base EV/Sales seeded from current EV ÷ revenue (25.0x).

## Scenario price ranges (headwinds & tailwinds) [S38]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Spot: $2.89
- Sparse Street mean target: $6.00
- Anchor multiple: 25.0x (driver_ev_ebitda_bridge)
- Anchor EBITDA: $974,977
- Probability-weighted midpoint: **$-2.31** (heuristic weights, not a rating)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Negative free cash flow** — Latest FCF -$469.69M — cash burn raises financing risk _(source: fundamentals)_
- **Revenue contraction** — Latest revenue YoY ≈ -75.5% _(source: fundamentals)_
- **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Auto Manufacturers revenue=974977.0 ebitda=-150991841.0 fcf=-469688372.0 net_debt=91694480.0 nd_ebitda=-0.6072810252045341 target=6.0 rec=none _(source: fundamentals)_

### Tailwinds (bull-case fuel)

- **Manageable leverage** — Net debt / EBITDA ≈ -0.6x — room for reinvestment or returns _(source: fundamentals)_
- **Street target implies upside** — Mean target $6.00 vs spot $2.89 _(source: fundamentals)_
- **Product / pricing power** — ### Item 1A — Risk Factors [Web SEC Fallback] - - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/EMPD/ Find the latest Empery Digital Inc. - [HIT] All SEC Fili _(source: item_1a)_
- **Multiple re-rating / Street upgrades** — Empery Digital: Share Repurchases Depend On BTC Recovery Now (Upgrade) Let's just run through the important data. The main thing might be the current NAV discount, which at current _(source: web)_
- **Margin expansion / cost takeout** — Investor Relations :: Empery Digital Inc. (EMPD) Jun 30, 2026 · Empery Digital initiated a treasury strategy committed to efficiently and cost affectively generating capital to acq _(source: web)_
- **Contract / backlog wins** — Empery Digital Inc. EMPD - Quotes, Financials, News, Charts and... Empery Digital Inc. EMPD Overview. Data delayed 15 minutes.$0.01 per share on stocks & ETF trades, $0.75 option c _(source: web)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.18 | 0.78x | 9.8x | $-3.02 | $-3.00 | $-2.97 | -204% |
| base | 0.44 | 1.06x | 25.0x | $-2.41 | $-2.34 | $-2.28 | -181% |
| bull | 0.38 | 1.21x | 31.5x | $-2.07 | $-1.94 | $-1.81 | -167% |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- **Range:** $-3.02 – $-2.97 (mid $-3.00) · EBITDA $760,482 · multiple 9.8x
- Driver: **Negative free cash flow** — Latest FCF -$469.69M — cash burn raises financing risk
- Driver: **Revenue contraction** — Latest revenue YoY ≈ -75.5%
- Driver: **Balance-sheet / refinancing pressure** — sector=Consumer Cyclical industry=Auto Manufacturers revenue=974977.0 ebitda=-150991841.0 fcf=-469688372.0 net_debt=91694480.0 nd_ebitda=-0.6072810252045341 tar

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- **Range:** $-2.41 – $-2.28 (mid $-2.34) · EBITDA $1.03M · multiple 25.0x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ -0.6x — room for reinvestment or returns
- Driver: **Street target implies upside** — Mean target $6.00 vs spot $2.89
- Driver: **Negative free cash flow** — Latest FCF -$469.69M — cash burn raises financing risk
- Driver: **Revenue contraction** — Latest revenue YoY ≈ -75.5%

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- **Range:** $-2.07 – $-1.81 (mid $-1.94) · EBITDA $1.18M · multiple 31.5x
- Driver: **Manageable leverage** — Net debt / EBITDA ≈ -0.6x — room for reinvestment or returns
- Driver: **Street target implies upside** — Mean target $6.00 vs spot $2.89
- Driver: **Product / pricing power** — ### Item 1A — Risk Factors [Web SEC Fallback] - - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/EMPD/ Find the latest Empery Digital Inc. 
- Driver: **Multiple re-rating / Street upgrades** — Empery Digital: Share Repurchases Depend On BTC Recovery Now (Upgrade) Let's just run through the important data. The main thing might be the current NAV discou
- Driver: **Margin expansion / cost takeout** — Investor Relations :: Empery Digital Inc. (EMPD) Jun 30, 2026 · Empery Digital initiated a treasury strategy committed to efficiently and cost affectively gener

### Method notes

- Item 1A risks weighted toward headwinds.
- Current ev_ebitda multiple missing; anchored at 25.0x.
- Peer EV/EBITDA band 10.3x–30.8x (median 17.5x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

## Altman Z-score (medium-term bankruptcy risk) [S39]

**Ticker:** EMPD
**Primary model:** `classic`
**Z-score:** **-2.18** — Distress zone

### Medium-term read (18–36 months)

High bankruptcy / credit-stress risk on a medium-term horizon. Treat as a core falsifier for bullish theses until leverage and earnings repair.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | -2.18 | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | -3.45 | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | $372.4M |
| Total liabilities | $103.2M |
| Working capital | $-38.5M |
| Current assets | $14.3M |
| Current liabilities | $52.8M |
| Retained earnings | $-316.4M |
| EBIT / operating income | $-151.7M |
| Sales / revenue | $974,977 |
| Market value of equity | $81.2M |
| Book equity | $269.2M |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | -0.103 |
| X2 | Retained earnings / Total assets | -0.849 |
| X3 | EBIT / Total assets | -0.407 |
| X4 | Market equity / Total liabilities | 0.787 |
| X4b | Book equity / Total liabilities (Z'') | 2.608 |
| X5 | Sales / Total assets | 0.003 |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Primary screen uses classic public Altman Z (manufacturing-oriented sample)._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Peer & factor comps

- Sector / industry: Consumer Cyclical / Auto Manufacturers
- Peers: AMZN, WMT, TGT, COST, HD

| Ticker | Company | EV/EBITDA | P/E | FCF yield | ND/EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| EMPD | Empery Digital Inc. | -3.7x | 3.6x | 2.2% | -1.4x | -426.7% |
| AMZN | Amazon.com, Inc. | 17.5x | 25.3x | 0.1% | 0.8x | 30.6% |
| WMT | Walmart Inc. | 22.1x | 35.1x | 0.7% | 1.4x | 24.1% |
| TGT | Target Corporation | 10.3x | 17.1x | — | 1.9x | 22.0% |
| COST | Costco Wholesale Corporation | 30.8x | 42.4x | 1.6% | -0.1x | 29.2% |
| HD | Home Depot, Inc. (The) | 16.1x | 21.0x | — | 2.5x | 128.4% |
| **Peer median** | | 17.5x | 25.3x | 0.7% | 1.4x | 29.2% |

- Peer set (heuristic sector/industry): AMZN, WMT, TGT, COST, HD
- Beta vs AMZN (daily, ~5y overlap): 0.41

_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._

## Earnings, guidance & revision catalysts

- Next earnings (calendar): 2026-11-06

| Date | EPS est | EPS actual | Surprise | 1-day move |
|---|---:|---:|---:|---:|
| 2026-11-06 | -0.11 | — | — | — |
| 2026-08-07 | -0.11 | -1.53 | -1.42 | -11.1% |
| 2026-05-08 | -0.10 | -2.59 | -2.49 | 5.6% |
| 2023-11-01 | -388800.39 | -2649602.65 | -2260802.26 | -5.3% |
| 2023-08-11 | -489600.49 | -1224001.22 | -734400.73 | -8.0% |
| 2023-05-05 | -475200.48 | -432000.43 | 43200.05 | 4.0% |
| 2023-03-07 | -475200.48 | -460800.46 | 14400.02 | -1.2% |
| 2022-11-10 | -561600.56 | -460800.46 | 100800.10 | 2.3% |
| 2022-08-15 | -518400.52 | -590400.59 | -72000.07 | 1.5% |
| 2022-05-12 | -576000.58 | -576000.58 | 0.00 | 21.4% |
| 2022-03-23 | -777600.78 | -1785601.79 | -1008001.01 | -17.9% |

_EPS surprise vs 1-day move Pearson r=0.446 (n=10, p≈0.159); treat as suggestive only._

_Guidance vs Street and adjusted EBITDA are often missing from free feeds; use web/SEC sections for narrative guidance._

## Recent SEC filings (10-Q / 8-K)

| Date | Form | Description |
|---|---|---|
| 2026-08-07 | 10-Q | [FORM 10-Q FOR JUN 2026](https://www.sec.gov/Archives/edgar/data/1829794/000168316826006099/empery_i10q-063026.htm) |
| 2026-07-23 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1829794/000168316826005723/empery_8k.htm) |
| 2026-07-10 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1829794/000168316826005429/empery_8k.htm) |
| 2026-07-06 | 8-K | [FORM 8-K](https://www.sec.gov/Archives/edgar/data/1829794/000168316826005307/empery_8k.htm) |
| 2026-07-01 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1829794/000168316826005201/empery_8k.htm) |
| 2026-06-30 | 8-K | [FORM 8-K](https://www.sec.gov/Archives/edgar/data/1829794/000168316826005178/empery_8k.htm) |
| 2026-06-03 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1829794/000168316826004479/empery_8k.htm) |
| 2026-05-08 | 10-Q | [FORM 10-Q FOR MAR 2026](https://www.sec.gov/Archives/edgar/data/1829794/000168316826003608/empery_i10q-033126.htm) |
| 2026-03-27 | 10-K | [FORM 10-K FOR DEC 2025](https://www.sec.gov/Archives/edgar/data/1829794/000168316826002333/empery_i10k-123125.htm) |
| 2026-03-23 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1829794/000168316826002114/empery_8k.htm) |
| 2026-02-11 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1829794/000168316826000898/empery_8k.htm) |
| 2026-02-09 | 8-K | [CURRENT REPORT](https://www.sec.gov/Archives/edgar/data/1829794/000168316826000866/empery_8k.htm) |

_Headlines/meta only — documents not fully parsed in this pass._

## Key driver analysis (quarterly)

Pearson / Spearman correlations of quarterly stock returns with fundamentals.

| Driver | Pearson r | p | n | Spearman ρ | p |
|---|---:|---:|---:|---:|---:|
| Revenue growth (YoY) | — | — | 1 | — | — |
| Free cash flow | -0.610 | 0.183 | 5 | -0.700 | 0.090 |
| FCF margin | -0.616 | 0.176 | 5 | -0.700 | 0.090 |
| Operating cash flow | -0.524 | 0.286 | 5 | -0.700 | 0.090 |
| Long-term debt level | -0.741 | 0.056 | 5 | -0.900 | 0.000 |
| EBITDA | 0.746 | 0.052 | 5 | 0.800 | 0.021 |
| Capex (abs) | 0.609 | 0.184 | 5 | 0.800 | 0.021 |

### Regime check (FCF)

- later: r=-0.61 (n=5, p≈0.183)

- Correlations describe association, not causation.
- Small samples (especially regime splits) are directional only.
- Regime split at 2024-06-30 (sample midpoint); directional only.

## 1. Executive Summary & Investment Recommendation

**Recommendation**: UNDERWEIGHT
**12-Month Target Price**: $0.00 (Methodology: Adaptive EV/Sales and asset/run-rate multiples ($0 DCF floor excluded from the 12-month PT))
**Target Price Spread**: Base -100.0%, Bull -100.0%, Bear -100.0% vs. Spot ($2.89)

- **Pillar 1 — cash generation:** revenue $974,977, FCF -$469.69M, FCF yield -578.2%, ROIC -42.0%.
- **Pillar 2 — leverage mix:** funded ND $90.90M (-0.60x EBITDA) vs reported ND $91.69M (-0.61x) with leases $793,786.
- **Pillar 3 — operating trajectory:** Rev YoY -75.5%, op. margin -3161.2%.

## 2. Variant Perception & Street Consensus Debate

- **Street Consensus View:** rec=none, mean target=$6.00. Sparse targets are not a full Street model.
- **Variant Thesis:** (1) funded-vs-lease split can re-rate equity if the market capitalizes ASC 842 as funded debt; (2) UFCF DCF vs levered FCF; (3) peer-median EV/EBITDA vs the name's print.
- **The Inflection Trigger:** funded ND/EBITDA path and whether FCF covers capex plus funded-debt service.

## 3. Segment Operating Teardown & Revenue Forensics

| Segment / Business Line | Key Revenue Engines / Products | Revenue Share (%) | Operating Margin (%) | Core Operational Drivers |
| :--- | :--- | :--- | :--- | :--- |
| Consolidated operations | — | 100.0% | -3161.2% | — |
| **Total / Consolidated** | — | **100.0%** | **-3161.2%** | — |

## Segment breakdown & revenue mix

- _Source tag: **[Web SEC Fallback]** — synthesized from public web results after local Item extraction failed; verify against EDGAR before relying on wording._  TRANSCRIPTS / GUIDANCE WEB:

## Recent operational dynamics

- Not disclosed in extracts.

## Balance sheet forensics & refinancing

- Not disclosed in extracts.

## Guidance evolution & sentiment

- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.

- **Margin mechanics / channel mix:** Not disclosed in structured feed unless MD&A extract below states it. Company-level ROIC -42.0%.

## 4. Balance Sheet, Credit Durability & Capital Allocation

| Capital Structure Element | Amount ($M / $B) | % of Total EV | Notes & Interest Profile |
| :--- | :--- | :--- | :--- |
| Cash & Cash Equivalents | $8.96M | 6.7% | Unrestricted liquidity |
| Funded Financial Debt | $99.86M | 75.0% | Senior notes & credit facilities |
| ASC 842 Lease Liabilities | $793,786 | 0.6% | Capitalized operating leases |
| **Total Debt Stack** | **$100.66M** | **75.6%** | — |
| **Funded Net Debt / Reported Net Debt** | **$90.90M / $91.69M** | — | **-0.6x / -0.6x EBITDA** |

- Cash & Equivalents: $8.96M
- Funded Financial Debt (senior notes / credit facilities): $99.86M
- ASC 842 Lease Liabilities: $793,786
- Net Debt / EBITDA (Reported vs Funded): -0.61x vs -0.60x
- Interest coverage (EBIT / interest): -67.3x
- Liquidity runway: 0.2 months at trailing FCF burn (-$469.69M / year vs cash $8.96M)
- Cash-burn / adaptive note: Trailing EBITDA is negative (-$150.99M). Trailing FCF is negative (-$469.69M). UFCF DCF prints a $0.00 option floor — 12-month PT must use EV/Sales and asset/run-rate multiples, not that floor alone.
- Debt maturity wall (1–5 years): Not disclosed in structured feed.
- Dividend yield: —; buybacks: Not disclosed.
- Altman Z: -2.1827084585287375 (distress; classic). High bankruptcy / credit-stress risk on a medium-term horizon. Treat as a core falsifier for bullish theses until leverage and earnings repair.

## 5. Integrated Valuation & Scenario Blueprint

- **Cost of capital:** Rf 4.2%, beta -0.38x, ERP 5.0% → r_e 2.4%; r_d 2.3%, tax 3.5% → after-tax 2.2%; E/V 44.9% vs D/V 55.1% → WACC 6.0%
- **EV → equity (base):** PV UFCF $141,512 + PV TV $424,537 = EV $566,050; less funded ND $90.90M → raw equity -$90.33M → published $0 (option floor $0.00/sh) / $0.00.

| Metric | Bear Case | Base Case | Bull Case |
| :--- | :--- | :--- | :--- |
| Operating Metric Anchor | Revenue (EV/Sales) $828,730 | Revenue (EV/Sales) $974,977 | Revenue (EV/Sales) $1.12M |
| Target Multiple / WACC | 16.2x / 8.0% | 25.0x / 6.0% | 30.0x / 5.5% |
| Implied Enterprise Value | $13.47M | $24.37M | $33.64M |
| Less: Net Debt & Leases | $90.90M | $90.90M | $90.90M |
| **Target Share Price** | **$0.00** | **$0.00** | **$0.00** |
| **Implied Upside / Downside** | **-100.0%** | **-100.0%** | **-100.0%** |


**Institutional Peer Comps Matrix**

| Ticker | Company Name | EV / Sales | EV / EBITDA | P / E | ND / EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| EMPD | Empery Digital Inc. | 212.0x | -3.7x | 3.6x | -1.4x | -4.3% |
| AMZN | Amazon.com, Inc. | 3.8x | 17.5x | 25.3x | 0.8x | 30.6% |
| WMT | Walmart Inc. | 1.4x | 22.1x | 35.1x | 1.4x | 24.1% |
| TGT | Target Corporation | 0.8x | 10.3x | 17.1x | 1.9x | 22.0% |
| COST | Costco Wholesale Corporation | 1.4x | 30.8x | 42.4x | -0.1x | 29.2% |
| HD | Home Depot, Inc. (The) | 2.4x | 16.1x | 21.0x | 2.5x | N/M (Capital Base Distortion) |
| Peer Median | — | 1.4x | 17.5x | 25.3x | 1.4x | 29.2% |

| Top-Line Growth \ Margin / Multiple | Multiple -20% | Base Multiple | Multiple +20% |
| :--- | :--- | :--- | :--- |
| **Lower Growth Case** | $0.00 (-100.0%) | $0.00 (-100.0%) | $0.00 (-100.0%) |
| **Base Growth Case** | $0.00 (-100.0%) | **$0.00 (-100.0%)** | $0.00 (-100.0%) |
| **Higher Growth Case** | $0.00 (-100.0%) | $0.00 (-100.0%) | $0.00 (-100.0%) |

## 6. Catalyst Roadmap & Thesis Falsification Criteria

| Date / Window | Event / Filing | Expected Focus & Key Metric to Monitor |
| :--- | :--- | :--- |
| 2026-11-06 | Earnings | Next print from calendar |
| 2026-08-07 | 10-Q | FORM 10-Q FOR JUN 2026 |
| 2026-07-23 | 8-K | CURRENT REPORT |
| 2026-07-10 | 8-K | CURRENT REPORT |
| 2026-07-06 | 8-K | FORM 8-K |
| 2026-07-01 | 8-K | CURRENT REPORT |

- Peer tape: AMZN, WMT, TGT, COST, HD.

**Thesis Falsifiers (Kill Switches)**

- *Kill Switch 1 (Liquidity / Cash Burn)*: Cash runway below six months at trailing FCF burn, or a primary raise that dilutes shares >15% without a contracted capacity offset. Current cash $8.96M.
- *Kill Switch 2 (Execution / Contract Failure)*: Contracted pipeline, lease, or MW energization slips more than two quarters vs the last disclosed timetable.
- *Kill Switch 3 (Unit Cost / Margin Break)*: Company-level operating margin break vs last reported print (-3161.2%) without a disclosed price/mix or unit-cost offset.
- *Credit overlay*: Funded ND/EBITDA sustained above -0.60x without EBITDA growth (or >4.0x if funded print was lower).

_Source limits: yfinance + SEC extracts + public web. Heuristic peers. Local draft — not investment advice._

## Early proxy tracker

| Proxy | Why it matters | Current signal | Source |
| --- | --- | --- | --- |
| Guidance / outlook | Forward cash/earnings path | Empery Digital Inc (EMPD) Stock Forecast & Price Target - Investing.com Our Empery Digital Inc stock forecast data is based on consensus analyst prediction, covering public compani | Empery Digital Inc (EMPD) Stock Forecast & Price Target - Investing.com |
| Contract / backlog | Demand durability | Empery Digital Inc. EMPD - Quotes, Financials, News, Charts and... Empery Digital Inc. EMPD Overview. Data delayed 15 minutes.$0.01 per share on stocks & ETF trades, $0.75 option c | Empery Digital Inc. EMPD - Quotes, Financials, News, Charts and... |
| Leverage / leases / refinancing | Balance-sheet repair | Investor Relations :: Empery Digital Inc. (EMPD) Investor Relations Latest News View All News Jul 23, 2026 • 8:30am EDT Empery Digital Announces $20 Million Strategic Investment in | Investor Relations :: Empery Digital Inc. (EMPD) |

_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._

## Catalyst calendar

| Window | Catalyst | Notes |
|---|---|---|
| 2026-11-06 | Earnings | Next report date from yfinance calendar |
| 2026-08-07 | 10-Q | FORM 10-Q FOR JUN 2026 |
| 2026-07-23 | 8-K | CURRENT REPORT |
| 2026-07-10 | 8-K | CURRENT REPORT |
| 2026-07-06 | 8-K | FORM 8-K |
| 2026-07-01 | 8-K | CURRENT REPORT |
| 2026-06-30 | 8-K | FORM 8-K |
| 2026-06-03 | 8-K | CURRENT REPORT |
| 2026-05-08 | 10-Q | FORM 10-Q FOR MAR 2026 |
| 2026-03-27 | 10-K | FORM 10-K FOR DEC 2025 |
| 2026-03-23 | 8-K | CURRENT REPORT |
| 2026-02-11 | 8-K | CURRENT REPORT |
| 2026-02-09 | 8-K | CURRENT REPORT |
| Jul 23, 2026 | Web event | Empery Digital Inc Stock Price Today | NASDAQ: EMPD Live |
| Aug 4, 2026 | Web event | Empery Digital Inc. Research & Ratings | EMPD | Barron's |
| Jun 30, 2026 | Web event | Investor Relations :: Empery Digital Inc. (EMPD) |
| Aug 12, 2025 | Web event | Empery Digital Inc. 10-Q - SEC.gov |

## Web research — web_analysts

- Queries: Empery Digital Inc. (EMPD) stock analyst price target OR consensus, Empery Digital Inc. (EMPD) stock rating OR upgrade OR downgrade OR wall street, Empery Digital Inc. (EMPD) guidance OR investor day OR catalyst
- Unique hits: 11
- Pages fetched: 0/3

### Web synthesis — web_analysts
- [HIT] Empery Digital Inc (EMPD) Stock Forecast & Price Target - Investing.com | www.investing.com | https://www.investing.com/equities/volcon-consensus-estimates Our Empery Digital Inc stock forecast data is based on consensus analyst prediction, covering public companies earnings per share and revenue.
- Assess the Empery Digital stock price estimates.
- (EMPD) Stock Forecast, Price Target, and Price Chart | Seeking Alpha | seekingalpha.com | https://seekingalpha.com/symbol/EMPD/ratings/sell-side-ratings Get detailed forecast and price target charts for Empery Digital Inc.

### Sources found
- [Empery Digital Inc (EMPD) Stock Forecast & Price Target - Investing.com](https://www.investing.com/equities/volcon-consensus-estimates)
  - Our Empery Digital Inc stock forecast data is based on consensus analyst prediction, covering public companies earnings per share and revenue. Assess the Emp…
- [Empery Digital Inc. (EMPD) Stock Forecast, Price Target, and Price Chart | Seeking Alpha](https://seekingalpha.com/symbol/EMPD/ratings/sell-side-ratings)
  - Get detailed forecast and price target charts for Empery Digital Inc. stock on Seeking Alpha. Click here to see the forecast for EMPD stock
- [Empery Digital (EMPD) Stock Statistics & Valuation Metrics - TipRanks.com](https://www.tipranks.com/stocks/empd/statistics)
  - The average price target for Empery Digital is ―, which is 11.43% higher than the current price. The consensus rating is ―
- [Empery Digital Inc Stock Price Today | NASDAQ: EMPD Live - Investing.com](https://www.investing.com/equities/volcon)
  - The average 12-month price target for Empery Digital is 6.000 USD, with a high estimate of 6 USD and a low estimate of 6 USD. 1 analysts recommend buying the…
- [Empery Digital: Share Repurchases Depend On BTC Recovery Now (Upgrade)](https://seekingalpha.com/article/4889211-empery-digital-share-repurchases-depend-on-btc-recovery-now-upgrade)
  - Let's just run through the important data. The main thing might be the current NAV discount, which at current prices and given the cash balances on Bitcoin s…
- [Empery Digital Announces Update on Share Repurchase Program](https://www.nasdaq.com/press-release/empery-digital-announces-update-share-repurchase-program-2026-04-20)
  - AUSTIN, Texas--(BUSINESS WIRE)-- Empery Digital Inc. (NASDAQ: EMPD) (the "Company" or "Empery Digital") today announced an update on its previously authorize…
- [Empery Digital Inc.](https://www.barrons.com/market-data/stocks/empd/interactive-chart)
  - Empery Digital Inc. advanced stock charts by Barron's. View EMPD historical stock data and compare to other stocks, and exchanges.
- [EMPD | Empery Digital Inc. Analyst Estimates & Ratings – WSJ](https://www.wsj.com/market-data/quotes/EMPD/research-ratings)
  - Empery Digital Inc. analyst ratings, historical stock prices, earnings estimates & actuals. EMPD updated stock price target summary.
- [EMPD | Empery Digital Inc. Stock Overview (U.S.: Nasdaq ...](https://www.barrons.com/market-data/stocks/empd)
  - 1 day ago · Complete Empery Digital Inc. stock information by Barron's. View real-time EMPD stock price and news, along with industry-best analysis.
- [Empery Digital Inc. (EMPD) Stock Price, News, Quote & History ...](https://finance.yahoo.com/quote/EMPD/?fr=sycsrp_catchall)
  - Find the latest Empery Digital Inc. (EMPD) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Empery Digital Inc. Research & Ratings | EMPD | Barron's](https://www.barrons.com/market-data/stocks/empd/research-ratings)
  - Aug 4, 2026 · Empery Digital Inc. research and ratings by Barron's. View EMPD revenue estimates and earnings estimates, as well as in-depth analyst breakdowns.

### Search warnings
- news:Empery Digital Inc. (EMPD) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:Empery Digital Inc. (EMPD) guidance OR investor day OR catalyst: No results found.

## Web research — web_drivers

- Queries: Empery Digital Inc. (EMPD) outlook OR catalyst OR commodity OR demand drivers, Empery Digital Inc. (EMPD) sector drivers OR market demand OR competitive position, Empery Digital Inc. (EMPD) backlog OR contract OR refinancing OR leverage
- Unique hits: 9
- Pages fetched: 3/3

### Web synthesis — web_drivers
- [HIT] Catalyst | www.catalystsolutions.com | https://www.catalystsolutions.com/ Market Volatility Demands Cost Predictability For nearly three decades, Catalyst Solutions has partnered exclusively with healthcare payers across 48 states to deliver technology-agnostic BPO/BPM, BPaaS, Consulting, and Digital + AI solutions—sharing risk, accountability and savings to deliver predictable results.
- [HIT] Investor Relations :: Empery Digital Inc.
- (EMPD) | ir.emperydigital.com | https://ir.emperydigital.com/ Jun 30, 2026 · Empery Digital initiated a treasury strategy committed to efficiently and cost affectively generating capital to acquire bitcoin, the Company’s primary treasury asset.

### Sources found
- [Catalyst](https://www.catalystsolutions.com/)
  - Market Volatility Demands Cost Predictability For nearly three decades, Catalyst Solutions has partnered exclusively with healthcare payers across 48 states …
- [Investor Relations :: Empery Digital Inc. (EMPD)](https://ir.emperydigital.com/)
  - Jun 30, 2026 · Empery Digital initiated a treasury strategy committed to efficiently and cost affectively generating capital to acquire bitcoin, the Company’…
- [Empery Digital Inc. 10-Q - SEC.gov](https://www.sec.gov/Archives/edgar/data/1829794/000168316825005920/empery_i10q-063025.htm)
  - Aug 12, 2025 · For the transition period from ________ to__________ Commission file number: 001-40867 Empery Digital Inc. (Exact Name of Registrant as Specif…
- [Latest SEC filings for Empery Digital Inc. (EMPD) | Seeking Alpha](https://seekingalpha.com/symbol/EMPD/sec-filings)
  - 1 day ago · Empery Digital Inc. (EMPD) - 10-Q - Quarterly Report SEC FilingsFri, Aug 07
- [Empery Digital Inc. (EMPD) Company Profile & Facts - Yahoo ...](https://finance.yahoo.com/quote/EMPD/profile/?fr=sycsrp_catchall)
  - See the company profile for Empery Digital Inc. (EMPD) including business summary, industry/sector information, number of employees, business summary, corpor…
- [Empery Digital Inc. (EMPD) Stock Price, News... - Yahoo Finance](https://finance.yahoo.com/quote/EMPD/)
  - Find the latest Empery Digital Inc. (EMPD) stock quote, history, news and other vital information to help you with your stock trading and investing.
- [Empery Digital Inc Stock Price Today | NASDAQ: EMPD Live](https://www.investing.com/equities/volcon)
  - Empery Digital Inc. (EMPD) said its financial obligation for a planned Midwest data center investment is limited to $65 millionEmpery Digital Inc. (EMPD), a …
- [Empery Digital Inc. EMPD - Quotes, Financials, News, Charts and...](https://money.usnews.com/investing/stocks/empd-empery-digital-inc)
  - Empery Digital Inc. EMPD Overview. Data delayed 15 minutes.$0.01 per share on stocks & ETF trades, $0.75 option contracts ($1 for 1st contract), and no extra…
- [Volcon, Inc. EMPD Fundamental Data | Intrinio](https://data.intrinio.com/company/EMPD)
  - Empery Digital (EMPD) announced an update on its previously authorized share repurchase program.With 55% ownership of the shares, Empery Digital Inc. (NASDAQ…

### Search warnings
- news:Empery Digital Inc. (EMPD) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:Empery Digital Inc. (EMPD) sector drivers OR market demand OR competitive position: No results found.
- news:Empery Digital Inc. (EMPD) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S25]
- Filing: 10-K dated 2026-04-21 for —
- Accession: 0001683168-26-003108
- Local extraction: failed or incomplete (Item 1: 0 chars; Item 1A: 0 chars; Item 7: 0 chars)

- Note: one or more Item sections were empty locally; qualitative blocks may use **[Web SEC Fallback]** synthesis tagged as such.

## Research loop (think → act)

1. _heuristic_ — Coverage looks adequate for this pass; stopping iterative loop.

## Sources

- **[S1]** EMPD fundamentals (yfinance)
  - Empery Digital Inc.: price=2.89, rev=974977.0, fcf=-469688372.0, shares=28110111.0, rev_cagr=-0.40145087150600767, ROIC=-0.420330674381061, FCF yield=-5.7816179240944505
- **[S2]** EMPD EV/EBITDA valuation (multiples)
  - Base implied price=0.0, multiple=25.0
- **[S3]** EMPD DCF valuation (dcf)
  - Base share price=0.0, bull=0.0, bear=0.0
- **[S4]** EMPD peer comps (peers)
  - Peers: AMZN, WMT, TGT, COST, HD; rows=6
- **[S5]** EMPD earnings history (earnings)
  - rows=11; next=2026-11-06
- **[S6]** Empery Digital Inc (EMPD) Stock Forecast & Price Target - Investing.com (web) — https://www.investing.com/equities/volcon-consensus-estimates
  - Our Empery Digital Inc stock forecast data is based on consensus analyst prediction, covering public companies earnings per share and revenue. Assess the Empery Digital stock pr…
- **[S7]** Empery Digital Inc. (EMPD) Stock Forecast, Price Target, and Price Chart | Seeking Alpha (web) — https://seekingalpha.com/symbol/EMPD/ratings/sell-side-ratings
  - Get detailed forecast and price target charts for Empery Digital Inc. stock on Seeking Alpha. Click here to see the forecast for EMPD stock
- **[S8]** Empery Digital (EMPD) Stock Statistics & Valuation Metrics - TipRanks.com (web) — https://www.tipranks.com/stocks/empd/statistics
  - The average price target for Empery Digital is ―, which is 11.43% higher than the current price. The consensus rating is ―
- **[S9]** Empery Digital Inc Stock Price Today | NASDAQ: EMPD Live - Investing.com (web) — https://www.investing.com/equities/volcon
  - The average 12-month price target for Empery Digital is 6.000 USD, with a high estimate of 6 USD and a low estimate of 6 USD. 1 analysts recommend buying the stock, while 0 sugg…
- **[S10]** Empery Digital: Share Repurchases Depend On BTC Recovery Now (Upgrade) (web) — https://seekingalpha.com/article/4889211-empery-digital-share-repurchases-depend-on-btc-recovery-now-upgrade
  - Let's just run through the important data. The main thing might be the current NAV discount, which at current prices and given the cash balances on Bitcoin sold (capitulation at…
- **[S11]** Empery Digital Announces Update on Share Repurchase Program (web) — https://www.nasdaq.com/press-release/empery-digital-announces-update-share-repurchase-program-2026-04-20
  - AUSTIN, Texas--(BUSINESS WIRE)-- Empery Digital Inc. (NASDAQ: EMPD) (the "Company" or "Empery Digital") today announced an update on its previously authorized share repurchase p…
- **[S12]** Empery Digital Inc. (web) — https://www.barrons.com/market-data/stocks/empd/interactive-chart
  - Empery Digital Inc. advanced stock charts by Barron's. View EMPD historical stock data and compare to other stocks, and exchanges.
- **[S13]** EMPD | Empery Digital Inc. Analyst Estimates & Ratings – WSJ (web) — https://www.wsj.com/market-data/quotes/EMPD/research-ratings
  - Empery Digital Inc. analyst ratings, historical stock prices, earnings estimates & actuals. EMPD updated stock price target summary.
- **[S14]** Catalyst (web) — https://www.catalystsolutions.com/
  - Market Volatility Demands Cost Predictability For nearly three decades, Catalyst Solutions has partnered exclusively with healthcare payers across 48 states to deliver technolog…
- **[S15]** Investor Relations :: Empery Digital Inc. (EMPD) (web) — https://ir.emperydigital.com/
  - Jun 30, 2026 · Empery Digital initiated a treasury strategy committed to efficiently and cost affectively generating capital to acquire bitcoin, the Company’s primary treasury a…
- **[S16]** Empery Digital Inc. 10-Q - SEC.gov (web) — https://www.sec.gov/Archives/edgar/data/1829794/000168316825005920/empery_i10q-063025.htm
  - Aug 12, 2025 · For the transition period from ________ to__________ Commission file number: 001-40867 Empery Digital Inc. (Exact Name of Registrant as Specified in Its Charter)
- **[S17]** Latest SEC filings for Empery Digital Inc. (EMPD) | Seeking Alpha (web) — https://seekingalpha.com/symbol/EMPD/sec-filings
  - 1 day ago · Empery Digital Inc. (EMPD) - 10-Q - Quarterly Report SEC FilingsFri, Aug 07
- **[S18]** Empery Digital Inc. (EMPD) Company Profile & Facts - Yahoo ... (web) — https://finance.yahoo.com/quote/EMPD/profile/?fr=sycsrp_catchall
  - See the company profile for Empery Digital Inc. (EMPD) including business summary, industry/sector information, number of employees, business summary, corporate governance, key …
- **[S19]** Empery Digital Inc. (EMPD) Stock Price, News... - Yahoo Finance (web) — https://finance.yahoo.com/quote/EMPD/
  - Find the latest Empery Digital Inc. (EMPD) stock quote, history, news and other vital information to help you with your stock trading and investing.
- **[S20]** Empery Digital Inc Stock Price Today | NASDAQ: EMPD Live (web) — https://www.investing.com/equities/volcon
  - Empery Digital Inc. (EMPD) said its financial obligation for a planned Midwest data center investment is limited to $65 millionEmpery Digital Inc. (EMPD), a bitcoin treasury com…
- **[S21]** Empery Digital Inc. EMPD - Quotes, Financials, News, Charts and... (web) — https://money.usnews.com/investing/stocks/empd-empery-digital-inc
  - Empery Digital Inc. EMPD Overview. Data delayed 15 minutes.$0.01 per share on stocks & ETF trades, $0.75 option contracts ($1 for 1st contract), and no extra charge for broker a…
- **[S22]** Catalyst (web_page) — https://www.catalystsolutions.com/
  - Catalyst 0 Market Volatility Demands Cost Predictability For nearly three decades, Catalyst Solutions has partnered exclusively with healthcare payers across 48 states to delive…
- **[S23]** Investor Relations :: Empery Digital Inc. (EMPD) (web_page) — https://ir.emperydigital.com/
  - Investor Relations :: Empery Digital Inc. (EMPD) Investor Relations Latest News View All News Jul 23, 2026 • 8:30am EDT Empery Digital Announces $20 Million Strategic Investment…
- **[S24]** Empery Digital Inc. 10-Q (web_page) — https://www.sec.gov/Archives/edgar/data/1829794/000168316825005920/empery_i10q-063025.htm
  - Empery Digital Inc. 10-Q false Q2 2025 --12-31 0001829794 7 2 7 1 7 4 8 4 0001829794 2025-01-01 2025-06-30 0001829794 2025-08-08 0001829794 2025-06-30 0001829794 2024-12-31 0001…
- **[S25]** EMPD 10-K (sec)
  - Item 1 chars=0, Item 1A chars=0, Item 7 chars=0, ok=False, source=edgartools
- **[S26]** EMPD 10-Q 2026-08-07 (sec) — https://www.sec.gov/Archives/edgar/data/1829794/000168316826006099/empery_i10q-063026.htm
  - FORM 10-Q FOR JUN 2026
- **[S27]** EMPD 8-K 2026-07-23 (sec) — https://www.sec.gov/Archives/edgar/data/1829794/000168316826005723/empery_8k.htm
  - CURRENT REPORT
- **[S28]** EMPD 8-K 2026-07-10 (sec) — https://www.sec.gov/Archives/edgar/data/1829794/000168316826005429/empery_8k.htm
  - CURRENT REPORT
- **[S29]** EMPD 8-K 2026-07-06 (sec) — https://www.sec.gov/Archives/edgar/data/1829794/000168316826005307/empery_8k.htm
  - FORM 8-K
- **[S30]** EMPD 8-K 2026-07-01 (sec) — https://www.sec.gov/Archives/edgar/data/1829794/000168316826005201/empery_8k.htm
  - CURRENT REPORT
- **[S31]** EMPD 8-K 2026-06-30 (sec) — https://www.sec.gov/Archives/edgar/data/1829794/000168316826005178/empery_8k.htm
  - FORM 8-K
- **[S32]** EMPD 8-K 2026-06-03 (sec) — https://www.sec.gov/Archives/edgar/data/1829794/000168316826004479/empery_8k.htm
  - CURRENT REPORT
- **[S33]** EMPD 10-Q 2026-05-08 (sec) — https://www.sec.gov/Archives/edgar/data/1829794/000168316826003608/empery_i10q-033126.htm
  - FORM 10-Q FOR MAR 2026
- **[S34]** Item 1 Business summary (nlp)
  - ### Item 1 — Business [Web SEC Fallback] - - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/EMPD/ Empery Digital Inc. - engages in digital asset treasury bu…
- **[S35]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors [Web SEC Fallback] - - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/EMPD/ Find the latest Empery Digital Inc. - [HIT] All SEC F…
- **[S36]** Item 7 summary (nlp)
  - ### Item 7 — MD&A [Web SEC Fallback] - - Yahoo Finance | finance.yahoo.com | https://finance.yahoo.com/quote/EMPD/ Find the latest Empery Digital Inc. - [HIT] Empery Digital Inc…
- **[S37]** EMPD associate forensics (associate)
  - mode=rules
- **[S38]** EMPD scenario price ranges (scenarios)
  - ok=True; base mid=-2.3428434523079615; headwinds=3; tailwinds=6
- **[S39]** EMPD Altman Z-score (altman)
  - ok=True; model=classic; Z=-2.1827084585287375; zone=distress
- **[S40]** EMPD driver analysis (drivers)
  - ok=True; drivers=7
- **[S41]** EMPD equity-analyst note (memo)
  - mode=rules; proxies=3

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
