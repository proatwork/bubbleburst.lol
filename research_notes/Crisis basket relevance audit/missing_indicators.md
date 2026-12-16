# Missing indicators in the Bubble Burst crisis basket: gaps flagged by central banks and keyless feeds to fill them

Research date 2026-12-16. Every feed below was fetched in this session with curl (no key, no login) and the value shown is what the file returned. The basket being audited is ROUTINE.md section 2a. Candidates already rejected in `docs/research/financial-crisis-indicators.md` section 5 (VIX, NFCI headline, CRE prices/delinquency, EM spreads, private credit, Treasury liquidity, MOVE, cross-currency basis, Italy–Germany spread and others) are only revisited where something has changed.

## Q1. Which risks do the latest (Nov 2026 Fed, Oct 2026 IMF) stability reports flag that the basket cannot see?

### Takeaway
Both reports put **higher long-term yields / term premia and fiscal sustainability**, **an AI-led risk-asset correction**, **nonbank leverage (hedge funds, private credit/BDCs, life insurers)** and **cyber** at the top. The basket covers the equity correction (CAPE, bank drawdown, stress indices) but has no bond-market or term-premium gauge, no nonbank leverage gauge, nothing on Japan, and only indirect EM coverage (dollar, OFR FSI).

### Cited Findings
- Fed FSR Nov 2026 (data to 28 Oct 2026): Treasury yields "rose markedly" over the six months since May; equity P/E "well above its historical median"; HY spreads rose moderately but corporate spreads remain below long-run medians — [Fed FSR Nov 2026 overview](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-overview.htm)
- Same report: **hedge fund leverage reached its highest level since data collection began in 2013**, concentrated in a few large funds; leverage at the largest life insurers "stayed at historically high levels"; business debt-to-GDP "in the upper quartile of its historical range"; CRE refinancing risks "remained salient"; nontraded BDCs still have negative net flows — [Fed FSR Nov 2026 overview](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-overview.htm)
- Fed survey of 23 market contacts (Box 5.1): most-cited shocks were AI (valuations, AI cyber, AI financing), risk-asset correction, **higher long-term rates**, cyberattacks, **fiscal debt sustainability**, energy prices; cyber and fiscal sustainability rated most severe; fiscal concerns could "trigger a disorderly rise in yields"; fewer contacts cited private credit than in spring. Japan, EM and stablecoins are not mentioned — [Fed FSR Nov 2026, near-term risks](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-near-term-risks-to-the-financial-system.htm)
- IMF GFSR Oct 2026 ch.1: term premiums "at the upper end of historical ranges," especially for advanced-economy bonds; rollover risk "remains high"; the stress test assumes +300 bp long yields — [IMF GFSR Oct 2026 ch.1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf.md)
- IMF: **JGB market liquidity "continued to deteriorate"**, with yield volatility after the end of yield-curve control and wider bid-ask spreads at the long end — [IMF GFSR Oct 2026 ch.1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf.md)
- IMF: EM risk premiums back at "historically compressed levels"; median reserve adequacy of weaker EMs fell from 72% (Q1 2026) to 63% (Q2); frontier spreads widened ~60 bp when the Middle East war began in late Feb 2026, then retraced — [IMF GFSR Oct 2026 ch.1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf.md)
- IMF: direct lending "nearly $2 trillion globally"; of 10 BDCs with $300bn assets, four (~$90bn) have commitments above liquidity buffers; US bank loans to NBFIs +18% in 2026, bank exposure to PE/private credit firms +30%; hedge-fund gross equity positions plus margin loans rose from ~10% to ~15% of AE GDP; hedge-fund sovereign repo borrowing has "partly unwound without notable repo market pressure" — [IMF GFSR Oct 2026 ch.1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf.md)
- IMF: a US 10y yield above 4.5% together with compressed sovereign spreads is "historically unusual," last seen in 2007 — [IMF GFSR Oct 2026 ch.1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf.md)
- IMF press materials name three triggers: AI-related correction, higher yields, cyber; the report's focus is NBFIs — search-result summary of [IMF GFSR Oct 2026 launch page](https://www.imf.org/en/publications/gfsr/issues/2026/10/13/global-financial-stability-report-october-2026) (the press transcript returned HTTP 403, so not read directly)

### Inferences
- Biggest blind spot: **bond-market / term-premium risk** (top-3 in both reports, absent from the basket; the 10y–3m curve and Fed funds change do not measure it).
- Second: **nonbank leverage** (hedge funds, BDCs/private credit, life insurers). Public series exist but are short (OFR hedge fund data from 2013) — evidence base is thin.
- Third: **Japan** (JGB repricing, yen carry) and **global dollar credit/EM** — both improve non-US coverage.
- Stablecoins, CRE and cyber are not headline items in either report's text as read; cyber has no indicator.

### Gaps
- BoE FSR, ECB FSR (Nov 2026) and BIS Annual Economic Report 2026 were not opened (tool-call budget). The Fed overview page gave no numeric hedge-fund leverage or basis-trade size; the full PDF was not read.
- The "87% of contacts cited AI" figure appears only in secondary sources; not verified against the Fed text.

## Q2. Which candidates have a free keyless feed, and what do they read now? (ranked shortlist)

### Takeaway
Six candidates have working keyless feeds. Ranked by (gap importance × evidence × feed quality): (1) ACM 10y term premium, (2) BIS global USD credit growth to non-US borrowers, (3) Japan 10y JGB 12-month change, (4) Chicago Fed nonfinancial leverage subindex, (5) OFR hedge fund leverage (watch/tile, not scored), (6) US federal interest/receipts (slow, weak evidence). Current readings are mostly calm-to-moderate; none would move the score sharply.

### Cited Findings

**1. ACM 10-year Treasury term premium (NY Fed)** — fills bond-market/fiscal gap.
- Feed: `https://www.newyorkfed.org/medialibrary/media/research/data_indicators/ACMTermPremium.xls` (binary .xls, ~10 MB, sheets "ACM Monthly" and "ACM Daily", column `ACMTP10`; parse with `xlrd` as the CAPE step already does). Fetched: HTTP 200. Latest daily **0.537 pp on 14-Dec-2026**; latest monthly **0.630 pp, 30-Nov-2026**; monthly history from Jun 1961, range −1.38 to 5.21 — [NY Fed ACM file](https://www.newyorkfed.org/medialibrary/media/research/data_indicators/ACMTermPremium.xls)
- Fallback (different model, Kim–Wright, Fed Board): `https://fred.stlouisfed.org/graph/fredgraph.csv?id=THREEFYTP10` — **0.847 on 2026-12-11**, daily from 1990, range −0.66 to 2.52 — [FRED THREEFYTP10](https://fred.stlouisfed.org/graph/fredgraph.csv?id=THREEFYTP10). The two models differ in level, so the fallback should be scored on its own scale or only used for direction.
- Relevance: IMF says term premia at upper end of historical ranges; Fed contacts rank higher long-term rates and fiscal sustainability among top shocks — [IMF ch.1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf.md); [Fed FSR near-term risks](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-near-term-risks-to-the-financial-system.htm)
- Suggested levels: **0 → 2.0 pp, higher** (KW fallback: 0 → 1.5). Kim–Wright June readings: 1994 2.08, 2000 1.35, 2007 0.78, 2020 −0.59, 2025 0.57 (computed from the FRED CSV). Score now ≈ 27–32.
- Evidence class: **plausible, not a documented crisis predictor.** Term premium spikes are a trigger channel (disorderly yield rise) per the reports; I found no early-warning study with crisis AUC for it.

**2. BIS global liquidity: USD credit to non-bank borrowers outside the US, % y/y** — global, fills EM/dollar-funding gap.
- Feed: `https://stats.bis.org/api/v2/data/dataflow/BIS/WS_GLI/1.0/Q.USD.3P.N.A.I.B.771?format=csv&lastNObservations=1` — **8.05% y/y, 2026-Q2** (2026-Q1 7.30, 2025-Q4 8.66). EM-only variant `Q.USD.4T.N.A.I.B.771` — **8.71%, 2026-Q2** — [BIS WS_GLI](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_GLI/1.0/Q.USD.3P.N.A.I.B.771?format=csv&lastNObservations=1); [EM variant](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_GLI/1.0/Q.USD.4T.N.A.I.B.771?format=csv&lastNObservations=2)
- History from 1999-Q1 (110 quarters): peak **24.35 in 2007-Q2**, 19.3 in 2006-Q4, 12.3 in 2004-Q4; 3.7–8 in 2013–2021; low −4.2 in 2023-Q1 (from the full-series CSV).
- Evidence: BIS work (Aldasoro, Borio, Drehmann 2018) finds cross-border claims growth has a statistically significant AUC for banking crises with a noise-to-signal ratio "roughly equivalent" to the credit gap, though it catches fewer crises; foreign-currency debt growth "does not perform as well" — [BIS Quarterly Review Mar 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm). Note: the indicator tested there is cross-border claims (3-yr growth relative to GDP), not exactly this GLI series.
- Suggested levels: **5 → 20 % y/y, higher** (boom-side fragility). Score now ≈ 20. Lag ~6 months, same as other BIS series. Same API as the existing BIS indicators, so no new parsing.
- Evidence class: **moderately documented** (cross-border credit booms) — weaker than the credit gap, stronger than most market gauges.

**3. Japan 10-year JGB yield, 12-month change** — non-US, fills Japan/yen-carry gap.
- Primary: MOF Japan daily CSV, current month `https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme.csv` (header `Date,1Y,…,10Y,…,40Y`; trailing note lines to skip) — **10Y 2.621% on 2026/12/15**; full history `https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv` (from 1974; 10Y 1.961 on 2025/12/15) — [MOF current month](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme.csv); [MOF history](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv)
- 12-month change: **+66 bp** (2.621 − 1.961). Fallback monthly FRED `IRLTLT01JPM156N`: 2.64 Nov 2026 vs 1.805 Nov 2025 (+84 bp); peaked 3.05 Sep 2026 — [FRED IRLTLT01JPM156N](https://fred.stlouisfed.org/graph/fredgraph.csv?id=IRLTLT01JPM156N)
- Relevance: IMF flags deteriorating JGB liquidity and long-end volatility — [IMF ch.1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf.md). Context: BIS credit gap for Japan is **+4.99 pp (2026-Q2)**, above the 2-pp Basel buffer guide, unlike euro area (−15.7), UK (−16.2) and most others — [BIS WS_CREDIT_GAP](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.XM+JP+GB+5R+4T.P.A.C?format=csv&lastNObservations=1)
- Suggested levels: **0 → 150 bp, higher** (mirrors the Fed funds change scaling). Score now ≈ 44.
- Evidence class: **plausible only.** No modern-era crisis sample for JGB repricing; the case rests on Japan's role as the largest creditor nation and on carry-trade unwinds. Yen (FRED `DEXJPUS`, 161.33 on 2026-12-11) could be an alternative but its sign is ambiguous.

**4. Chicago Fed NFCI nonfinancial leverage subindex** — US, adds a weekly leverage/froth gauge not in the stress indices.
- Feed: `https://fred.stlouisfed.org/graph/fredgraph.csv?id=NFCINONFINLEVERAGE` — **−0.390 on 2026-12-11**, weekly from 1971 — [FRED NFCINONFINLEVERAGE](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NFCINONFINLEVERAGE)
- History (June readings): 1979 1.28, 1989 0.95, 2000 0.62, 2006 2.31, 2007 2.80 (series max 2.84 on 2007-08-31), 2021 −1.50, 2025 −0.58 (computed from the CSV).
- Evidence: the Chicago Fed says this subindex "best exemplifies how leverage can serve as an early warning signal for financial stress," citing its Letter "Detecting Early Signs of Financial Instability" — [Chicago Fed NFCI about](https://www.chicagofed.org/research/data/nfci/about) (the Letter itself was not opened).
- Note the broader `NFCILEVERAGE` (−0.023, 2026-12-11) peaked 3.95 in Feb 2009 — it is coincident with the crisis, so prefer the nonfinancial one — [FRED NFCILEVERAGE](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NFCILEVERAGE)
- Suggested levels: **−0.5 → 2.0, higher**. Score now ≈ 4.
- Evidence class: **documented by the producer**, one big out-of-sample hit (2007), US only. Partly overlaps the credit gap; the previous research rejected the headline NFCI as a duplicate of the OFR FSI, but this subindex is a different (slow, leading) object.

**5. OFR Hedge Fund Monitor: leverage of the 10 largest qualifying hedge funds (Form PF)** — nonbank leverage gap; recommend as a watch tile, not a scored input.
- Feed: `https://data.financialresearch.gov/hf/v1/series/timeseries?mnemonic=FPF-ALLQHF_GAVN10_LEVERAGERATIO_AVERAGE` (JSON `[date, value]`) — **19.25 (2026-06-30)**, down from 23.72 (2026-03-31) and 23.91 (2025-12-31); first value 15.55 (2013-03-31) — [OFR HFM API](https://data.financialresearch.gov/hf/v1/series/timeseries?mnemonic=FPF-ALLQHF_GAVN10_LEVERAGERATIO_AVERAGE)
- Related: hedge-fund repo borrowing `FPF-BORROW_REPO_SUM` **$3.382tn (2026-Q2)** vs $0.591tn in 2013-Q1; FICC sponsored repo `FICC-SPONSORED_REPO_VOL` **$1.231tn on 2026-10-30** (from 2020-05) — basis-trade proxies — [OFR HFM API repo](https://data.financialresearch.gov/hf/v1/series/timeseries?mnemonic=FPF-BORROW_REPO_SUM); [sponsored repo](https://data.financialresearch.gov/hf/v1/series/timeseries?mnemonic=FICC-SPONSORED_REPO_VOL). Mnemonic list at `https://data.financialresearch.gov/hf/v1/metadata/mnemonics`.
- Fed FSR: hedge fund leverage at its highest since 2013 — [Fed FSR Nov 2026](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-overview.htm)
- Suggested levels if scored anyway: 15 → 25 (higher); score now ≈ 42. But: quarterly, ~6 months lag, only 54 observations, no crisis in sample except March 2020.
- Evidence class: **plausible only** (no crisis-prediction track record).

**6. US federal interest payments / federal receipts** — fiscal-sustainability gap (slow).
- Computed from `https://fred.stlouisfed.org/graph/fredgraph.csv?id=A091RC1Q027SBEA` (federal interest payments, SAAR $bn) ÷ `https://fred.stlouisfed.org/graph/fredgraph.csv?id=FGRECPT` (federal current receipts) — **21.8% in 2026-Q3** (1328.8 / 6097.0); 21.1–21.4% through 2025–26; 2007 14.9, 2015 12.6, 2023 18.1; record **28.6% in 1985-Q2** — [FRED A091RC1Q027SBEA](https://fred.stlouisfed.org/graph/fredgraph.csv?id=A091RC1Q027SBEA); [FRED FGRECPT](https://fred.stlouisfed.org/graph/fredgraph.csv?id=FGRECPT)
- Also fetched: federal debt/GDP `GFDEGDQ188S` **121.2% (2026-Q2)** — [FRED GFDEGDQ188S](https://fred.stlouisfed.org/graph/fredgraph.csv?id=GFDEGDQ188S)
- Suggested levels: **15 → 28 %, higher**; score now ≈ 52.
- Evidence class: **plausible only** for an advanced-economy reserve-currency issuer; the 1980s peak did not produce a sovereign crisis. Better as a fundamentals tile.

**Re-checked and still not recommended**
- ICE BofA EM corporate OAS `BAMLEMCBPIOAS`: history still starts **2023-12-18** (latest 2.03 on 2026-12-15) — too short to calibrate; same 3-year window on `BAMLH0A0HYM2` (3.91) — [FRED BAMLEMCBPIOAS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLEMCBPIOAS)
- CRE delinquency `DRCRELEXFACBS` **1.48% (2026-Q3)**, max 11.99 (1991-Q1); CRE prices `COMREPUSQ159N` +8.8% (2026-Q2). Calm; covered by all-loan delinquency — [FRED DRCRELEXFACBS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRCRELEXFACBS)
- UK 10y gilt: BoE IADB keyless CSV works (`IUDMNZC` nominal 10y zero-coupon: **5.009 on 14 Dec 2026**) — [BoE IADB](https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom=01/Nov/2026&Dateto=now&SeriesCodes=IUDMNZC&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N); FRED monthly `IRLTLT01GBM156N` 5.20 (Nov 2026). Overlaps with term-premium candidate; no crisis track record.
- Stablecoin supply: DefiLlama keyless JSON `https://stablecoins.llama.fi/stablecoincharts/all` — **$280.5bn pegged-USD circulating on 2026-12-16** — [DefiLlama](https://stablecoins.llama.fi/stablecoincharts/all). Neither the Fed FSR overview nor IMF ch.1 text as read discusses stablecoins; no track record. Not recommended for the score.

### Inferences
- Simplest high-value swap: add **ACM term premium** (trigger group) and **BIS USD credit growth outside the US** (fragility group); both use parsing the routine already has (xlrd; BIS SDMX CSV).
- **JGB 12-month change** is the cleanest daily non-US trigger with a working primary + fallback.
- Weights: if ACM (0.75), BIS GLI (0.75) and JGB (0.5) are added, non-US weight rises from ~2.5/16 to ~3.75/18 (BIS GLI counts as global). Candidates to make room: `fundingSpread` (calm, and CP–bill sits beside OFR FSI funding sub-index) or lower `fedFundsRate` weight; this is a judgment call, not evidence-based.
- Expected effect today: scores ≈ ACM 27–32, GLI 20, JGB 44, NFCI nonfin leverage 4 — adding them leaves the composite roughly unchanged; they add coverage, not alarm.

### Gaps
- No keyless, long-history series for private credit, life-insurer leverage, basis-trade size before 2013/2020, or Treasury market liquidity found.
- No keyless EM sovereign spread (EMBI) with long history; BIS GLI EM variant is the substitute.
- Fed Z.1 HTML table URL tried (`/releases/z1/20261211/html/b101f.htm`) returned 404; Z.1 nonbank leverage was not obtained. Fed Data Download Program not tested.

## Q3. Which are documented crisis predictors versus only plausible; which improve global coverage?

### Takeaway
Only the BIS cross-border/global USD credit measure and the Chicago Fed nonfinancial leverage subindex have published early-warning support; term premium, JGB, hedge-fund leverage and fiscal interest burden are supported by current central-bank risk narratives, not crisis-prediction studies. Global coverage improves most from BIS GLI (global/EM) and JGB (Japan).

### Cited Findings
- BIS: household DSR is the strongest added early-warning indicator (threshold +1.4 pp over long-run average, ~70% of crises caught at ~20% noise-to-signal); cross-border claims significant but catch fewer crises than the credit gap; FX debt growth weak; credit plus property prices lowers noise-to-signal to as low as 11.8% — [BIS QR Mar 2018](https://www.bis.org/publ/qtrpdf/r_qt1803e.htm)
- Household DSRs (2026-Q2, BIS): US 8.1, UK 8.8, Japan 7.6, Korea 11.0, Canada 14.0, Australia 16.2 — [BIS WS_DSR](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.US+GB+JP+XM+CN+KR+CA+AU.H?format=csv&lastNObservations=1). (The earlier research rejected the household DSR as a duplicate of the private DSR; the BIS evidence suggests the household-specific DSR gap is a better predictor, so a swap — not an addition — could be revisited. Its signal is a deviation from the country's own long-run mean, not a level.)
- Chicago Fed: nonfinancial leverage subindex as early-warning signal — [Chicago Fed NFCI about](https://www.chicagofed.org/research/data/nfci/about)
- Credit gaps outside the US are mostly negative in 2026-Q2 (Canada −15.8, Korea −22.6, Sweden −31.0, France −12.7, Germany −3.6, Brazil 0.55, India 4.24, Japan 4.99) — [BIS WS_CREDIT_GAP](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.CA+AU+KR+FR+DE+IN+BR+SE+CH.P.A.C?format=csv&lastNObservations=1). The G20 aggregate code `G2` returned an SDMX error.

### Inferences
- Documented (some evidence): BIS global USD credit growth (via cross-border claims literature); NFCI nonfinancial leverage; household DSR gap (strongest, but US-only swap).
- Plausible only: ACM term premium, JGB change, hedge fund leverage, federal interest/receipts, stablecoins, UK gilts.
- A "major-economy credit gap" average would raise global coverage but would currently read calm (most gaps negative); Japan is the one major economy above the 2-pp guide.

### Gaps
- Did not open the Chicago Fed Letter "Detecting Early Signs of Financial Instability" or any study testing term premium or JGB yields as crisis predictors; no out-of-sample AUC figures found for them.
- Did not test BIS property-price gaps for other countries or a GDP-weighted global aggregate.
