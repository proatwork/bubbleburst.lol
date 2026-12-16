# Non-US coverage audit: literature

Research date: 2026-12-17. Every source below was fetched and read during this session unless the Gaps section says it was not.

Tags:
- [published test]: a paper or agency tested the claim statistically.
- [official narrative]: an agency or the authors state it without a test.
- [judgment]: my inference.

Caveat that applies to the whole file: several papers were read as working-paper or conference drafts, not as the final journal versions. Table numbers and point estimates can differ slightly from the published articles. Each section names the version I read.

---

## Q1. Greenwood, Hanson, Shleifer & Sørensen, "Predictable Financial Crises" (JF 2022)

Version read: HBS Working Paper 20-130, dated March 2021, from Harvard DASH (an open-access copy of the JF article): [DASH PDF](https://dash.harvard.edu/server/api/core/bitstreams/42e2beac-33be-4900-9360-60acc202f180/content).

**Takeaway.**
- "Rapid credit growth" means the 3-year change in credit-to-GDP is in the top quintile of the pooled full-sample panel. "Rapid asset price growth" means the 3-year log change in the real price is in the top tercile. The "R-zone" is both at once, within the same sector.
- In the R-zone, the probability of a crisis within 3 years is about 45% (business sector) or 37% (household sector), against about 7% in normal times.
- The paper does test a global breadth measure: the share of countries in the R-zone. It predicts a country's own crisis strongly, over and above the country's own R-zone status.

**Cited findings**
- [published test] Variables ([DASH PDF](https://dash.harvard.edu/server/api/core/bitstreams/42e2beac-33be-4900-9360-60acc202f180/content), §2.3, pp. 9–11, eqs. 2a–2c):
  - Business sector: Δ3(business debt/GDP) and Δ3 log real equity index.
  - Household sector: Δ3(household debt/GDP) and Δ3 log real house price index.
  - High-Debt-Growth = 1 above the 80th percentile. High-Price-Growth = 1 above the 66.7th percentile. R-zone = the product of the two.
  - Cutoffs are pooled across all 42 countries over 1950–2016 and are the same for every country.
- [published test] Numeric cutoffs (Table 1, p. 39):

  | Variable | Cutoff |
  |---|---|
  | Δ3 business debt/GDP, Q80 | 8.99 pp |
  | Δ3 household debt/GDP, Q80 | 7.60 pp |
  | Δ3 log real equity, Q66.7 | 26.56% |
  | Δ3 log real house prices, Q66.7 | 12.67% |

- [published test] With pre-2000 cutoffs, the business-debt Q80 is 6.7 pp instead of 9.0 pp, and the equity Q66.7 is 22.7% instead of 26.6% (p. 18). These cutoffs are in-sample and depend on the sample period.
- [published test] Conditional crisis probabilities (Table 3, discussed on pp. 10–11):
  - Business sector, top tercile × top quintile: 13.3% within 1 year, 45.3% within 3 years.
  - The 3-year difference from the median bin is 37.4 pp (p = 0.006).
  - Household sector: 14.0% within 1 year, 36.8% within 3 years.
  - The unconditional 1-year probability is 4.1%.
- [published test] The abstract summarises this as about 40% within 3 years in the R-zone, against roughly 7% when neither credit nor prices are elevated.
- [published test] 64% of crises were preceded by a household or business R-zone event within the prior 3 years (p. 3).
- [published test] Crisis dating follows Baron, Verner & Xiong (BVX). The unconditional annual onset probability is 4.0% under BVX, 2.6% under JST and 3.6% under Reinhart-Rogoff (p. 6). Results are similar under JST and RR dating, without developing countries, and with sample ending before 2008 (p. 3).
- [published test] Global test, §3.3 and Table 7 (pp. 20–21, 47):
  - "Global R-zone" is the fraction of sample countries in the R-zone in year t.
  - Crisis within 3 years, business sector, column 3.1: Local R-zone coefficient = 18.3% (t = 2.4); Global R-zone coefficient = 116% (t = 4.7).
  - Household sector, column 3.2: Local = 14.3%; Global = 76.6% (t = 4.9).
  - Both sectors together, column 3.3: within-R² = 19.2%, against about 7–8% for local-only models.
  - Worked example from the text: Denmark in 2007, in the R-zone while 32.5% of countries were too, had 18.3 + 0.325 × 116 ≈ 56 pp higher crisis likelihood.
- [published test] The Global R-zone results are almost unchanged with a leave-one-out version (other countries only) and are similar with GDP weights (footnote 20, Internet Appendix Tables A8–A9).
- [official narrative] Germany was not in the R-zone in 2007, yet its predicted 3-year crisis probability was 37% because of global R-zone breadth. It had a crisis in 2008. US predicted probability rose from 31% (2002) to 51% (2006) (p. 3).
- [official narrative] The Global business R-zone surged in 1983–89, 1997–99 and 2004–07. The Global household R-zone surged in 1984–89 and 1999–2007 (p. 20, Figure 3).
- [official narrative] Data sources: credit from the IMF Global Debt Database (keyless), plus JST and BIS. Equity mainly from Global Financial Data (licensed). House prices from the BIS property price database (p. 7, Table 1 note).
- [judgment] The breadth variable is directly implementable from keyless data: BIS total credit plus BIS property prices give the household R-zone per country, and averaging across countries gives breadth. The equity leg needs a non-licensed equity source.

**Gaps**
- The NBER PDF (w27396) and Shleifer's author copies returned HTTP 403, so I did not open the typeset JF version. Table numbering in the JF article may differ from WP 20-130.
- I did not open the Internet Appendix (Tables A8 and A9). The leave-one-out claim comes from footnote 20 only.
- The paper does not test crisis-to-crisis contagion directly. Global R-zone measures booms in other countries, not crises in other countries.

---

## Q2. Aldasoro, Borio & Drehmann, "Early warning indicators of banking crises: expanding the family" (BIS QR, March 2018)

Sources read: [BIS PDF](https://www.bis.org/publications/early-warning-indicators-banking-crises-expanding-family_0.pdf); landing page [r_qt1803e.htm](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm).

**Takeaway.**
- Thresholds that catch at least two thirds of crises within a 3-year window with the lowest noise-to-signal ratio (NTS):

  | Indicator | Threshold |
  |---|---|
  | Credit-to-GDP gap | 9 pp |
  | Total DSR deviation | 1.8 pp |
  | Household DSR deviation | 1.4 pp |
  | Cross-border claims, 3-year growth of claims/GDP | 34 |
  | Property price gap | 11 |

- The household DSR has the lowest NTS. A corporate DSR was not tested.
- The paper has no breadth or cross-country aggregate. Its Table 4 is a per-country dashboard.

**Cited findings**
- [published test] Indicator definitions (pp. 31–32, Graph 1 and Graph 2 notes):
  - Credit-to-GDP gap: deviation from a one-sided HP trend.
  - DSR: deviation from a country-specific 20-year rolling average, not from the full-sample country mean.
  - Property price gap: real property prices relative to a one-sided HP trend.
  - Cross-border claims: 12-quarter growth rate of the cross-border claims/GDP ratio.
  - Foreign-currency debt: 12-quarter growth rate of the FX debt/GDP ratio.
- [published test] Sample (p. 32): up to 42 jurisdictions, 1980Q1–2017Q2. Credit-gap coverage includes 30 crises. The common sample has 19 crises, 12 of them from the Great Financial Crisis (GFC) (p. 36).
- [published test] AUCs (Table 1, p. 37):

  | Indicator | Q1 AUC | Q12 AUC | Notes |
  |---|---|---|---|
  | Credit-to-GDP gap | 0.80 | 0.77 | — |
  | Total DSR | 0.84 | 0.69 | — |
  | Household DSR | 0.82 | 0.67 | — |
  | Household credit gap | 0.60 | 0.76 | — |
  | Cross-border claims | 0.75 | 0.58 | — |
  | FX debt | 0.73 | 0.45 | — |
  | Property price gap | 0.43 | 0.68 | Peaks at 0.72 around Q8 |

  Q1 and Q12 are the forecast horizons in quarters.
- [published test] Standalone thresholds, at least 66% of crises predicted (Table 2, p. 38):

  | Indicator | Threshold | Predicted | NTS | Crises in sample |
  |---|---|---|---|---|
  | Household DSR | 1.4 | 68.4% | 18.7% | 19 |
  | Total DSR | 1.8 | 67.9% | 22.4% | 28 |
  | Credit gap | 9.0 | 80.0% | 25.7% | 30 |
  | Cross-border claims | 34.0 | 72.4% | 27.3% | 29 |

  The thresholds are identical in the common sample.
- [published test] Combined with a property price gap above 11 in the prior 12 quarters (Table 3, p. 39), the debt thresholds fall:

  | Indicator | Threshold | NTS |
  |---|---|---|
  | Household DSR | 0.5 | 12.1% |
  | Total DSR | 0.4 | 11.8% |
  | Credit gap | 4.0 | 20.9% |
  | Cross-border claims | 19.0 | 19.0% |

- [published test] Amber bands, which capture about 90% of crises (Table 4 legend, p. 41):

  | Indicator | Amber band |
  |---|---|
  | Credit gap | 4 to 9 |
  | Total DSR | 0.1 to 1.8 |
  | Household DSR | 0.6 to 1.4 |
  | Cross-border claims | 18 to 34 |

- [published test] The household DSR "performs even slightly better than the aggregate credit gap" in the pre-crisis year. It exceeded 1.4 in 4 of the 6 pre-2000 crises (pp. 37–38).
- [official narrative] Household vs corporate: only the household DSR and the total (private non-financial) DSR were evaluated. The words "corporate" and "non-financial corporations" do not appear as a tested indicator anywhere in the article.
- [official narrative] The credit-to-GDP gap often signals 5–7 years ahead. Under the 3-year criterion these early signals count as false alarms, which inflates its NTS (p. 38).
- [official narrative] Breadth: Table 4 is a per-country snapshot as of June 2017, with Central and Eastern Europe shown as a simple average of CZ, HU and PL. No cross-country aggregate or breadth indicator was tested.
- [judgment] Units: the Table 2 note says thresholds are "in percentage points". For cross-border claims the variable is a growth rate, so 34 most plausibly means 34% growth in claims/GDP over 3 years. The units are ambiguous as printed.

**Gaps**
- I did not open the Online Appendix (Tables A2–A6 with the broader threshold sets). My attempt fetched an HTML page, not the PDF.

---

## Q3. Drehmann & Juselius: DSR thresholds and lead times

Sources read: [BIS QR Sept 2012 PDF](https://www.bis.org/publications/do-debt-service-costs-affect-macroeconomic-and-financial-stability_0.pdf); [BIS WP 421 (2013), the working version of the IJF 2014 paper](https://www.bis.org/publications/working-paper-421-evaluating-early-warning-indicators-banking-crises-satisfying-policy-requirements.pdf).

**Takeaway.**
- The DSR is a short-horizon indicator. With the DSR measured as a deviation from a 15-year rolling average, a reading above 6 pp catches 68% of crises with NTS 5% over 3 years. Nearly all of its power is in the final 1–2 years before a crisis.
- The credit-to-GDP gap works over 1–5 years. In the IJF paper, DSR AUCs are about 0.94 at 1–4 quarters ahead and fall to about 0.62 at 20 quarters ahead.

**Cited findings**
- [published test] QR 2012 setup (pp. 26–28):
  - Sample: DSRs for 27 countries from the early 1980s.
  - The DSR is demeaned by a 15-year rolling average.
  - A signal is correct if a crisis follows within 3 years. The chosen threshold minimises NTS subject to predicting at least two thirds of crises.
- [published test] QR 2012 thresholds over the full 3-year window (Table 2, p. 30):

  | Indicator | Threshold | Predicted | NTS |
  |---|---|---|---|
  | DSR | 2.5 pp | 84% | 27% |
  | DSR | 4 pp | 80% | 13% |
  | DSR | 5 pp | 80% | 8% |
  | DSR | 6 pp | 68% | 5% |
  | Credit gap | 14 | 72% | 17% |

- [published test] QR 2012 lead-time breakdown (Table 2):
  - DSR in year 1 alone: the same as the full window (6 pp → 68%/5%).
  - DSR in year 2: minimum NTS rises to 15%.
  - DSR in year 3: minimum NTS rises to 33%.
  - The credit gap stays at NTS 20–30% in each year.
- [published test] Source inconsistency in QR 2012: the text (p. 31) says a year-3 credit gap above 12 pp predicts 72% with NTS 26%. Table 2 has no 12 row; its 9.5 row shows 72/26. Use the table.
- [official narrative] Conclusion, p. 30: "a rapid rise in the DSR above 6%" relative to the 15-year average strongly suggests an imminent crisis.
- [official narrative] In levels, a DSR "above 20–25%" signals risk, but levels vary by country, which is why the series is demeaned (p. 26).
- [published test] WP 421 / IJF 2014 sample: 26 countries, 1980–2012Q2. Laeven-Valencia (LV) 2012 crisis dates, excluding 3 crises driven by cross-border exposures. Balanced sample of about 2,500 quarters and 19 crises (§3.2).
- [published test] WP 421 / IJF 2014 AUCs (Annex Table A2 and §4):
  - DSR: about 0.94 at quarters −1 to −4, 0.82–0.91 at quarters −6 to −10, falling to 0.62 at −20.
  - Credit-to-GDP gap: 0.83–0.85 across years 1–4 before the crisis, falling to about 0.80 at −16 to −20.
- [published test] WP 421 reports no level threshold for the DSR. It ranks indicators by AUC only.

**Gaps**
- I read WP 421, not the typeset IJF article. The IJF table numbering may differ.
- The DSR deviation window differs between papers: 15-year rolling in DJ 2012 and 2014, 20-year rolling in ABD 2018. Neither uses a full-sample country mean.
- [judgment] BIS publishes DSR levels, so the gauge would have to compute the rolling-mean deviation itself. That needs at least 15–20 years of history per country.

---

## Q4. Global (cross-country) credit booms as a predictor of domestic crises

Sources read:
- [JST 2011, final draft, IMF Econ Review](https://www.jfki.fu-berlin.de/faculty/economics/Ehemalige_Mitarbeiter_innen/schularick/IMF_paper_Financial_Crises__Credit_Booms_and_External_Imbalances.pdf)
- [Cesa-Bianchi, Eguren Martin & Thwaites, BoE SWP 644 (2017), the working version of JIE 2019](https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2017/foreign-booms-domestic-busts-the-global-dimension-of-banking-crises.pdf)
- [Bluwstein et al., BoE SWP 848 (2020)](https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2020/credit-growth-the-yield-curve-and-financial-crisis-prediction-evidence-from-a-machine-learning.pdf)
- GHSS Table 7 (see Q1)

**Takeaway.**
- Yes. Three independent published tests find that rest-of-world or global credit growth predicts a country's own banking crisis, over and above that country's own credit: CMT 2017/2019, BoE SWP 848, and GHSS Table 7. In CMT and BoE 848 the global effect is larger than the domestic one.
- CMT also finds that US credit growth itself is not significant. US-centred price signals (VIX, US corporate spreads, US short rates, US broker-dealer leverage) predict non-US crises about as well as foreign credit does.

**Cited findings**
- [published test] CMT setup (pp. 12–13, eq. 3, Table 1, p. 14):
  - Sample: 38 advanced and emerging economies, 1970–2011, 34 crises, LV and BIS dating.
  - Foreign credit ΔCred* = the PPP-GDP-weighted average of real credit growth in the other N−1 countries (leave-one-out).
  - Model: 5 lags each of domestic and foreign credit.
- [published test] CMT Table 1 results:

  | Variable | OLS with country FE | Logit with country FE |
  |---|---|---|
  | Sum of foreign credit lags | 1.42, p = 0.006 | 49.71, p = 0.001 |
  | Sum of domestic credit lags | 0.27, p = 0.014 | 10.66, p = 0.008 |

  AUROC is 0.80–0.84.
- [published test] CMT magnitudes (p. 13): a 1-SD rise in 5-year-average foreign credit growth raises crisis probability by about 2.2 pp, against about 1.6 pp for domestic credit. The base rate is about 3%.
- [published test] CMT on the long JST sample, 1870–2008 (Table 5, p. 28): foreign credit is not significant overall. It is highly significant once Bretton Woods (1945–71, low capital mobility) is interacted out. A 1-SD rise moves crisis probability by 4.1 pp (foreign) against 2.9 pp (domestic), with a base rate of about 4.2%.
- [published test] CMT, advanced vs emerging (Table 6, p. 29): the effect holds for advanced economies, more strongly for financially open ones. It is not significant for emerging markets.
- [published test] CMT, US variables (Table 4 and text, pp. 23–25):
  - US corporate spreads, VIX, US real short rates and US broker-dealer leverage are each significant.
  - US credit growth (correlation 0.65 with global credit) "was not statistically significant".
  - Single-global-variable models have AUROCs that are statistically indistinguishable.
- [official narrative] CMT's reading of the US result: the US variables are "signals for global rather than US-based risk" (p. 25). This is the authors' interpretation, not a test.
- [published test] CMT, contagion (p. 24, Appendix Table B.4): a GDP-weighted foreign-crisis dummy is significant, and foreign credit stays significant alongside it. So the effect goes beyond direct crisis contagion.
- [published test] BoE SWP 848 setup (Table I, p. 11): 17 countries, 1870–2016, JST data. "Global credit" = the mean across all other countries of the 2-year change in credit/GDP. The global yield curve slope is built the same way.
- [published test] BoE SWP 848 logit, standardised coefficients (Table II, p. 13):

  | Variable | Coefficient |
  |---|---|
  | Global credit | 0.668*** |
  | Domestic credit | 0.426*** |
  | Global slope | −0.613*** |
  | Domestic slope | −0.581*** |

- [published test] BoE SWP 848 Shapley analysis (p. 32): the global slope and global credit are "consistently ranked as the top two" predictors across 5 ML models.
- [published test] BoE SWP 848 non-linearity (p. 3): crisis probability rises sharply only at high global credit growth.
- [official narrative] BoE SWP 848: global credit mainly drove the prediction of 2007–08 and mattered less for other crises (p. 2).
- [published test] JST 2011 does not test global credit. It tests crisis synchronisation (Table 5, p. 10):
  - Wiring-ratio AUC: 0.75 concurrent, 0.56 at a 1-year lag (significant).
  - Authors' reading: "relatively weak evidence" that last year's foreign crises predict this year's (p. 11).
  - 31 of 71 crises hit only one country.
  - Global crises: 1873, 1890, 1907, 1930/31 and 2007/08 (pp. 2, 11).
- [official narrative] JST 2011: credit and money growth are elevated before both national and global crises, and global crises came with depressed natural rates (p. 3).
- [judgment] For the gauge, the strongest evidence-backed non-US additions are:
  1. A cross-country average of credit growth or credit-gap readings (CMT, BoE 848, GHSS).
  2. The breadth of countries in a credit/price boom (GHSS Global R-zone).
  3. The global yield curve slope (BoE 848).

  US credit growth alone is a weak proxy for global credit (CMT).

**Gaps**
- Not opened: Miranda-Agrippino & Rey (global financial cycle), JST "Sovereigns versus banks", JST "When credit bites back", ECB WP 2614 (the later version of BoE 848), and the JIE 2019 typeset version of CMT. I make no claims about their content.
- I did not open CMT Appendix Table B.4. The contagion result above comes from the p. 24 text.

---

## Q5. Laeven & Valencia, "Systemic Banking Crises Revisited" (IMF WP/18/206)

Source read: [IMF WP/18/206 PDF](https://www.imf.org/-/media/files/publications/wp/2018/wp18206.pdf). WebFetch saved the PDF locally and I extracted the text.

**Takeaway.**
- The database has 151 systemic banking crises in 1970–2017, plus 236 currency and 74 sovereign crises.
- From Appendix Table 1, starts cluster in:
  - 1980–83: 19
  - 1987–88: 13
  - 1990–95: 55
  - 1997–98: 15
  - 2007–08: 24
- Only one of the five waves LV names (the GFC) started in the US. Even that one is dated Sep-07 for the UK and Dec-07 for the US. The only other US entry, 1988, is marked borderline.

**Cited findings**
- [official narrative] Counts (abstract and pp. 4, 9): 151 banking crises, 236 currency crises and 74 sovereign crises. 4 banking crises began after 2011: Cyprus 2011, Guinea-Bissau 2014, Moldova 2014 and Ukraine 2014.
- [official narrative] LV on waves (p. 9): "systemic banking crises are rarely single-country events". LV names five waves:
  1. Early-1980s Latin America
  2. Post-Soviet breakup
  3. Tequila
  4. Asian
  5. Global financial crisis

  LV also notes high-income episodes: the US savings and loan crisis, the Nordic early-1990s crises and Japan in the late 1990s (pp. 9–10). LV does not test origin or spread.
- [official narrative] (LV data, my tally) My count from Appendix Table 1 (pp. 31–34): transcribing every banking-crisis start year gives 151 crises in 118 countries, which matches the paper's total.
- [official narrative] (LV data, my tally) Starts by decade: 1970s 3, 1980s 40, 1990s 74, 2000s 30, 2010s 4. No starts in 1970–75; only 5 in 1999–2006.
- [official narrative] (LV data, my tally) Peak years: 2008 (22), 1995 (13), 1994 (11), 1991 (10), 1983 (8), 1992 (8), 1998 (8).

Clusters and where they started (start years from LV Table 1; month dates from LV Table 3; origin attribution is my judgment):

| Cluster | LV starts | First LV start (country, date) | Origin US? | Spread internationally? |
|---|---|---|---|---|
| Early-80s LatAm/EM debt | 1980–83: 19 (Argentina Mar-80, Chile Nov-81, Mexico 1981, Uruguay 1981, Colombia/Ecuador/Turkey 1982, Peru/Philippines/Thailand/Israel 1983 …) | Argentina, Mar-1980 | No [judgment]. A US rate-shock trigger is plausible, but LV does not attribute one. | Yes: 19 starts across LatAm, Africa and Asia |
| US S&L | US 1988, marked borderline (footnote 8/) | US 1988 | Yes | No other high-income crises in 1988 [judgment] |
| Nordic | Finland Sep-91, Norway Oct-91, Sweden Sep-91 | Nordic, 1991 | No | Regional only |
| Transition economies | 1991–96, many (Georgia, Hungary 1991; Estonia, Poland, Slovenia 1992; Baltics 1995 …) | Former Soviet bloc | No | Region-wide, common cause rather than contagion [judgment] |
| Tequila | Mexico Dec-94; Venezuela, Brazil, Bolivia 1994; Argentina, Paraguay 1995 | Mexico | No | Yes, in LatAm |
| Asia/Russia | Thailand Jul-97, Malaysia Jul-97, Philippines Jul-97, Korea Aug-97, Indonesia Nov-97, Japan Nov-97, Vietnam 1997; Russia Aug-98, Ukraine, Colombia, Ecuador, China, Romania 1998 | Thailand | No | Yes: 15 starts in 1997–98 |
| GFC | UK Sep-07, US Dec-07; 22 starts in 2008, mostly Europe | UK/US | Yes, US jointly with UK | Yes: 24 starts in 2007–08 |
| Euro 2011 | Only Cyprus 2011. GR, IE, PT, ES and IT are dated 2008. | — | — | Not a separate wave in LV |

- [judgment] Of the 6 multi-country waves since 1970 (early-80s, transition, Nordic, Tequila, Asia/Russia, GFC), 5 began outside the US. With LV's five named waves, the count is 4 of 5. The US is the origin only of the GFC, shared with the UK, and of the borderline 1988 S&L episode, which did not spread.
- [judgment] Starting outside the US is not the same as having no US trigger. CMT (Q4) find that US financial-condition variables predict crises elsewhere [published test].
- [official narrative] The count of waves depends on the chronology:
  - LV dates euro-periphery crises to 2008.
  - BVX treat 2011 Eurozone crises as separate, newly identified episodes (BVX p. 35).
  - JST merge 2008 and 2010–11 for European countries (GHSS p. 7).
- [official narrative] Before 2008, banking crises were "predominantly" a low- and middle-income phenomenon (LV p. 10).

**Gaps**
- I could not download the accompanying xlsx data file. The IMF site returned 403 to scripted requests, and the session's auto mode blocked a retry with browser headers, so I did not pursue it further. The count above comes from the PDF Appendix Table 1 and matches 151.
- Borderline flags come from the Table 2 footnote "8/ Borderline cases" (Argentina 1995, Brazil 1990, Czech Republic 1996, France, Hungary, Kazakhstan, Russia, Sweden and Switzerland 2008, US 1988). Table 1 flags are not readable in the text extraction.
- LV offers no statistical test of cross-border spread. The "spread" column above is inferred from the timing of start dates.

---

## Q6. Baron, Verner & Xiong, "Banking Crises Without Panics" (QJE 2021)

Version read: NBER conference draft, March 2020: [PDF](https://conference.nber.org/conf_papers/f138414/f138414.pdf).

**Takeaway.**
- The threshold is a 30% bank-equity decline: annual for the crash regressions, cumulative from peak for crisis dating.
- 57% of narrative crises have a 30% crash in the same or an adjacent year.
- Among crises with panics, a 30% crash came first in 74% (69 of 93), on average 7.5 months before the panic.
- The data covers 46 countries, 1870–2016. Bank indices for 1980–2016 come mainly from Datastream, and pre-made indices from Global Financial Data. Both are licensed.

**Cited findings**
- [published test] "Bank equity crash" = an annual bank equity decline of more than 30%. There are 263 such country-years in the full sample (p. 3, p. 15).
- [published test] The BVX crisis list dates each start to the year bank equity first falls 30% from its prior peak, combined with narrative evidence of widespread bank failures or a panic (p. 35). The list has 27 newly identified crises, including the 2011 Eurozone episodes.
- [published test] 57% of crises in existing narrative chronologies involve a 30% bank-equity crash in the crisis year or adjacent years (p. 21). This measures coincidence, not lead.
- [published test] Lead over panics (Table 4, pp. 30–31):
  - The 30% crash strictly precedes the panic in 74% of panic crises (69 of 93). Panic comes first in 20% (19 of 93).
  - The mean lag is 7.5 months.
  - Bank equity is down 36% on average before the panic month (p. 3).
- [published test] A non-panic 30% crash predicts bank credit-to-GDP 3.4% lower and real GDP 2.9% lower after 3 years (p. 3).
- [official narrative] Data sources (pp. 11–13):
  - Pre-made indices from Global Financial Data and Datastream.
  - Bank indices for 1980–2016 mainly from Datastream, which "covers nearly all 46 countries".
  - Pre-1980 data hand-collected from newspapers.
  - Credit spreads mainly from GFD.
- [judgment] Non-US bank indices are used throughout (46 countries). Datastream and GFD are licensed, so the gauge cannot replicate the inputs keylessly. Keyless substitutes, such as STOXX bank index levels where a free feed exists, would need their own validation.
- [official narrative] From GHSS footnote 3, on the overlap in GHSS's subsample: 41 of 47 widespread-failure episodes and 34 of 39 panics saw a bank-stock drop of more than 30%.

**Gaps**
- I read the 2020 conference draft, not the QJE typeset version. The numbers (57%, 74%, 7.5 months) may differ slightly in the final version.
- I did not check whether BVX publish their bank-equity index series keylessly, for example as a replication package.

---

## Q7. Mian, Sufi & Verner, "Household Debt and Business Cycles Worldwide" (QJE 2017)

Version read: NBER conference draft, June 2016: [PDF](https://conference.nber.org/conf_papers/f88558/f88558.pdf).

**Takeaway.**
- The global household-debt cycle predicts global GDP growth: a 1-SD rise (2.0 pp of GDP over 3 years) predicts 2.2% lower world growth over the next 3 years.
- Leave-one-out global household debt also predicts each country's own growth, alongside the country's own debt.
- The outcome tested is GDP growth, not crises.

**Cited findings**
- [published test] Sample and baseline (abstract): 30 countries, 1960–2012. A rise in household debt/GDP over t−4 to t−1 predicts lower GDP growth from t to t+3.
- [published test] Global time series (Table 12, p. 51), dependent variable = global average 3-year-ahead GDP growth:
  - Global Δ3 household debt/GDP: −1.094 (SE 0.300), R² 0.295, 46 years of observations.
  - Global firm debt: −0.103, not significant.
  - Pre-2000 only: −1.095, almost identical.
- [published test] The global coefficient is about 3 times the country-level one, which the authors read as an import-demand spillover (pp. 32–33).
- [published test] Country panel with leave-one-out global household debt, Global−i (Table 13, column 4, p. 52):
  - Global−i Δ3 household debt/GDP: −0.718 (SE 0.152).
  - Own Δ3 household debt/GDP: −0.216 (SE 0.088).
  - Both matter.
- [published test] Countries whose household debt cycle is more correlated with the global cycle see a sharper slowdown after a domestic rise (Table 13, column 1).
- [official narrative] MSV cite prior work showing that mortgage credit growth predicts financial crises (p. 3), but they do not test crises themselves.
- [judgment] For a crisis gauge, MSV supports a global average of household debt growth as a slow-moving downturn-risk input. The crisis-specific evidence comes from GHSS (household R-zone breadth) and CMT.

**Gaps**
- I read the 2016 draft. The QJE version's table numbering may differ.
- I did not check whether the published version adds a crisis outcome.
