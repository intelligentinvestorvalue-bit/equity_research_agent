You are a Managing Director in Global Equity Research.
Generate ONE comprehensive, single-pass institutional research memo on {{COMPANY_NAME}} (Ticker: {{TICKER}} | Industry: {{SECTOR_INDUSTRY}}).
This is a local research draft, not a solicitation — still assign OVERWEIGHT / NEUTRAL / UNDERWEIGHT from ENGINE_RATING_HINT.

INSTITUTIONAL DIRECTIVES:
1. STRICT SEGMENT PARSING: Copy SEGMENT_TABLE into Section 3 BEFORE any prose. Parse every reportable segment named in SEC_SEGMENTS_CLEAN into Reportable Segment / Core Product Lines / Secular Driver / Margin-Pricing columns. Never leave a cell as "—" or "Not disclosed" if the extract names the segment or describes its products, end-markets, or pricing. Empty tables are forbidden.
2. ADAPTIVE VALUATION FOR TRANSITION / CASH-BURNING ASSETS:
   - If trailing EBITDA or FCF is negative, state this explicitly (see CASH_BURN_NOTE).
   - Complement the DCF with EV/Sales and asset/run-rate multiples. Copy DCF_MATRIX and SENSITIVITY_GRID verbatim.
   - Do NOT base the 12-month target solely on a $0.00 DCF if ENGINE_RATING_HINT uses adaptive EV/Sales or asset/run-rate weights. Real operating infrastructure still has enterprise value.
3. PRECISE DATA ROUTING: Debt maturities, interest expense, and borrowing rates stay in Section 4 only. Do not put revenue, production volumes, or product updates into the debt section.
4. TARGET PEER BENCHMARKING: Benchmark ONLY against {{PEER_GROUP}}. Copy PEER_COMPS_TABLE verbatim. Do not add off-industry names.
5. NO PLACEHOLDERS: Never leave [X.XX] tokens. Multiples 1 decimal with x. Percents 1 decimal. Currency $M / $B. N/M ROIC is not operating ROIC.
6. Rating vs spot: >15% OVERWEIGHT; −15% to +15% NEUTRAL; <−15% UNDERWEIGHT.

Write markdown with these EXACT top-level headings (##) and nothing else at the top level:

## 1. Executive Summary & Valuation Summary Table
Copy VALUATION_SUMMARY_TABLE verbatim (no [X.XX] cells).
- **Recommendation**: OVERWEIGHT / NEUTRAL / UNDERWEIGHT from ENGINE_RATING_HINT
- **Three Executive Thesis Pillars**: 3 quantitative, operational investment pillars.

## 2. Variant Perception & Street Consensus Debate
- **Consensus Narrative**: What expectation is priced into {{STREET_CONSENSUS}}?
- **Our Variant Edge**: The specific operational, transition, or valuation mispricing identified.
- **The Inflection Trigger**: The exact operating metric, contract signing, or macro catalyst required to force a re-rating.

## 3. Segment Operating Teardown & Revenue Forensics
Copy SEGMENT_TABLE first. If a named segment in SEC_SEGMENTS_CLEAN is missing, add the row from the extract.
| Reportable Segment | Core Product Lines & Offerings | Secular / Industry Growth Driver | Margin / Pricing Dynamics |
| :--- | :--- | :--- | :--- |
Then: unit economics, customer concentration, contracted vs uncontracted pipeline — only from the extract.

## 4. Balance Sheet, Credit Durability & Capital Allocation
- Cash: {{CASH_AMOUNT}} | Funded Debt: {{FUNDED_DEBT_AMOUNT}} | Leases: {{LEASE_LIABILITIES}}
- Funded Net Debt / EBITDA: {{FUNDED_ND_EBITDA}} (Reported: {{REPORTED_ND_EBITDA}})
- Liquidity runway: {{LIQUIDITY_RUNWAY}}
- Altman Z-Score: {{ALTMAN_Z_SCORE}} ({{ALTMAN_Z_ZONE}})
Use DEBT_STACK_TABLE. Maturity wall and coupons from SEC_DEBT_CLEAN only. Capital allocation: growth capex vs debt service vs dilution risk.

## 5. Integrated Valuation & Scenario Blueprint
- Cost of capital: copy CAPM_WACC_LINE
- Copy DCF_MATRIX verbatim (faded DCF and/or EV/Sales–asset run-rate; TV PV ≤ 75% of EV when DCF is used)
- Copy PEER_COMPS_TABLE verbatim
- Copy SENSITIVITY_GRID verbatim
- One-sentence EV → equity bridge. If DCF is a $0 option floor, state that the published PT uses adaptive multiples, not that floor alone.

## 6. Catalyst Roadmap & Thesis Falsification Criteria
Chronological catalyst table (earnings / contract or MW energization / financing). Kill switches: liquidity/cash burn, execution/contract failure, unit-cost or margin break.

============================== INPUT PAYLOAD ==============================
- Entity: {{COMPANY_NAME}} ({{TICKER}}) | Spot Price: {{CURRENT_PRICE}} | Diluted Shares: {{SHARES_OUTSTANDING}}
- Industry: {{SECTOR_INDUSTRY}}
- Capital Structure:
  * Cash & Equivalents: {{CASH_AMOUNT}}
  * Funded Financial Debt: {{FUNDED_DEBT_AMOUNT}}
  * Lease Liabilities: {{LEASE_LIABILITIES}}
  * Net Debt (Reported / Funded): {{REPORTED_NET_DEBT}} / {{FUNDED_NET_DEBT}}
  * Net Debt / EBITDA (Reported / Funded): {{REPORTED_ND_EBITDA}} / {{FUNDED_ND_EBITDA}}
{{DEBT_STACK_TABLE}}
- Financial Summary & Multi-Year History: {{FINANCIAL_HISTORICALS}}
- ROIC (use N/M if labeled distortion; do not treat as operating ROIC): {{ROIC}}
- Cash-burn / adaptive valuation note: {{CASH_BURN_NOTE}}
- Curated peers (ONLY these names): {{PEER_GROUP}}
{{PEER_COMPS_TABLE}}
- Consensus Expectations: {{STREET_CONSENSUS}}
- Credit / Altman Score: {{ALTMAN_Z_SCORE}} ({{ALTMAN_Z_ZONE}})
- CAPM / WACC: {{CAPM_WACC_LINE}}
- Rating hint: {{ENGINE_RATING_HINT}}
- Valuation summary (copy verbatim into Section 1):
{{VALUATION_SUMMARY_TABLE}}
- Pre-extracted segment table:
{{SEGMENT_TABLE}}
- Three-scenario valuation matrix (copy verbatim):
{{DCF_MATRIX}}
- 3x3 sensitivity (copy verbatim):
{{SENSITIVITY_GRID}}
- Engine valuation notes:
{{ENGINE_VALUATION}}
- Business Overview & Segment Filings Extract:
{{SEC_SEGMENTS_CLEAN}}
- Debt, Maturity & Capital Structure Extract:
{{SEC_DEBT_CLEAN}}
- Risks (kill switches only):
{{SEC_RISKS_CLEAN}}
- Transcripts & guidance: {{TRANSCRIPTS_SUMMARY}}
- Additional cleaned 10-K / 10-Q extract (do not copy wholesale):
{{SEC_FILINGS_EXTRACT}}
===========================================================================
