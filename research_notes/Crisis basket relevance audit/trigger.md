# Trigger indicators: do they earn their place, and how should they be calibrated?

Scope: the eight `trigger` indicators in `ROUTINE.md` section 2a (total weight 7.5). Date of audit: 2026-12-16. All feed readings below were fetched today. Historical scores were computed by me from the full series on the same feeds, using the routine's formula and its current calm→crisis levels. Scripts: `/tmp/claude-0/s/125246652488/scratchpad/scripts/a.py`, `b.py` and `c.py` (scratch, not committed).

Feed URLs used (all keyless, all worked on 2026-12-16):
- FRED CSVs: [T10Y3M](https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10Y3M), [DFEDTARU](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU), [DFEDTAR](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTAR) (target before Dec 2008), [DTWEXBGS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTWEXBGS), [RIFSPPFAAD90NB](https://fred.stlouisfed.org/graph/fredgraph.csv?id=RIFSPPFAAD90NB), [DTB3](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTB3), [NASDAQNQUSB3010](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQUSB3010), [STLFSI4](https://fred.stlouisfed.org/graph/fredgraph.csv?id=STLFSI4), [NFCI](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NFCI), [SOFR](https://fred.stlouisfed.org/graph/fredgraph.csv?id=SOFR)
- [Fed EBP CSV](https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv); [OFR FSI CSV](https://www.financialresearch.gov/financial-stress-index/data/fsi.csv); [ECB CISS API](https://data-api.ecb.europa.eu/service/data/CISS/D.U2.Z0Z.4F.EC.SS_CIN.IDX?format=csvdata); [Treasury daily curve CSV, Dec 2026](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/all/202612?type=daily_treasury_yield_curve&field_tdr_date_value_month=202612&page&_format=csv)

## Summary verdicts

| id | current weight | verdict | proposed weight | leading or coincident |
|---|---|---|---|---|
| `yieldCurve10y3m` | 1.25 | KEEP, small change | 1.0 | leading (1–2 yr), recession-first; some crisis evidence |
| `fedFundsRate` | 0.75 | CHANGE the measure | 1.0 | leading (1–3 yr), conditional on prior easing |
| `excessBondPremium` | 1.0 | KEEP, cut weight | 0.75 | coincident for crises (high = crisis has started) |
| `dollarChange` | 0.75 | KEEP, cut weight | 0.5 | mostly coincident; partly inside OFR FSI |
| `fundingSpread` | 0.75 | KEEP, cut weight (or drop) | 0.5 | coincident/acute; literally a component of OFR FSI |
| `bankEquityDrawdown` | 1.25 | KEEP | 1.25 | short lead; best-evidenced trigger |
| `ofrFsi` | 1.0 | CHANGE: keep as the one "stress now" composite | 0.75 | coincident by design |
| `euroAreaCiss` | 0.75 | DROP (or 0.25) | 0 | coincident by design; corr 0.87 with OFR FSI |

Effect on today's trigger mean: current basket 32.0; proposed basket (with the rate measure changed as below) 35.0.

Today's readings and scores (current calibration):

| id | value | as of | score |
|---|---|---|---|
| `yieldCurve10y3m` | 0.45 pp (Treasury: 10 Yr 4.84 − 3 Mo 4.39) | 2026-12-15 | 52.5 |
| `fedFundsRate` | +50 bp (4.25 upper bound vs 3.75 a year earlier) | 2026-12-16 | 33.3 |
| `excessBondPremium` | −0.072 pp | 2026-11-01 | 17.5 |
| `dollarChange` | +4.4% y/y (125.1602) | 2026-12-11 | 44.0 |
| `fundingSpread` | 0.10 pp (CP 4.38 − bill 4.28) | 2026-12-14 | 0 |
| `bankEquityDrawdown` | 23.1% below 12-month high | 2026-12-15 | 72.3 |
| `ofrFsi` | −1.411 | 2026-12-14 | 8.4 |
| `euroAreaCiss` | 0.0127 | 2026-12-15 | 0 |

## Does each indicator lead financial crises, or only move once one has started?

### Takeaway
Only three of the eight have evidence of leading *crises* (not just recessions) by 1–3 years: the yield curve slope, rate hikes that follow a long easing, and (with a short lead) bank equity declines. EBP, the funding spread, OFR FSI and CISS are, by their designers' own descriptions or by the data, coincident: they hit 100 at or after onset and sit near zero 12 months before. The basket currently gives the coincident group 3.5 of 7.5 trigger weight (47%); that is too much for a "is a crisis coming?" gauge, though some weight is defensible because a crisis already under way should push the score up.

### Cited Findings
- The CISS is explicitly a measure of "contemporaneous instability or 'stress'" and of "systemic risk, i.e. risk which has materialised already"; its authors suggest it helps date crises for use in early-warning models, not as an early warning itself — [Holló, Kremer & Lo Duca, ECB WP 1426](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf)
- "The OFR FSI is designed to be a coincident indicator of stress in the global financial system." The OFR separates it from its vulnerabilities monitor: the FSVM "is intended to provide advanced warning of potential problems, the FSI measures the severity and nature of stress as it occurs. Vulnerabilities can build during periods of low stress." It adds that low FSI "does not mean that risk or systemic risk is low" — [Monin, OFR WP 17-04](https://www.financialresearch.gov/working-papers/files/OFRwp-17-04_The-OFR-Financial-Stress-Index.pdf)
- The OFR FSI does Granger-predict lower real activity ("higher values of the OFR FSI help predict decreased real economic activity, but not vice-versa"), i.e. it leads the *real economy*, not crises — [Monin, OFR WP 17-04](https://www.financialresearch.gov/working-papers/files/OFRwp-17-04_The-OFR-Financial-Stress-Index.pdf)
- Computed from the feeds (current calibration), scores 12 months before and at onset:
  - GFC: Aug 2006 → Aug 2007 → Sep 2008: yield curve 81.5 → 76.0 → 0; EBP 3.6 → 36.7 → 100; funding 21.2 → 50.6 → 100; OFR FSI 0 → 36.6 → 100; CISS 0 → 22.4 → 91.8. Rate rise from 3-year low: +425 bp in Aug 2006. (Bank drawdown not computable: Nasdaq bank series on FRED starts 2011.) — feeds above
  - SVB: Mar 2022 → Mar 2023: yield curve 5 → 100; Fed funds 12m change 0 → 100; EBP 0 → 10.1; funding 8.2 → 0; bank drawdown 35.2 → 96.3; OFR FSI 37.8 → 49.0; CISS 20.8 → 19.0 — feeds above
  - Covid (exogenous): Mar 2019 → Mar 2020: yield curve 59 → 38; Fed funds 66.7 → 0; EBP 15.2 → 100; dollar 55.3 → 99.8; funding 7.1 → 100; bank 28.6 → 100; OFR FSI 0 → 100; CISS 0.8 → 100 — feeds above
  - Euro crisis: Aug 2010 → Aug 2011: OFR FSI 46.3 → 82.6; CISS 46.7 → 100; everything else near zero — feeds above
- Krishnamurthy & Muir: "precrisis spreads tend to drop to low levels while credit growth accelerates" and "Crises are marked by a sharp rise in credit spreads" — quoted from the JF 2025 paper in the earlier project research [docs/research/financial-crisis-indicators.md](../../docs/research/financial-crisis-indicators.md); I saw the same findings in the [NBER w23850 listing](https://nber.org/papers/w23850) via search snippets but did not open the paper text myself.

### Inferences
- The coincident measures are useful as "is a crisis already happening?" detectors and to stop the gauge sitting at 40 while markets are breaking. They should not dominate the trigger mean. Proposed: OFR FSI 0.75, EBP 0.75, funding 0.5, dollar 0.5, CISS dropped, so coincident weight falls from 3.5/7.5 (47%) to 2.5/5.75 (43%) and, more importantly, the redundant double-counting falls (see redundancy section).
- An alternative cleaner design: move OFR FSI (and EBP) into the `confirmation` group, which already holds lagging series at 0.5 each. That changes the group means the build validates, so it is a bigger edit; flagged as an option, not required.

### Gaps
- I did not find a published out-of-sample test of OFR FSI or CISS as a 1–3-year *crisis* predictor; absence of evidence, not proof of none.

## Yield curve (`yieldCurve10y3m`): recession predictor or crisis predictor? 2022–25 record

### Takeaway
KEEP at 1.0 (from 1.25). It is primarily a recession predictor, but there is long-run cross-country evidence that the slope also predicts financial crises, especially when rates are low and credit is booming. Its 2022–25 inversion was the longest in the FRED series era without a declared US recession I could verify, though it did precede the March 2023 bank failures. It is also the noisiest trigger: 35% of months since mid-2012 score ≥ 50.

### Cited Findings
- In a 17-country 1870–2016 machine-learning early-warning study, "the most important predictors are credit growth and the slope of the yield curve," "both domestically and globally"; "A flat or inverted yield curve is of most concern when nominal interest rates are low and credit growth is high." — [Bluwstein et al., BoE Staff WP 848 (2020)](https://www.bankofengland.co.uk/working-paper/2020/credit-growth-the-yield-curve-and-financial-crisis-prediction-evidence-from-a-machine-learning)
- Estrella & Mishkin and Estrella & Trubin (recession evidence) — as cited in the earlier project research; I did not re-open them. The NY Fed's yield-curve FAQ page [newyorkfed.org/research/capital_markets/ycfaq](https://www.newyorkfed.org/research/capital_markets/ycfaq) returned no body text to my fetch.
- FRED `T10Y3M`: below zero on 621 trading days between 2022-10-18 and 2025-10-16 (my count); trough −1.89 (May 2023). The last negative day is 2025-10-16, so the routine's "inverted within the last 12 months" note does not apply today (12-month minimum is +0.30). — [FRED T10Y3M](https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10Y3M)
- Share of months (Jul 2012–Nov 2026) with score ≥ 50: 35%; at 100: 14%; median score 23. This is the highest "alarm rate" in the trigger group. — computed from the feed
- Commentary at the time treated the 2022–24 inversion as a false recession signal (e.g. BMO, Sept 2024, per search results); I did not open these pages and they are secondary — search results only, not cited as evidence.

### Inferences
- Bluwstein et al. justify keeping the curve in a *crisis* gauge, but its crisis signal is conditional on low rates and a credit boom; the basket cannot do interactions, so the curve on its own over-fires. Cutting to 1.0 balances that.
- Calibration 1.5 → −0.5 is fine. Consider scoring the *minimum of the last 12 months* (12-month minimum is +0.30 today, scoring 60) because crises and recessions tend to arrive after re-steepening; the linear score on the latest day reads re-steepening as calming. If that is too complex, keep the `detail` note as the routine already does.

### Gaps
- Could not open an NBER business-cycle page or NY Fed primary source on the 2022–25 episode; "no recession" is not verified from a primary source here (earlier research shows the real-time Sahm indicator at −0.03 in Nov 2026).

## Fed funds 12-month change (`fedFundsRate`): do tightening cycles precede crises?

### Takeaway
CHANGE the measure. The best new evidence (Jiménez, Kuvshinov, Peydró & Richter, JF 2026) says hikes raise banking-crisis risk over a three-year horizon **only when they follow a long period of cuts** (a U-shaped rate path), and raw hikes alone mainly predict ordinary recessions. A 12-month change captures neither the 3-year horizon nor the prior easing. Recommend "rise of the Fed target upper bound above its lowest level of the last 3 years", calm 0 → crisis 300 bp, weight 1.0.

### Cited Findings
- "a U-shaped monetary rate path increases banking crisis risk ... analyzing 17 countries over 150 years. Rate hikes (raw or instrumented) increase crisis risk, but only if preceded by prolonged cuts. These patterns are unique to banking crises, unlike noncrisis recessions." — [Jiménez, Kuvshinov, Peydró & Richter, JF 81(2), April 2026](https://iris.luiss.it/retrieve/b54f11ec-7e61-41b1-8ede-7a6db0462e8f/The%20Journal%20of%20Finance%20-%202026%20-%20JIM%c3%89NEZ%20-%20Monetary%20Policy%20%20Inflation%20%20and%20Crises%20%20Evidence%20from%20History%20and%20Administrative.pdf)
- Same paper: three-year crisis frequency after a U-shaped path is 18% vs 9% after a "double raise" and ~10% unconditional; "a one percentage point (ppt) rate increase over three years, after rates had been cut over the previous five years, increases the three-year crisis probability by 12 ppts"; with both a U-shape and a "red zone" (high credit and asset-price growth, from Greenwood et al. 2022) the three-year crisis probability is 36%, vs about 10% with only one of them — same source
- Same paper: for nonfinancial recessions, "only the recent monetary rate increases—regardless of previous cuts—increasing recession risk"; it cites Schularick, ter Steege & Ward (2021) for hikes raising crisis risk and Boissay et al. (2023) for the theory that long easing then tightening triggers crises — same source (I did not open those two papers)
- Fed path from `DFEDTARU`: 5.50 (Jul 2023) → cuts from Sep 2024 to 3.75 (2025-12-11) → hikes to 4.00 (2026-09-17) and 4.25 (2026-12-10). So 2026 is a short U-shape: ~15 months of cuts, then +50 bp. — [FRED DFEDTARU](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU)
- Back-test of the proposed "rise above 3-year low" (computed, `DFEDTAR` spliced with `DFEDTARU`): +425 bp in Aug 2006, +400 Aug 2007, +200 Mar 2019, +300 Sep 2022, +450 Mar 2023, +525 Mar 2024, +400 Apr 2025, 0 Jun 2026, **+50 today (score 16.7 at 0→300)**. The current 12-month-change measure was 0 in Aug 2007 (score 0 at GFC onset) because hikes had stopped in mid-2006. — feeds above

### Inferences
- The 3-year rise captures the 2004–06 cycle at GFC onset, which the 12-month change misses entirely. Its weakness: it stays at 100 for up to 3 years after the last hike, including through early cuts (Apr 2025 = 400 bp). That matches the paper's 3-year crisis window but will read as "high" through easing phases. Accept, or decay it.
- Jiménez et al. condition on *prolonged* cuts (≥ 3–5 years). The 2024–25 easing was short, so today's +50 bp is a weak form of their U-shape. The +50 bp after cuts is worth noting in `detail`.
- Raising weight to 1.0 is justified: this is one of the few triggers with causal (IV) evidence specific to banking crises.

### Gaps
- Did not open Boissay et al. or Schularick–ter Steege–Ward directly; Grimm–Jordà–Schularick–Taylor (CEPR DP17896, "Loose monetary policy and financial instability") download returned HTML, not the paper.

## Excess bond premium (`excessBondPremium`): crisis vs recession

### Takeaway
KEEP but cut to 0.75. A *high* EBP marks a crisis or credit crunch already under way; the pre-crisis warning in the spread literature is spreads being *too low*, which this "higher = worse" scoring treats as calm. It is monthly, revised, and its credit content overlaps the OFR FSI credit category.

### Cited Findings
- Krishnamurthy & Muir: pre-crisis spreads are low and crises are marked by a sharp rise (see above; via earlier research, not re-opened).
- EBP from the Fed file: Aug 2006 −0.25, Aug 2007 0.18, Sep 2008 1.80, Oct 2008 3.42; Mar 2022 −0.85 (score 0) and Mar 2023 −0.17 (score 10) around SVB; latest 2026-11-01 −0.072 with the file's own 12-month recession probability 17.4%. — [Fed EBP CSV](https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv)
- Share of months since mid-2012 scoring ≥ 50: 7% (Feb 2016, Mar 2020 and similar). — computed
- Monthly level correlation with OFR FSI 0.62 (Jul 2012–Nov 2026). — computed
- The EBP's evidence base is recession/activity prediction (Gilchrist & Zakrajšek, AER 2012, as cited in earlier research; not re-opened).

### Inferences
- EBP missed SVB (score 10) and was low a year before the GFC. It fires at the same time as the stress indices. Its forward value is for recessions, which the confirmation group covers.
- If the owner wants the Krishnamurthy–Muir "complacency" signal, it belongs in the fragility group as a low-spread reading (the earlier research proposed `baaCorporateSpread` for this, but the routine basket does not include it). Today's EBP of −0.07 is not in complacency territory (2004–05 median −0.48 per earlier research).

### Gaps
- No independent keyless fallback (confirmed: only the Fed CSV).

## Broad dollar y/y (`dollarChange`)

### Takeaway
KEEP at 0.5. BIS work supports the dollar as a global financial-conditions channel, which a "global" gauge should have, but historically its spikes coincide with stress (Oct 2008, Mar 2020, 2022) and the dollar was *falling* into the GFC. The OFR FSI already contains the DXY.

### Cited Findings
- "a stronger dollar is associated with lower growth in dollar-denominated cross-border bank flows" and "lower real investment in emerging market economies"; "the dollar exchange rate is a barometer for risk appetite supporting real economic activity." — [Avdjiev, Bruno, Koch & Shin, BIS WP 695](https://www.bis.org/publ/work695.htm)
- OFR FSI safe-asset variables include the US Dollar Index (DXY), yen/USD, Swiss franc/USD and gold/USD — [Monin, OFR WP 17-04](https://www.financialresearch.gov/working-papers/files/OFRwp-17-04_The-OFR-Financial-Stress-Index.pdf)
- Computed y/y: −4.1% at Aug 2007 onset, −1.0% at Lehman, +7.2% Oct 2008, +10.0% Mar 2020, +12.1% Sep 2022 (UK LDI), +3.3% at SVB; today +4.4% (score 44). Correlation with OFR FSI 0.49, with CISS 0.54. — [FRED DTWEXBGS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTWEXBGS)

### Inferences
- The dollar is the main EM/global channel in the trigger group, so dropping it would make the gauge more US-centric. But the evidence opened is about real effects, not crisis prediction, and its timing is coincident. 0.5 is enough.
- Calibration 0 → 10 is reasonable against the episodes above.

### Gaps
- Did not find (or open) evidence that broad-dollar appreciation predicts *crises* 1–3 years ahead (as opposed to EM slowdowns). The earlier brief's Bruno–Shin "global liquidity" papers were not opened by me.

## Funding spread (`fundingSpread`): still informative after the LIBOR transition?

### Takeaway
KEEP at 0.5, or DROP if the owner wants to cut duplication. It is still a sensible post-LIBOR unsecured bank-funding gauge (the OFR adopted exactly this spread when it retired LIBOR), but it is purely an acute-phase signal: it was ≥ 50 in 1% of months since 2012, missed SVB, and recently goes negative because T-bill supply moves the bill leg. Because it is a component of the OFR FSI, it is partly counted twice.

### Cited Findings
- When the OFR retired LIBOR-based variables on 1 January 2022 it replaced 3m LIBOR−OIS with "3m Commercial Paper - SOFR OIS" and the TED spread with "3m Commercial Paper - 3m Treasury", using "the US 3-month AA Financial Commercial Paper Interest Rates published by the Board of Governors" — the same series as `RIFSPPFAAD90NB` — [OFR WP 23-07](https://www.financialresearch.gov/working-papers/files/OFRwp-23-07-transition-to-alternative-reference-rates-in-ofr-financial-stress-index.pdf); categories confirmed in the [OFR FSI fact sheet](https://www.financialresearch.gov/press-releases/files/FSI_factsheet.pdf)
- The OFR notes CP rates "increased in early 2020 and demonstrated elevated volatility in 2022, mirroring LIBOR", and that SOFR, being secured and overnight, lacks LIBOR's credit-sensitive component — same WP 23-07
- Computed CP − bill: Jun 2007 0.81 (earlier research), Aug 2007 0.58, Sep 2008 1.70, Oct 2008 3.73, Mar 2020 2.07; around SVB the maximum was 0.41 on 2023-03-23 (score 30) and 0.10 on 2023-03-13; since Jun 2023 the median is 0.09, range −0.10 to 0.39; today 0.10 (score 0). — FRED [RIFSPPFAAD90NB](https://fred.stlouisfed.org/graph/fredgraph.csv?id=RIFSPPFAAD90NB), [DTB3](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTB3)
- Correlation with OFR FSI (monthly levels) 0.53. — computed

### Inferences
- Alternatives: CP − SOFR (SOFR is keyless on FRED, 4.20 on 2026-12-15) removes the bill-supply noise; FRA−OIS and repo-stress measures need paid or non-public data as far as I found. A CP − SOFR spread would be a modest improvement but only has history from 2018, so it cannot be calibrated against 2008.
- It did lead Lehman by a year (it spiked in Aug 2007), so in a classic interbank run it is an early alarm for the *acute* phase; that is the case for keeping it at low weight.
- If kept, calibration 0.15 → 1.0 is fine; floor negative readings at 0 (the formula already clamps).

### Gaps
- No FEDS Note found that validates AA CP − bill as a post-2022 stress gauge; the evidence is the OFR's adoption.

## Bank equity drawdown (`bankEquityDrawdown`): is 5 → 30% right?

### Takeaway
KEEP at 1.25. It is the best-evidenced trigger: large bank equity declines precede panics and predict credit contractions and output losses. The 30% crisis anchor matches the threshold the Baron–Verner–Xiong (BVX) literature is reported to use, though I could not open the paper text to confirm it. Its alarm rate is moderate (18% of months ≥ 50 since 2012) and it hits 30% in episodes that did not become systemic (2016, 2022).

### Cited Findings
- "even in the absence of panics, large bank equity declines are associated with substantial credit contractions and output gaps"; "panics tend to be preceded by large bank equity declines, suggesting that panics are the result, rather than the cause, of earlier bank losses." — [Baron, Verner & Xiong, QJE 2021 (MIT DSpace abstract)](https://dspace.mit.edu/handle/1721.1/134406)
- The abstract page gives no numeric threshold. Search snippets (not opened) say the paper defines banking distress as a bank equity fall of more than 30% within a year, and the NBER working paper reports 3.4% lower GDP and 5.7 pp lower bank credit/GDP three years after such a fall — UNVERIFIED, see Gaps.
- Jiménez et al. find that bank equity prices rise sharply during "red zone" booms and that red zones are "followed by predictably low bank stock returns" — [JF 2026](https://iris.luiss.it/retrieve/b54f11ec-7e61-41b1-8ede-7a6db0462e8f/The%20Journal%20of%20Finance%20-%202026%20-%20JIM%c3%89NEZ%20-%20Monetary%20Policy%20%20Inflation%20%20and%20Crises%20%20Evidence%20from%20History%20and%20Administrative.pdf)
- Computed from Nasdaq US Benchmark Banks (FRED): drawdown 13.8% a year before SVB, 29.1% on 2023-03-13; 31.1% at UK LDI (Sep 2022); 49.2% Mar 2020; 27.6% Feb 2016; 24.2% Apr 2025; 23.1% today (first crossed 20% on 2026-12-11). Episodes above 20% since 2012: 2012, 2016, late 2018, 2020, 2022, 2023, Apr 2025, Dec 2026. Correlation with OFR FSI 0.72, with CISS 0.65. — [FRED NASDAQNQUSB3010](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQUSB3010)
- The CISS financial-intermediaries segment itself uses a CMAX (maximum cumulated loss over a 2-year window) of the bank/financial equity index, interacted with the book-to-price ratio — [ECB WP 1426](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf)

### Inferences
- 30% = crisis is consistent with the reported BVX definition; keep it. Calm 5% is the 2013–19 median (earlier research), fine.
- Possible refinement: score the bank index *relative* to the broad market (excess decline), which separates bank-specific losses (BVX's channel) from general sell-offs (Covid, Apr 2025). Earlier research found the broad Nasdaq US index 10.6% below its high on 2026-12-14 while banks were 22%, so today's drop is bank-specific — a reason the current reading deserves attention. Not proposed as a required change: it adds a second licensed series.
- Today's 23% drawdown is the single largest contributor to the trigger score (72.3).

### Gaps
- Could not open the BVX paper text (NBER returned 403/HTML) to verify the 30% threshold and the horizon of the output/credit effects.
- FRED history starts 2011, so no GFC back-test.

## Which indicators are near-duplicates?

### Takeaway
The stress cluster (OFR FSI, CISS, EBP, funding spread, dollar, bank drawdown) is heavily overlapping, both by construction and in the data. OFR FSI and CISS are near-duplicates (monthly correlation 0.87). The OFR FSI literally contains the funding spread, the DXY and HY credit spreads. The yield curve and the Fed rate change are not correlated with the stress cluster (|r| ≤ 0.36) and carry independent information.

### Cited Findings
- Monthly level correlations, Jul 2012–Nov 2026 (computed from the feeds):

| | yc | ff | ebp | dx | fund | bank | fsi | ciss |
|---|---|---|---|---|---|---|---|---|
| yc | 1.00 | −0.36 | −0.09 | 0.20 | 0.02 | −0.29 | −0.24 | −0.05 |
| ff | | 1.00 | 0.15 | 0.10 | −0.12 | 0.16 | 0.22 | 0.24 |
| ebp | | | 1.00 | 0.51 | 0.44 | 0.41 | 0.62 | 0.50 |
| dx | | | | 1.00 | 0.13 | 0.21 | 0.49 | 0.54 |
| fund | | | | | 1.00 | 0.32 | 0.53 | 0.43 |
| bank | | | | | | 1.00 | 0.72 | 0.65 |
| fsi | | | | | | | 1.00 | 0.87 |
| ciss | | | | | | | | 1.00 |

- OFR FSI components: 33 variables in five categories (credit, equity valuation, funding, safe assets, volatility) across US, other advanced and EM; funding includes 3m CP − 3m Treasury and 3m CP − SOFR OIS; safe assets include DXY; credit includes BofA US and euro HY OAS; it also includes 3m Euribor − €STR OIS and the 10-year German yield — [OFR WP 17-04](https://www.financialresearch.gov/working-papers/files/OFRwp-17-04_The-OFR-Financial-Stress-Index.pdf); [OFR WP 23-07](https://www.financialresearch.gov/working-papers/files/OFRwp-23-07-transition-to-alternative-reference-rates-in-ofr-financial-stress-index.pdf)
- CISS: 15 indicators in five segments (financial intermediaries, money markets, equity, bond, FX), including a 3m Euribor − French bill spread, A-rated financial vs non-financial corporate spreads and bank-equity CMAX — [ECB WP 1426](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf)
- The OFR FSI does not contain the 10y–3m curve slope as such (it contains the 10-year Treasury yield level relative to its 250-day average) — [OFR WP 17-04](https://www.financialresearch.gov/working-papers/files/OFRwp-17-04_The-OFR-Financial-Stress-Index.pdf). So the assignment's premise that "FSI includes the yield curve" is only partly right.

### Inferences
- Keep one composite (OFR FSI: global, daily, not revised, has EM and other-advanced sub-indices). Drop CISS, or keep it at 0.25 only for euro-area sovereign coverage; in the Aug 2011 euro crisis OFR FSI scored 82.6 vs CISS 100, so OFR FSI already caught it.
- With OFR FSI kept, the funding spread and dollar are partially double-counted; hence 0.5 each.
- The independent forward-looking triggers (curve, rate path, bank drawdown) should carry more of the weight than today. Proposed trigger weights: yc 1.0, rates 1.0, EBP 0.75, dollar 0.5, funding 0.5, bank 1.25, OFR FSI 0.75, CISS 0 (total 5.75).

### Gaps
- Correlations are of monthly levels over 2012–2026 only (bank series limit); level correlations overstate co-movement in trending series. I did not test changes or lead-lag cross-correlations.

## Feed health and today's scores

### Takeaway
All eight primary feeds, plus the FRED fallbacks and SOFR/STLFSI4/NFCI, returned data on 2026-12-16. Trigger mean today is 32.0 on the current basket and 35.0 on the proposed one; the bank drawdown and yield curve drive it.

### Cited Findings
- Last rows on 2026-12-16: T10Y3M 2026-12-15 0.45; Treasury CSV 12/15/2026 10 Yr 4.84, 3 Mo 4.39; DFEDTARU 2026-12-16 4.25; EBP 2026-11-01 −0.0723; DTWEXBGS 2026-12-11 125.1602; RIFSPPFAAD90NB 2026-12-14 4.38; DTB3 2026-12-14 4.28; NASDAQNQUSB3010 2026-12-15 (level not reproduced, licensed); OFR FSI 2026-12-14 −1.411; CISS 2026-12-15 0.012728 (series titled "NEW CISS - Composite Indicator of Systemic Stress"); STLFSI4 2026-12-04 −0.4519; NFCI 2026-12-11 −0.433; SOFR 2026-12-15 4.20 — feeds listed at top
- The fallback CP − bill on the latest common date is 0.10 (2026-12-14), not the 0.12 (2026-12-11) in the earlier research; bank drawdown is 23.1% (2026-12-15) vs 22.0% (2026-12-14) earlier. — feeds

### Inferences
- The CISS API now labels the series "NEW CISS". Levels (0.94 peak in 2008, 0.0127 today) look consistent with the calibration, but check that the ECB did not rebase history.
- Proposed-basket historical trigger means (computed): Aug 2006 48.7, Aug 2007 56.9, Mar 2019 35.5, Mar 2022 16.7, Mar 2023 66.3, Jun 2026 7.3, today 35.0. Current basket: Aug 2006 25.6, Aug 2007 40.6, Mar 2022 17.6, Mar 2023 55.8, today 32.0. The proposal raises the pre-GFC reading (good) without inflating calm periods.

### Gaps
- EBP, OFR FSI and CISS still have no independent fallback; STLFSI4 (FRED) is the only keyless substitute for OFR FSI and needs its own levels.
