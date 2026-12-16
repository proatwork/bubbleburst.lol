# Q1–Q2. Global credit-boom breadth and house-price breadth: construction and back-test

Research date 2026-12-17. Tags: [published test], [official narrative], [judgment]; every back-test below is my own and counts as [judgment]. Fetched values carry their URL and date.

Data: BIS bulk files downloaded 2026-12-17 (`https://data.bis.org/static/bulk/WS_CREDIT_GAP_csv_flat.zip`, `WS_TC`, `WS_SPP`, `WS_DSR`; files inside are stamped 25–27 Nov 2026, latest quarter 2026-Q2), and the live SDMX API for today's readings. Scripts: `scripts/common.py`, `breadth.py`, `breadth2.py`, `corr.py`, `live.py`, `outcome.py`. The back-test runs on today's vintage: BIS revises credit and GDP, so real-time readings in 1997 or 2007 would have differed. [judgment]

Panel: the 44 economies in `WS_CREDIT_GAP` minus the US and the euro-area aggregate `XM` (members are counted one by one), so 42 economies for credit; 40 of them also have BIS real residential property prices (`WS_SPP`, value `R`, unit `628`). Saudi Arabia and Argentina have no house-price series. Coverage grows over time: 20–21 economies have both series in 1985–90, 26 in 1997, 33 in 2007, 40 from 2013. A fixed 20-economy panel with both series since 1987 (AT AU BE CA CH DE DK ES FI FR GB HK IE IT KR NL NO NZ SE ZA) is used as a robustness check.

## Takeaway

1. **The parent session's "credit boom outside the US" is mostly GDP arithmetic.** Norway's +20.4 pp comes from GDP falling 2.3% over three years while credit grew 7.5%; at trend GDP growth its ratio would have *fallen* 22 pp. China's +8.7 pp turns into −12.4 pp at its own ten-year trend growth. Saudi Arabia (+34% credit), India (+52%), Brazil (+39%) and Russia (+50%) show real credit growth, but in high-inflation or oil-GDP economies. [judgment, from WS_TC decomposition below]
2. **Credit-only breadth is a poor indicator.** It jumps after crises, because GDP falls (60–87% of economies "booming" in 2009–11 and 50–79% in 2020), and its GDP-weighted form swings on whether China sits just above or just below the threshold (34.8% in 2026-Q1, 10.2% in 2026-Q2 at a 10 pp cut). [judgment]
3. **The Greenwood "R-zone" form works on this feed.** Count an economy only when credit-to-GDP *and* real house prices rose fast over the same 12 quarters. The house-price leg removes the denominator jumps without a separate guard. Two versions were tested: total private credit (+8 pp, +15%, my cutoffs) and **household credit with Greenwood et al.'s own published cutoffs (+7.60 pp household credit/GDP, +12.67% log real house prices)**. Both read 0% today.
4. **Recommended: the household version, as a plain count share of 40 non-US economies.** On the same 40 non-US economies and country-quarters it predicts crises better (AUC of the global share 0.85 against 0.78, `scripts/hh_test.py`), it has no reading above 14% since 2009 (the private version reaches 20% in 2015 and 15% in 2021), and its cutoffs are published rather than mine. A plain count beats GDP weights: the same shape (correlation 0.92–0.94 in the private version), no knife-edge on China, and one feed fewer. Greenwood et al. report that GDP weights give similar results (their footnote 20). [published test for the construction; judgment for the choice]
5. **House-price breadth on its own adds nothing separate**: correlation 0.82–0.90 with the private-credit red zone and 0.76 (0.77 since 2000) with the household boom share, and more false alarms (house-price-only share at +12.67% log: 38% in 2015-Q4, 50% in 2021-Q4, 21% today). It belongs inside the boom rule. [judgment]
6. **DSR breadth fails** (reads 48% today, GDP-weighted, against 20% in 2007-Q2; see below). [judgment]

## Today's decomposition (2026-Q2, WS_TC private non-financial sector, adjusted for breaks)

`credit3y` and `GDP3y` are three-year nominal growth in local currency; GDP is implied as credit ÷ ratio. `Δ at trend GDP` recomputes the ratio change as if GDP had grown at its own average of the ten years before the window.

| economy | Δ credit/GDP, pp | credit 3y % | GDP 3y % | GDP trend 3y % | Δ at trend GDP, pp | real house prices 3y % |
|---|---|---|---|---|---|---|
| Norway | +20.4 | +7.5 | −2.3 | +20.7 | −22.1 | +1.4 |
| Saudi Arabia | +15.8 | +34.0 | +6.7 | +15.8 | +9.7 | n/a |
| India | +13.7 | +52.3 | +32.5 | +36.2 | +10.9 | +3.0 |
| Australia | +10.2 | +20.7 | +13.8 | +16.6 | +5.9 | +11.3 |
| Brazil | +9.4 | +39.2 | +25.1 | +24.6 | +9.8 | +2.9 |
| China | +8.7 | +18.7 | +13.6 | +26.8 | −12.4 | −19.5 |
| Russia | +7.1 | +50.2 | +40.0 | +27.8 | +17.1 | +26.3 |
| Czechia | +5.2 | +25.7 | +18.3 | +19.3 | +4.4 | +16.7 |
| euro area (XM) | −8.5 | +7.2 | +13.1 | +11.4 | −6.2 | +3.3 |
| US | −9.1 | +10.7 | +17.8 | +15.8 | −6.6 | −1.6 |
| Korea | −24.9 | +11.0 | +26.1 | +13.7 | −4.9 | −5.8 |

India's ratio jumped from 96.0 to 105.3 between 2025-Q1 and 2026-Q1. That is large for one year and may include a statistical break; not checked. [judgment]

Sources: [BIS WS_CREDIT_GAP, all economies, last 13 quarters](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q..P.A.A?format=csv&lastNObservations=13) (HTTP 200, 2026-12-17); [BIS WS_SPP real index, all economies](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_SPP/1.0/Q..R.628?format=csv&lastNObservations=13) (HTTP 200); [BIS WS_TC, private credit in USD](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q..P.A.M.USD.A?format=csv&lastNObservations=13) (HTTP 200); WS_TC bulk for local-currency credit.

## Constructions compared (share of the panel, %)

`cnt` = plain count share; `gdpw` = weighted by USD GDP three years earlier; `T` = credit threshold in pp; `trend` = also require the trend-GDP Δ ≥ T/2. `red` = credit Δ ≥ 8 pp and real house prices ≥ +15%.

| quarter | credit cnt T10 | credit gdpw T8 | credit gdpw T8 trend | house +15% gdpw | **red cnt** | red gdpw | red cnt, fixed 20 | DSR ≥ +2 pp gdpw | US Δ credit/GDP |
|---|---|---|---|---|---|---|---|---|---|
| 1990-Q4 | 44 | 74 | 63 | 72 | **52** | 69 | 50 | – | +2.4 |
| 1996-Q4 | 24 | 8 | 7 | 5 | **12** | 3 | – | – | +3.5 |
| 1997-Q2 | 26 | 11 | 8 | 6 | **19** | 4 | 20 | – | +3.8 |
| 2000-Q4 | 45 | 53 | 44 | 31 | **29** | 29 | 30 | – | +12.6 |
| 2003-Q4 | 36 | 38 | 24 | 42 | **24** | 25 | 25 | 0 | +12.6 |
| 2006-Q4 | 43 | 40 | 37 | 44 | **33** | 32 | 45 | 18 | +14.6 |
| 2007-Q2 | 52 | 46 | 39 | 45 | **39** | 34 | 55 | 20 | +16.9 |
| 2008-Q2 | 60 | 51 | 49 | 24 | **23** | 20 | 35 | 32 | +16.4 |
| 2009-Q2 | 71 | 65 | 53 | 8 | **6** | 4 | – | 23 | +10.0 |
| 2010-Q4 | 60 | 56 | 25 | 6 | **6** | 5 | – | 23 | −10.2 |
| 2011-Q2 | 50 | 54 | 18 | 7 | **5** | 5 | 5 | 25 | −13.8 |
| 2015-Q4 | 41 | 49 | 20 | 23 | **20** | 12 | 20 | 37 | −1.5 |
| 2019-Q4 | 17 | 12 | 8 | 5 | **8** | 1 | 5 | 36 | +1.1 |
| 2020-Q4 | 50 | 77 | 36 | 13 | **8** | 8 | – | 42 | +10.4 |
| 2021-Q4 | 36 | 38 | 36 | 28 | **15** | 15 | 20 | 39 | +6.2 |
| 2026-Q2 | 10 | 40 | 13 | 9 | **0** | 0 | 0 | 48 | −9.1 |

Fixed-panel cells marked – were not printed for that quarter. Highest yearly red-zone count share: 55% (1989), 42% (2007), 20% (2015), 18% (2021); 0% in 2023–25 and 3% in 2026.

### The 1996–97 miss
The red zone reads only 12–19% before the Asian crisis. Thailand, Malaysia, Indonesia and Korea had credit booms, but real house prices were flat or the series is missing (Indonesia from 2002), and Asia's crisis ran through short-term foreign-currency debt. Plain credit breadth at T10 reads 24–26%, no better. **No construction on these feeds flags 1997.** The gauge's dollar and global dollar-credit slots are the better channel for that kind of crisis. [judgment]

### False alarms
2000–2003 reads 24–31%: the booms in Spain, Ireland, the UK, Australia and others ran for seven years before 2007–08. Within a three-year horizon these readings are early, not wrong in kind. 2015 (20%) and 2021 (15–20%) are the genuine false alarms: no systemic wave followed. [judgment]

## Correlation with overlapping inputs (quarterly)

| | red cnt | red gdpw | credit gdpw T10 | credit cnt T10 |
|---|---|---|---|---|
| US credit/GDP 3y change, 1980–2026 | 0.54 | 0.44 | 0.31 | 0.46 |
| same, 2000–2026 | 0.73 | 0.74 | 0.36 | 0.52 |
| BIS GLI USD credit outside US, 1999–2026 | 0.56 | 0.49 | 0.15 | 0.26 |
| OFR FSI (quarterly mean), 2000–2026 | 0.03 | 0.10 | 0.37 | 0.46 |
| US real house prices 3y | 0.44 | 0.43 | −0.34 | −0.35 |

The red zone overlaps US credit growth heavily since 2000 (one synchronised boom), less over the longer sample. No historical window shows it seeing what US credit growth missed: in 1988–89, when the boom shares peaked, the US 3-year change was +8 to +15 pp; it was +2–3 pp only in late 1990, after the shares had fallen (independent re-check, 2026-12-17). [judgment]

## DSR breadth: rejected
Share of economies (GDP-weighted) whose private DSR is ≥ 2 pp above its own expanding mean since 1999 (needs 20 quarters, so it starts in 2004): 18% in 2006-Q4, 20% in 2007-Q2, 32% in 2008-Q2, then 23–48% every year since, with **48% today**, the series high. Today's drivers are Türkiye (+13.6 pp), Hong Kong (+10.6), Brazil (+10.1), Russia (+9.0), China (+4.0), Norway (+3.7) and Canada (+3.5): rate and inflation spikes, plus China's upward trend, not credit booms. One crisis in the sample, a trend problem, and a reading that would be at its maximum today while every credit measure is calm. Reject as a scored input. [judgment]

## Crisis-outcome tests against Laeven–Valencia (2018)

Crisis start years for the panel economies were read from Laeven & Valencia, IMF WP/18/206, Appendix Table 1 (PDF fetched 2026-12-17 from [imf.org](https://www.imf.org/-/media/files/publications/wp/2018/wp18206.pdf), text extracted with `pdftotext`), saved as `scripts/lv_crisis_starts.csv` (50 crisis starts, borderline cases kept). Australia, Canada, Hong Kong, New Zealand, Singapore and South Africa have no systemic banking crisis in the database; Saudi Arabia has no row in it at all. Sample: country-quarters 1975–2014 (so the 3-year window ends by 2017, the database's end), excluding the crisis start year and the three years after it. Outcome: a crisis starts in the country within the next three calendar years. All results [judgment] (my tests), unless marked.

**Own-country flag** (`scripts/outcome.py`, private-credit version, 42 economies incl. US, 3,878 country-quarters, 26 crises in sample):

| rule | share of quarters flagged | P(crisis in 3y \| flagged) | P(crisis \| not flagged) | crises with a flag in the 3 prior years |
|---|---|---|---|---|
| credit +8 pp & house prices +15% | 18.9% | 18.3% | 5.5% | 18 of 26 |
| credit +10 pp & +15% | 16.4% | 20.1% | 5.6% | 18 of 26 |
| credit +10 pp & +25% | 9.8% | 25.2% | 6.1% | 13 of 26 |
| credit +8 pp only | 33.9% | 14.3% | 4.7% | 20 of 26 |
| house prices +15% only | 26.5% | 15.3% | 5.3% | 19 of 26 |

Greenwood et al. report 37–45% for their R-zone over 1950–2016 with BVX crisis dates [published test]; this feed and LV dating give about half that, still three times the base rate.

**Global share, GHSS Table 7 analogue** (GHSS figures checked by me against the DASH PDF, Table 1 and Table 7, on 2026-12-17) (`scripts/hh_global_test.py`, household version, 40 non-US economies, 2,561 country-quarters, base rate 10.2%). Linear probability model, crisis within 3 years on own R-zone flag and the leave-one-out share of other economies in the R-zone, standard errors clustered by year:

| regressor | coefficient | t |
|---|---|---|
| own R-zone (0/1) | 0.107 | 2.9 |
| share of others in R-zone (0–1) | 0.887 | 3.7 |

AUC: global share 0.854, own flag 0.616. Greenwood et al. find the same ranking: global 76.6% (t 4.9) against local 14.3% for the household sector [published test]. Crisis rate by global share bucket: ≤ 10%: 0.0–0.3%; 10–15%: 9.2%; 15–20%: 3.4%; 20–25%: 10.1%; 25–30%: 30.1%; > 30%: 37.9%.

Which crises the global share flagged (maximum share in the three years before the start year): the 1988–93 group (Brazil 1990, the Nordics 1991, Hungary 1991, Poland 1992, India 1993: 38–46%) and the 2007–08 group (UK, US and 17 others: 33–35%). It missed the 1994–2000 emerging-market crises (Mexico 1994: 14%; Asia 1997: 12%; Russia, China, Colombia 1998: 19%; Türkiye 2000: 19%) and the US 1988 (15%).

**Caveat.** 16 of the 22 crisis starts in the household-test sample are 2007–08. An independent re-estimation (2026-12-17) gives, without the 2007–08 outcomes, a global coefficient of 0.15–0.33 (t 1.7–2.9) and AUC 0.67–0.73, resting on the three Nordic crises of 1991; the ranking global > own survives every variant (1980–2007, GDP weights, panel ≥ 20, from 1995, without 1985–92, country clusters t 5.3). On this feed the test is essentially one episode. The tests rest on at most two independent global episodes (late 1980s and mid-2000s). Every country-quarter in 2005–07 counts as an observation, but they are one event. The t-statistics overstate the evidence; the honest summary is "two for two on synchronised advanced-economy booms, nothing on EM currency crises." [judgment]

## Calibration proposal: `globalHouseholdBoom` (household R-zone share, ex-US)

calm **5** → crisis **30**, direction higher. The crisis rate is near zero up to 10% and jumps above 25%. Readings scored on this scale (40-economy panel, ex-US, `scripts/hh_calib.py`): 1990-Q4 72, 1997-Q2 20, 2000-Q4 63, 2003-Q4 88, 2006-Q4 100, 2007-Q2 100, 2008-Q2 18, 2010-Q4 0, 2011-Q2 0, 2015-Q4 0, 2019-Q4 0, 2021-Q4 0, **2026-Q2 0**. Yearly maximum share: 46% (1988–89), 35% (2007), 14% (2011), 10% (2015), 2% (2021–22), 0% (2023–26). Since 1990 the share is ≥ 20% in 23% of quarters, almost all in 2000–08. False alarms by the prior audit's three-year standard: of 42 quarters up to 2014 scoring ≥ 50, 30 were followed by a panel crisis within three years; the 12 that were not are 2001-Q2 to 2003-Q4 (three to six years before 2007–08) and 2008-Q1 (after the crisis began). Counting only crises in household-panel economies, 2000-Q4 (followed only by Argentina 2001) is a 13th false alarm. None since 2008. [judgment]

Today (live API, T = 2026-Q2, `scripts/live_hh.py`): **0 of 39**; Japan drops out because its house-price series ends at 2025-Q4. Closest: Australia (household credit +5.7 pp, house prices +10.7 log points, +11.3%). The house-price figures in the next sentence are 100 × log changes. Fast house-price rises without household credit: Portugal +30.6%, Hungary +27.8%, Russia +23.3%, Spain +22.4%, Poland +17.2%. Fast household credit without house prices: Norway +11.7 pp (house prices +1.4%), India +7.3 pp (+3.0%).

Correlation of the share with overlapping inputs, quarterly 1985–2026 (2000–2026): US credit-to-GDP 3-year change 0.60 (0.64); BIS GLI dollar credit outside the US 0.58 (0.62); OFR FSI −0.03. [judgment]

## Gaps
- Back-test on revised data, not real-time vintages.
- Panel composition changes over time; the fixed 20-economy panel gives the same shape but cannot see EMs before the 2000s.
- Laeven–Valencia dates were transcribed from the PDF table; the IMF's xlsx was not downloaded. The household-credit series starts later than total credit for many economies (14 economies with both legs in 1985–90, 22 in 1997, 32 in 2007).
- GHSS use annual data and the log change; this audit applies their annual-sample cutoffs to quarterly BIS data, a judgment call.
