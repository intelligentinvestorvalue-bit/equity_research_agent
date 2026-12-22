# MDTR — Planned Research Report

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
- Company: None
- Sector / industry: — / —
- Price: None
- 52-week range: — – —
- Market cap: —
- Enterprise value: —
- Shares outstanding: —
- Beta: —
- Book equity: —
- Revenue (latest): —
- EBITDA (latest): —
- Free cash flow (latest): —
- Operating income: —
- Operating margin: —
- EV / EBITDA: —
- ROIC: —
- FCF yield: —
- Debt / Equity: —
- FCF / share: —
- Revenue / share: —

### Capital structure
- Cash: —
- Short-term debt: —
- Long-term debt: —
- Total debt (reported, may include leases): —
- Funded financial debt (bonds/bank): —
- Lease liabilities (ASC 842 / capital leases): —
- Net debt (total − cash): —
- Funded net debt (funded − cash): —
- Net debt / EBITDA (reported): —
- Funded net debt / EBITDA: —
- Working capital: —
- Total assets: —
- Total liabilities: —
- Retained earnings: —
- Current ratio: —

### Growth
- Revenue CAGR: —
- FCF CAGR: —
- Latest revenue YoY: —
- Latest FCF YoY: —

## Charts

### Normalized price vs peers
![Normalized price vs peers](/charts/MDTR_equity_peers_normalized.png)

## DCF valuation (base / bull / bear) [S36]

> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). EV → equity bridge is explicit. Impaired equity uses a $0 option floor. Not investment advice; assumptions are editable heuristics.

- **Error:** Cannot run DCF without positive base revenue.
- **Error:** Cannot run DCF without shares outstanding.

## Valuation — multiples unavailable

> Could not form EV/EBITDA, EV/Sales, or P/B scenarios without inventing metrics.

- EBITDA/revenue/book unavailable — cannot form priced-in multiples without inventing metrics.

## Scenario price ranges (headwinds & tailwinds) [S28]

> Medium-term (18–36 months (medium / medium-long term)) driver → EV/EBITDA bridge. Distinct from the FCF DCF path. Not investment advice.

- Anchor multiple: 8.0x (driver_ev_ebitda_bridge)
- Driver extraction: `rules`

### Headwinds (bear-case fuel)

- **Balance-sheet / refinancing pressure** — sector=None industry=None revenue=None ebitda=None fcf=None net_debt=None nd_ebitda=None target=None rec=None _(source: fundamentals)_

### Tailwinds (bull-case fuel)

- **Product / pricing power** — ### Item 1A — Risk Factors [Web SEC Fallback] - 10-K Annual Report May 2020.Summary Of Significant Accounting Policies - Revenues (Details). - [HIT] Mediterranean Towers Ltd Stock  _(source: item_1a)_
- **Margin expansion / cost takeout** — ### Item 1 — Business [Web SEC Fallback] - | www.barrons.com | https://www.barrons.com/market-data/stocks/mdtr?countrycode=jo View real-time MDTR stock price and news, along with i _(source: item_1)_
- **Multiple re-rating / Street upgrades** — Mediterranean Towers Ltd. (MDTR.TA) Analyst... - Yahoo Finance See Mediterranean Towers Ltd. (MDTR.TA) stock analyst estimates, including earnings and revenue, EPS, upgrades and do _(source: web)_
- **Growth / execution upside** — Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Forecasts - Yahoo Finance Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Forecasts - Yahoo Financ _(source: web_page)_

### Price ranges by case

| Case | Prob. | Metric vs TTM | Multiple | Price low | Mid | High | Upside vs spot |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 0.18 | — | — | — | — | — | Missing positive EBITDA and revenue — cannot price scenarios; Missing shares outstanding |
| base | 0.44 | — | — | — | — | — | Missing positive EBITDA and revenue — cannot price scenarios; Missing shares outstanding |
| bull | 0.38 | — | — | — | — | — | Missing positive EBITDA and revenue — cannot price scenarios; Missing shares outstanding |

#### Bear — headwinds dominate

Headwinds bite: weaker operating trajectory and multiple compression. Equity duration shrinks if cash generation fails to offset leverage / competitive pressure.

- Driver: **Balance-sheet / refinancing pressure** — sector=None industry=None revenue=None ebitda=None fcf=None net_debt=None nd_ebitda=None target=None rec=None

#### Base — mixed execution

Balanced path: some tailwinds offset headwinds. Operating scale roughly holds with modest repair/normalization; valuation stays near the current EV/EBITDA anchor.

- Driver: **Product / pricing power** — ### Item 1A — Risk Factors [Web SEC Fallback] - 10-K Annual Report May 2020.Summary Of Significant Accounting Policies - Revenues (Details). - [HIT] Mediterrane
- Driver: **Margin expansion / cost takeout** — ### Item 1 — Business [Web SEC Fallback] - | www.barrons.com | https://www.barrons.com/market-data/stocks/mdtr?countrycode=jo View real-time MDTR stock price an
- Driver: **Balance-sheet / refinancing pressure** — sector=None industry=None revenue=None ebitda=None fcf=None net_debt=None nd_ebitda=None target=None rec=None

#### Bull — tailwinds dominate

Tailwinds compound: operating improvement plus a re-rating toward peer or recovery multiples as balance-sheet and growth narratives improve.

- Driver: **Product / pricing power** — ### Item 1A — Risk Factors [Web SEC Fallback] - 10-K Annual Report May 2020.Summary Of Significant Accounting Policies - Revenues (Details). - [HIT] Mediterrane
- Driver: **Margin expansion / cost takeout** — ### Item 1 — Business [Web SEC Fallback] - | www.barrons.com | https://www.barrons.com/market-data/stocks/mdtr?countrycode=jo View real-time MDTR stock price an
- Driver: **Multiple re-rating / Street upgrades** — Mediterranean Towers Ltd. (MDTR.TA) Analyst... - Yahoo Finance See Mediterranean Towers Ltd. (MDTR.TA) stock analyst estimates, including earnings and revenue, 
- Driver: **Growth / execution upside** — Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Forecasts - Yahoo Finance Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Fore

### Method notes

- Item 1A risks weighted toward headwinds.
- Current ev_ebitda multiple missing; anchored at 8.0x.
- Peer EV/EBITDA band 7.7x–15.2x (median 11.9x) informs multiple ranges.
- Mapping follows Gemini/Perplexity-style scenario memos: qualitative drivers → operating metric & multiple paths → share-price ranges over a medium-term horizon.

### Errors

- Missing positive EBITDA and revenue — cannot price scenarios
- Missing shares outstanding

## Altman Z-score (medium-term bankruptcy risk) [S29]

**Ticker:** MDTR
**Primary model:** `classic`
**Z-score:** **—** — Insufficient data

### Medium-term read (18–36 months)

Could not score medium-term bankruptcy risk — missing balance-sheet inputs.

### Model scores

| Model | Score | Zone guide |
| --- | ---: | --- |
| Classic public Z | — | >2.99 safe · 1.81–2.99 grey · <1.81 distress |
| Non-manufacturer Z'' | — | >2.60 safe · 1.10–2.60 grey · <1.10 distress |

### Inputs (latest statements / market)

| Item | Value |
| --- | ---: |
| Total assets | — |
| Total liabilities | — |
| Working capital | — |
| Current assets | — |
| Current liabilities | — |
| Retained earnings | — |
| EBIT / operating income | — |
| Sales / revenue | — |
| Market value of equity | — |
| Book equity | — |

### Ratio components

| Component | Definition | Value |
| --- | --- | ---: |
| X1 | Working capital / Total assets | — |
| X2 | Retained earnings / Total assets | — |
| X3 | EBIT / Total assets | — |
| X4 | Market equity / Total liabilities | — |
| X4b | Book equity / Total liabilities (Z'') | — |
| X5 | Sales / Total assets | — |

### Formulas

- Classic Z = `1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5`
- Z'' = `6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4b`

**Missing inputs:** total_assets, total_liabilities, working_capital, retained_earnings, ebit, sales

**Data gaps / errors:**
- total_assets missing or zero — cannot compute Z ratios
- total_liabilities missing or zero — cannot compute X4
- Classic Z incomplete — missing x1_wc_ta, x2_re_ta, x3_ebit_ta, x4_mve_tl, x5_sales_ta

- _Altman Z is a statistical screen from historical samples — not a forecast or credit rating._
- _Use alongside liquidity, covenants, and refinancing calendar over an 18–36 month horizon._
- _Primary screen uses classic public Altman Z (manufacturing-oriented sample)._

_Not investment advice. Altman thresholds are historical; banks/REITs/financials are poorly suited to these models._

## Peer & factor comps

- Sector / industry: — / —
- Peers: MAS, AOS, ALLE, LII, SPB, FBIN

| Ticker | Company | EV/EBITDA | P/E | FCF yield | ND/EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| MDTR | — | — | — | — | — | — |
| MAS | Masco Corporation | 11.9x | 15.9x | 6.1% | 2.0x | 5862.5% |
| AOS | A.O. Smith Corporation | 11.4x | 15.2x | 5.7% | 0.6x | 27.1% |
| ALLE | Allegion plc | 15.2x | 16.9x | 3.5% | 1.8x | 33.7% |
| LII | Lennox International, Inc. | 14.1x | 16.0x | 1.9% | 1.7x | 71.8% |
| SPB | Spectrum Brands Holdings, In | 7.7x | 16.0x | 13.2% | 1.4x | 4.5% |
| FBIN | Fortune Brands Innovations,  | 9.9x | 13.8x | 6.3% | 3.1x | 6.4% |
| **Peer median** | | 11.6x | 16.0x | 5.9% | 1.7x | 30.4% |

- No industry peer map match; using default peer basket to populate comps.

_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._

## Earnings, guidance & revision catalysts

_No earnings surprise history available from yfinance._

- No earnings dates available from yfinance

## Recent SEC filings (10-Q / 8-K)

**Error:** CIK not found for ticker MDTR

## Key driver analysis (quarterly)

Insufficient historical quarterly data to establish statistically significant factor correlations.

## 1. Executive Summary & Investment Recommendation

**Recommendation**: NEUTRAL
**12-Month Target Price**: — (Methodology: Blended weighting of DCF, Multiple Comps, and Asset/Run-Rate Multiples)
**Target Price Spread**: Base —, Bull —, Bear — vs. Spot (—)

- **Pillar 1 — cash generation:** revenue —, FCF —, FCF yield —, ROIC N/A.
- **Pillar 2 — leverage mix:** funded ND — (— EBITDA) vs reported ND — (—) with leases —.
- **Pillar 3 — operating trajectory:** Rev YoY —, op. margin —.

## 2. Variant Perception & Street Consensus Debate

- **Street Consensus View:** rec=—, mean target=—. Sparse targets are not a full Street model.
- **Variant Thesis:** (1) funded-vs-lease split can re-rate equity if the market capitalizes ASC 842 as funded debt; (2) UFCF DCF vs levered FCF; (3) peer-median EV/EBITDA vs the name's print.
- **The Inflection Trigger:** funded ND/EBITDA path and whether FCF covers capex plus funded-debt service.

## 3. Segment Operating Teardown & Revenue Forensics

| Segment / Business Line | Key Revenue Engines / Products | Revenue Share (%) | Operating Margin (%) | Core Operational Drivers |
| :--- | :--- | :--- | :--- | :--- |
| Consolidated operations | — | 100.0% | — | — |
| **Total / Consolidated** | — | **100.0%** | **—** | — |

## Segment breakdown & revenue mix

- - 2026), 35% below its 10Y median of 0.95.The current ratio can give a sense of the efficiency of a company's operating cycle or its ability to turn its product into cash.
- _Source tag: **[Web SEC Fallback]** — synthesized from public web results after local Item extraction failed; verify against EDGAR before relying on wording._  TRANSCRIPTS / GUIDANCE WEB:

## Recent operational dynamics

- Not disclosed in extracts.

## Balance sheet forensics & refinancing

- Not disclosed in extracts.

## Guidance evolution & sentiment

- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.

- **Margin mechanics / channel mix:** Not disclosed in structured feed unless MD&A extract below states it. Company-level ROIC N/A.

## 4. Balance Sheet, Credit Durability & Capital Allocation

| Capital Structure Element | Amount ($M / $B) | % of Total EV | Notes & Interest Profile |
| :--- | :--- | :--- | :--- |
| Cash & Cash Equivalents | — | N/A | Unrestricted liquidity |
| Funded Financial Debt | — | N/A | Senior notes & credit facilities |
| ASC 842 Lease Liabilities | — | N/A | Capitalized operating leases |
| **Total Debt Stack** | **$0** | **N/A** | — |
| **Funded Net Debt / Reported Net Debt** | **— / —** | — | **N/A / N/A EBITDA** |

- Cash & Equivalents: —
- Funded Financial Debt (senior notes / credit facilities): —
- ASC 842 Lease Liabilities: —
- Net Debt / EBITDA (Reported vs Funded): — vs —
- Interest coverage (EBIT / interest): Not disclosed
- Liquidity runway: Not disclosed
- Cash-burn / adaptive note: Trailing EBITDA/FCF not flagged as cash-burning on this pass.
- Debt maturity wall (1–5 years): Not disclosed in structured feed.
- Dividend yield: —; buybacks: Not disclosed.
- Altman Z: not computed this pass.

## 5. Integrated Valuation & Scenario Blueprint

- **Cost of capital:** Not disclosed

| Metric | Bear Case | Base Case | Bull Case |
| :--- | :--- | :--- | :--- |
| Operating Metric Anchor | — | — | — |
| Target Multiple / WACC | — / — | — / — | — / — |
| Implied Enterprise Value | — | — | — |
| Less: Net Debt & Leases | — | — | — |
| **Target Share Price** | **—** | **—** | **—** |
| **Implied Upside / Downside** | **N/A** | **N/A** | **N/A** |


**Institutional Peer Comps Matrix**

| Ticker | Company Name | EV / Sales | EV / EBITDA | P / E | ND / EBITDA | ROIC |
|---|---|---:|---:|---:|---:|---:|
| MDTR | — | N/A | N/A | N/A | N/A | N/A |
| MAS | Masco Corporation | 2.3x | 11.9x | 15.9x | 2.0x | 58.6% |
| AOS | A.O. Smith Corporation | 2.4x | 11.4x | 15.2x | 0.6x | 27.1% |
| ALLE | Allegion plc | 3.7x | 15.2x | 16.9x | 1.8x | 33.7% |
| LII | Lennox International, Inc. | 3.1x | 14.1x | 16.0x | 1.7x | 71.8% |
| SPB | Spectrum Brands Holdings, In | 0.9x | 7.7x | 16.0x | 1.4x | 4.5% |
| FBIN | Fortune Brands Innovations,  | 1.9x | 9.9x | 13.8x | 3.1x | 6.4% |
| Peer Median | — | 2.3x | 11.6x | 16.0x | 1.7x | 30.4% |

| Top-Line Growth \ UFCF Margin | Margin -150 bps | Base Margin | Margin +150 bps |
| :--- | :--- | :--- | :--- |
| **Lower Growth Path** | — (N/A) | — (N/A) | — (N/A) |
| **Base Growth Path** | — (N/A) | **— (N/A)** | — (N/A) |
| **Higher Growth Path** | — (N/A) | — (N/A) | — (N/A) |

## 6. Catalyst Roadmap & Thesis Falsification Criteria

| Date / Window | Event / Filing | Expected Focus & Key Metric to Monitor |
| :--- | :--- | :--- |
| unconfirmed | Earnings | Next print from calendar |

- Peer tape: MAS, AOS, ALLE, LII, SPB, FBIN.

**Thesis Falsifiers (Kill Switches)**

- *Kill Switch 1 (Liquidity / Cash Burn)*: Cash runway below six months at trailing FCF burn, or a primary raise that dilutes shares >15% without a contracted capacity offset. Current cash —.
- *Kill Switch 2 (Execution / Contract Failure)*: Contracted pipeline, lease, or MW energization slips more than two quarters vs the last disclosed timetable.
- *Kill Switch 3 (Unit Cost / Margin Break)*: Company-level operating margin break vs last reported print (—) without a disclosed price/mix or unit-cost offset.
- *Credit overlay*: Funded ND/EBITDA sustained above — without EBITDA growth (or >4.0x if funded print was lower).

_Source limits: yfinance + SEC extracts + public web. Heuristic peers. Local draft — not investment advice._

## Early proxy tracker

| Proxy | Why it matters | Current signal | Source |
| --- | --- | --- | --- |
| Guidance / outlook | Forward cash/earnings path | Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Forecasts - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right column T | Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Forecasts - Yahoo Finance |

_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._

## Catalyst calendar

| Window | Catalyst | Notes |
|---|---|---|
| Near term | Monitor filings & earnings | No dated catalysts extracted |

## Web research — web_analysts

- Queries: MDTR (MDTR) stock analyst price target OR consensus, MDTR (MDTR) stock rating OR upgrade OR downgrade OR wall street, MDTR (MDTR) guidance OR investor day OR catalyst
- Unique hits: 7
- Pages fetched: 1/3

### Web synthesis — web_analysts
- (MDTR.TA) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- [HIT] Mediterranean Towers Ltd Stock Price Today | TASE: MDTR Live | www.investing.com | https://www.investing.com/equities/mediteranean-ltd View the MDTR premarket stock price ahead of the market session or assess the after hours quote.
- | MarketWatch | www.marketwatch.com | https://www.marketwatch.com/investing/stock/mdtr?countryCode=IL MDTR | Complete Mediterranean Towers Ltd.

### Sources found
- [Mediterranean Towers Ltd. (MDTR.TA) Analyst... - Yahoo Finance](https://ca.finance.yahoo.com/quote/MDTR.TA/analysis/)
  - See Mediterranean Towers Ltd. (MDTR.TA) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- [Mediterranean Towers Ltd Stock Price Today | TASE: MDTR Live](https://www.investing.com/equities/mediteranean-ltd)
  - View the MDTR premarket stock price ahead of the market session or assess the after hours quote. Monitor the latest movements within the Mediterranean Towers…
- [MDTR Stock | Mediterranean Towers Ltd. Price... - TipRanks.com](https://www.tipranks.com/stocks/il:mdtr)
  - Track MDTR Stock with real-time price updates, overview, analysis, insider insights, and Smart Score ratings.Price Target UpsideN/A. Rating ConsensusN/A. Num…
- [MDTR Stock Price and Chart — TASE:MDTR — TradingView](https://www.tradingview.com/symbols/TASE-MDTR/)
  - View more price dynamics on MDTR chart. See other stocks reaching their highest and lowest prices.
- [MDTR Stock Price | Mediterranean Towers Ltd. Stock... | MarketWatch](https://www.marketwatch.com/investing/stock/mdtr?countryCode=IL)
  - MDTR | Complete Mediterranean Towers Ltd. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.
- [Mediterranean Tourism & Investment Co. Advanced Charts | MDTR](https://www.barrons.com/market-data/stocks/mdtr/interactive-chart?countrycode=jo)
  - View MDTR historical stock data and compare to other stocks, and exchanges.
- [Mediterranean Tourism Investment Co (AMM:MDTR)... | GuruFocus](https://www.gurufocus.com/stock/JO0030/summary)
  - GuruFocus detected 5 Medium warning signs with MDTR. Try a 7-Day Free Trial to check it out. Trade In: VolumeThe 52 week high of AMM:MDTR is JOD1.97 and 52 w…

### Search warnings
- news:MDTR (MDTR) stock analyst price target OR consensus: No results found.
- news:MDTR (MDTR) stock rating OR upgrade OR downgrade OR wall street: No results found.
- news:MDTR (MDTR) guidance OR investor day OR catalyst: No results found.

## Web research — web_drivers

- Queries: MDTR (MDTR) outlook OR catalyst OR commodity OR demand drivers, MDTR (MDTR) sector drivers OR market demand OR competitive position, MDTR (MDTR) backlog OR contract OR refinancing OR leverage
- Unique hits: 8
- Pages fetched: 1/3

### Web synthesis — web_drivers
- [HIT] Mediterranean Towers Ltd Stock Price Today | TASE: MDTR Live | www.investing.com | https://www.investing.com/equities/mediteranean-ltd View the MDTR premarket stock price ahead of the market session or assess the after hours quote.
- (MDTR.TA) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- Advanced Charts | MDTR | www.barrons.com | https://www.barrons.com/market-data/stocks/mdtr/interactive-chart?countrycode=jo View MDTR historical stock data and compare to other stocks, and exchanges.

### Sources found
- [Mediterranean Towers Ltd Stock Price Today | TASE: MDTR Live](https://www.investing.com/equities/mediteranean-ltd)
  - View the MDTR premarket stock price ahead of the market session or assess the after hours quote. Monitor the latest movements within the Mediterranean Towers…
- [Mediterranean Towers Ltd. (MDTR.TA) Analyst... - Yahoo Finance](https://ca.finance.yahoo.com/quote/MDTR.TA/analysis/)
  - See Mediterranean Towers Ltd. (MDTR.TA) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- [Mediterranean Tourism & Investment Co. Advanced Charts | MDTR](https://www.barrons.com/market-data/stocks/mdtr/interactive-chart?countrycode=jo)
  - View MDTR historical stock data and compare to other stocks, and exchanges.
- [MDTR Stock | Mediterranean Towers Ltd. Price, Quote... - TipRanks.com](https://www.tipranks.com/stocks/il:mdtr)
  - Track MDTR Stock with real-time price updates, overview, analysis, insider insights, and Smart Score ratings. Get Mediterranean Towers Ltd. news, earnings, a…
- [Mediterranean Tourism Investment Co (AMM:MDTR)... | GuruFocus](https://www.gurufocus.com/stock/JO0030/summary)
  - Traded in other countries / regions. MDTR.Jordan. IPO Date.The current price of AMM:MDTR is JOD1.92.
- [MDTR Stock Price and Chart — TASE:MDTR — TradingView — India](https://in.tradingview.com/symbols/TASE-MDTR/)
  - View live Mediterranean Towers Ltd. chart to track its stock's price action. Find market predictions, MDTR financials and market news.
- [PNC Bank v. MDTR, LLC, 243 So. 3d 456 (Fla. 5th DCA 2018) - FLexlaw](https://flexlaw.co/case/290995/2018-pnc-bank-v-mdtr-llc-243-so-3d-456)
  - While the deed purported to assign MDTR the right to defend against foreclosure proceedings, nothing in the deed assigned MDTR an interest in the note or mor…
- [AMM:MDTR Current Ratio: 0.62 — 35% Below Median](https://www.gurufocus.com/term/current-ratio/AMM:MDTR)
  - Mediterranean Tourism Investment Co (AMM:MDTR) Current Ratio Explanation. The current ratio can give a sense of the efficiency of a company's operating cycle…

### Search warnings
- news:MDTR (MDTR) outlook OR catalyst OR commodity OR demand drivers: No results found.
- news:MDTR (MDTR) sector drivers OR market demand OR competitive position: No results found.
- news:MDTR (MDTR) backlog OR contract OR refinancing OR leverage: No results found.

## SEC filing [S23]
- Filing: 10-K dated — for —
- Accession: —
- Local extraction: failed or incomplete (Item 1: 0 chars; Item 1A: 0 chars; Item 7: 0 chars)

- Note: one or more Item sections were empty locally; qualitative blocks may use **[Web SEC Fallback]** synthesis tagged as such.

## Run warnings

- ev_ebitda: No suitable operating metric for multiples (EBITDA/revenue/book missing).
- dcf: Cannot run DCF without positive base revenue.; Cannot run DCF without shares outstanding.
- sec: CIK not found for ticker MDTR
- scenarios: Missing positive EBITDA and revenue — cannot price scenarios; Missing shares outstanding
- altman: total_assets missing or zero — cannot compute Z ratios; total_liabilities missing or zero — cannot compute X4; Classic Z incomplete — missing x1_wc_ta, x2_re_ta, x3_ebit_ta, x4_mve_tl, x5_sales_ta
- dcf: Cannot run DCF without positive base revenue.; Cannot run DCF without shares outstanding.
- ev_ebitda: No suitable operating metric for multiples (EBITDA/revenue/book missing).
- dcf: Cannot run DCF without positive base revenue.; Cannot run DCF without shares outstanding.
- ev_ebitda: No suitable operating metric for multiples (EBITDA/revenue/book missing).
- dcf: Cannot run DCF without positive base revenue.; Cannot run DCF without shares outstanding.
- ev_ebitda: No suitable operating metric for multiples (EBITDA/revenue/book missing).

## Research loop (think → act)

1. _heuristic_ — Fundamentals present but DCF missing/failed; retrying valuation. EV/EBITDA scenarios missing; retrying multiples valuation.
   - act `run_dcf`: DCF incomplete 
   - act `run_ev_ebitda`: EV/EBITDA incomplete 
2. _heuristic_ — Fundamentals present but DCF missing/failed; retrying valuation. EV/EBITDA scenarios missing; retrying multiples valuation.
   - act `run_dcf`: DCF incomplete 
   - act `run_ev_ebitda`: EV/EBITDA incomplete 
3. _heuristic_ — Fundamentals present but DCF missing/failed; retrying valuation. EV/EBITDA scenarios missing; retrying multiples valuation.
   - act `run_dcf`: DCF incomplete 
   - act `run_ev_ebitda`: EV/EBITDA incomplete 

## Sources

- **[S1]** MDTR fundamentals (yfinance)
  - MDTR: price=None, rev=None, fcf=None, shares=None, rev_cagr=None, ROIC=None, FCF yield=None
- **[S2]** MDTR EV/EBITDA valuation (multiples)
  - Base implied price=None, multiple=None
- **[S3]** MDTR DCF valuation (dcf)
  - DCF failed: Cannot run DCF without positive base revenue.; Cannot run DCF without shares outstanding.
- **[S4]** MDTR peer comps (peers)
  - Peers: MAS, AOS, ALLE, LII, SPB, FBIN; rows=7
- **[S5]** MDTR earnings history (earnings)
  - rows=0; next=None
- **[S6]** Mediterranean Towers Ltd. (MDTR.TA) Analyst... - Yahoo Finance (web) — https://ca.finance.yahoo.com/quote/MDTR.TA/analysis/
  - See Mediterranean Towers Ltd. (MDTR.TA) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- **[S7]** Mediterranean Towers Ltd Stock Price Today | TASE: MDTR Live (web) — https://www.investing.com/equities/mediteranean-ltd
  - View the MDTR premarket stock price ahead of the market session or assess the after hours quote. Monitor the latest movements within the Mediterranean Towers Ltd real time stock…
- **[S8]** MDTR Stock | Mediterranean Towers Ltd. Price... - TipRanks.com (web) — https://www.tipranks.com/stocks/il:mdtr
  - Track MDTR Stock with real-time price updates, overview, analysis, insider insights, and Smart Score ratings.Price Target UpsideN/A. Rating ConsensusN/A. Number of Analyst Cover…
- **[S9]** MDTR Stock Price and Chart — TASE:MDTR — TradingView (web) — https://www.tradingview.com/symbols/TASE-MDTR/
  - View more price dynamics on MDTR chart. See other stocks reaching their highest and lowest prices.
- **[S10]** MDTR Stock Price | Mediterranean Towers Ltd. Stock... | MarketWatch (web) — https://www.marketwatch.com/investing/stock/mdtr?countryCode=IL
  - MDTR | Complete Mediterranean Towers Ltd. stock news by MarketWatch. View real-time stock prices and stock quotes for a full financial overview.
- **[S11]** Mediterranean Tourism & Investment Co. Advanced Charts | MDTR (web) — https://www.barrons.com/market-data/stocks/mdtr/interactive-chart?countrycode=jo
  - View MDTR historical stock data and compare to other stocks, and exchanges.
- **[S12]** Mediterranean Tourism Investment Co (AMM:MDTR)... | GuruFocus (web) — https://www.gurufocus.com/stock/JO0030/summary
  - GuruFocus detected 5 Medium warning signs with MDTR. Try a 7-Day Free Trial to check it out. Trade In: VolumeThe 52 week high of AMM:MDTR is JOD1.97 and 52 week low is JOD1.33. …
- **[S13]** Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Forecasts - Yahoo Finance (web_page) — https://ca.finance.yahoo.com/quote/MDTR.TA/analysis/
  - Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Forecasts - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right colum…
- **[S14]** Mediterranean Towers Ltd Stock Price Today | TASE: MDTR Live (web) — https://www.investing.com/equities/mediteranean-ltd
  - View the MDTR premarket stock price ahead of the market session or assess the after hours quote. Monitor the latest movements within the Mediterranean Towers Ltd real time stock…
- **[S15]** Mediterranean Towers Ltd. (MDTR.TA) Analyst... - Yahoo Finance (web) — https://ca.finance.yahoo.com/quote/MDTR.TA/analysis/
  - See Mediterranean Towers Ltd. (MDTR.TA) stock analyst estimates, including earnings and revenue, EPS, upgrades and downgrades.
- **[S16]** Mediterranean Tourism & Investment Co. Advanced Charts | MDTR (web) — https://www.barrons.com/market-data/stocks/mdtr/interactive-chart?countrycode=jo
  - View MDTR historical stock data and compare to other stocks, and exchanges.
- **[S17]** MDTR Stock | Mediterranean Towers Ltd. Price, Quote... - TipRanks.com (web) — https://www.tipranks.com/stocks/il:mdtr
  - Track MDTR Stock with real-time price updates, overview, analysis, insider insights, and Smart Score ratings. Get Mediterranean Towers Ltd. news, earnings, and stock analysis — …
- **[S18]** Mediterranean Tourism Investment Co (AMM:MDTR)... | GuruFocus (web) — https://www.gurufocus.com/stock/JO0030/summary
  - Traded in other countries / regions. MDTR.Jordan. IPO Date.The current price of AMM:MDTR is JOD1.92.
- **[S19]** MDTR Stock Price and Chart — TASE:MDTR — TradingView — India (web) — https://in.tradingview.com/symbols/TASE-MDTR/
  - View live Mediterranean Towers Ltd. chart to track its stock's price action. Find market predictions, MDTR financials and market news.
- **[S20]** PNC Bank v. MDTR, LLC, 243 So. 3d 456 (Fla. 5th DCA 2018) - FLexlaw (web) — https://flexlaw.co/case/290995/2018-pnc-bank-v-mdtr-llc-243-so-3d-456
  - While the deed purported to assign MDTR the right to defend against foreclosure proceedings, nothing in the deed assigned MDTR an interest in the note or mortgage. Instead, the …
- **[S21]** AMM:MDTR Current Ratio: 0.62 — 35% Below Median (web) — https://www.gurufocus.com/term/current-ratio/AMM:MDTR
  - Mediterranean Tourism Investment Co (AMM:MDTR) Current Ratio Explanation. The current ratio can give a sense of the efficiency of a company's operating cycle or its ability to t…
- **[S22]** Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Forecasts - Yahoo Finance (web_page) — https://ca.finance.yahoo.com/quote/MDTR.TA/analysis/
  - Mediterranean Towers Ltd. (MDTR.TA) Analyst Ratings, Estimates & Forecasts - Yahoo Finance Oops, something went wrong Skip to navigation Skip to main content Skip to right colum…
- **[S23]** MDTR 10-K (sec)
  - Error: CIK not found for ticker MDTR
- **[S24]** Item 1 Business summary (nlp)
  - ### Item 1 — Business [Web SEC Fallback] - | www.barrons.com | https://www.barrons.com/market-data/stocks/mdtr?countrycode=jo View real-time MDTR stock price and news, along wit…
- **[S25]** Item 1A summary (nlp)
  - ### Item 1A — Risk Factors [Web SEC Fallback] - 10-K Annual Report May 2020.Summary Of Significant Accounting Policies - Revenues (Details). - [HIT] Mediterranean Towers Ltd Sto…
- **[S26]** Item 7 summary (nlp)
  - ### Item 7 — MD&A [Web SEC Fallback] - [HIT] Mediterranean Towers Ltd Stock Price Today | TASE: MDTR Live | www.investing.com | https://www.investing.com/equities/mediteranean-l…
- **[S27]** MDTR associate forensics (associate)
  - mode=rules
- **[S28]** MDTR scenario price ranges (scenarios)
  - ok=False; base mid=None; headwinds=1; tailwinds=4
- **[S29]** MDTR Altman Z-score (altman)
  - ok=False; model=classic; Z=None; zone=n/a
- **[S30]** MDTR driver analysis (drivers)
  - ok=False; drivers=7
- **[S31]** MDTR equity-analyst note (memo)
  - mode=rules; proxies=1
- **[S32]** MDTR DCF valuation (dcf)
  - DCF failed: Cannot run DCF without positive base revenue.; Cannot run DCF without shares outstanding.
- **[S33]** MDTR EV/EBITDA valuation (multiples)
  - Base implied price=None, multiple=None
- **[S34]** MDTR DCF valuation (dcf)
  - DCF failed: Cannot run DCF without positive base revenue.; Cannot run DCF without shares outstanding.
- **[S35]** MDTR EV/EBITDA valuation (multiples)
  - Base implied price=None, multiple=None
- **[S36]** MDTR DCF valuation (dcf)
  - DCF failed: Cannot run DCF without positive base revenue.; Cannot run DCF without shares outstanding.
- **[S37]** MDTR EV/EBITDA valuation (multiples)
  - Base implied price=None, multiple=None

## Self-critique

_Automated review (heuristic)._

### Strengths
- Combines local fundamentals, optional DCF scenarios, and cited sources where available.
- Keeps a non-advisory framing for local research drafts.

### Issues & gaps
- DCF section was planned but valuation did not complete successfully.
- EV/EBITDA section was planned but multiples valuation did not complete.
- Run recorded 11 tool warning(s); see Run warnings before relying on the draft.

### Caution for readers
- Treat scenario prices as sensitivity output, not a forecast.
- Re-check primary filings and fresh market data before any decision.
