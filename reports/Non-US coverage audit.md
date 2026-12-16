# Make the gauge's fragility half look beyond the US

Yes, the basket is too US-centred, but only in the fragility group, and fixing it does not raise today's score. Add two indicators. The first is a **global household-boom share**: the share of about 40 non-US economies (39 today) where household credit and house prices have both risen fast over three years. Give it fragility weight 1.5 and cut US credit growth from 2.5 to 2.0. The second is a **non-US bank-stock drawdown** (Europe and Japan), at trigger weight 0.5, with the US bank slot cut from 1.25 to 1.0. Put the Italy–Germany 10-year spread on the page as an unscored watch tile. Nothing else earns a slot: not emerging markets, not China beyond its DSR, not the euro-area spread. The parent session's "credit is booming outside the US" reading mostly comes from GDP arithmetic. Norway's +20.4 pp is a GDP fall, not a credit boom. No economy in the panel is in a combined credit and house-price boom today, so the new fragility slot scores 0 and the headline moves from **21.0 to 20.7**: fragility 12.5 → 11.3, trigger 31.9 → 33.4. The global-boom slot is the best-supported addition, though its own test rests on two global episodes. The bank slot rests on one published test and is noisy. Neither addition has a fallback outside its own institution (BIS bulk files on `data.bis.org`, FRED `/data/` pages), a deviation from the brief that the basket's existing BIS and bank slots already share. Every calm→crisis level is a calibration I made, and each is listed at the end.

The live page is not on the `ROUTINE.md` basket yet: `content/status.json` on `main` (2026-12-16 12:56 UTC) still holds the retired AI basket at 66.5. All "today" figures here are measured against the basket the 2026-12-16 audit scored (headline 21.0, fragility 12.5, trigger 31.9), with that audit's readings for the 17 existing slots.

## The verdict: two additions, two weight cuts, one watch tile

| rank | change | group | weight | today: value → score |
|---|---|---|---|---|
| 1 | **add** `globalHouseholdBoom` | fragility | 1.5 | 0% → 0 |
| 2 | **add** `nonUsBankDrawdown` | trigger | 0.5 | 23.8% → 75.4 |
| – | **cut** `usCreditGrowth3y` | fragility | 2.5 → 2.0 | −9.1 → 0 (unchanged) |
| – | **cut** `bankEquityDrawdown` (US) | trigger | 1.25 → 1.0 | 23.1 → 72.3 (unchanged) |
| – | watch tile, unscored: Italy–Germany 10y spread | – | – | 120 bp (Nov 2026) |

Weights become fragility 10.5 and trigger 7.75 (total 18.25), so fragility is **57.5%** of the headline, inside the 55–60% band. Both cuts keep the new slots from simply adding weight to themes already in the basket. US credit growth overlaps the global-boom share (correlation 0.60–0.64), and US and non-US bank drawdowns correlate at 0.68. US-only weight falls from 78% to 68% of the basket. Non-US weight rises from 15% to 25%, and from 21% to 33% of the fragility group.

## The candidates in one table

Readings fetched on 2026-12-17, without a key. BIS quarterly series refer to 2026-Q2. Scores use the proposed calm → crisis levels.

| id | label (≤ 56) | group | unit | primary URL | fallback URL (other host) | parse rule | calm → crisis | dir. | weight | frequency / lag | licence | evidence | today: value → score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `globalHouseholdBoom` | Economies in a household credit and house-price boom | fragility | % of non-US economies (39 today) | [BIS WS_TC households, % GDP](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q..H.A.M.770.A?format=csv&lastNObservations=13) + [BIS WS_SPP real index](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_SPP/1.0/Q..R.628?format=csv&lastNObservations=13) | [WS_TC bulk](https://data.bis.org/static/bulk/WS_TC_csv_flat.zip) + [WS_SPP bulk](https://data.bis.org/static/bulk/WS_SPP_csv_flat.zip) (data.bis.org; same institution) | drop `US`, `XM` and aggregates (`4T 5A 5R G2 XW`). T = the latest `TIME_PERIOD` that at least 30 economies have in both files; `asOf` = T. For each economy with rows at T and at T − 12 quarters (matched by `TIME_PERIOD`, not row position) in both files: Δhh = household value at T − value at T−12; Δp = 100 × ln(price at T ÷ price at T−12); in boom if Δhh ≥ 7.60 and Δp ≥ 12.67. Value = 100 × booms ÷ economies counted | 5 → 30 | higher | 1.5 | quarterly, ~5–6 months behind | BIS statistics, as the basket's five BIS slots | strong: published test (GHSS 2022 Table 7) + own test on these feeds | 0.0 → 0 |
| `nonUsBankDrawdown` | Europe and Japan bank stocks, drop from 12-month high | trigger | % below 12-month high | [FRED NASDAQNQDMEU3010](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQDMEU3010) + [FRED NASDAQNQJP3010](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQJP3010) | none on another host; same-host fallback `fred.stlouisfed.org/data/NASDAQNQDMEU3010` and `…/NASDAQNQJP3010`; otherwise carry forward as stale | for each index: `(1 − latest ÷ highest close in the last 365 days) × 100`, skip empty and `.` rows; value = mean of the two | 5 → 30 | higher | 0.5 | daily, 1–2 days behind | **licensed**: FRED tags both "Copyrighted: Pre-Approval Required"; series page reads "Copyright © 2025, NASDAQ, Inc." Publish only the drawdown, never a level, as for the US slot | moderate: published test (BVX 2021), coincident, noisy | 23.8 → 75.4 |
| `itDeSpread10y` (watch) | Italy minus Germany 10-year bond yield | watch tile | bp | [ECB IRS Italy](https://data-api.ecb.europa.eu/service/data/IRS/M.IT.L.L40.CI.0000.EUR.N.Z?format=csvdata) − [ECB IRS Germany](https://data-api.ecb.europa.eu/service/data/IRS/M.DE.L.L40.CI.0000.EUR.N.Z?format=csvdata) | [FRED IRLTLT01ITM156N](https://fred.stlouisfed.org/graph/fredgraph.csv?id=IRLTLT01ITM156N) − [FRED IRLTLT01DEM156N](https://fred.stlouisfed.org/graph/fredgraph.csv?id=IRLTLT01DEM156N) | latest common `TIME_PERIOD`, (IT − DE) × 100 | reference 150 / 300 | – | 0 | monthly, ~2 weeks (FRED ~6 weeks) | ESCB free reuse; label as derived | weak: 1 hit, 5 false alarms since 1999 (own test) | 120 bp, unscored |
| rejected: `globalYieldCurve` | Average 10y–3m slope, 12 non-US economies | trigger | pp | FRED OECD `IRLTLT01xxM156N` − `IR3TIB01xxM156N`, 24 files | none | mean of available slopes | – | lower | 0 | monthly | OECD reuse terms on FRED not checked | strong in the literature (BoE SWP 848), feed unusable today | +0.85 pp, not scored |
| rejected: `emUsdCredit` | USD credit to emerging-market borrowers | fragility | % y/y | [BIS WS_GLI 4T](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_GLI/1.0/Q.USD.4T.N.A.I.B.771?format=csv&lastNObservations=1) | [BIS LBS claims on EMEs](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_LBS_D_PUB/1.0/Q.G.C.A.TO1.A.5J.A.5A.A.4T.N?format=csv&lastNObservations=1) (same host) | latest row | – | higher | 0 | quarterly, ~5.5 months | BIS | duplicates `globalUsdCredit` (correlation 0.84) | 8.7%, not scored |
| rejected: `chinaCreditGap` | China credit-to-GDP gap (BIS) | fragility | pp | [BIS WS_CREDIT_GAP CN C](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.CN.P.A.C?format=csv&lastNObservations=1) | bulk zip | latest row | – | higher | 0 | quarterly | BIS | HP-filter gap, peaked 2016 with no crisis | −7.7, not scored |
| rejected: `globalDsrBreadth` | Economies with DSR ≥ 2 pp above own average | fragility | % of economies | [BIS WS_DSR](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q..P?format=csv) | bulk zip | expanding own mean since 1999 | – | higher | 0 | quarterly | BIS | fails own test: reads 48% now, 20% in 2007 | 48%, not scored |
| rejected: `globalCreditBoom` | Economies with credit/GDP up ≥ 10 pp in 3 years | fragility | % | [BIS WS_CREDIT_GAP all](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q..P.A.A?format=csv&lastNObservations=13) | bulk zip | last − first of 13 rows | – | higher | 0 | quarterly | BIS | fails own test: jumps after crises on GDP falls | 9.5% (count), not scored |

The household and bank labels are 52 and 53 characters. The parse rule for `globalHouseholdBoom` was run today on the live API: T = 2026-Q2; 39 economies qualify for the count (Japan's house-price series ends at 2025-Q4, so it drops out), and none is in a boom (`scripts/live_hh.py`). BIS publishes `WS_TC` and `WS_SPP` on different days, which is why the rule fixes one common quarter T.

## 1. `globalHouseholdBoom`: the best-supported non-US slot

**Construction.** Greenwood, Hanson, Shleifer and Sørensen define the household "R-zone" as a three-year rise in household debt-to-GDP above the pooled 80th percentile (7.60 pp) together with a three-year log rise in real house prices above the 66.7th percentile (12.67%), cutoffs common to 42 countries over 1950–2016. Inside it, the chance of a crisis within three years is 36.8%, against about 7% normally. Their Table 7 tests breadth directly: the share of countries in the R-zone predicts a country's crisis with a coefficient of 76.6% (t 4.9), against 14.3% for the country's own status. A leave-one-out version gives almost the same result **[published test]** ([HBS WP 20-130 / JF 2022](https://dash.harvard.edu/server/api/core/bitstreams/42e2beac-33be-4900-9360-60acc202f180/content)). Two other studies find that rest-of-world credit predicts domestic crises beyond domestic credit, and one of them finds US credit growth itself insignificant for other countries' crises **[published test]** ([Cesa-Bianchi, Martin & Thwaites, BoE SWP 644](https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2017/foreign-booms-domestic-busts-the-global-dimension-of-banking-crises.pdf); [Bluwstein et al., BoE SWP 848](https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2020/credit-growth-the-yield-curve-and-financial-crisis-prediction-evidence-from-a-machine-learning.pdf)).

**The answers to Q1's design questions, all [judgment] from my tests on BIS data:**
- **Credit plus house prices, not credit alone.** Credit-only breadth jumps after crises because GDP falls: 60–87% of economies "boom" in 2009–11 and 50–79% in 2020. Requiring the house-price leg removes this without a separate guard. That is the answer to the GDP-denominator worry. Today's apparent booms are mostly that worry come true. Norway's credit grew 7.5% in three years while its GDP fell 2.3%; at its trend GDP growth its ratio would have fallen 22 pp. China's +8.7 pp becomes −12.4 pp at its own ten-year trend growth.
- **Household credit, not total private credit.** Tested on the same 40 non-US economies and country-quarters, the household version predicts crises better (AUC of the global share 0.85 against 0.78). It has also never read above 14% since 2009, against 20% (2015) and 18% (2021) for the private version. And it uses the paper's published cutoffs instead of mine.
- **Plain count, not GDP weights.** The GDP-weighted credit measure fell from 34.8% to 10.2% in one quarter because China slipped just under the cutoff. China, at 20% of ex-US GDP, would make the slot a second China indicator. The count has the same shape, and the paper reports GDP weights give similar results.
- **Not the DSR.** A share of economies with the DSR above its own average reads 48% today, its series high, against 20% in 2007-Q2. The drivers are Türkiye, Hong Kong, Brazil and Russia, where rate and inflation spikes push the DSR up, plus China's upward trend. That is not a credit boom.
- **House-price breadth alone** (share of the 40 economies with real house prices up ≥ 12.67% log over three years) correlates 0.76 with the household boom share (0.77 since 2000) but false-alarms where the boom share does not: 38% in 2015-Q4, 50% in 2021-Q4, and 21% today, driven by Portugal, Hungary, Russia and Spain, whose house-price rises are not credit-financed. It belongs inside the rule, not beside it. That answers Q2.

**Own crisis test** (Laeven–Valencia start dates read from [IMF WP/18/206](https://www.imf.org/-/media/files/publications/wp/2018/wp18206.pdf) Appendix Table 1; 40 non-US economies; country-quarters 1975–2014, excluding crisis years; outcome: a crisis within three years; linear probability model with year-clustered errors). The leave-one-out global share has coefficient **0.89 (t 3.7)**, against **0.11 (t 2.9)** for the economy's own boom flag. The global share's AUC is **0.85**. Crisis frequency by share bucket: 0–0.3% at ≤ 10%, 9.2% at 10–15%, 3.4% at 15–20%, 10.1% at 20–25%, 30.1% at 25–30% and 37.9% above 30%. It is not monotone below 20%, so the 5 → 30 scale, which scores 10–20% at 20–60, is generous in that range. **[judgment]** This reproduces the published ranking on the gauge's own feed. The honest limit is larger than the t-statistics suggest: 16 of the 22 crisis starts in this sample are 2007–08. With the 2007–08 outcomes removed, the global coefficient falls to 0.15–0.33 (t 1.7–2.9) and its AUC to 0.67–0.73, resting on the three Nordic crises of 1991. The ranking (global above own) survives every variant tried: 1980–2007 only, GDP weights, a panel of at least 20, data from 1995, without 1985–92, and clustering by country (t 5.3). On this feed the test is essentially one episode. The published GHSS test, over 42 countries and 1950–2016, is the stronger support **[judgment, from an independent re-estimation]**.

**Back-test** (share of 40-economy panel → score on 5 → 30):

| quarter | share | score | what followed |
|---|---|---|---|
| 1990-Q4 | 23.1 | 72 | Nordic crises 1991; peak share 46% in 1988–89 |
| 1996-Q4 | 10.5 | 22 | **missed** Asia 1997 |
| 1997-Q2 | 10.0 | 20 | **missed** Asia 1997, Russia 1998 |
| 2003-Q4 | 26.9 | 88 | early: the 2007–08 crises came 4 years later |
| 2006-Q4 | 32.3 | 100 | UK and US 2007, 16 panel economies in 2008 |
| 2007-Q2 | 32.3 | 100 | as above |
| 2010-Q4 | 2.9 | 0 | euro crises already dated 2008 by LV |
| 2011-Q2 | 2.7 | 0 | as above |
| 2019-Q2 | 5.0 | 0 | no crisis |
| 2019-Q4 | 2.5 | 0 | no crisis |
| 2026-Q2 | 0.0 | 0 | – |

**False alarms and misses.** By the prior audit's standard (a signal more than three years early is a wrong call), and counting quarters that score 50 or more (share ≥ 17.5%), 11 quarters were false alarms: 2001-Q2 to 2003-Q4 scored 50–88 with no panel crisis starting within three years. One more, 2008-Q1, fired after the crisis had begun. Of 42 quarters scoring 50 or more up to 2014, 29 were followed by a crisis in a panel economy within three years (13 false alarms, counting 2000-Q4, whose only follow-up was Argentina 2001, outside the household panel). None since 2008: the yearly maximum share has been 14% (2011), 10% (2015) and 2% (2021–22). The slot misses every 1994–2000 emerging-market crisis (12–19% before Mexico, Asia, Russia and Türkiye), because those ran on foreign-currency debt, not house prices. The basket's dollar and dollar-credit slots are the channel for that kind of crisis. **[judgment]**

**Overlap.** Quarterly correlation with US three-year credit growth is 0.60 (0.64 since 2000), with the BIS dollar credit outside the US 0.58, and with the OFR FSI −0.03 **[judgment]**. No historical window shows it seeing what the US slot missed: when the share peaked at 38–46% in 1988–89, US credit-to-GDP was also up 8–15 pp over three years (US slot score 35–97). Its case rests on the published global-versus-local result and on covering a future non-US boom, not on a past miss by the US slot.

**Today.** 0 of 39. Closest: Australia (household credit +5.7 pp, real house prices +11.3% over three years, below the +13.5% the log cutoff implies). Fast house-price rises without household credit: Portugal (+35.8%), Hungary (+32.0%), Russia (+26.3%), Spain (+25.1%). Fast household credit without house prices: Norway (+11.7 pp, prices +1.4%), India (+7.3 pp).

Details: `research_notes/Non-US coverage audit/breadth_backtest.md`.

## 2. `nonUsBankDrawdown`: wider bank-stock coverage, at a low weight

Baron, Verner and Xiong find, across 46 countries, that bank-stock crashes of 30% or more come before 74% of banking panics, on average 7.5 months ahead, and are followed by credit contractions even without a panic **[published test]** ([QJE 2021](https://dspace.mit.edu/handle/1721.1/134406); see `literature.md`). Their index data come from Datastream and Global Financial Data, both licensed. **Every free source found for non-US bank equity is licensed too.** FRED's Nasdaq indices for Developed Europe banks and Japan banks (daily from 2001-03-30) carry the same "Copyrighted: Pre-Approval Required" tag as the US index the basket already uses. The basket's rule (publish the drawdown, never the level) would carry over. That rule is the owner's call on risk, not a licence. The ECB, the Bank of Japan's API and OECD have no free bank-equity index. The ECB CISS financial-intermediaries part is a stress composite of the kind the prior audit dropped **[official narrative for the licence tags; judgment for the rest]**.

**Back-test** (mean of Europe and Japan drawdowns, % → score on 5 → 30; the US index on FRED starts in 2011):

| date | Europe | Japan | mean | score |
|---|---|---|---|---|
| 1996–97 | – | – | – | no data before 2001 |
| 2006-12-29 | 0.0 | 20.2 | 10.1 | 20 |
| 2007-06-29 | 5.6 | 19.5 | 12.6 | 30 |
| 2007-09-28 | 9.4 | 27.6 | 18.5 | 54 |
| 2008-09-15 | 39.8 | 26.0 | 32.9 | 100 |
| 2010-12-31 | 21.8 | 5.2 | 13.5 | 34 |
| 2011-06-30 | 13.3 | 16.6 | 15.0 | 40 |
| 2011-12-30 | 44.9 | 22.6 | 33.8 | 100 |
| 2019-06-28 | 22.7 | 23.5 | 23.1 | 72 |
| 2019-12-31 | 5.4 | 2.7 | 4.1 | 0 |
| 2026-12-15 | 23.2 | 24.5 | 23.8 | 75 |

**False alarms.** It was at or above 30 from February to August 2016 (peak 42), in December 2018 to February 2019 (37), March and July–November 2020 (40), and July and September–October 2022 (33), with no Laeven–Valencia crisis after any of them. Since May 2012 (the first full year of the US series) it scores 50 or more on 28% of trading days, against 19% for the US slot (30% against 18% counted from January 2012). It is coincident: Europe first passed a 20% drawdown on 2008-01-16, five months after the OFR FSI first exceeded 2 **[judgment]**. Its correlation with the US drawdown is 0.68 and with the OFR FSI 0.60 (weekly, 2012–26) **[judgment]**. It earns a place because it is the only non-US trigger with a published crisis test, and because today it says the bank-stock slide is global: Europe −23.2%, Japan −24.5%, UK −27.1%, US −23.1%. It does not earn more than 0.5.

Details: `research_notes/Non-US coverage audit/banks_em_china_tests.md`.

## What was looked at and not added

- **Italy–Germany 10-year spread (Q4).** Its level is almost uncorrelated with the OFR FSI (−0.05 monthly since 2000), so it is new information. But it did not lead 2008 (21 bp in June 2007, 71 bp at Lehman). It rose before the 2011 peak and then crossed 200 bp five more times with no banking crisis (2017, 2018–19, 2020, 2022–23, 2023). A wide spread also does not predict a higher FSI later (correlation −0.15 to −0.30 at 3–12-month leads). It works as a watch tile: 120 bp in November 2026, up from 80–89 bp in the summer **[judgment]** (`euro_trigger.md`).
- **China beyond the DSR (Q5).** The BIS credit gap (−7.7) is the HP-filter measure the prior audit removed for the US, and it peaked in 2016 with no crisis. Total social financing is published by the PBoC in timestamped files at changing paths, with definition breaks in 2018–19. The NBS query service returns HTTP 403 from outside China. No machine-readable official series exists for local-government financing vehicles. China sits in the household-boom panel, so a renewed China housing and credit boom would show there **[official narrative for the source checks; judgment for the verdict]**.
- **Emerging markets (Q6).** No keyless EM spread has 2007 history: FRED's ICE EM corporate index starts 2023-12-18 and is tagged pre-approval required **[official narrative]**. BIS dollar credit to EM borrowers (8.7%) and cross-border bank claims on EMs (10.3%) correlate 0.84 and 0.79 with the basket's existing `globalUsdCredit`. Cross-border credit has a published crisis signal **[published test]** ([BIS QR March 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm)), and the basket already holds its closest keyless form. IMF reserve data are keyless but marked "All Rights Reserved" **[official narrative]**. The correlations are mine **[judgment]**.
- **Global yield-curve slope.** It has the strongest literature after global credit (BoE SWP 848 ranks it in the top two) **[published test]**. Built from OECD data on FRED across 12 economies, it was inverted in 1989–90 and in 2023, and its correlation with the US curve is only 0.46. But it needs 24 FRED requests a run, the UK 3-month series stopped in January 2026, and Japan's starts in 2002. It is worth revisiting with a single bulk source.
- **Credit-only breadth and DSR breadth**: rejected on my own tests, see section 1.

## Is US-heavy defensible? (Q7)

For fragility, no. For triggers, acceptably, but on weaker grounds. Laeven and Valencia count 151 systemic banking crises in 1970–2017 and call them "rarely single-country events" **[official narrative]**. From their start dates, five of six multi-country waves began outside the US: early-1980s Latin America, the transition economies, the Nordics, Tequila, and Asia/Russia. The US was the origin only of 2007–08, jointly with the UK, and of the borderline 1988 savings-and-loan crisis, which did not spread **[judgment]**. US financial conditions do predict crises elsewhere: *low* VIX, *low* US corporate spreads and *low* US short rates, and rising US broker-dealer leverage, each predict non-US crises about as well as foreign credit does. US credit growth does not **[published test]** ([Cesa-Bianchi, Martin & Thwaites, BoE SWP 644, pp. 23–25](https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2017/foreign-booms-domestic-busts-the-global-dimension-of-banking-crises.pdf)). Those are loose-conditions readings, so they argue for global fragility measures, not for US triggers. The case for keeping the trigger group US-centred is weaker and indirect: the Fed rate, the dollar and US market stress carry the global monetary channel, and the trigger group already has its one global composite in the OFR FSI **[judgment]**. A US-centred fragility group is the clear weakness: US credit growth does not predict crises abroad, and the global boom share does. The OFR FSI is also more global than the basket's description suggests: by covariance, 45% of its variance since 2000 comes from its US part, 47% from other advanced economies and 8% from emerging markets **[judgment]**. The group split should stay at 55–60%. What should change is how much of the fragility weight looks abroad. Details: `us_weighting.md`.

## Effect on today's score

Baseline = the `ROUTINE.md` basket with the 2026-12-16 audit readings. Only the four changed slots differ.

| | weights (frag / trig) | fragility | trigger | headline | fragility share |
|---|---|---|---|---|---|
| `ROUTINE.md` basket | 9.5 / 7.5 | 118.6 / 9.5 = **12.5** | 239.0 / 7.5 = **31.9** | 357.6 / 17 = **21.0** | 55.9% |
| proposed | 10.5 / 7.75 | 118.6 / 10.5 = **11.3** | 258.6 / 7.75 = **33.4** | 377.2 / 18.25 = **20.7** | 57.5% |

Trigger arithmetic: 239.0 − 72.3 × 0.25 (US bank cut) + 75.4 × 0.5 (new slot) = 258.6. The headline stays in the "Calm" band. The new fragility slot adds weight at score 0 because no economy is in a household boom today, which is what the evidence says.

## Calibration choices that are judgment, not published test

1. Applying GHSS's annual-sample cutoffs (7.60 pp, 12.67% log) to quarterly BIS data over 12 quarters, and using BIS household credit (all lenders, % of GDP, adjusted for breaks) as their "household debt".
2. Excluding the US and the euro-area aggregate from the panel (members are counted one by one), and using the panel of whatever economies have both series each quarter (39 today, 13 in 1984–90).
3. Plain count instead of GDP weights, and the household-credit version instead of the total-private-credit version (chosen on AUC 0.85 against 0.78 and fewer post-2008 readings).
4. The parse rule's common quarter T: the latest quarter at least 30 economies share, and a 12-quarter window matched by `TIME_PERIOD`.
5. `globalHouseholdBoom` calm 5 → crisis 30, set from my crisis-frequency buckets, not from a published threshold.
6. Weight 1.5 for `globalHouseholdBoom` and the cut of `usCreditGrowth3y` to 2.0. The conservative alternative, given that the own test is essentially one episode, is weight 1.0 with `usCreditGrowth3y` kept at 2.5: fragility 10.5 of 18.25 again, and the same headline today, since both slots score 0.
7. `nonUsBankDrawdown` as the plain mean of Developed Europe and Japan; leaving out the UK, the EM index and Asia-Pacific.
8. Reusing the US slot's 5 → 30 levels for non-US banks, although the non-US series is noisier (scores 50+ on 28% of days against 19%).
9. Weight 0.5 for `nonUsBankDrawdown` and the cut of the US bank slot to 1.0.
10. Treating Laeven–Valencia start years as the crisis list, keeping their borderline cases, and transcribing them from the PDF table instead of the IMF spreadsheet, which this session could not download.
11. The crisis-test design: quarterly observations, 1975–2014, crisis window excluded, three-calendar-year outcome, linear model with year clusters.
12. Counting "waves" and their origins from LV start dates.
13. The watch-tile references for the Italy–Germany spread (150 / 300 bp).
14. Treating the Nasdaq drawdown-only rule as acceptable publication of a licensed series. That is the owner's risk decision, as it already is for the US slot.

## Open items before any change goes live

**Deviation from the brief:** neither addition has a fallback from a different institution. `globalHouseholdBoom` falls back to the BIS bulk files on `data.bis.org`, as the basket's five BIS slots already do. `nonUsBankDrawdown` falls back to FRED's `/data/` pages, as the US bank slot already does. A further point from the CMT test: a *low* OFR FSI and low US spreads predicted crises abroad years later, while the basket scores them as calm. That is a design question for a later audit, not a change proposed here. The cloud trigger's prompt is unchanged, and changing it needs the owner's OK. The routine would need two more BIS GETs and two more FRED GETs, plus the parse rules above. The BIS reuse terms page could not be found (two URLs returned 404, one 403). The basket already publishes five BIS-derived values, so this adds no new exposure, but the wording is unverified. All back-tests use today's revised data, not real-time vintages. To reproduce the figures: run `scripts/fetch.sh`, then `prep.py`, `breadth.py` and `breadth2.py`, then any analysis script (pandas required; set `BB_DATA` to choose the data folder). Notes and scripts: `research_notes/Non-US coverage audit/` (`breadth_backtest.md`, `banks_em_china_tests.md`, `euro_trigger.md`, `us_weighting.md`, `literature.md`, `data_sources.md`, `scripts/`).
