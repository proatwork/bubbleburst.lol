# Q3, Q5, Q6 and the global yield curve: my own checks on the feeds in `data_sources.md`

Research date 2026-12-17. Every URL below was re-fetched by me today (HTTP 200) after the sources agent reported it. Tags: [published test], [official narrative], [judgment]; my back-tests are [judgment]. Scripts: `scripts/banks.py`, `scripts/em_curve.py`.

## Q3. Bank equity outside the US

### Takeaway
There is a usable feed, and it is licensed on the same terms as the US bank index the basket already uses. FRED carries Nasdaq bank indices for Developed Europe (`NASDAQNQDMEU3010`), Japan (`NASDAQNQJP3010`), emerging markets (`NASDAQNQEM3010`) and the UK (`NASDAQNQGB3010`), daily from 2001-03-30. FRED tags every one "Copyrighted: Pre-Approval Required" and the series page reads "Copyright © 2025, NASDAQ, Inc." The basket's existing rule (publish only the computed drawdown, never the level) carries over, but that rule is the owner's risk call, not clearance from Nasdaq. No free, unlicensed bank-*equity* index for the euro area, Japan or EM was found. [official narrative for the licence tag; judgment for the risk call]

As an indicator, an average of the European and Japanese drawdowns behaves like the US slot: coincident, with false alarms. It adds geographic breadth, and it gives the gauge its first bank-equity reading through 2007–09 (the US index on FRED starts in 2011). [judgment]

### Cited findings
- Latest (2026-12-15), % below the 365-day high: Developed Europe **23.2**, Japan **24.5**, EM 6.3, UK 27.1, US 23.1. Europe+Japan average **23.8** (23.84 unrounded, score 75.4).
- Baron, Verner & Xiong use a 30% bank-equity decline. The crash came before the panic in 74% of panic crises (69 of 93), on average 7.5 months earlier, across 46 countries. Their index data come from Datastream and Global Financial Data, both licensed. [published test; see `literature.md` Q6]
- Drawdown readings at stress dates (% below 365-day high):

| date | Europe | Japan | Europe+Japan | US |
|---|---|---|---|---|
| 2007-06-29 | 5.6 | 19.5 | 12.6 | – |
| 2007-08-31 | 11.8 | 25.2 | 18.5 | – |
| 2008-03-31 | 21.6 | 28.6 | 25.1 | – |
| 2008-09-15 | 39.8 | 26.0 | 32.9 | – |
| 2009-03-09 | 79.0 | 56.3 | 67.6 | – |
| 2011-11-30 | 44.0 | 23.8 | 33.9 | 23.9 |
| 2016-02-11 | 40.4 | 39.3 | 39.9 | 27.6 |
| 2018-12-31 | 38.4 | 32.1 | 35.2 | 24.5 |
| 2020-03-31 | 43.2 | 27.6 | 35.4 | 41.2 |
| 2022-09-30 | 38.2 | 27.0 | 32.6 | 32.8 |
| 2023-03-20 | 14.9 | 15.4 | 15.2 | 30.8 |
| 2026-12-15 | 23.2 | 24.5 | 23.8 | 23.1 |

- Episodes with the Europe+Japan average ≥ 30 (the slot's crisis level): 2008 (from 14 Aug), 2010 (June), 2011–12 (Sep 2011–Jan 2012, May–Jun 2012), 2016 (Feb–Aug, peak 42.0), Dec 2018–Feb 2019, 2020 (Mar, Jul–Nov), 2022 (Jul, Sep–Oct). Episode boundaries corrected after an independent re-check. By Laeven–Valencia dating (euro crises in 2008), 2008 was coincident and 2010, 2011–12 and 2012 were false alarms too; under BVX/JST dating of separate 2010–12 euro-area crises they are hits. False alarms under any dating: 2016, 2018, 2020, 2022. The US slot over 2012–26 crossed 30 in 2020, 2022 and on 5 days in March 2023 (SVB, a hit), so it has a similar profile with one more hit. [judgment]
- Not a leading signal in 2007: Europe first crossed a 20% drawdown on 2008-01-16, five months after the OFR FSI first exceeded 2 (2007-08-15). [judgment]
- Weekly correlations 2012–2026: Europe+Japan vs US drawdown 0.68; vs OFR FSI 0.60. Over 2002–2026, Europe+Japan vs OFR FSI 0.73. [judgment]
- Euro-area alternative without a licence: ECB CISS financial-intermediaries contribution, `https://data-api.ecb.europa.eu/service/data/CISS/D.U2.Z0Z.4F.EC.SS_FIN.CON?format=csvdata` (0.0402 on 2026-12-15 per the sources agent). It is a piece of the CISS, which the prior audit dropped for its 0.87 correlation with the OFR FSI, so it is not proposed. [judgment]

### Proposal
`nonUsBankDrawdown`: average of the Developed Europe and Japan drawdowns from their own 365-day highs, calm 5 → crisis 30 (same as the US slot), trigger, weight 0.5, with the US slot cut from 1.25 to 1.0. Today: 23.84 → score 75.4. The EM index is left out: EM bank crashes in the sample (2008, 2011, 2016, 2020) all came with Europe's, and its 6.3 today would dilute a signal driven by different banks. [judgment]

## Q6. Emerging markets: no new slot

- No keyless EM spread with 2007 history: FRED `BAMLEMCBPIOAS` starts 2023-12-18 and is ICE-licensed. The prior rejection stands.
- BIS dollar credit to EME non-banks, `https://stats.bis.org/api/v2/data/dataflow/BIS/WS_GLI/1.0/Q.USD.4T.N.A.I.B.771?format=csv`: 8.71% y/y in 2026-Q2. BIS cross-border bank claims on EMEs, `https://stats.bis.org/api/v2/data/dataflow/BIS/WS_LBS_D_PUB/1.0/Q.G.C.A.TO1.A.5J.A.5A.A.4T.N?format=csv`: 10.31% in 2026-Q2, history from 1978.
- Overlap with the slot the basket already has (`globalUsdCredit`, all non-US borrowers), quarterly 1999–2026: GLI non-US vs GLI EME 0.84; vs LBS EME 0.79; GLI EME vs LBS EME 0.86. Readings: 2007-Q2 24.4 / 18.1 / 24.7; 2008-Q2 13.3 / 25.1 / 26.8; 2026-Q2 8.1 / 8.7 / 10.3. [judgment]
- Aldasoro, Borio & Drehmann tested cross-border credit and found a usable crisis signal [published test]. The basket's GLI slot is the nearest keyless form of it, so an EME-only copy would double-count. The one place LBS beats the GLI is history (1978 against 1999): useful for back-tests, not for a second scored slot. [judgment]
- Cesa-Bianchi, Martin & Thwaites find the foreign-credit effect is not significant for emerging markets, and that loose US conditions (low VIX, low spreads, low short rates) predict crises abroad about as well as foreign credit [published test]. No EM-specific keyless series adds to that. [judgment]

## Q5. China beyond the DSR: nothing to add

- BIS China credit gap (`WS_CREDIT_GAP/1.0/Q.CN.P.A.C`): −7.68 in 2026-Q2; history from 1995-Q4; it peaked at +25.4 in 2016-Q1 and no LV crisis followed. It is the same HP-filter measure the prior audit removed for the US. [judgment]
- China real house prices (`WS_SPP Q.CN.R.771`): −6.95% y/y in 2026-Q2 and −19.5% over three years (my live pull of `WS_SPP/1.0/Q..R.628`). China is in the household R-zone panel, so a renewed China boom would show there.
- Total social financing (PBoC) is fetchable but sits in timestamped files at changing paths, with definition changes in 2018–19. NBS easyquery returns HTTP 403 from outside China. No machine-readable official LGFV series. Not suitable for a twice-daily GET. [official narrative from the sources agent; not re-fetched by me]
- A credit impulse derived from BIS WS_TC (change in the 4-quarter change of credit/GDP) reads −3.1 pp. It is no BIS series, has no crisis test for China, and China has no LV systemic crisis after 1998, so it cannot be calibrated. [judgment]

## Global yield-curve slope: the runner-up, not now

- Bluwstein et al. (BoE SWP 848) rank the global slope and global credit as the two strongest crisis predictors in 17 countries, 1870–2016 [published test].
- Built from OECD data on FRED (`IRLTLT01xxM156N` minus `IR3TIB01xxM156N`, 12 economies: DE GB JP FR IT CA AU ES NL SE CH KR), the ex-US average reads +0.85 pp (2026-11). It was inverted in 1989–90 (−2.1 in Dec 1989, before the Nordic and Japanese crises) and in mid-2023 (−0.5), but positive in 2006–07 (+0.15 to +0.45) while the US curve was inverted. Monthly correlation with the US 10y–3m since 1982: 0.46. [judgment]
- Why not now: 24 FRED requests per run (the 24 downloads today took over two minutes); the UK 3-month series stopped at 2026-01, so only 11 economies have current data; Japan's 3-month series starts in 2002; the OECD reuse terms for these FRED copies were not checked. Fix the feed first (one bulk source) before scoring it. [judgment]
