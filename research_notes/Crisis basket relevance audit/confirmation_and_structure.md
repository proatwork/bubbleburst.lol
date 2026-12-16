# Confirmation indicators and gauge structure: relevance audit (2026-12-16)

Scope: the three confirmation indicators in ROUTINE.md section 2a (`sahmRule`, `bankLoanDelinquency`, `loanStandardsTightening`, 0.5 each) and the gauge's group structure (fragility 5.75, trigger 7.5, confirmation 1.5; weighted mean of clamped 0–100 scores). Prior research reviewed: `docs/research/financial-crisis-indicators.md` (sections 4–6).

Verdicts in brief:

| id | verdict | short reason |
|---|---|---|
| `loanStandardsTightening` | **CHANGE: move to trigger, weight 0.5 → 0.75, keep feed and 0→50 levels** | It leads recessions and credit crunches by about 2–4 quarters. In 2022–23 it scored 90–100 before SVB. It is not a lagging series. |
| `sahmRule` | **DROP from the score; show it unscored** | It marks recession starts, not financial crises. It falsely triggered in 2024 and fully triggered on COVID, which was not a financial crisis. |
| `bankLoanDelinquency` | **CHANGE: take it out of the score and show it unscored. If it stays scored, switch to CRE delinquency (`DRCRELEXFACBS`) scored on its 4-quarter change** | The all-loans level is non-stationary: its pre-2007 baseline already scored 30–45. It moves after the crisis starts. CRE moved first in 2007. |
| Structure | **Two scored groups (fragility, trigger), with fragility raised to at least half the weight. Add an unscored "is it happening?" panel. Fill the empty "financial-sector leverage" slot of the Fed framework. Add a breadth count.** | See the structure and aggregation sections below. |

## Do lagging/coincident confirmation series belong in a "is a crisis coming?" score?

### Takeaway
Established early-warning composites score only leading vulnerability measures and test them on pre-crisis windows with crisis periods excluded. Confirmation series cannot help that kind of forecast. Their real job is to show that a crisis is under way, and the basket's trigger stress indices (OFR FSI, CISS, bank drawdown, funding spread) already do that faster. So recession/delinquency confirmation should be shown separately, unscored. The one exception is SLOOS, which leads.

### Cited Findings
- The ECB's d-SRI is built from six leading indicators: the two-year change in bank credit-to-GDP (36%), current account (20%), three-year change in RRE price-to-income (17%), three-year real equity growth (17%), the DSR change (5%) and real total credit growth (5%). No delinquency, unemployment or lending-survey series is in it. — [Lang, Izzo, Fahr & Ruzicka 2019, ECB OP 219](https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op219~7483083881.en.pdf)
- The d-SRI's indicators are chosen and weighted by AUROC on pre-crisis windows of 12–5 and 16–5 quarters before crises. Purely foreign-induced crises are excluded. The "optimal signalling threshold" is set from Type I/II errors in vulnerable versus tranquil periods, and tranquil periods exclude crisis periods and the 12 pre-crisis quarters. — [ECB OP 219](https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op219~7483083881.en.pdf)
- The d-SRI "starts to increase on average around four to five years ahead of systemic financial crises" and "usually reached its peak value between four to eight quarters before the onset". — [ECB OP 219](https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op219~7483083881.en.pdf)
- The Fed's FSR framework separates shocks from vulnerabilities. "Shocks are inherently difficult to predict, while vulnerabilities ... can be monitored as they build up or recede over time. As a result, the framework focuses primarily on assessing vulnerabilities." — [Fed Financial Stability Report, November 2026](https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf)
- The CISS (already in the basket) is described by its authors as "an ex post measure of systemic risk, i.e. risk which has materialised already". It is a real-time stress gauge, which is the "confirmation that it is happening" role. — [Holló, Kremer & Lo Duca 2012, ECB WP 1426](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf)
- The Fed's heat-map vulnerability measure fell in late 2008 and early 2009 because falling asset prices and credit contraction lower the imbalance readings. Its authors say the measure is designed to gauge the build-up of vulnerabilities, not to identify crises. — [Aikman et al., FEDS Note 2015 summary](https://www.federalreserve.gov/econresdata/notes/feds-notes/2015/mapping-heat-in-the-us-financial-system-a-summary-20150805.html)
- Back-test of the current confirmation group (my computation from FRED CSVs `DRTSCILM`, `DRALACBS`, `SAHMREALTIME`, using the basket's calm→crisis levels; observations dated by quarter start). The group mean was 6–8 in H1 2007 and 20 in 2007-Q3, when the August 2007 funding stress began. It was 42 in 2007-Q4, 71 in 2008-Q1 and 97–100 from 2008-Q2. In 2020 it reached 62–68 only from 2020-Q2. It peaked at 45 in 2023-Q4 and 39 in 2024-Q3, with no crisis. — [FRED DRTSCILM](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRTSCILM); [FRED DRALACBS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRALACBS); [FRED SAHMREALTIME](https://fred.stlouisfed.org/graph/fredgraph.csv?id=SAHMREALTIME)

### Inferences
- At weight 1.5/14.75 (about 10%), confirmation can move the headline by at most about 10 points. It only does so once a recession or crunch is visible, so it adds little to "coming?" and a 2024-style false Sahm trigger adds noise.
- The trigger stress indices already handle "the crisis is under way", and at daily frequency. OFR FSI, CISS, bank drawdown and the funding spread react in days. Delinquency is reported about two months after quarter end, and the Sahm rule monthly.
- There is one argument for keeping a scored confirmation layer. Fragility readings fall once a crisis starts, as the Fed heat-map note shows. So something must hold the score up for the "100 = Burst" band. Trigger can do this. Confirmation is not needed for it.
- Recommendation: an unscored "Is it happening?" strip on the page (Sahm, delinquency, optionally initial claims), each with its eli5 and a plain "confirms, does not predict" label.

### Gaps
- I did not test how the full basket's headline would have moved in 2007–08 with and without confirmation. Several trigger feeds (OFR FSI from 2000, Nasdaq bank index) have shorter or licensed history, so I could not rebuild it here.

## SLOOS (`loanStandardsTightening`): leading or confirming? Move to trigger?

### Takeaway
SLOOS leads. Bank tightening starts before recessions, and in three of the last four stress episodes the series crossed 25 net % 2–4 quarters before the acute phase. That includes about 6 months before SVB. It belongs in trigger alongside EBP, which it complements: a survey quantity measure next to a price measure. The 0→50 calibration is reasonable. Its false-alarm record is modest (1998, 2025-Q2 at 18.5).

### Cited Findings
- Shocks to SLOOS lending standards are significantly correlated with later commercial loans and output. "Credit standards strongly dominate loan rates in explaining variation in business loans and output", and standards stay significant after loan-demand proxies. — [Lown & Morgan 2006, JMCB](https://econpapers.repec.org/RePEc:mcb:jmoncb:v:38:y:2006:i:6:p:1575-1597)
- Using bank-level SLOOS answers adjusted for demand factors, "tightening shocks to this credit supply indicator lead to a substantial decline in output and the capacity of businesses and households to borrow from banks, as well as to a widening of credit spreads and an easing of monetary policy." — [Bassett, Chosak, Driscoll & Zakrajšek, FEDS 2012-24 / JME 2014](https://www.federalreserve.gov/pubs/feds/2012/201224/201224abs.html)
- "Tightening of lending standards begins prior to recessions and rises sharply once the recessions hit." Also, "the delinquency rate begins to rise while the economy is still expanding." — [Leukhina, St. Louis Fed On the Economy, 25 Oct 2024](https://www.stlouisfed.org/on-the-economy/2024/oct/how-lending-standards-change-business-cycle)
- Timing (my reading of FRED `DRTSCILM`, survey dates). It crossed 25 in Jul 2000 (33.9), and the recession began Mar 2001. It was 7.5 in Jul 2007, 19.2 in Oct 2007 and 32.1 in Jan 2008, then 55.4 in Apr 2008, ahead of Lehman (Sep 2008). It went from 24.2 in Jul 2022 to 39.1 in Oct 2022 and 44.8 in Jan 2023, before SVB in Mar 2023, and peaked at 50.8 in Jul 2023. 1998: 0.0 in Jul, then 36.4 in Oct (coincident with LTCM). 2020: 0.0 in Jan, then 41.5 in Apr (coincident). Other false or small alarms: 18.5 in Apr 2025. Latest: 1.7 (Oct 2026). — [FRED DRTSCILM](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRTSCILM)
- Fed staff continue to treat SLOOS as a supply-shock signal. The November 2026 FSR reports that standards eased in H1 2026 and stood "below historical medians for the period since 2011" for C&I, CRE and residential loans. — [Fed FSR, November 2026](https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf)

### Inferences
- The earlier research placed SLOOS in confirmation because tightening *peaks* after stress begins (2008-Q4, 2020-Q3, 2023-Q3). That is true of the peak but not of the rise. The 0→50 scale reaches 50–90 well before the peak: Jan 2008 at 64 and Jan 2023 at 90.
- It is quarterly, about 1 month behind, so it is slower than the other triggers, but faster than BIS fragility series. Trigger weight 0.75 matches `dollarChange` and `fundingSpread`.
- It overlaps with `excessBondPremium`. Bassett et al. find standards shocks widen spreads. But one is a bank-survey quantity and the other a bond-market price, so they are not duplicates.
- Optional upgrade, not needed now: the Fed's demand-adjusted credit supply indicator (Bassett et al.) is cleaner, but I did not find a keyless machine-readable feed for it.

### Gaps
- I did not find a published AUROC or signal-to-noise figure for SLOOS against financial-crisis dates (as opposed to recessions). The lead evidence above is from VARs and my own timing reading.

## Sahm rule: relevance to financial crises

### Takeaway
The Sahm rule is a real-time recession *identifier*. Its author calls it "a recession indicator, not a recession forecast". Recessions and financial crises overlap only partly: COVID set it off fully, and 2024 was a supply-driven false trigger. Drop it from the score and show it unscored, or replace it if a scored labour signal is wanted at all.

### Cited Findings
- Sahm calls it a "recession indicator, not a recession forecast". In real time it "has been triggered early in every recession since 1970", with two false positives since 1959. A trigger would suggest "we are in the early months of a recession." — [Sahm, Stay-At-Home Macro, 26 Jul 2024](https://stayathomemacro.substack.com/p/sahm-thing-more-on-the-sahm-rule)
- On the 2024 episode, she said a trigger "would almost certainly be wrong" because broader NBER indicators were not contracting. She attributed it to labour-force shifts, with entrant data "consistent with increased labor supply from immigrants pushing up unemployment": the rule was "sending the right cautionary message" but "the volume is too loud." — [Sahm, 26 Jul 2024](https://stayathomemacro.substack.com/p/sahm-thing-more-on-the-sahm-rule)
- Real-time crossings of 0.50 in FRED `SAHMREALTIME`: 1990-11, 2001-06, 2008-04, 2020-04, 2024-07; latest −0.03 (2026-11). The 2024-07 crossing (peak about 0.57) was followed by a decline with no recession. — [FRED SAHMREALTIME](https://fred.stlouisfed.org/graph/fredgraph.csv?id=SAHMREALTIME)

### Inferences
- Against financial-crisis dates: in 2008 it crossed in April 2008, before Lehman but eight months after the August 2007 funding stress. In 2001 it came 3 months after the recession start. In 2020 it lit fully for a non-financial shock. In 2024 it was a false positive. That is one useful early read out of four episodes.
- Its calm→crisis band (0→0.5) is binary in practice. It scores 0 most of the time and 100 in every recession, so at weight 0.5 it is a ±3.4-point switch on the headline that flips on recessions, not crises.
- If the owner wants a labour signal on the page, show `SAHMREALTIME` unscored. Initial claims (`ICSA`), noted in the earlier research, is faster but also a recession signal.

### Gaps
- No NBER determination about 2024–25 was checked. Calling it a "false positive" rests on the subsequent data (the rule fell back to −0.03) and Sahm's own view at the time.

## Delinquency: all-loans vs credit-card / CRE / consumer in 2026

### Takeaway
All-loans delinquency is a poor scored indicator. Its level drifts structurally: the post-2010 lows are below the 1998–2006 normal, so the 1.5 "calm" level would have scored pre-GFC normal times at 30–45. It also rises late. CRE delinquency was the earliest and largest mover before 2008. Credit-card delinquency rose 2022–24 without any crisis and the FSR calls it near its long-run median. In 2026 all four series are flat or falling. Recommendation: show unscored. If it must be scored, use CRE delinquency's 4-quarter change.

### Cited Findings
- Levels from FRED (quarterly; latest 2026-Q3): all loans `DRALACBS` 1.39, credit card `DRCCLACBS` 2.83, CRE excl. farmland `DRCRELEXFACBS` 1.48, consumer `DRCLACBS` 2.62. All four have declined since 2024–25 (all loans peaked at 1.51 in 2024-Q3/2025-Q1, cards 3.23 in 2024-Q2, CRE 1.58 in 2025-Q4). — [FRED DRALACBS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRALACBS); [FRED DRCCLACBS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRCCLACBS); [FRED DRCRELEXFACBS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRCRELEXFACBS); [FRED DRCLACBS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRCLACBS)
- Pre-GFC path (computed): from 2006-Q1 to 2007-Q3, all loans went 1.50 → 2.13 and CRE 1.02 → 1.97, nearly doubling. Cards went 3.86 → 4.41 and consumer 2.78 → 3.20. By 2008-Q1, CRE was 3.50 (about 3.4×) against all loans 2.86. — same FRED series
- Structural drift: all-loans delinquency was 2.05–2.39 through 1999–2001 and 1.50–1.58 in the 2005–06 boom. Its post-crisis low is 1.19 (2022). Full-history median 2.42. — [FRED DRALACBS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRALACBS)
- Credit cards rose from 1.69 (2022-Q1) to 3.23 (2024-Q2) with no financial crisis. The FSR says card delinquency "settled at an elevated level relative to the past 10 years but were near the median of the longer time series dating back to 2000". It attributes the rise "primarily to nonprime performance, reflecting looser underwriting standards". — [FRED DRCCLACBS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRCCLACBS); [Fed FSR, November 2026](https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf)
- The FSR (Nov 2026) says bank "credit performance remained strong, with delinquency rates declining across a range of loan categories". It flags FHA mortgage delinquencies rising in 2026 and auto-loan delinquent balances "at the 85th percentile". — [Fed FSR, November 2026](https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf)
- "The delinquency rate begins to rise while the economy is still expanding." — [Leukhina, St. Louis Fed, Oct 2024](https://www.stlouisfed.org/on-the-economy/2024/oct/how-lending-standards-change-business-cycle)

### Inferences
- A level score with fixed calm 1.5 is biased by regime. It would have read 30–45 in 1998–2001 and 0 in 2005–06, the actual boom. A *change* score (pp rise over 4 quarters) avoids the drift. CRE's rise was the clearest early credit-loss signal in 2007 and is the bank-exposure theme regulators keep flagging.
- Credit-card delinquency is the worst choice for a crisis gauge in 2026. It is consumer-cycle noise, and its 2022–24 rise would have added score with no crisis.
- Whichever series is used, its role is "losses are showing up". It belongs on the unscored panel unless the owner accepts a lagging input.

### Gaps
- I did not calibrate a change-based threshold (e.g. +0.5 pp y/y calm→crisis) against crisis dates. Treat any such number as a guess until back-tested.

## Structure: slow vulnerability vs fast stress; Fed four-vulnerability mapping; is fragility under-weighted for 1–3 years?

### Takeaway
For a 1–3 year horizon the strongest evidence is on slow credit and asset-price build-up. Greenwood et al. find a 40% crisis probability within 3 years after joint credit and price booms, against 7% normally. The ECB d-SRI and the Fed heat map both score only vulnerabilities. Loose financial conditions *lower* near-term risk but *raise* medium-term risk. A score that is 51% trigger therefore reads calm exactly while vulnerability builds. Fragility at 5.75/14.75 (39%) is under-weighted for the stated question. The basket also has no reading in the Fed's "financial-sector leverage" category.

### Cited Findings
- The Fed's four vulnerability categories are: (1) valuation pressures, (2) excessive borrowing by businesses and households, (3) excessive leverage within the financial sector, and (4) funding risks. Separately, it tracks "near-term risks", meaning plausible shocks assessed "given our current assessment of vulnerabilities". — [Fed FSR, November 2026](https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf)
- Greenwood, Hanson, Shleifer & Sørensen: rapid credit and asset-price growth over the prior three years, in either the business or household sector, is associated with about a 40% chance of a crisis within three years, versus about 7% in normal times. — [Predictable Financial Crises, HKS summary](https://www.hks.harvard.edu/centers/mrcbg/programs/growthpolicy/predictable-financial-crises)
- Growth-at-risk has an intertemporal trade-off. Loose initial financial conditions mean GaR is "higher in the short run" but "lower in the medium run", and the trade-off is "amplified by a credit boom". — [Adrian, Grinberg, Liang, Malik & Yu, IMF WP/18/180](https://www.imf.org/en/publications/wp/issues/2018/08/02/the-term-structure-of-growth-at-risk-46150)
- The Fed heat map (44 indicators) uses three categories: valuation pressures/risk appetite, nonfinancial imbalances and financial-sector imbalances. It aggregates with essentially equal weights and leads the credit-to-GDP gap by 5–10 quarters, with risk appetite leading by about 2–3 years. Low asset-price volatility "can be a precondition for building vulnerabilities". — [Aikman et al., FEDS Note 2015](https://www.federalreserve.gov/econresdata/notes/feds-notes/2015/mapping-heat-in-the-us-financial-system-a-summary-20150805.html)
- The ESRB's CCyB guidance lists six risk categories: credit developments, property overvaluation, external imbalances, bank balance-sheet strength, private debt burden and mispricing of risk. The d-SRI omits bank balance-sheet strength "due to limited data availability". A d-SRI rise of one standard deviation predicts about 4 pp lower real GDP growth 3–4 years ahead (significant at 9–20 quarters). — [ECB OP 219](https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op219~7483083881.en.pdf)

### Inferences
- Mapping the current basket to the Fed's four categories:
  - Valuations: `shillerCape`, `realHousePriceGrowth`.
  - Borrowing: `bisCreditGap`, `usDebtServiceRatio`, `chinaDebtServiceRatio`.
  - Financial-sector leverage: **none**. `bankEquityDrawdown` is a market price of bank risk, not leverage.
  - Funding risk: `fundingSpread` only.
  - Shocks/near-term risks: `yieldCurve10y3m`, `fedFundsRate`, `dollarChange`, `excessBondPremium`, `ofrFsi`, `euroAreaCiss`, `bankEquityDrawdown`, plus SLOOS if moved.
  - The page could label groups this way. The main structural hole is financial-sector leverage. I did not verify a keyless series to fill it; that needs a separate check.
- Suggested weights if confirmation leaves the score: fragility about 9 (the earlier research's own "2–3 year" suggestion), trigger 7.5 + SLOOS 0.75 = 8.25, giving fragility about 52%. If the page is meant to answer "1–3 years", fragility at 55–65% is closer to what the d-SRI, the heat map and Greenwood et al. imply. That is a judgment, not a computed optimum.
- The trade-off cuts both ways. A purely vulnerability-weighted score barely moves during a day. Daily movement can come from trigger while the *level* is set mostly by fragility. Alternatively, show the two as separate sub-dials ("how far to fall" and "how close to the edge") with the headline as their product or interaction, not their average.

### Gaps
- I did not open the latest IMF GFSR or the IMF Vulnerability Exercise methodology, so I make no claims about their weighting.
- No keyless financial-sector leverage series was verified in this audit.

## Does a weighted mean of clamped scores have known problems? What do practitioners do instead?

### Takeaway
Yes. A plain arithmetic mean assumes every component is perfectly correlated with the others and lets calm readings offset hot ones. Clamping at 0 and 100 throws away information at both ends. The calm→crisis levels are hand-set, not chosen for signalling performance. Practitioners still use linear weighted averages for transparency (the d-SRI does), but they normalise against history, choose weights or thresholds by AUROC or Type I/II error, or weight by co-movement (CISS).

### Cited Findings
- CISS authors: a simple arithmetic average "implicitly assumes perfect correlation across all sub-indices all the times". It "would not be able to differentiate so clearly" between stress after 9/11 and stages of the GFC. The CISS instead aggregates with portfolio-theory weights based on time-varying cross-correlations, so it "puts relatively more weight on situations in which stress prevails in several market segments at the same time". — [Holló, Kremer & Lo Duca 2012, ECB WP 1426](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf)
- The d-SRI normalises each indicator by subtracting the median and dividing by the standard deviation of the pooled history. Weights are chosen to maximise early-warning performance, with a minimum 5% weight per indicator. Its linear form is defended as "more transparent and easier to interpret" than "more complex logit early warning models or composite indicators that use time-varying weights", and as easy to decompose. — [ECB OP 219](https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op219~7483083881.en.pdf)
- d-SRI signalling threshold: +0.32 (balanced preferences), with 13.4% Type I errors, 25.4% Type II errors and a 28.7% conditional pre-crisis probability. It was stable in quasi real time (+0.27 in the early 2000s). — [ECB OP 219](https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op219~7483083881.en.pdf)
- The Fed heat map standardises indicators against long-run means or trends, averages within components, and maps each component to 0–1 with a kernel density estimate of its own history, a percentile-type transform. — [Aikman et al., FEDS Note 2015](https://www.federalreserve.gov/econresdata/notes/feds-notes/2015/mapping-heat-in-the-us-financial-system-a-summary-20150805.html)
- CNB and NBS composite indicators that feed the CCyB use non-linear buffer guides or "cyclogram" aggregation. — [ECB OP 219](https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op219~7483083881.en.pdf)

### Inferences
- Problems specific to this gauge:
  1. **Offsetting.** Today the China DSR at 100 and bank drawdown near 70 are diluted by many zeros. The headline cannot show "two things are badly wrong".
  2. **Saturation.** At 100, any further deterioration is invisible (China DSR "beyond any prior reading").
  3. **Floor clamping.** The credit gap at −9 and at +1 both score 0, so you cannot see how calm things are.
  4. **Hand calibration.** Calm/crisis levels are expert picks with no stated error rates.
- Low-cost fixes that keep the routine's simple, auditable arithmetic:
  - (a) Add a **breadth** statistic: the number of indicators scoring ≥ 50, shown next to the headline. This is the poor man's CISS correlation term.
  - (b) Optionally a **co-movement bonus**: e.g. headline = mean + k × (share of groups with mean ≥ 50). The constant k would need back-testing.
  - (c) Long term: replace hand calm/crisis levels with percentile-of-own-history (heat-map style). Leave the clamp at 100 but show raw values.
- A logit or AUROC-optimised weighting is out of reach without a crisis-date panel and full histories for every feed. The d-SRI's own argument for transparent linear aggregation supports keeping the weighted mean as the core.

### Gaps
- I found no source that quantifies the cost of clamping specifically. The saturation/floor points are my analysis.
- I did not test a breadth or co-movement variant on historical data.
