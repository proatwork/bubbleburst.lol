# Q4. Does the Italy–Germany 10-year spread earn a trigger slot?

Research date 2026-12-17. All series fetched today with curl, no key. Analysis in pandas on the files as downloaded: `scripts/btp.py` in this folder. Tags: [published test], [official narrative], [judgment]; my own back-tests count as [judgment]. A fetched value carries its URL and date (2026-12-17) instead of a tag.

## Takeaway
No scored slot. The spread carries information the OFR FSI does not (level correlation −0.05), but it is a sovereign-stress gauge for one channel, not a leading indicator of banking crises. It did not lead 2008 (21 bp in June 2007, 71 bp at Lehman), it led the 2011 euro-area peak by about four months, and it then crossed 200 bp five more times (2017, 2018–19, 2020, 2022–23, 2023) with no banking crisis. One hit, five false alarms. It reads 120 bp now (November 2026), up from 80–89 bp over the summer. It is a reasonable candidate for an unscored watch tile if the page wants a euro-area reading. [judgment]

## Cited findings
- Feed, primary: ECB Data Portal, long-term interest rates for convergence purposes, monthly, 10-year, keyless SDMX CSV. Italy `https://data-api.ecb.europa.eu/service/data/IRS/M.IT.L.L40.CI.0000.EUR.N.Z?format=csvdata`, Germany `…/IRS/M.DE.L.L40.CI.0000.EUR.N.Z?format=csvdata`. HTTP 200 today. History from 1991-03 (Italy). Latest 2026-11: Italy 4.497%, spread **120 bp**. Columns `TIME_PERIOD`, `OBS_VALUE`. Lag: about two weeks after month end.
- Fallback, different host: FRED (OECD MEI) `IRLTLT01ITM156N` and `IRLTLT01DEM156N`. HTTP 200 today; Italy's latest is 2026-10 (4.68%), so FRED runs one month behind the ECB.
- Licence: the ESCB reuse policy (read 2026-12-17) offers its statistics "free of charge … irrespective of any subsequent commercial or non-commercial use", on condition that they are not modified, and the right "does not apply to third-party data". The ECB disclaimer allows modified data if the modification is stated explicitly; its examples are seasonal adjustment and growth rates, not spreads. Publishing the spread labelled as derived from ESCB data rests on the disclaimer, not the reuse policy. [official narrative] ([ESCB reuse policy](https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html); [ECB disclaimer](https://www.ecb.europa.eu/services/disclaimer/html/index.en.html))
- Correlation with the OFR FSI, monthly, 2000-01 to 2026-11 (323 months): level −0.05; 12-month change 0.31; with the FSI's "Other advanced economies" component, level 0.03, 12-month change 0.34. Leads: corr(spread_t, FSI_t+k) for k = 3, 6, 12 months is −0.15, −0.23, −0.30, so a wide spread does not predict a higher FSI later. [judgment]
- Episode table (monthly average):

| month | spread, bp | OFR FSI | FSI "other advanced" part |
|---|---|---|---|
| 2007-06 | 21 | −4.34 | −2.21 |
| 2008-09 (Lehman) | 71 | 11.65 | 4.72 |
| 2009-03 | 144 | 14.02 | 7.29 |
| 2010-11 | 165 | 0.69 | 0.80 |
| 2011-07 | 272 | 0.38 | 0.57 |
| 2011-11 (euro peak) | 519 | 5.28 | 3.33 |
| 2018-11 (Italian budget) | 308 | −1.64 | −0.95 |
| 2020-03 | 209 | 6.12 | 2.43 |
| 2022-10 | 235 | 2.93 | 1.83 |
| 2026-11 | 120 | −1.41 (Dec 14) | −0.19 |

- Episodes above 200 bp since 1999: 2011-07 to 2014-02 (max 519), 2017-02 to 2017-04 (209), 2018-06 to 2019-08 (308), 2020-03 to 2020-05 (228), 2022-05 to 2023-01 (235), 2023-10 (206). Percentiles since 1999: median 120, 75th 171, 90th 266. [judgment]

## Inferences
- The spread's 2011 signal is real but the OFR FSI's November 2011 monthly mean (5.28) already scores 100 on the basket's −2→5 scale, and the FSI's "other advanced economies" block rose with it. In a two-group gauge, the spread would add a second, noisier reading of the same episode. [judgment]
- If wanted on the page: watch tile "Italy–Germany 10y spread", calm reference 150 bp, stressed 300 bp, monthly. Not scored. [judgment]

## Gaps
- Daily data: not searched. The monthly convergence yields were used, so the lead/lag test is monthly and a daily feed (and its licence) remains unchecked.
- Not tested: whether the spread predicts *Italian bank* equity falls (no free Italian bank index; see `data_sources.md`).
