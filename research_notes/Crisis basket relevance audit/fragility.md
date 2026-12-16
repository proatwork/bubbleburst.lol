# Fragility indicators: relevance and calibration audit (2026-12-16)

Scope: `bisCreditGap` (1.75), `usDebtServiceRatio` (1.25), `chinaDebtServiceRatio` (0.75), `realHousePriceGrowth` (1.0), `shillerCape` (1.0). Live data was fetched on 2026-12-16 from the BIS SDMX API (keyless), FRED CSV and Shiller's `ie_data.xls`. Every computed figure below comes from those feeds:
- BIS credit gap / credit-to-GDP: https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.US+CN.P.A.A?format=csv&startPeriod=1960 (ratio, `CG_DTYPE=A`) and `...Q.US.P.A.C` / `Q.CN.P.A.` (gap)
- BIS DSR: https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.US.?format=csv and `Q.CN.P`
- BIS sector credit: https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q.US.H+N.A.M.770.A?format=csv
- FRED real house prices: https://fred.stlouisfed.org/graph/fredgraph.csv?id=QUSR628BIS
- Shiller data: https://shillerdata.com/ (ie_data.xls, link read off the page)

**Verdict summary**

| id | verdict | score today (current levels) | one-line reason |
|---|---|---|---|
| `bisCreditGap` | **CHANGE**: replace with the 3-year change in US private credit-to-GDP (same BIS feed, `CG_DTYPE=A`), calm 4 → crisis 15, weight 1.5. Second-best: keep the gap at weight 1.0 | gap −9.41 → 0; 3-yr change −9.1 → 0 | The gap is unreliable in real time and stuck negative after deleveraging. Credit growth is the Greenwood et al. measure, needs no filter, and catches the same pre-1990 and pre-2008 booms. |
| `usDebtServiceRatio` | **KEEP** (1.25). Optional: crisis 18.5 → 18.0 | 14.2 → 0 | It is the best short-horizon BIS indicator. The levels match the BIS "deviation from country mean" method. |
| `chinaDebtServiceRatio` | **CHANGE**: cut the weight to 0.5 and re-base the levels (calm ≈ 17.8, the 2016–25 mean, → crisis ≈ 20.8), or swap to China's 3-year credit-to-GDP change. Do not leave it pinned at 100 | 19.0 → 100 | The series trends structurally (9.9 → 19.1 since 1999), so a full-sample mean makes "record" permanent. BIS flagged China red on both gap and DSR in mid-2017, and no crisis followed within 3 years. |
| `realHousePriceGrowth` | **CHANGE** (keep the concept): score only when household credit is also growing (Greenwood "household R-zone"), or cut to 0.75. The levels 2 → 10 are fine | −2.6 → 0 | Price growth alone false-alarmed in 2021 (+10.8% y/y, scores 100, no housing crisis). Its evidence is as an interaction with credit. |
| `shillerCape` | **CHANGE**: cut the weight to 0.5 (or gate it on business-credit growth). Crisis level 44.2 is OK | 38.33 (Dec 2026) → 78.4 | Valuation level predicts returns, not banking crises. It scored only ≈39 before the GFC and peaked in 2000 with no banking crisis. Equity matters for crises when paired with business credit growth. |

Fragility mean today on the current basket: (0×1.75 + 0×1.25 + 100×0.75 + 0×1.0 + 78.4×1.0) / 5.75 ≈ **26.7**. That figure comes entirely from China's DSR and CAPE, the two weakest-evidence slots. The audited readings with the strongest evidence (US credit growth or gap, US DSR) all read calm.

## Q1. What does post-2008 and out-of-sample evidence say about each indicator's 1–3 year crisis power?

### Takeaway
Credit-based measures (credit gap or credit growth, and the DSR) have the best evidence, the DSR at short horizons and credit at longer ones. Asset prices predict crises mainly *in combination* with credit growth. The HP credit gap's edge over simpler measures is small, and it is unreliable in real time.

### Cited Findings
- BIS horse race (Aldasoro, Borio & Drehmann, QR March 2018), 3-year horizon. The total DSR and the credit-to-GDP gap have the highest AUCs, with no significant difference between them. The DSR is best at short horizons and the gap at longer ones. The household DSR is informative, and its point AUC is slightly above the aggregate gap in the year before a crisis. The household credit gap becomes uninformative in that year. The property price gap works about 2 years ahead but is "uninformative in the pre-crisis year". FX debt underperforms. — [BIS QR March 2018, "Early warning indicators of banking crises: expanding the family"](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm)
- Same source: the credit gap often signals "some five to seven years ahead", which is formally a wrong call at a 3-year horizon. A household DSR 1.4 pp above its long-run average catches about 70% of crises at a noise-to-signal ratio of about 20%, the lowest of any indicator. After a threshold breach a crisis follows about 50% of the time. Credit-gap threshold: 9. Property-gap threshold: 11. — [BIS QR March 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm)
- Same source, June 2017 readings: Canada, China and Hong Kong red on both credit gap and total DSR. — [BIS QR March 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm)
- Drehmann & Yetman (BIS WP 878, update of WP 744): an expanding-sample horse race over 41 economies, 1970–2017. Country-by-country linear-projection (Hamilton) gaps "perform poorly" in real time and have their own end-point problem. Panel linear projections are "marginally better" than the HP gap, mainly post-2000 and in EMs. The practical gain is about "one less wrong call" per ten years. — [BIS WP 878](https://www.bis.org/publ/work878.htm); [BIS WP 744](https://bis.org/publ/work744.htm)
- WP 744 concedes the HP filter "has undesirable statistical properties" and that normalising by GDP has conceptual problems, so "any proposed gap measure should be treated only as a proxy". This responds to Hamilton (2017, NBER WP 23429, not opened). — [BIS WP 744](https://bis.org/publ/work744.htm)
- Edge & Meisenzahl (Fed FEDS 2011-37 / IJCB 2011): "ex-post revisions to the U.S. credit-to-GDP ratio gap are sizable and as large as the gap itself". The main cause is "the unreliability of end-of-sample estimates of the series' trend", not data revisions. — [Fed FEDS 2011-37](https://www.federalreserve.gov/econres/feds/the-unreliability-of-credit-to-gdp-ratio-gaps-in-real-time-implications-for-countercyclical-capital-buffers.htm). An ESRB working paper reportedly describes their US revisions as small. That conflicts with the abstract; I did not open the ESRB paper.
- Greenwood, Hanson, Shleifer & Sørensen (JF 2022), 42 countries, 1950–2016. Rapid credit *and* asset-price growth over the prior 3 years in the business or household sector gives about a 40% probability of a crisis within 3 years, against about 7% normally. — [NBER w27396 page](https://www.nber.org/papers/w27396); [EconPapers JF 2022](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:863-921)
- The HBS summary of the same paper defines the business R-zone as firm-credit growth over 3 years in the top 20% of past experience *plus* stock returns in the top third: a 45% chance of a crisis within 3 years. The household R-zone (household credit plus house prices) gives 37%. R-zone conditions preceded almost two-thirds of crises. — [HBS Working Knowledge](https://www.library.hbs.edu/working-knowledge/financial-meltdowns-are-more-predictable-than-we-thought)
- Richter, Schularick & Wachtel (JMCB 2021): of 112 credit booms in 17 advanced economies over about 150 years, about a quarter were "bad" (a crisis during the boom or within 3 years of its peak). Booms with house-price booms and a rising loan-to-deposit ratio are much more likely to end in crisis, and these can be separated "in real time". — [EconPapers JMCB 2021](https://econpapers.repec.org/RePEc:wly:jmoncb:v:53:y:2021:i:1:p:5-39); [IfW Kiel](https://www.ifw-kiel.de/publications/when-to-lean-against-the-wind-20488)
- Jordà, Schularick & Taylor, "Leveraged bubbles" (JME 2015): 17 countries, 140 years. Credit-fuelled bubbles raise crisis risk and leave deeper recessions. Credit-financed housing bubbles are "a particularly dangerous phenomenon". — [EconPapers JME 2015](https://econpapers.repec.org/RePEc:eee:moneco:v:76:y:2015:i:s:p:s1-s20)

### Inferences
- The two US credit slots (gap or growth, and DSR) deserve the core weight. Asset-price slots should carry less weight, or be made conditional on credit.
- The 3-year horizon matters. The gap often fires 5–7 years early, the DSR is sharper inside 1–2 years, and property gaps fade in the last year. Because this site asks about 1–3 years, the case for the DSR over the gap strengthens.

### Gaps
- I could not open the Greenwood et al. full text (NBER PDF and Harvard copies returned 403). So I could not verify their exact head-to-head with the BIS gap, their out-of-sample tests, or whether stock-price growth predicts crises on its own. Those points rest on the NBER and HBS summaries.
- I did not open Hamilton (2017) directly.

## Q2. Is the US credit gap meaningful now? Is credit growth better?

### Takeaway
The US gap has been negative since about 2010 (−17.25 low in 2012, −9.41 in 2026-Q2) because the one-sided HP trend still carries the pre-2008 boom. It cannot signal for years, and its end point is revision-prone. The 3-year change in credit-to-GDP gives the same historical warnings (1986, 2007) without a filter, and it is in the same BIS feed.

### Cited Findings (computed from the BIS feeds above)
- US private credit-to-GDP gap: 2006-Q4 10.1, 2008-Q1 11.1, 2012-Q4 −16.6, 2019-Q4 −5.3, 2020-Q2 +3.4 (a COVID GDP-denominator artifact), 2026-Q2 −9.41. Mean since 2000: −2.6.
- US credit-to-GDP 2026-Q2: 142.5%, down from 170.6% in 2007-Q4.
- US 3-year change in credit-to-GDP, 1960–2026 distribution: median +3.6 pp, 80th percentile +11.2, 90th +12.7, max +18.1 (2008-Q1). Pre-crisis readings: 1986-Q4 +16.0 (ahead of the S&L crisis), 1999-Q4 +11.6, 2007-Q3 +17.8. False alarm: 2020-Q4 +10.4 (GDP collapse). Latest 2026-Q2 −9.1.
- By sector, 3-year change to 2026-Q2: households −4.9 pp (67.0% of GDP), non-financial corporates −4.2 pp (75.5%). In 2006-Q4 households were +11.5. (BIS WS_TC)
- Edge & Meisenzahl: end-of-sample trend estimates are the main problem in the US gap. — [Fed FEDS 2011-37](https://www.federalreserve.gov/econres/feds/the-unreliability-of-credit-to-gdp-ratio-gaps-in-real-time-implications-for-countercyclical-capital-buffers.htm)
- Credit growth over 3 years is the Greenwood et al. measure, and it predicts crises with high probability when combined with asset-price growth. — [NBER w27396](https://www.nber.org/papers/w27396); [HBS WK](https://www.library.hbs.edu/working-knowledge/financial-meltdowns-are-more-predictable-than-we-thought)
- Fed FSR November 2026: business debt-to-GDP is "in the upper quartile of its historical range" but declining. Household debt-to-GDP is below its historical median. Overall, vulnerabilities from business and household debt are "moderate". — [Fed FSR Nov 2026 overview](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-overview.htm)

### Inferences
- **Proposal for `bisCreditGap`:** rename and replace with `usCreditGrowth3y`, defined as latest US `Q.US.P.A.A` credit-to-GDP minus the value 12 quarters earlier, from https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.US.P.A.A?format=csv&lastNObservations=13 (fallback: the same bulk zip). Calm 4 (≈ median) → crisis 15 (between the 90th percentile and the 1986 and 2007 readings), weight 1.5. Today −9.1 → 0, the same as the gap, so there is no score jump. COVID-type denominator swings are a known false-positive mode; the routine's "re-check if moved >10" step should catch them.
- If the owner wants to keep the Basel-anchored gap for its regulatory familiarity, keep it at 1.0 and add credit growth at 1.0. Do not run both at full weight, because they are highly collinear in booms.
- Both read 0 today. The calm reading is right on the evidence: the Fed and BIS sector data show no private credit boom.

### Gaps
- I did not backtest the 3-year-change thresholds against a crisis list. Calm 4 → crisis 15 is my calibration from the US distribution, not a published threshold.

## Q3. Is CAPE a crisis predictor or only a return predictor?

### Takeaway
I found no evidence that the valuation *level* predicts banking crises. The evidence is about *price growth combined with credit* (Greenwood's business R-zone; JST's leveraged bubbles). CAPE at 38.3 scores 78 today and is the second-largest fragility contributor. That overstates crisis risk relative to the credit evidence.

### Cited Findings
- Shiller CAPE (ie_data.xls, fetched 2026-12-16): Dec 2026 38.33. Peaks: Dec 1999 44.20, Sep 1929 32.56, Nov 2021 38.58, Jun 2026 40.35. Pre-GFC: May 2007 27.55, Oct 2007 27.32. Median since 1871: 16.6. Median since 1990: 26.4. Months at ≥35: 4.2%.
- With calm 17 → crisis 44.2, CAPE would have scored about 38 just before the GFC (the canonical banking crisis) and 100 in 2000 (no systemic banking crisis). Today it scores 78.4. (Computed.)
- JST: "credit-fueled" bubbles are the dangerous ones, and credit-financed housing especially. — [EconPapers JME 2015](https://econpapers.repec.org/RePEc:eee:moneco:v:76:y:2015:i:s:p:s1-s20)
- Greenwood et al.: equity matters as stock *returns* in the top third *together with* business credit growth in the top 20% (business R-zone, 45%). — [HBS WK](https://www.library.hbs.edu/working-knowledge/financial-meltdowns-are-more-predictable-than-we-thought)
- The Fed still treats asset valuations as one of four vulnerability categories. Nov 2026: equity valuations "remained high" (P/E well above median, low equity risk premium, AI enthusiasm). "Asset valuation pressures continued to be elevated." — [Fed FSR Nov 2026 overview](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-overview.htm)

### Inferences
- CAPE says "how far there is to fall", which is the group's stated purpose. That justifies a slot but not weight parity with the DSR. Recommendation: weight 0.5. Better, gate it: score CAPE fully only when US non-financial corporate credit-to-GDP 3-year change > 0 (BIS `WS_TC Q.US.N.A.M.770.A`, keyless), otherwise halve it. Today NFC credit is −4.2 pp over 3 years, so the business R-zone is off.
- Levels 17 → 44.2 are defensible (long-run median → all-time peak). Using the post-1990 median (26.4) as calm would also be defensible and would score today at 67.

### Gaps
- I did not find a paper that tests CAPE (level) directly as a banking-crisis predictor. The verdict rests on the absence of such evidence plus the credit-interaction literature.

## Q4. China: which keyless series best captures crisis risk? Is stuck-at-100 acceptable?

### Takeaway
No China series has a crisis anchor (no systemic crisis in the sample). The DSR is the most defensible series, but its full-sample mean (15.0) sits far below a structurally rising series. "Record" is therefore permanent, and a reading stuck at 100 carries no information. BIS's own 2017 red flag for China (gap and DSR) was not followed by a crisis within 3 years.

### Cited Findings
- China private DSR (BIS): 1999 start ≈ 11.2, min 9.9, 2008-Q4 10.9, 2012-Q4 15.8, 2016-Q1 18.3, 2019-Q4 16.8, 2022-Q4 17.4, 2024 18.4–18.5, 2025 18.8, 2026-Q1 19.1 (max), 2026-Q2 19.0. Full-sample mean 15.01. (Computed from the BIS API.)
- China private credit-to-GDP 202.1% (2026-Q2, max 204.0). Credit gap −7.68 (peak +25.4 in 2016-Q1). 3-year change +8.7 pp, against a 1985–2026 median of +9.2, 90th percentile +27.7 and max +37.3 (2015-Q4). One-year change +0.4. (Computed.)
- In June 2017 BIS flagged China red on both the credit gap and the total DSR. — [BIS QR March 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm). No systemic crisis followed by mid-2020. That is a false positive at the site's horizon; the "no crisis" part is my observation, not a cited classification.
- The BIS DSR thresholds are deviations from each country's long-run average (household DSR +1.4 pp). — [BIS QR March 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm)

### Inferences
- A permanent 100 is not acceptable. It contributes a constant 75 weighted points (13 points of the fragility mean) that can never fall unless the DSR drops 4 pp. The gauge then reads "China is in crisis-mode fragility" every day, without evidence for that calibration.
- Preferred fix: keep the DSR, weight 0.5, levels relative to the recent regime: calm 17.8 (≈ 2016–2025 average) → crisis 20.8 (+3 pp, the US GFC peak-over-mean distance). Today that scores about 40. It still says "elevated and rising" and keeps room to move. Alternative: China 3-year credit-to-GDP change from the same BIS feed, calm 9 → crisis 28, which scores 0 today. That captures a new credit surge, but a credit gap or credit-growth measure for a credit-saturated, state-run system arguably misses stock-type risk.
- Keep `eli5` free of "record high", since the routine updates values.

### Gaps
- I did not research China-specific crisis literature (IMF Article IV, local-government debt, property developers). Those risks are largely outside the BIS private DSR. Government and LGFV debt is not in "private non-financial".

## Q5. US DSR and real house prices: are the calm and crisis levels defensible?

### Takeaway
US DSR: yes. US real house price growth: the levels are fine, but a single-year growth rate without a credit condition false-alarms.

### Cited Findings
- US private DSR (BIS): mean 15.62 since 1999, max 18.5 (2007-Q3 to 2007-Q4), 2000-Q4 17.6, 2019-Q4 14.8, 2026-Q2 14.2 (series min 13.8). Household DSR 8.1 (mean 9.07, max 11.6 in 2007-Q2). Non-financial corporate DSR 38.6 (mean 41.14). (Computed.)
- Calm 15.6 = the mean, matching the BIS deviation-from-average method. Crisis 18.5 = mean +2.9 pp, versus the BIS household-DSR threshold of +1.4 pp. — [BIS QR March 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm)
- US real house prices y/y (FRED QUSR628BIS): 2005-Q2 peak +12.8, 2004-Q1 +10.3, 2021-Q3 +10.8, 2022-Q1 +9.3, 2026-Q2 −2.6 (154.21 against 158.34). ≥10% in 11 of 222 quarters. (Computed.)
- Fed Nov 2026: home price growth slow, prices high relative to rents, homeowners have substantial equity. — [Fed FSR Nov 2026 overview](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-overview.htm)
- The property gap is uninformative in the year before crises. — [BIS QR March 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm). House booms are dangerous with credit booms. — [RSW 2021](https://econpapers.repec.org/RePEc:wly:jmoncb:v:53:y:2021:i:1:p:5-39); [JST 2015](https://econpapers.repec.org/RePEc:eee:moneco:v:76:y:2015:i:s:p:s1-s20)

### Inferences
- DSR: KEEP. Crisis 18.0 (≈ mean +2.4) would put the 2000 reading (17.6) at about 83, a defensible tweak but not needed.
- House prices: 2021 scored 100 while household credit-to-GDP was falling. That is exactly the "unleveraged" boom the literature says is benign. Fix: multiply the house-price score by 1 if the US household credit-to-GDP 3-year change (BIS `WS_TC Q.US.H.A.M.770.A`) is > 0, else by 0.5. Or simply cut the weight to 0.75. Today it scores 0 either way.
- The house-price level relative to rents or income (the Fed flags "high relative to rents") is arguably the more relevant fragility read now, but no keyless feed was checked in this audit.

### Gaps
- I did not compute 3-year real house-price growth or test gating rules historically.

## Q6. What is missing from fragility (flag only)?

### Takeaway
The biggest omission, per the Fed's own framework, is financial-sector and nonbank leverage. Hedge-fund leverage is at a record and life-insurer leverage is historically high. Also missing: the loan-to-deposit ratio from RSW, the household and corporate split, and government debt.

### Cited Findings
- Fed Nov 2026: hedge fund leverage at the highest since data began in 2013. Large life insurers' leverage at "historically high levels". "Vulnerabilities associated with financial leverage remained notable". Nontraded BDCs are limiting redemptions with negative net flows. Bank fair-value losses are sizable. — [Fed FSR Nov 2026 overview](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-overview.htm)
- A rising loan-to-deposit ratio separates bad credit booms from good ones. — [RSW 2021](https://econpapers.repec.org/RePEc:wly:jmoncb:v:53:y:2021:i:1:p:5-39)
- The household DSR has the lowest noise-to-signal ratio of the BIS indicators. — [BIS QR March 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm). The BIS publishes a keyless US household DSR (`WS_DSR Q.US.H`, 8.1 today, calm).
- The Greenwood R-zones are sector-specific (business credit plus stocks; household credit plus houses). — [HBS WK](https://www.library.hbs.edu/working-knowledge/financial-meltdowns-are-more-predictable-than-we-thought)

### Inferences
- Candidates for the missing-indicators researcher: a nonbank or hedge-fund leverage proxy (OFR hedge fund monitor?), the bank loan-to-deposit ratio (FRED H.8 loans/deposits, keyless), sectoral 3-year credit growth (BIS WS_TC, keyless), and US public debt-to-GDP (relevant to sovereign-bank links, weak in the banking-crisis literature I opened).
- Structural note: today the fragility group is driven by the two least evidence-backed slots (China DSR 100, CAPE 78). The literature-core US credit measures read 0. With the proposed changes (China ≈ 40 at 0.5, CAPE 78 at 0.5, credit growth 0 at 1.5, DSR 0 at 1.25, house prices 0 at 1.0), fragility ≈ (20 + 39.2) / 4.75 ≈ 12.5, against ≈ 26.7 now.

### Gaps
- I found no keyless daily or quarterly feed for private-credit or hedge-fund leverage in this audit (not searched in depth; that belongs to the other researcher).
