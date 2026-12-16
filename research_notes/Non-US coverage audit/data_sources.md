# Non-US coverage audit: data sources

All URLs fetched on 2026-12-17 with `curl` (no key, no login, no browser). "Status" is the HTTP code returned that day. Values are what the fetch returned that day.

Tags: [published test] = backed by a peer-reviewed empirical test. [official narrative] = the source institution's own statement or documentation. [judgment] = my inference.

## A. Bank equity outside the US

### Takeaway

Yes, there is a usable source. FRED mirrors the Nasdaq regional bank indices: Europe, Developed Europe, UK, Japan, Emerging Markets, Developed Markets and Asia-Pacific. Each is daily from 2001-03-30 to 2026-12-15, keyless, and shows the 2007–09 crash clearly (66–84% peak-to-trough). These indices share one catch with the US index the gauge already uses (`NASDAQNQUSB3010`): FRED tags them "Copyrighted: Pre-Approval Required". So they are in exactly the same licence position as the incumbent, no better and no worse. If the owner accepts the existing rule ("publish only the computed drawdown, never the index level"), these indices fit the same template unchanged. That acceptance is the owner's own risk call, not clearance from Nasdaq. [judgment]

Recommended: `NASDAQNQDMEU3010` (Developed Europe banks), `NASDAQNQJP3010` (Japan banks) and `NASDAQNQEM3010` (EM banks), each scored as drop from its 12-month high. Use `NASDAQNQDMEU3010` rather than `NASDAQNQEU3010`: NQEU3010 mixes in emerging Europe, which rose about 10x from its 2001 base. [judgment]

The only fully unlicensed euro-area alternative is the ECB CISS financial-intermediaries contribution. It is a bank-stress composite, not a bank share price. Every other option is licensed (STOXX via Datastream, JPX TOPIX Banks) or does not exist (BoJ, OECD, IMF have no bank-sector share index).

The predictive basis is Baron, Verner & Xiong (QJE 2021): large bank-equity declines predict banking crises and credit contraction across 46 countries. [published test]

### Cited findings

- **FRED Nasdaq Developed Markets Europe Banks**: https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQDMEU3010. Status 200. Latest 2029.35 on 2026-12-15. History from 2001-03-30. 2007–09: peak 2007-04-20 (3178.06), trough 2009-03-09 (564.93), down 82%. Now 23.2% below its 12-month high (2026-09-07). Series page tag: "Copyrighted: Pre-Approval Required". [official narrative]
- **FRED Nasdaq Europe Banks**: https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQEU3010. Status 200. Latest 1957.28 on 2026-12-15. History from 2001-03-30. 2007–09: down 82%. Now 23.0% below its 12-month high. Notes: "Copyright © 2025, NASDAQ, Inc."; tag "Copyrighted: Pre-Approval Required". Includes emerging Europe (`NASDAQNQEMEU3010` went from 106.88 in 2001 to 1137.87). [official narrative]
- **FRED Nasdaq United Kingdom Banks**: https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQGB3010. Status 200. Latest 1398.09 on 2026-12-15. History from 2001-03-30. 2007–09: down 84% (peak 2007-07-17, trough 2009-03-09). Now 27.1% below its 12-month high. Same "Pre-Approval Required" tag. [official narrative]
- **FRED Nasdaq Japan Banks**: https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQJP3010. Status 200. Latest 2851.60 on 2026-12-15. History from 2001-03-30. 2006–09: down 69.6% (peak 2006-05-08, trough 2009-03-09; corrected after an independent re-check). Now 24.5% below its 12-month high (2026-09-03). Same tag. [official narrative]
- **FRED Nasdaq Emerging Markets Banks**: https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQEM3010. Status 200. Latest 1463.81 on 2026-12-15. History from 2001-03-30. 2007–08: down 66% (peak 2007-10-31, trough 2008-10-27). Now 6.3% below its 12-month high. Same tag. [official narrative]
- **FRED Nasdaq Developed Markets Banks** (includes the US): https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQDM3010. Status 200. Latest 2455.65 on 2026-12-15. History from 2001-03-30. 2007–09: down 78%. Now 21.2% below its 12-month high. Same tag. [official narrative]
- **FRED Nasdaq Asia-Pacific Banks**: `NASDAQNQASPA3010` and `NASDAQNQDMASPA3010`, both status 200, history from 2001-03-30, latest 2026-12-15 (1833.22 and 1972.43). Same tag. [official narrative]
- **FRED ids that do not exist** (status 404): NASDAQNQEUB3010, NASDAQNQDXUSB3010, NASDAQNQJPB3010, NASDAQNQEMB3010, NASDAQNQGBB3010, NASDAQNQEZB3010. The "B" suffix exists only for the US Benchmark index. No euro-area-only (EZ) or developed-ex-US bank index was found. FRED's search page (`/searchresults`) dropped the connection on every attempt, so the ids were found from "related series" links on the series pages and by guessing ids.
- **The US incumbent**, for comparison: https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQUSB3010. Status 200. Latest 3380.53 on 2026-12-15. History from 2011-05-23 only. Same "Copyrighted: Pre-Approval Required" tag. The regional indices have longer history than the US one. [official narrative]
- **Parsing note:** each regional CSV has about 110 rows with value "." (holidays). The parser must skip them. [official narrative]
- **ECB CISS, financial intermediaries contribution** (euro area, daily): https://data-api.ecb.europa.eu/service/data/CISS/D.U2.Z0Z.4F.EC.SS_FIN.CON?format=csvdata&lastNObservations=1. Status 200. Latest 0.0402 on 2026-12-15. History from 1999-01-01. Peak 0.194 on 2008-11-20 (0.193 on 2008-10-10, 0.158 on 2011-11-25). ECB-computed. ECB terms: "users of this website may make free use of the information obtained directly from it", with the ECB cited as source. It measures stress in the bank and financial sector, not a share price. The old key `SS_FI.CON` stopped on 2025-05-02; use the `SS_FIN` ("NEW CISS") key. [official narrative]
- **ECB FM, EURO STOXX Financials**: https://data-api.ecb.europa.eu/service/data/FM/M.U2.EUR.DS.EI.S1ESFNE.HSTA?format=csvdata. Status 200. Latest 426.39 for 2026-11 (monthly average). History from 1986-12. The daily key returned 404. This is financials, not banks: the full `FM/..EUR.DS.EI..` listing has no EURO STOXX Banks series. Series metadata: "EURO STOXX FINANCIALS EURO Equity Index, provided by DataStream". **Licensed (STOXX/Refinitiv): reject.** [official narrative]
- **Bank of Japan time-series API**: https://www.stat-search.boj.or.jp/api/v1/getMetadata?format=csv&lang=en&db=FM01. Status 200, keyless. The FM01–FM09 and MD01–MD03 databases have no share-price or TOPIX series. BoJ is not a source for bank equity. Licence: not checked (source rejected). [official narrative]
- **TOPIX Banks (JPX)**: not tested. JPX index data is licensed, and `NASDAQNQJP3010` already covers Japan. [judgment]
- **OECD share prices**: https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_FINMARK,/JPN.M.SHARE......?lastNObservations=1&format=csvfilewithlabels. Status 200, keyless. Latest Japan 247.461 for 2026-11. `ACTIVITY` is `_Z` ("Not applicable"): this is an all-share index only, with no financial or bank sector. Licence: not checked (source rejected). [official narrative]
- **IMF**: no sector share-price dataset known. Not tested. [judgment]

### Gaps

- No unlicensed bank share index exists for any non-US region. All Nasdaq series carry the same "Pre-Approval Required" tag as the US index the gauge already uses. Whether that tag also covers derived drawdowns is not stated on FRED. [judgment]
- There is no euro-area-only bank index. Developed Europe includes the UK, Switzerland and the Nordics.
- No single-country bank index exists on FRED except Japan, the UK and the US: `NASDAQNQCN3010`, KR, IN, BR, DE, FR, IT, ES, CA and AU all returned 404. Regional ids that do exist: `NASDAQNQLA3010` (Latin America) and `NASDAQNQNA3010` (North America), both from 2001-03-30. The EM banks index probably has a heavy China weight. [judgment]
- The Nasdaq history before each index's launch date is very likely back-calculated, not live. Nasdaq's launch dates were not checked. [judgment]
- CISS SS_FIN is a stress level, so it scores differently from a drawdown, and it is euro area only.

## B. Emerging markets: keyless substitute for EMBI spreads or IIF flows

### Takeaway

No keyless source gives EM sovereign spreads back to 2007. EMBI is JPMorgan-licensed, and FRED's ICE EM spreads keep only a rolling 3-year window. What does exist are two keyless, publishable BIS quantity series that cover 2007–09 and lag about 5.5 months:

1. **Preferred: `WS_GLI Q.USD.4T.N.A.I.B.771`**, US-dollar credit to non-bank borrowers in emerging and developing economies (EMDEs), % y/y. It uses the same flow and key layout as the gauge's `globalUsdCredit`, with `3P` (all non-US) swapped for `4T` (EMDEs). It is a fragility/boom measure. It peaked at +25% in 2007–08 and fell to −7% in 2009-Q2. [official narrative for the data; judgment for the choice]
2. **Alternative: `WS_LBS_D_PUB Q.G.C.A.TO1.A.5J.A.5A.A.4T.N`**, BIS-reporting banks' cross-border claims on EMDEs, annual growth (BIS-calculated, FX- and break-adjusted). It is the closest free stand-in for "portfolio and bank flows to EMs": +34.6% in 2007-Q4, −13.3% in 2009-Q2, and −7.6% in 2015-Q4. [official narrative for the data; judgment for the choice]

These two overlap heavily: both are cross-border credit to EMs and both turn at the same time. Pick one, not both. [judgment] Neither is a market-price trigger. They will not catch a fast EM spread blowout until about 5 months later. [judgment]

### Cited findings

- **BIS GLI, USD credit to EMDEs**: https://stats.bis.org/api/v2/data/dataflow/BIS/WS_GLI/1.0/Q.USD.4T.N.A.I.B.771?format=csv&lastNObservations=1. Status 200. Latest **8.713% y/y for 2026-Q2**. History from 1999-Q1. Values: 2007-Q4 24.8, 2008-Q2 25.1, 2008-Q4 6.0, 2009-Q2 −7.2, 2015-Q4 −0.5, 2016-Q2 −2.4. Series title: "USD denominated credit (bank loans & debt securities) to non-bank borrowers located in EMEs". Licence: see BIS licence below. Code `4T` = "Emerging market and developing economies", from the `CL_BIS_IF_REF_AREA` codelist in https://stats.bis.org/api/v2/structure/dataflow/BIS/WS_GLI/1.0?references=all (status 200). Dimension order: FREQ.CURR_DENOM.BORROWERS_CTY.BORROWERS_SECTOR.LENDERS_SECTOR.L_POS_TYPE.L_INSTR.UNIT_MEASURE. [official narrative]
  - For comparison, the incumbent `Q.USD.3P.N.A.I.B.771` is 8.052 for 2026-Q2. It rose less in 2007 (19.8) and fell less in 2009-Q2 (−3.9). [official narrative]
  - The bank-loans-only variant `Q.USD.4T.N.B.I.G.771` swings more: 36.3 (2007-Q4), −11.1 (2009-Q2), 6.982 (2026-Q2). [official narrative]
- **BIS LBS, cross-border claims on EMDEs**: https://stats.bis.org/api/v2/data/dataflow/BIS/WS_LBS_D_PUB/1.0/Q.G.C.A.TO1.A.5J.A.5A.A.4T.N?format=csv&lastNObservations=1. Status 200. Latest **10.31% y/y for 2026-Q2**. History from 1978-Q4. Values: 2007-Q4 34.61, 2008-Q2 26.8, 2008-Q4 3.67, 2009-Q2 −13.25, 2015-Q4 −7.58. Licence: see BIS licence below.
  - Key: `G` annual growth, `C` total claims, `A` all instruments, `TO1` all currencies, `A` all currency types, `5J` all parent countries, `A` all bank types, `5A` all reporting countries, `A` all counterparty sectors, `4T` EMDEs, `N` cross-border.
  - The banks-only counterparty variant (`...5A.B.4T.N`) is 10.17 now and −18.96 in 2009-Q2.
  - The structure came from https://stats.bis.org/api/v2/structure/dataflow/BIS/WS_LBS_D_PUB/1.0?references=all (status 200). [official narrative]
- **BIS licence** (applies to every BIS series in B and C): https://www.bis.org/terms_conditions.htm (status 200; also at https://www.bis.org/about/terms-conditions) says users may use Data Portal statistics "in accordance with the terms set out under the heading 'About BIS statistics'". The general clause for other BIS material allows reproduction "free of charge, provided the BIS is cited as the source", but it explicitly excludes Data Portal statistics. **The 'About BIS statistics' terms themselves were not found:** https://www.bis.org/statistics/about_stats.htm and https://www.bis.org/statistics/about.htm returned 404, https://www.bis.org/terms_statistics.htm returned 403, and https://data.bis.org/help/legal is a JavaScript app with no readable text. The gauge already publishes five BIS-derived values under these terms, so adding more does not change the licence position. [official narrative for the quoted text; judgment for the conclusion]
- **IMF SDMX API**: keyless. https://api.imf.org/external/sdmx/2.1/dataflow returned status 200 with no key. Reserves are in dataflow `IMF.STA:IL` (International Liquidity, v13.0.1); COFER also exists.
  - Data query: https://api.imf.org/external/sdmx/2.1/data/IMF.STA,IL/CHN..?lastNObservations=1 with header `Accept: application/vnd.sdmx.data+csv;version=1.0.0`. Status 200, 42 series.
  - Example: CHN `TRGMV_REVS` (total reserves incl. gold, USD, monthly) = 3,786,110,832,113 for **2026-M06**, so China's figure is about 6 months behind.
  - Dimensions: COUNTRY.INDICATOR.UNIT.FREQUENCY.
  - LICENSE field: "© International Monetary Fund Copyright. All Rights Reserved." It points to https://www.imf.org/external/terms.htm. That page was fetched (status 200), but its data-reuse clause was not extracted.
  - No EMDE aggregate was tested. [official narrative]
- **FRED ICE BofA EM Corporate Plus OAS**: https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLEMCBPIOAS. Status 200. Latest 2.03 on 2026-12-15. First row 2023-12-18. FRED's note: "Starting in April 2026, this series will only include 3 years of observations." Tag "Copyrighted: Pre-Approval Required" (ICE). EM HY (`BAMLEMHBHYCRPIOAS`) has the same window: 4.42 on 2026-12-15, first row 2023-12-18. **The earlier rejection stands:** the window is rolling, so 2007–09 history can never come back. [official narrative]
- **JPMorgan EMBI**: not on FRED; licensed. [judgment]

### Gaps

- No free, daily EM price signal (sovereign spreads, EM FX stress, portfolio flows) has 2007 history. IIF flows are member-only. [judgment]
- The BIS series are quarterly and about 5.5 months behind: 2026-Q2 data on 2026-12-17. Just before the next BIS release, the latest quarter will be more than 6 months old. That is the same publication pattern as the gauge's existing BIS indicators, which are listed as "5–6 months behind". [judgment]
- The IMF reserves route works without a key, but building an EM aggregate would mean summing many countries with uneven lags. Not pursued. [judgment]
- The ICE EM OAS series could serve as a live overlay without history, but its licence tag is the same "Pre-Approval Required". Not recommended. [judgment]

## C. China beyond the debt service ratio

### Takeaway

The only keyless, machine-readable, stable China sources with 2007–09 history are the BIS ones, and the gauge already trusts that host. Two of them add something the debt service ratio does not:

1. **`WS_CREDIT_GAP Q.CN.P.A.C`**: China credit-to-GDP gap. −7.68 pp for 2026-Q2, history from 1995-Q4. The credit-to-GDP gap is the BIS early-warning indicator for banking crises (Borio & Drehmann; Drehmann & Juselius). [published test] It was +25.4 in 2016-Q1, the peak of the China credit boom, and is negative now: China is deleveraging relative to its trend.
2. **`WS_TC Q.CN.P.A.M.770.A`** (private non-financial credit, % of GDP) and **`Q.CN.G.A.N.770.A`** (general government debt, % of GDP). A credit impulse can be derived from the private series: the 4-quarter change in the ratio now, minus the same change a year earlier. Now: +0.4 pp − 3.5 pp = −3.1 pp (2026-Q2). This is my derivation, not a BIS series. [judgment]

`WS_SPP Q.CN.R.771` (China real house prices, % y/y) is also keyless with history from 2006-Q2. Latest −6.95% for 2026-Q2.

Total social financing (TSF) from PBoC is fetchable but not robust. NBS property data is blocked or HTML-only. No machine-readable local-government financing vehicle (LGFV) source exists. Recommended: add the China credit-to-GDP gap; skip PBoC and NBS for the automated fetch. [judgment]

### Cited findings

- **BIS credit gap, China**: https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.CN.P.A.C?format=csv&lastNObservations=1. Status 200. Latest **−7.6847 for 2026-Q2**. History from 1995-Q4. Values: 2009-Q4 11.93, 2016-Q1 25.45, 2020-Q4 −1.71. Licence: see BIS licence in B. [official narrative for the data; published test for the indicator class]
- **BIS total credit, China private non-financial, % of GDP**: https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q.CN.P.A.M.770.A?format=csv&lastNObservations=1. Status 200. Latest **202.1 for 2026-Q2**. History from 1985-Q4. 4-quarter change: 27.0 pp (2009-Q4), 12.6 (2020-Q4), 0.4 (2026-Q2). Licence: see BIS licence in B. [official narrative]
- **BIS China general government debt, % of GDP (nominal value)**: https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q.CN.G.A.N.770.A?format=csv&lastNObservations=1. Status 200. Latest **101.7 for 2026-Q2**. History from 1995-Q4. 4-quarter change 7.0 pp now. It covers explicit government debt only. LGFV debt sits in the corporate sector. Licence: see BIS licence in B. [official narrative; LGFV point is judgment]
- **Other WS_TC China keys found** with wildcard `Q.CN.....` (all status 200, 2026-Q2):
  - households `Q.CN.H.A.M.770.A` 56.2
  - non-financial corporates `Q.CN.N.A.M.770.A` 145.8 (history from 2006-Q1 only)
  - total non-financial sector `Q.CN.C.A.M.770.A` 303.8
  - private credit from banks `Q.CN.P.B.M.770.A` 200.7

  Dimension order: FREQ.BORROWERS_CTY.TC_BORROWERS.TC_LENDERS.VALUATION.UNIT_TYPE.TC_ADJUST. The flow version is **2.0**, not 1.0. [official narrative]
- **BIS China real residential property prices, % y/y**: https://stats.bis.org/api/v2/data/dataflow/BIS/WS_SPP/1.0/Q.CN.R.771?format=csv. Status 200. Latest **−6.95 for 2026-Q2**. History from 2006-Q2. Values: 2008-Q4 −0.77, 2015-Q2 −7.33, 2024-Q4 −8.75. Licence: see BIS licence in B. [official narrative]
  - FRED mirror: https://fred.stlouisfed.org/graph/fredgraph.csv?id=QCNR628BIS. Status 200. Index from 2005-04-01. Latest 84.37 for 2026-04-01 (Q2). [official narrative]
- **PBoC TSF (Aggregate Financing to the Real Economy)**:
  - 2026 page: https://www.pbc.gov.cn/diaochatongjisi/116219/116319/2026ntjsj/shrzgm/index.html, status 200. The `http://` form 302-redirects to https.
  - Stock table (htm): https://www.pbc.gov.cn/diaochatongjisi/attachDir/2026/12/2026121418023110025.htm, status 200.
  - Stock table (xlsx): https://www.pbc.gov.cn/diaochatongjisi/attachDir/2026/12/2026121418365525012.xlsx, status 200, 16 KB.
  - Latest: **AFRE stock 470.67 trillion yuan, +7.0% y/y, 2026-11**. That is 2 weeks of lag: the file name timestamp is 2026-12-14.
  - The table states "In the calculation of AFRE, data are from the PBC,NFRA,CSRC,CCDC and NAFMII".
  - Year pages go back to 2000. No licence text was found on the page.

  [official narrative for the data; fragility points below are judgment]
- **NBS data portal (easyquery)**: https://data.stats.gov.cn/english/easyquery.htm?m=QueryData&dbcode=hgyd&... returned **403**, a WAF block with reason "UrlACL". https://data.stats.gov.cn/easyquery.htm?cn=A01 also returned 403, and https://data.stats.gov.cn/english/ returned 404. The data portal is blocked from this (non-China) network. Licence: not checked (source rejected). [official narrative]
- **NBS English press releases** (HTML text, not data): https://www.stats.gov.cn/english/PressRelease/202611/t20261117_1965879.html. Status 200. For January–October 2026: newly started floor space 370.36 mn m², −24.4% y/y; commercial building sales 5,855.0 bn yuan, −14.3%; real estate investment −21.6%. The figures are year-to-date cumulative and only in prose, so a parser would need regex on free text. Licence: not checked (source rejected). [official narrative]
- **FRED `CHNLOCOSTORSTM`**: status 404, does not exist. The nearest OECD CLI mirror, `CHNLOLITONOSTSAM`, is status 200 but **stops at 2024-01-01** (last value 101.38), so it is dead. [official narrative]

### Gaps

- **TSF fragility** [judgment]:
  - The file URLs are upload timestamps (`attachDir/2026/12/2026121418365525012.xlsx`), so a twice-daily fetch has to scrape the year page, then find the "存量" link, then parse a merged-cell table.
  - The year page path changes every year (`2026ntjsj`, and before that numeric ids).
  - The TSF definition was widened in 2018 and 2019 (local-government special bonds, ABS, loan write-offs, then all government bonds), so series before 2018 is not comparable.
  - Year pages exist for 2007–09, but a comparable growth-rate series is not on one sheet.
- **NBS**: the data API is blocked outside China, and the press releases are prose with year-to-date cumulative numbers. Not usable for an automated twice-daily fetch. [judgment]
- **Local-government financing**: no keyless machine-readable source. BIS government debt excludes LGFV debt. The IMF "augmented debt" estimates are only in Article IV PDFs. [judgment]
- **China data quality**: official credit and price data are smoothed and revised (the BIS house-price series moves far less than private surveys). BIS-hosted versions inherit this. Treat China readings as slow-moving context, not a trigger. [judgment]
- **Lag**: all BIS China series are 2026-Q2 on 2026-12-17, about 5.5 months behind. That is within the 6-month limit, with little margin.
