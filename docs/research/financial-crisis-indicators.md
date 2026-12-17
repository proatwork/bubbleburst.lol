# Financial-crisis risk gauge: indicator research

Research date: 2026-12-15. Every value below was fetched on that date with `curl --http1.1` or web fetch unless it is marked UNVERIFIED. FRED needs `--http1.1`: over HTTP/2 the CSV endpoint reset the stream (`INTERNAL_ERROR`) in testing.

Throughout, "calm → crisis" replaces the contract's "calm → bubble". The score formula is unchanged.

## 1. Verdict

Use 17 indicators: 6 fragility, 8 trigger, 3 confirmation. Of the 11 non-AI indicators, three stay: `shillerCape`, `bisCreditGap` and `fedFundsRate`, with `bisCreditGap` regrouped. Four are replaced by better versions of the same idea, and four are dropped. The biggest changes:

- The BIS credit gap and the debt service ratio move to the centre of the basket, because they have the strongest evidence.
- A bank-equity drawdown, a yield-curve inversion, the excess bond premium, the dollar and two composite stress indices are added.
- Equity valuation is down-weighted. Unleveraged equity booms are the least dangerous kind ([Jordà, Schularick & Taylor 2015](https://econpapers.repec.org/RePEc:eee:moneco:v:76:y:2015:i:s:p:s1-s20)).

| id | label | group | unit | dir | calm → crisis | weight | primary URL | fallback URL | freq / lag | verified |
|---|---|---|---|---|---|---|---|---|---|---|
| `bisCreditGap` | US credit-to-GDP gap (BIS) | fragility | pp | higher | 2 → 10 | 1.75 | https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.US.P.A.C?format=csv&lastNObservations=1 | https://data.bis.org/static/bulk/WS_CREDIT_GAP_csv_flat.zip | quarterly, ~5–6 months | yes, both (bulk row US/P/C 2026-Q2 −9.4095) |
| `usDebtServiceRatio` | US private-sector debt service ratio (BIS) | fragility | % of income | higher | 15.6 → 18.5 | 1.25 | https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.US.P?format=csv&lastNObservations=1 | https://data.bis.org/static/bulk/WS_DSR_csv_flat.zip | quarterly, ~5–6 months | yes, both |
| `chinaDebtServiceRatio` | China private-sector debt service ratio (BIS) | fragility | % of income | higher | 15.0 → 18.0 | 0.75 | https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.CN.P?format=csv&lastNObservations=1 | https://data.bis.org/static/bulk/WS_DSR_csv_flat.zip | quarterly, ~5–6 months | yes, both (bulk row CN/P 2026-Q2 19.0) |
| `realHousePriceGrowth` | US real house prices, % change on a year earlier | fragility | % y/y | higher | 2 → 10 | 1.0 | https://fred.stlouisfed.org/graph/fredgraph.csv?id=QUSR628BIS | https://fred.stlouisfed.org/data/QUSR628BIS | quarterly, ~7 months | yes, both |
| `shillerCape` | S&P 500 cyclically adjusted P/E (CAPE) | fragility | ratio | higher | 17 → 44.2 | 1.0 | https://www.multpl.com/shiller-pe | https://shillerdata.com/ (link to `ie_data.xls`) | daily (monthly fallback) | **no**: multpl refused connections on 2026-12-15 |
| `baaCorporateSpread` | Baa corporate bond spread over 10y Treasury | fragility | pp | lower | 2.3 → 1.5 | 0.75 | https://fred.stlouisfed.org/data/BAA10Y | https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAA10Y | daily, 1 business day | yes, both |
| `yieldCurve10y3m` | Treasury yield curve: 10-year minus 3-month | trigger | pp | lower | 1.5 → −0.5 | 1.25 | https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/all/YYYYMM?type=daily_treasury_yield_curve&field_tdr_date_value_month=YYYYMM&page&_format=csv (`10 Yr` − `3 Mo`, newest row) | https://fred.stlouisfed.org/data/T10Y3M | daily, same day | yes, both |
| `fedFundsRate` | Fed funds target (upper), change over 12 months | trigger | bp | higher | 0 → 150 | 0.75 | https://fred.stlouisfed.org/data/DFEDTARU | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU | daily | yes, both |
| `excessBondPremium` | Excess bond premium (Fed, Gilchrist–Zakrajšek) | trigger | pp | higher | −0.3 → 1.0 | 1.0 | https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv | none independent (UNVERIFIED) | monthly, 4th business day | primary yes |
| `dollarChange` | Broad US dollar index, % change on a year earlier | trigger | % y/y | higher | 0 → 10 | 0.75 | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTWEXBGS | https://fred.stlouisfed.org/data/DTWEXBGS | daily, ~1 week | yes, both |
| `fundingSpread` | Financial commercial paper minus 3-month T-bill | trigger | pp | higher | 0.15 → 1.0 | 0.75 | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RIFSPPFAAD90NB and `?id=DTB3` | https://fred.stlouisfed.org/data/RIFSPPFAAD90NB and `/data/DTB3` | daily, 1–2 days | yes, both |
| `bankEquityDrawdown` | US bank stocks, % below their 12-month high | trigger | % | higher | 5 → 30 | 1.25 | https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQUSB3010 | https://fred.stlouisfed.org/data/NASDAQNQUSB3010 | daily, 1 day | yes, both |
| `ofrFsi` | OFR Financial Stress Index (global markets) | trigger | index | higher | −2 → 5 | 1.0 | https://www.financialresearch.gov/financial-stress-index/data/fsi.csv | none independent (UNVERIFIED) | daily, 2–3 days | primary yes |
| `euroAreaCiss` | ECB euro-area systemic stress indicator (CISS) | trigger | index 0–1 | higher | 0.05 → 0.6 | 0.75 | https://data-api.ecb.europa.eu/service/data/CISS/D.U2.Z0Z.4F.EC.SS_CIN.IDX?format=csvdata&lastNObservations=1 | none working (UNVERIFIED) | daily, 2–3 days | primary yes |
| `sahmRule` | Sahm recession indicator (real-time) | confirmation | pp | higher | 0 → 0.5 | 0.5 | https://fred.stlouisfed.org/data/SAHMREALTIME | https://fred.stlouisfed.org/graph/fredgraph.csv?id=SAHMREALTIME | monthly, ~1 week | yes, both |
| `bankLoanDelinquency` | US bank loan delinquency rate, all loans | confirmation | % | higher | 1.5 → 3.5 | 0.5 | https://fred.stlouisfed.org/data/DRALACBS | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRALACBS | quarterly, ~2 months | yes, both |
| `loanStandardsTightening` | Banks tightening business-loan standards (SLOOS) | confirmation | net % | higher | 0 → 50 | 0.5 | https://fred.stlouisfed.org/data/DRTSCILM | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRTSCILM | quarterly, ~1 month | yes, both |

Group weight totals are fragility 6.5, trigger 7.5 and confirmation 1.5, out of 15.5.

**Snapshot on 2026-12-15 (illustrative, CAPE excluded because it could not be fetched):**

| Group | Score | Main drivers |
|---|---|---|
| Fragility | ≈ 26 | China DSR 100, Baa spread 87.5, everything else 0 |
| Trigger | ≈ 32 | bank drawdown 68, yield curve 52.5, dollar 43, Fed hikes (`fedFundsRate`) 33 |
| Confirmation | ≈ 1 | |
| Weighted total | ≈ 26 | |

These are my arithmetic on the fetched values, not a run of `npm run validate`.

## 2. What the literature says

The strongest evidence, in rough order:

1. **Private credit growth, measured as the credit-to-GDP gap, is the best single long-horizon predictor.**
   - Schularick & Taylor (14 countries, 1870–2008): "Credit growth is a powerful predictor of financial crises" ([AER 2012](https://www.aeaweb.org/articles?id=10.1257/aer.102.2.1029)).
   - Drehmann & Juselius: the credit-to-GDP gap and the debt service ratio "consistently outperform other measures". The gap is best at longer horizons and the DSR at shorter ones ([BIS WP 421 / IJF 2014](https://www.bis.org/publ/work421.htm)).
   - The BIS calls the gap "the best single EWI for forecast horizons between five and two years". Basel III sets the countercyclical buffer to zero below a 2 pp gap and to its 2.5% cap above 10 pp ([BIS QR March 2014](https://www.bis.org/publ/qtrpdf/r_qt1403g.htm); guidance in [BCBS 187](https://www.bis.org/publ/bcbs187.htm)).
   - Borio & Drehmann found that "unusually strong increases in credit and asset prices have tended to precede banking crises" ([BIS QR March 2009](https://www.bis.org/publ/qtrpdf/r_qt0903e.htm)). Their exact gap and property thresholds are in the PDF, which I could not open: UNVERIFIED.
2. **Credit plus asset-price booms, especially in housing, are the dangerous combination.**
   - Greenwood, Hanson, Shleifer & Sørensen: rapid credit and asset-price growth over three years in the business or household sector "is associated with a 40% probability of entering a financial crisis within the next three years", against about 7% in normal times ([JF 2022](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:863-921)).
   - Jordà, Schularick & Taylor: "what makes some bubbles more dangerous than others is credit", and credit-financed housing bubbles are "a particularly dangerous phenomenon" ([JME 2015](https://econpapers.repec.org/RePEc:eee:moneco:v:76:y:2015:i:s:p:s1-s20)).
   - Reinhart & Rogoff: house- and equity-price run-ups are the best leading indicators in countries with large capital inflows ([NBER WP 13761 / AER P&P 2008](https://ideas.repec.org/p/nbr/nberwo/13761.html)).
3. **Debt service ratio and household debt.** Rising household debt-to-GDP predicts lower growth and higher unemployment in the medium run ([Mian, Sufi & Verner, QJE 2017](https://econpapers.repec.org/RePEc:oup:qjecon:v:132:y:2017:i:4:p:1755-1817)). More credit-intensive expansions are followed by deeper recessions ([Jordà, Schularick & Taylor, NBER WP 17621](https://ideas.repec.org/p/nbr/nberwo/17621.html)). The DSR gives "a very accurate early warning signal" of systemic banking crises one to two years ahead ([BIS QR Sept 2012](https://www.bis.org/publ/qtrpdf/r_qt1209e.htm)).
4. **Credit-market complacency, then a spread jump.**
   - Krishnamurthy & Muir: "precrisis spreads tend to drop to low levels while credit growth accelerates", and "Crises are marked by a sharp rise in credit spreads" ([JF 2025](https://ideas.repec.org/a/bla/jfinan/v80y2025i3p1339-1378.html)).
   - López-Salido, Stein & Zakrajšek: elevated credit-market sentiment in year t−2 predicts a decline in activity ([FEDS 2015-028](https://www.federalreserve.gov/econres/feds/credit-market-sentiment-and-the-business-cycle.htm)).
   - The excess bond premium carries most of the predictive power of credit spreads and reflects "a reduction in the risk-bearing capacity of the financial sector" ([Gilchrist & Zakrajšek, AER 2012](https://www.aeaweb.org/articles?id=10.1257/aer.102.4.1692)).
   - Danielsson, Valenzuela & Zer: long spells of low volatility predict crises, but "volatility itself does not predict crises" ([RFS 2018](https://econpapers.repec.org/RePEc:oup:rfinst:v:31:y:2018:i:7:p:2774-2805)).
5. **Bank equity.** Across 46 countries, large bank equity declines go with later credit contraction and output losses, panic or not ([Baron, Verner & Xiong, QJE 2021](https://dspace.mit.edu/handle/1721.1/134406)). MIT's summary gives a 30% decline as an example magnitude ([MIT News](https://news.mit.edu/2021/not-all-banking-crises-involve-panics-0205)). That is secondary and illustrative, not a threshold from the paper.
6. **Yield curve.** Beyond one quarter, the curve slope is "the clear individual choice" for predicting US recessions ([Estrella & Mishkin 1998](https://econpapers.repec.org/RePEc:tpr:restat:v:80:y:1998:i:1:p:45-61)). Every recession since 1968 followed an inversion of the 10y–3m spread, and "an inversion—even a slight one—is a simple and historically reliable benchmark" ([Estrella & Trubin, NY Fed 2006](https://www.newyorkfed.org/research/current_issues/ci12-5.html)). This is recession evidence, not crisis evidence.
7. **Financial conditions and tail risk.**
   - Tighter financial conditions move "the lower quantiles of GDP growth" ([Adrian, Boyarchenko & Giannone, AER 2019](https://www.aeaweb.org/articles?id=10.1257/aer.20161923)). The IMF's growth-at-risk framework builds on this ([GFSR Oct 2017, ch. 3](https://www.imf.org/en/Publications/GFSR/Issues/2017/09/27/global-financial-stability-report-october-2017)).
   - Composite stress indices measure stress as it happens: [ECB CISS (Holló, Kremer & Lo Duca 2012)](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf) and the [OFR FSI (Monin 2017)](https://www.financialresearch.gov/working-papers/files/OFRwp-17-04_The-OFR-Financial-Stress-Index.pdf).
8. **The dollar.** A stronger dollar goes with lower dollar cross-border bank lending and lower EM investment. The dollar is "a barometer for risk appetite" ([Avdjiev, Bruno, Koch & Shin, BIS WP 695](https://www.bis.org/publ/work695.htm)).
9. **Policy frameworks agree.**
   - The Fed's FSR tracks four vulnerability categories: asset valuations, household and business borrowing, financial-sector leverage and funding risks ([FSR Nov 2026 framework](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-purpose-and-framework.htm)). The basket maps onto three of them. Financial-sector leverage has no keyless daily feed and is proxied by bank equity.
   - The ECB's [Financial Stability Review, November 2026](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/html/ecb.fsr202611~e03b919d36.en.html) flags inflated AI-linked valuations, weak public finances and geopolitical tension as euro-area risks. It is a narrative report, not a feed. The ECB's own feed is CISS.
   - The [OFR Financial System Vulnerabilities Monitor](https://www.financialresearch.gov/financial-vulnerabilities/) was a quarterly heat map of 58 indicators in six categories. It "was discontinued after Q4 2019".
   - The [ESRB risk dashboard](https://www.esrb.europa.eu/pub/rd/html/index.en.html) and the [IMF FSIs](https://www.imf.org/en/Data/Statistics/FSI-guide) are quarterly, multi-series dashboards, not single feeds.

## 3. Current basket review

| Current id | Decision | Reason |
|---|---|---|
| `shillerCape` | **Keep, weight 1.5 → 1.0** | Covers asset valuations, one of the Fed's four FSR categories. Unleveraged equity booms do less damage than credit-fuelled ones ([JST 2015](https://econpapers.repec.org/RePEc:eee:moneco:v:76:y:2015:i:s:p:s1-s20)), so it should not be the top weight. Feed problem: multpl.com refused connections (ECONNREFUSED) from both curl and web fetch on 2026-12-15. The shillerdata.com fallback serves a binary `.xls` (downloaded, last saved 4 Dec 2026) behind a link that rotates (`?ver=`), so the routine cannot read it without a parser. UNVERIFIED this run. |
| `sp500PriceToSales` | **Drop** | Duplicates CAPE (same valuation category, same S&P 500). Same multpl feed, which is down. |
| `marginDebtGrowth` | **Drop** | No crisis-prediction literature; margin debt is a small, noisy part of system leverage. The Z.1 y/y series swings with recoveries as much as with booms: +46% in 2010-Q1 and +44% in 2020-Q4 (FRED `BOGZ1FL663067003Q`, computed). The feed works: FINRA Nov-26 $1,360,714m vs Nov-25 $1,214,321m, +12.1%. |
| `householdEquityShare` | **Drop** | No crisis evidence. It is a return predictor, not a banking-crisis predictor. It is at 48.6% (2026-Q3, FRED `BOGZ1FL153064486Q`), above its 2000 peak of 38.9%, so it would score 100 permanently and carry no information. |
| `highYieldSpread` | **Replace with `baaCorporateSpread`, regroup to fragility** | Read it as complacency (low = risky), following Krishnamurthy & Muir and López-Salido et al. FRED now serves only about 3 years of ICE BofA history (CSV starts 2023-12-15), so its levels cannot be checked against 2000/2007/2020. Moody's Baa–10y on FRED goes back to 1986 and gives the same signal. If you keep HY OAS for its familiarity, the 468 → 250 bp levels are carried over unverified. |
| `bisCreditGap` | **Keep, regroup trigger → fragility, weight 0.75 → 1.75, levels 0→10 → 2→10** | Strongest single long-horizon indicator. It is slow, so it belongs in fragility. The 2/10 pp levels are the Basel III buffer guide points ([BIS QR March 2014](https://www.bis.org/publ/qtrpdf/r_qt1403g.htm)). |
| `fedFundsRate` | **Keep (same id, same 12-month bp change), weight 1.0 → 0.75** | Tightening cycles are the classic trigger. 2022–23's +475 bp preceded SVB (12-month change peaked at +4.75 pp on 2023-05-04, computed from `DFEDTARU`). Down-weighted because the yield curve and DSR carry the same shock. |
| `treasury10yYield` | **Drop** | The level of long rates has no crisis-prediction evidence. The rate shock is covered by `fedFundsRate`, the curve and the DSR. |
| `unemploymentRate` | **Replace with `sahmRule`** | For a crisis gauge, the level read "low = bubble" points the wrong way. The Sahm rule turns it into a standard confirmation trigger at 0.50 pp ([Sahm 2019](https://www.hamiltonproject.org/publication/policy-proposal/direct-stimulus-payments-to-individuals/)). |
| `autoLoanDelinquency` | **Replace with `bankLoanDelinquency`** | One subprime-auto ABS index scraped from an aggregator (tradingeconomics) is narrow and fragile. The Fed's all-loans delinquency rate covers the whole bank book from a keyless FRED feed. |
| `nfci` | **Drop (replaced by `ofrFsi`)** | Read "loose = bubble", it scores calm during a crisis. Flipped, it duplicates the OFR FSI, which is daily and global. NFCI's growth-at-risk evidence ([ABG 2019](https://www.aeaweb.org/articles?id=10.1257/aer.20161923)) is the case for swapping it back in if OFR's feed proves unreliable. Use NFCI with its own levels in that case, not as a fallback. |

## 4. New and changed indicators

Formulas use the full CSV unless noted. In FRED CSVs a missing value is an empty field, or `.` on `/data/` pages: skip those rows. "Latest" means the last row with a value.

### `usDebtServiceRatio` (fragility, 1.25)
- **Why:** Drehmann & Juselius found the DSR dominates at 1–2 year horizons and pairs with the credit gap ([BIS WP 421](https://www.bis.org/publ/work421.htm); [BIS QR Sept 2012](https://www.bis.org/publ/qtrpdf/r_qt1209e.htm)). It also captures how rate rises bite through debt.
- **Feed test:**
  - Primary: BIS API returned `Q,US,P … 2026-Q2, 14.2`.
  - Fallback: the bulk zip (40 KB, Last-Modified 11 Dec 2026), unzipped, gives `US: United States, P: Private non-financial sector, 2026-Q2, 14.2`. In the zip, filter rows containing `US: United States,P:` and take the latest `TIME_PERIOD`.
- **Levels:** the US mean over 1999-Q1–2026-Q2 is 15.6 (computed from the BIS series). The 2013–2019 range is 14.3–14.9, the 2000 peak 17.6 (2000-Q3) and the GFC peak 18.5 (2007-Q3).
  - Calm 15.6 is the long-run mean; Drehmann & Juselius measure the DSR as a deviation from the country mean.
  - Crisis 18.5 is the pre-GFC peak.
  - Current 14.2 scores 0.
- **Choice:** BIS private-sector DSR rather than the Fed's household-only `TDSP` (11.11%, 2026-Q2). It includes businesses and has a China equivalent. Use one, not both.
- **eli5:** "The share of their income that US households and companies spend just on paying interest and repaying debt. When it climbs high, a small shock can make many borrowers miss payments."

### `chinaDebtServiceRatio` (fragility, 0.75)
- **Why:** China is the largest credit system outside the US and the only global-coverage slot with a keyless, literature-backed series. China's BIS credit gap reads −7.7 (2026-Q2). It is distorted after a decade-long boom: the trend has caught up with the level, which is a known weakness of one-sided HP gaps. The DSR is not affected.
- **Feed test:** BIS API returned 19.0 for 2026-Q2, a series high. The previous peak was 18.3 in 2016-Q1, and 1999–2007 values were 10–13.
- **Levels (guess, flagged):** China has had no systemic crisis in the sample, so there is no crisis reading to anchor on. Calm 15.0 is the series mean. Crisis 18.0 is mean + 3 pp, the same distance as the US GFC peak above its mean. Current 19.0 scores 100: "beyond any prior reading", not a new move.
- **eli5:** "The share of their income that Chinese households and companies spend on debt payments. China has the world's second-biggest credit system, and this burden is at a record high."

### `realHousePriceGrowth` (fragility, 1.0)
- **Why:** property booms financed by credit are the most dangerous kind ([JST 2015](https://econpapers.repec.org/RePEc:eee:moneco:v:76:y:2015:i:s:p:s1-s20); [Greenwood et al. 2022](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:863-921); [Borio & Drehmann 2009](https://www.bis.org/publ/qtrpdf/r_qt0903e.htm)).
- **Feed test:** the FRED CSV (BIS series, 2010 = 100) and the `/data/` page both show 154.2147 for 2026-04-01 (2026-Q2).
- **Formula:** `(latest / value four rows earlier − 1) × 100`. Result: −2.60%.
- **Levels:**
  - 2004–05 boom: +10.3% to +12.8% y/y.
  - 2006: up to +8.7%, then turning negative.
  - 2013–2019: +2% to +8.5%.
  - 2019: about +2%.
  - Calm 2 → crisis 10. Current −2.6 scores 0.
- **Limit:** it misses the bust itself (2008: −19%). That is the confirmation side, which this indicator does not try to cover.
- **eli5:** "How fast US home prices are rising after inflation. Fast house-price booms built on borrowed money have come before the worst banking crises in history."

### `baaCorporateSpread` (fragility, lower, 0.75), replacing `highYieldSpread`
- **Why:** low spreads mean investors are pricing credit risk aggressively, which precedes crises ([Krishnamurthy & Muir 2025](https://ideas.repec.org/a/bla/jfinan/v80y2025i3p1339-1378.html); [López-Salido, Stein & Zakrajšek](https://www.federalreserve.gov/econres/feds/credit-market-sentiment-and-the-business-cycle.htm)).
- **Feed test:** the `/data/` page and the CSV both show 1.60 for 2026-12-11.
- **Levels (computed from `BAA10Y`, 1986–2026):**
  - Pre-crisis lows: 1.55 (Jan 2000), 1.48 (Mar 2005), 1.56 (Jan 2018), 1.57 (Dec 2023).
  - Calm medians: 1.82 (2004–06) and 2.34 (2013–19).
  - Stress peaks: 3.90 (Oct 2002), 6.16 (Dec 2008), 4.31 (Mar 2020).
  - Calm 2.3 → crisis 1.5. Current 1.60 scores 87.5.
- **Cross-check:** the GZ spread (Fed EBP file) is 1.08 (Nov 2026), against a 2026-05 low of 0.83. That is the file's lowest reading since 1978 (minimum 0.56 in 1978-10). Both say corporate credit is priced very tightly.
- **eli5:** "The extra interest that solid but not top-rated companies pay over the US government. When it is very low, lenders are relaxed about risk, which has often come before a crisis."

### `yieldCurve10y3m` (trigger, lower, 1.25)
- **Why:** the strongest recession predictor ([Estrella & Mishkin 1998](https://econpapers.repec.org/RePEc:tpr:restat:v:80:y:1998:i:1:p:45-61); [Estrella & Trubin 2006](https://www.newyorkfed.org/research/current_issues/ci12-5.html)). The NY Fed uses 10y–3m, not 10y–2y.
- **Feed test:**
  - Primary: the Treasury CSV for 202612 had 12/15/2026 with `3 Mo` 4.39 and `10 Yr` 4.84, so the spread is **0.45**.
  - Fallback: FRED `T10Y3M` `/data/` page and CSV, 0.47 for 2026-12-14.
  - Formula: newest row's `10 Yr` − `3 Mo`.
- **Levels (FRED `T10Y3M`):**
  - Inversion troughs before downturns: −0.83 (Dec 2000), −0.64 (Feb 2007), −0.52 (Aug 2019), −1.89 (May 2023).
  - Calm medians: 1.93 (2004–05), 1.85 (2013–18).
  - Calm 1.5 → crisis −0.5. Current 0.45 scores 52.5.
- **Caveat:** recessions usually start after the curve has re-steepened, so a reading that falls back from inversion is not all-clear. The owner may want the routine to note "inverted within the last 12 months" in `detail`.
- **eli5:** "Long-term US interest rates minus short-term ones. When short rates rise above long rates, the curve has 'inverted', which came before every US recession since 1968."

### `fedFundsRate` (trigger, 0.75), kept with the same id and meaning
- **Feed test:** `DFEDTARU` `/data/` and CSV both show 4.25 for 2026-12-15. The row 365 days earlier gives a 12-month change of +0.50 pp, so the value is **+50 bp**.
- **Levels:** 0 → 150 bp (unchanged). The 2022–23 cycle reached +475 bp. Current +50 scores 33.3.
- **eli5:** "How much the Federal Reserve has raised its key interest rate over the last year. Fast rate rises are what most often expose weak borrowers and banks."

### `excessBondPremium` (trigger, 1.0)
- **Why:** it is the part of corporate spreads that predicts activity, and it tracks lenders' risk-bearing capacity ([Gilchrist & Zakrajšek 2012](https://www.aeaweb.org/articles?id=10.1257/aer.102.4.1692)).
- **Feed test:** the Fed CSV (`date,gz_spread,ebp,est_prob`) last row is `2026-11-01, ebp −0.0723` (est. 12-month recession probability 17.4%).
  - It is posted after 10:00 on the 4th business day of each month, and the whole history may revise ([FEDS Note 2016](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html)).
  - No independent fallback exists. Carry forward as stale.
- **Levels (from the file):**
  - Calm medians: −0.48 (2004–05), −0.10 (2013–18).
  - Peaks: 1.63 (Nov 2000), 1.69 (Sep 2002), 3.42 (Oct 2008), 0.96 (Feb 2016), 1.19 (Mar 2020).
  - Calm −0.3 → crisis 1.0. Current −0.07 scores 17.7.
- **eli5:** "The part of company borrowing costs not explained by default risk: a gauge of lenders' nerves. When it jumps, banks and investors are pulling back from lending."

### `dollarChange` (trigger, 0.75)
- **Why:** a rising dollar tightens global credit through dollar borrowing ([Avdjiev, Bruno, Koch & Shin, BIS WP 695](https://www.bis.org/publ/work695.htm)). It is the basket's main channel for global, especially EM, stress.
- **Feed test:** the `DTWEXBGS` CSV and `/data/` page both show 125.1602 for 2026-12-11.
- **Formula:** `(latest / value on the last date ≤ 365 days earlier − 1) × 100`. Result: **+4.3%**.
- **Levels (computed y/y):** +21.7% (Mar 2009), +17.0% (Aug 2015, EM/China stress), +10.0% (Mar 2020), +13.0% (Oct 2022). 2019 median +3.3%.
  - Calm 0 → crisis 10. Current scores 43.
- **eli5:** "How much the US dollar has risen against other currencies over a year. Much of the world borrows in dollars, so a fast-rising dollar squeezes borrowers everywhere."

### `fundingSpread` (trigger, 0.75)
- **Why:** funding risk is one of the Fed's four FSR categories ([FSR framework](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-purpose-and-framework.htm)), and short-term funding runs were the acute phase of 2007–08. LIBOR–OIS and TED are discontinued; this is the keyless daily substitute.
- **Feed test:**
  - `RIFSPPFAAD90NB` (90-day AA financial CP) is 4.38 for 2026-12-11 and 2026-12-14.
  - `DTB3` is 4.26 for 2026-12-11.
  - Spread on 2026-12-11: **0.12**. Both `/data/` pages confirmed the same last rows.
  - Formula: latest common date of the two series, CP − bill.
- **Levels (computed):**
  - Calm medians: 0.12–0.19 (2004–05, 2013–19).
  - Peaks: 0.81 (Jun 2007), 3.73 (Oct 2008), 2.57 (Mar 2020), 1.11 (Jul 2022).
  - Calm 0.15 → crisis 1.0. Current scores 0.
- **eli5:** "How much more banks and finance firms pay than the US government to borrow for three months. A jump means lenders fear for each other, as in 2008."

### `bankEquityDrawdown` (trigger, 1.25)
- **Why:** bank equity crashes predict credit contraction and output losses, with or without panics ([Baron, Verner & Xiong 2021](https://dspace.mit.edu/handle/1721.1/134406)). It is also the only keyless daily proxy for the FSR's financial-sector leverage category.
- **Feed test:** the `NASDAQNQUSB3010` (Nasdaq US Benchmark Banks) CSV and `/data/` page both show 3426.92 for 2026-12-14. The 12-month high is 4394.54 (2026-08-14).
- **Formula:** `(1 − latest / max of rows in the last 365 days) × 100`. Result: **22.0%**.
  - For comparison, the broad Nasdaq US Benchmark index is 10.6% below its high (5041.82 vs 5638.79).
  - The series is "Copyright © 2025, NASDAQ, Inc." on FRED: publish the derived drawdown only, not index levels.
  - FRED history starts 2011-05, so there is no 2008 reading.
- **Levels (computed):**
  - 2013–19 median 5%.
  - Peaks: 32.6% (Oct 2011), 27.6% (Feb 2016), 49.2% (Mar 2020), 33.2% (Oct 2022), 31.4% (Mar 2023, SVB), 25.2% (Apr 2025).
  - Calm 5 → crisis 30. The 30 echoes the MIT summary's example decline (illustrative, see section 2). Current scores 68.
- **eli5:** "How far US bank shares have fallen from their high of the past year. Big falls in bank stocks have come before credit crunches, even when there was no bank run."

### `ofrFsi` (trigger, 1.0), replacing `nfci`
- **Why:** a daily systemic-stress composite that "performs well in identifying systemic financial stress" ([Monin 2017](https://www.financialresearch.gov/working-papers/files/OFRwp-17-04_The-OFR-Financial-Stress-Index.pdf)). It has US, other-advanced and EM sub-indices, so it is the most global market feed in the basket.
- **Feed test:** `fsi.csv` (header `Date,OFR FSI,Credit,Equity valuation,Safe assets,Funding,Volatility,United States,Other advanced economies,Emerging markets`) last row is `2026-12-11, −1.262`.
  - No independent fallback: STLFSI4 is a different index in different units. If you want a fallback-capable feed, use `STLFSI4` as the indicator instead. It was verified on both FRED URLs at −0.4519 on 2026-12-04; levels would be calm −0.5 → crisis 2.0, from 2001 2.03, GFC 9.68, 2011 1.40, 2020 5.64, 2023 1.14.
- **Levels (computed 2000–2026):**
  - Calm medians: −3.5 (2004–06), −2.3 (2013–19), −1.9 (2024–26).
  - Peaks: 7.7 (Oct 2002), 29.3 (Oct 2008), 6.9 (Oct 2011), 10.3 (Mar 2020), 3.5 (Sep 2022), 2.4 (Mar 2023), 2.7 (Apr 2025).
  - Calm −2 → crisis 5. Current scores 10.5.
- **eli5:** "One number summing up stress across world markets: credit, shares, funding, safe-haven demand and volatility. Above zero means more stress than usual."

### `euroAreaCiss` (trigger, 0.75)
- **Why:** the ECB's systemic stress composite weights stress more when several market segments are stressed at once ([Holló, Kremer & Lo Duca 2012](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf)). It is the euro-area counterpart and covers the sovereign channel, so the Italy–Germany spread is not needed.
- **Feed test:** the ECB Data API (keyless CSV) returned `2026-12-11, 0.016461`.
  - Fallbacks failed. The legacy `sdw-wsrest.ecb.europa.eu` host failed to connect. The data-portal page (`data.ecb.europa.eu/data/datasets/CISS/...`) returns HTML with no value, because it renders by JS.
  - Fallback: UNVERIFIED. Carry forward as stale.
- **Levels (computed, 1999–2026):**
  - Calm medians: 0.026 (2004–06), 0.048 (2013–19).
  - Peaks: 0.39 (May 2000), 0.94 (Nov 2008), 0.72 (Oct 2011), 0.69 (Apr 2020), 0.74 (Oct 2022), 0.37 (Mar 2023).
  - Calm 0.05 → crisis 0.6. Current scores 0.
- **eli5:** "The European Central Bank's 0-to-1 gauge of stress in euro-area markets: banks, bonds, shares and currencies. It jumps when several of them are in trouble at once."

### `sahmRule` (confirmation, 0.5)
- **Feed test:** the `SAHMREALTIME` `/data/` page and CSV both show −0.03 for 2026-11-01.
- **Levels:** the rule's own 0.50 trigger ([Sahm 2019](https://www.hamiltonproject.org/publication/policy-proposal/direct-stimulus-payments-to-individuals/)). Calm 0 → crisis 0.5.
  - 2024-08 reached 0.57, then fell back to −0.03 by Nov 2026 while U-3 stayed near 4%. It reads as a false positive, though that is my interpretation, not an NBER call.
  - Current scores 0.
- **eli5:** "Tracks whether US unemployment has jumped from its recent low. A rise of half a point has marked the start of almost every US recession."

### `bankLoanDelinquency` (confirmation, 0.5)
- **Feed test:** the `DRALACBS` `/data/` page and CSV both show 1.39 for 2026-07-01 (Q3).
- **Levels (computed):**
  - 2019: 1.41–1.52. 2001 peak 2.69. 2009–10 peak 7.25–7.35.
  - Calm 1.5 → crisis 3.5. Current scores 0.
- **Related series:** CRE delinquency (`DRCRELEXFACBS`, 1.48 in Q3 2026) and charge-offs (`CORALACBS`, 0.54) are subsets or duplicates. See section 5.
- **eli5:** "The share of all US bank loans that borrowers are behind on. It rises once a downturn is hurting households and firms, confirming trouble rather than predicting it."

### `loanStandardsTightening` (confirmation, 0.5)
- **Why:** credit standards, more than loan rates, explain swings in lending and output ([Lown & Morgan 2006](https://econpapers.repec.org/RePEc:mcb:jmoncb:v:38:y:2006:i:6:p:1575-1597)). It is placed in confirmation because tightening peaks after stress begins: 2008-Q4, 2020-Q3, 2023-Q3.
- **Feed test:** the `DRTSCILM` `/data/` page and CSV both show 1.7 for 2026-10-01 (October 2026 survey).
- **Levels:**
  - Peaks: 59.6 (2001-Q1), 83.6 (2008-Q4), 71.2 (2020-Q3), 50.8 (2023-Q3).
  - Calm medians: −20.6 (2004–05), −7.9 (2013–18).
  - Calm 0 → crisis 50. Current scores 3.4.
- **eli5:** "The share of US banks making it harder for businesses to borrow, from a Fed survey of loan officers. When many tighten at once, a credit crunch is under way."

### `shillerCape` and `bisCreditGap` (kept)
- **CAPE:** UNVERIFIED today, as described in section 3. Its levels (17 → 44.2, the 2000 peak) are unchanged. Current eli5 text can stay.
- **Credit gap:** the BIS API returned −9.4095 for 2026-Q2 (US). New levels are 2 → 10, so it scores 0.
  - History (computed): 2000-Q2 4.8, 2007-Q3 11.6, 2008-Q1 11.1, 2020-Q4 4.7 (the GDP drop, not a credit boom), 2025-Q1 −11.0.
  - Suggested new eli5: "How far US borrowing has run ahead of its long-term trend relative to the economy. Bank regulators watch it: above 2 points they start building safety buffers, and 10 is their top setting."

## 5. Considered and rejected

- **T10Y2Y (10y–2y):** duplicates 10y–3m, and the NY Fed evidence is on 10y–3m. FRED CSV fetched: 0.14 on 2026-12-14.
- **STLFSI4:** same job as the OFR FSI. Keep it as the alternative if the OFR CSV proves flaky. Verified at −0.4519 on 2026-12-04.
- **NFCI:** duplicates the OFR FSI; see section 3. Verified at −0.422 on 2026-12-04.
- **VIX:** a component of both stress indices. Danielsson et al. find the level itself does not predict crises. FRED CSV: 24.61 on 2026-12-14.
- **MOVE index:** no keyless feed. Yahoo returned HTTP 429.
- **KBW bank index (BKX), EURO STOXX Banks:** no keyless feed. stooq now serves a JS challenge, Yahoo returned 429, the STOXX history file redirected (302) and CNBC's page had no value. The Nasdaq US Banks index on FRED replaces BKX.
- **SOFR − T-bill:** a repo rate versus bills mostly tracks Treasury supply, not bank credit risk. CP − bill is the better funding-stress measure. SOFR 4.14 on 2026-12-14.
- **FRA–OIS, LIBOR–OIS, TED:** FRED's TED page is titled "TED Spread (DISCONTINUED)" ([FRED TEDRATE](https://fred.stlouisfed.org/data/TEDRATE)). LIBOR–OIS ended with LIBOR. FRA–OIS has no keyless feed (not verified).
- **Cross-currency basis:** no free feed.
- **TDSP (household DSR):** duplicates the BIS private DSR. Fetched: 11.11 (2026-Q2).
- **Nonfinancial corporate and household debt/GDP (BIS on FRED, `QUSNAM770A` 75.5, `QUSHAM770A` 67.0):** the credit gap already uses total private credit. Sector levels trend and would need detrending to mean anything.
- **China credit gap (BIS, −7.7):** the gap's trend has caught up after a decade-long boom (25.4 in 2016-Q1). The DSR is the better China series.
- **House price to income:** no keyless quarterly feed found in time. Real price growth carries the same boom signal.
- **CRE prices (BIS `COMREPUSQ159N`, +8.8% y/y 2026-Q2) and CRE delinquency (1.48%):** CRE is covered inside all-loans delinquency. Prices are BIS/licensed with a long lag. Worth revisiting if CRE becomes the theme.
- **Charge-offs (`CORALACBS`):** lag delinquencies and duplicate them.
- **Initial jobless claims (`ICSA`, 193k for w/e 2026-12-05):** weekly, but noisy, and it duplicates the Sahm rule. Swap it in if a faster labour signal is wanted.
- **Italy–Germany 10y spread:** OECD monthly series on FRED lag a month (Oct 2026: 4.680 − 3.416 = 1.26 pp). Covered by CISS.
- **EM spreads:** EMBI is a J.P. Morgan product with no keyless feed found (licensing not verified). ICE EM corporate OAS on FRED (`BAMLEMCBPIOAS`, 2.00 on 2026-12-14) has only 3 years of history, so it cannot be calibrated. EM stress is covered by the OFR FSI EM sub-index and the dollar.
- **China credit impulse, China stress index:** no keyless primary feed. Private estimates only.
- **Private credit stress:** no public series. BDC prices are licensed.
- **Gold, copper/gold:** no crisis-prediction evidence found. FRED's former LBMA gold page (`/data/GOLDAMGBD228NLBM`) returns 404.
- **Treasury market liquidity:** no keyless series.
- **Margin debt, household equity share, P/S, 10y yield level:** see section 3.
- **IMF FSIs, ESRB dashboard:** quarterly multi-series dashboards. The IMF FSI data URL returned 404.
- **OFR Financial System Vulnerabilities Monitor:** discontinued after Q4 2019, and its page has no data download ([OFR](https://www.financialresearch.gov/financial-vulnerabilities/)).

## 6. Open issues (owner decisions)

1. **Complacency against stress.** `baaCorporateSpread` (fragility, lower) and the stress indices (trigger, higher) move in opposite directions in a crisis. When spreads blow out, fragility falls while trigger rises, so they partly cancel.
   - That is deliberate: fragility measures the build-up, trigger the release.
   - The headline still drops slightly in an acute crisis. Accept that and say so on the page, or drop the complacency reading.
   - **My pick:** keep it at 0.75. It is the only indicator that is high right now on direct evidence (87.5).
   - **Decision (2026-12-16):** dropped. The headline should not fall as a crisis starts. Fragility now totals 5.75 and the basket 14.75.
2. **Group weights.** Proposed totals are fragility 6.5, trigger 7.5 and confirmation 1.5. The literature's best predictors (credit gap, DSR, credit+price booms) are slow fragility measures. Most of the daily movement will come from trigger.
   - If the page is meant to move during the day, that split is right.
   - If it should answer "how likely is a crisis in 2–3 years", raise fragility to about 9.
3. **Global coverage is thin.** It covers:
   - US: most of the basket.
   - Euro area: CISS.
   - China: DSR only, quarterly.
   - EM: the OFR sub-index and the dollar.
   - The UK, Japan and EM credit have no direct reading. BIS credit gaps for 43 economies are one keyless call away (`Q..P.A.C`, all negative except IN 4.2, AR 3.6, SA 5.5, JP 5.0, IL 5.0 on 2026-Q2).
   - A derived "share of economies with gap > 2 pp" would be a cheap global add, but its calibration would be my guess.
4. **Lag.** The BIS series (credit gap, DSRs) and real house prices lag 5–7 months. Running them "several times a day" just re-reads the same quarter. That is fine under the routine's "only update when newer" rule.
5. **Single-host fallbacks.** Both FRED URLs share one host, so a FRED outage takes out both for 11 indicators. EBP, OFR FSI and CISS have no independent fallback. Expect stale carry-forwards.
6. **CAPE feed.** multpl was down on 2026-12-15. If it stays down, the routine needs another CAPE source. shillerdata.com's `.xls` needs a parser, and its link rotates.
7. **China DSR calibration is a guess.** China has had no crisis in the sample, and the reading scores 100 today. Down-weight it further if that is uncomfortable.
8. **Yield-curve timing.** The danger window is after re-steepening, which the linear score reads as improving. Consider a `detail` note for "inverted in last 12 months".
9. **Licensing.** Publish only the derived bank drawdown, not Nasdaq index levels. ICE data now has restricted history on FRED.
10. **Migration.** Fourteen ids are new, and each starts with no `previousScore` on the first run. `fedFundsRate` keeps its id and meaning, so its history continues. `bisCreditGap` keeps its id, but it changes group and its levels change (0→10 to 2→10), so its first new score is not comparable with the old one.
11. **Today's notable readings are UNVERIFIED by any second source.** Banks are 22% below their August high, VIX is 24.6, the Fed has hiked +50 bp in 12 months and China's DSR is at a record. They come from FRED and BIS as fetched. They are not cross-checked against news.

## 7. Sources

Literature and frameworks:
- https://www.aeaweb.org/articles?id=10.1257/aer.102.2.1029 (Schularick & Taylor 2012)
- https://econpapers.repec.org/RePEc:eee:moneco:v:76:y:2015:i:s:p:s1-s20 (Jordà, Schularick & Taylor 2015)
- https://ideas.repec.org/p/nbr/nberwo/17621.html (Jordà, Schularick & Taylor, When credit bites back, WP)
- https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:863-921 (Greenwood, Hanson, Shleifer & Sørensen 2022)
- https://ideas.repec.org/a/bla/jfinan/v80y2025i3p1339-1378.html (Krishnamurthy & Muir 2025)
- https://www.federalreserve.gov/econres/feds/credit-market-sentiment-and-the-business-cycle.htm (López-Salido, Stein & Zakrajšek)
- https://www.bis.org/publ/qtrpdf/r_qt0903e.htm (BIS QR March 2009, banking-crisis risk)
- https://www.bis.org/publ/qtrpdf/r_qt1209e.htm (BIS QR Sept 2012, debt service costs)
- https://www.bis.org/publ/work421.htm (Drehmann & Juselius, BIS WP 421)
- https://econpapers.repec.org/RePEc:eee:intfor:v:30:y:2014:i:3:p:759-780 (same, IJF 2014)
- https://www.bis.org/publ/bcbs187.htm (BCBS countercyclical buffer guidance)
- https://www.bis.org/publ/qtrpdf/r_qt1403g.htm (BIS QR March 2014, credit gap Q&A)
- https://econpapers.repec.org/RePEc:tpr:restat:v:80:y:1998:i:1:p:45-61 (Estrella & Mishkin 1998)
- https://www.newyorkfed.org/research/current_issues/ci12-5.html (Estrella & Trubin 2006)
- https://ideas.repec.org/p/nbr/nberwo/13761.html (Reinhart & Rogoff 2008, WP)
- https://www.aeaweb.org/articles?id=10.1257/aer.98.2.339 (Reinhart & Rogoff 2008, AER P&P)
- https://dspace.mit.edu/handle/1721.1/134406 (Baron, Verner & Xiong 2021)
- https://news.mit.edu/2021/not-all-banking-crises-involve-panics-0205 (MIT News summary, secondary)
- https://www.aeaweb.org/articles?id=10.1257/aer.20161923 (Adrian, Boyarchenko & Giannone 2019)
- https://www.imf.org/en/Publications/GFSR/Issues/2017/09/27/global-financial-stability-report-october-2017 (IMF GFSR Oct 2017, growth at risk)
- https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf (Holló, Kremer & Lo Duca 2012, CISS)
- https://www.financialresearch.gov/working-papers/files/OFRwp-17-04_The-OFR-Financial-Stress-Index.pdf (Monin 2017, OFR FSI)
- https://www.mdpi.com/2227-9091/7/1/25 (Monin 2019, Risks)
- https://www.federalreserve.gov/publications/2026-november-financial-stability-report-purpose-and-framework.htm (Fed FSR Nov 2026 framework)
- https://www.federalreserve.gov/publications/financial-stability-report.htm (Fed FSR index)
- https://econpapers.repec.org/RePEc:oup:rfinst:v:31:y:2018:i:7:p:2774-2805 (Danielsson, Valenzuela & Zer 2018)
- https://www.aeaweb.org/articles?id=10.1257/aer.102.4.1692 (Gilchrist & Zakrajšek 2012)
- https://econpapers.repec.org/RePEc:oup:qjecon:v:132:y:2017:i:4:p:1755-1817 (Mian, Sufi & Verner 2017)
- https://www.hamiltonproject.org/publication/policy-proposal/direct-stimulus-payments-to-individuals/ (Sahm 2019)
- https://www.bis.org/publ/work695.htm (Avdjiev, Bruno, Koch & Shin, BIS WP 695)
- https://econpapers.repec.org/RePEc:pal:imfecr:v:67:y:2019:i:1:d:10.1057_s41308-019-00074-4 (same, IMF Economic Review)
- https://econpapers.repec.org/RePEc:mcb:jmoncb:v:38:y:2006:i:6:p:1575-1597 (Lown & Morgan 2006)
- https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html (FEDS Note on EBP updates)
- https://www.esrb.europa.eu/pub/rd/html/index.en.html (ESRB risk dashboard)
- https://www.ecb.europa.eu/press/financial-stability-publications/fsr/html/ecb.fsr202611~e03b919d36.en.html (ECB Financial Stability Review, Nov 2026)
- https://www.financialresearch.gov/financial-vulnerabilities/ (OFR Financial System Vulnerabilities Monitor, discontinued)
- https://fred.stlouisfed.org/data/TEDRATE (TED spread, discontinued)
- https://fred.stlouisfed.org/data/GOLDAMGBD228NLBM (404)
- https://www.imf.org/en/Data/Statistics/FSI-guide (IMF FSI guide)

Data feeds fetched on 2026-12-15:
- https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.US.P.A.C?format=csv&lastNObservations=1 (also `Q.CN…`, `Q..P.A.C`)
- https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.US.P?format=csv (also `Q.CN.P`, `Q..P`)
- https://data.bis.org/static/bulk/WS_DSR_csv_flat.zip
- https://data.bis.org/static/bulk/WS_CREDIT_GAP_csv_flat.zip
- https://data-api.ecb.europa.eu/service/data/CISS/D.U2.Z0Z.4F.EC.SS_CIN.IDX?format=csvdata
- https://data.ecb.europa.eu/data/datasets/CISS/CISS.D.U2.Z0Z.4F.EC.SS_CIN.IDX (no value in HTML)
- https://www.financialresearch.gov/financial-stress-index/data/fsi.csv
- https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv
- https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/all/202612?type=daily_treasury_yield_curve&field_tdr_date_value_month=202612&page&_format=csv
- https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics
- https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES> and https://fred.stlouisfed.org/data/<SERIES> for:
  - BAA10Y, T10Y3M, T10Y2Y, DFEDTARU, DGS10, DGS2, DTB3, SOFR
  - RIFSPPFAAD90NB, DCPF3M, DTWEXBGS, QUSR628BIS
  - NASDAQNQUSB3010, NASDAQNQUSB, STLFSI4, NFCI, VIXCLS
  - SAHMREALTIME, UNRATE, ICSA, DRALACBS, CORALACBS, DRCRELEXFACBS, DRTSCILM
  - TDSP, QUSNAM770A, QUSHAM770A, CRDQUSAPABIS, COMREPUSQ159N
  - BAMLH0A0HYM2, BAMLC0A0CM, BAMLEMCBPIOAS
  - IRLTLT01ITM156N, IRLTLT01DEM156N
  - BOGZ1FL153064486Q, BOGZ1FL663067003Q
  - The `/data/` page was checked only for the series in the proposed basket plus STLFSI4, NFCI, UNRATE, TDSP, DGS10 and BOGZ1FL663067003Q.
- https://fred.stlouisfed.org/series/NASDAQNQUSB3010 (found via search; data fetched via CSV)
- https://shillerdata.com/ (ie_data.xls link)
- Failed: https://www.multpl.com/shiller-pe and https://www.multpl.com/s-p-500-price-to-sales (ECONNREFUSED); https://stooq.com/q/d/l/?s=kbe.us&i=d (JS challenge); https://query1.finance.yahoo.com/v8/finance/chart/%5EBKX and %5EMOVE (HTTP 429); https://www.stoxx.com/document/Indices/Current/HistoricalData/h_sx7e.txt (302); https://www.cnbc.com/quotes/.BKX (no value); https://www.gurufocus.com/shiller-PE.php (403); https://sdw-wsrest.ecb.europa.eu (no connection)

## 8. Faster sources for US credit and house prices (2026-12-17)

The BIS series behind `usCreditGrowth3y` and `realHousePriceGrowth` run 5–7 months behind. Both now read faster US sources first, with the BIS series as fallback. The calm → crisis levels are unchanged, because the faster series track the BIS ones closely. The checks were run on FRED CSVs fetched on 2026-12-17.

| id | new primary | lag | latest then | BIS latest then | 3-yr / 1-yr change, latest | correlation with BIS | mean, new vs BIS |
|---|---|---|---|---|---|---|---|
| `usCreditGrowth3y` | Fed Z.1: `(CMDEBT + TBSDODNS) / GDP` | ~2½ months | 2026-Q3 | 2026-Q2 | −7.1 pp (BIS −9.1 for Q2) | 0.959 over 291 quarters | +3.62 vs +3.71 pp |
| `realHousePriceGrowth` | Case-Shiller national (`CSUSHPINSA`) ÷ CPI (`CPIAUCSL`) | ~3 months | September 2026 | 2026-Q2 | −1.57% (BIS −2.60% for Q2) | 0.962 over 154 quarters | +1.58% vs +1.74% |

- **Credit:** the Fed ratio sits about 5 points below the BIS level (137.6% vs 142.5% of GDP), for reasons not checked here (both cover households and non-profits). The 3-year change is what is scored, and that matches: 2007-Q4 was +18.9 pp (Fed) vs +17.4 pp (BIS). In 2008 the Fed change ran 2–6 points higher (2008-Q4: +19.0 vs +13.4 pp) as the BIS series turned down sooner, so at the turn the Fed reading scored up to about 15 points higher (100 vs 85). Both cross the 15 pp crisis level in 2007.
- **House prices:** Case-Shiller (the month in the middle of each quarter) vs BIS: 2005-Q1 +10.6% vs +12.7%, 2006-Q3 +0.9% vs −0.1%, 2026-Q2 −2.8% vs −2.6%. Base months are matched by date: CPI has no October 2025 value, so counting back 12 rows lands on the wrong month. The boom-peak gap of about 2 points leaves the 10% crisis level in reach of both.
- **Licence:** the Case-Shiller index is S&P data, so the page publishes only the computed change, as it does for the Nasdaq bank indices.
