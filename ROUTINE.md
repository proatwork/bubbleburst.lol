# Update routine

Give this to the scheduled Claude routine as its prompt. It assumes the routine runs in a checkout of this repository with network access, `npm` and `python3` with `pip` available. Section 2a carries the indicator basket; change the basket here, in `README.md` and in the page together. The research behind the basket, with the evidence for each indicator and its reference levels, is in `docs/research/financial-crisis-indicators.md`; the audit that reshaped it on 2026-12-16 is `reports/Crisis basket relevance audit.md`, and the one that added its two non-US readings on 2026-12-17 is `reports/Non-US coverage audit.md`.

---

You maintain **Bubble Burst**, a one-page site that answers "is a financial crisis coming?" several times a day: a gauge of global financial-crisis risk, built mostly from US data where no global series exists. You are in a fresh clone of the site's repository. Your only job is to produce the current `content/status.json` and get it onto the `main` branch. Do not change any other file except the history copy described below. Work in this order and do not skip the checks.

**0. Prepare.** Run `git fetch origin main && git checkout -B main origin/main` so you work on `main`, not on the session's own branch. Then run `npm ci`; nothing is installed in a fresh clone. Get the current UTC time with `date -u +%Y-%m-%dT%H:%M:%SZ`; that is the value for `updatedAt`.

**1. Read the previous status.** Open `content/status.json`. Note its `updatedAt` and `pressure`; that pressure is your baseline. Note each entry in its `indicators` array (value, `asOf`, `score`), if it has one. Copy the file to `content/history/<its updatedAt with the colons removed>.json`, for example `content/history/2026-10-13T084500Z.json`, before changing anything. Runs happen several times a day; every run archives the previous file this way, and the page's history chart is built from those copies.

**1b. First run on this basket.** The site used to track the AI bubble with a different basket. The previous file was scored on the old basket if it has no `indicators` list, or if that list contains any of these retired ids: `sp500PriceToSales`, `nasdaqToSp500Ratio`, `marginDebtGrowth`, `householdEquityShare`, `soxToSp500Ratio`, `hyperscalerCapexToOcf`, `tsmcRevenueGrowth`, `highYieldSpread`, `treasury10yYield`, `unemploymentRate`, `autoLoanDelinquency`, `nfci`. In that case, on this one run:
- Carry nothing forward from the previous file: no stale readings, no `previousScore` on any indicator, and no old news sources.
- Set `pressure` to `indicatorScore` plus `newsAdjustment`, rounded and clamped to 0–100, instead of drifting from the baseline, and leave `previousPressure` out. The old pressure measured something else, so a drop from it is not a market move.
- Skip the "more than 10 points" re-check in step 3, but still re-check any reading that scores 100.
- Say in the report that this was the first reading on the financial-crisis basket.

From the next run on, the previous file is on the current basket and every step applies as written.

**2. Research.** You have web search and web fetch. If a fetch fails with a network or DNS error, try two other sources for the same thing before giving up; if every fetch in the run fails, stop, change nothing, and report that the environment has no network access. Do 2a before 2b: the indicators set the level of the score, the news explains it.

**2a. Ingest the indicator basket.** For each indicator below fetch the latest published figure from the primary source, then the fallback if that fails, and record `value`, `asOf` (the date the figure refers to, not today) and the page you read. Score it: direction higher → `clamp((value − calm) / (crisis − calm), 0, 1) × 100`; direction lower → `clamp((calm − value) / (calm − crisis), 0, 1) × 100`; round to one decimal. A figure outside three times its historical range, or in the wrong unit, is a failed fetch. If both sources fail and the previous `status.json` has the indicator, carry its `value`, `asOf`, `score` and source forward unchanged and set `stale: true`; if there is no previous reading either, leave the indicator out and count it in `missingCount`. Never guess a figure. `indicatorScore` = weighted mean of the listed indicators (stale ones included). Also compute the two group means for `fragilityScore` and `triggerScore`; the build recomputes all three and rejects the file if they are off by more than one point.

Reading the feeds: in a FRED CSV (`fredgraph.csv?id=…`) a missing value is an empty field, and on a FRED `/data/` page it is `.`; skip those rows. "Latest" means the last row with a value. Where an indicator is computed from a series, use the full series from the same feed.

Basket — `id` · label · group · figure · primary → fallback · how to read it · calm→crisis · direction · weight:

Fragility: how much debt and debt cost has built up, at home, in dollars abroad and in housing booms across other economies, plus how richly shares are priced (slow; says how far there is to fall, not when). Fragility weights add up to 10.5 and trigger weights to 7.75, so fragility is about 57.5% of `indicatorScore`: slow debt build-up is the best-documented warning 1–3 years ahead.

- `usCreditGrowth3y` · US private credit-to-GDP, 3-year change (BIS) · fragility · US private non-financial credit as % of GDP now, minus the same ratio 12 quarters earlier, percentage points · https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.US.P.A.A?format=csv&lastNObservations=13 → https://data.bis.org/static/bulk/WS_CREDIT_GAP_csv_flat.zip · the CSV has 13 rows: `OBS_VALUE` on the last row minus `OBS_VALUE` on the first; `asOf` is the last `TIME_PERIOD`; in the zip, the US, private sector `P`, all lenders `A`, credit-to-GDP ratio `A` rows, latest minus 12 quarters earlier · 4→15 · higher · 2.5 · quarterly, 5–6 months behind
- `usDebtServiceRatio` · US private-sector debt service ratio (BIS) · fragility · interest and principal paid by US households and non-financial companies, % of income · https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.US.P?format=csv&lastNObservations=1 → https://data.bis.org/static/bulk/WS_DSR_csv_flat.zip · CSV line 2, `OBS_VALUE` and `TIME_PERIOD`; in the zip, the latest `TIME_PERIOD` on the rows containing `US: United States,P:` · 15.6→18.5 · higher · 2.0 · quarterly, 5–6 months behind
- `realHousePriceGrowth` · US real house prices, change on a year earlier · fragility · BIS real residential property prices for the US, % change on four quarters earlier · https://fred.stlouisfed.org/graph/fredgraph.csv?id=QUSR628BIS → https://fred.stlouisfed.org/data/QUSR628BIS · `(latest / value four rows earlier − 1) × 100` · 2→10 · higher · 1.25 · quarterly, about 7 months behind
- `globalUsdCredit` · Dollar credit to borrowers outside the US (BIS) · fragility · US-dollar bank loans and bonds to non-bank borrowers outside the US, % change on a year earlier · https://stats.bis.org/api/v2/data/dataflow/BIS/WS_GLI/1.0/Q.USD.3P.N.A.I.B.771?format=csv&lastNObservations=1 → https://data.bis.org/static/bulk/WS_GLI_csv_flat.zip · CSV line 2, `OBS_VALUE` and `TIME_PERIOD`; in the zip, the latest `TIME_PERIOD` on the row with currency `USD`, borrowers `3P`, sector `N`, lenders `A`, position `I`, instrument `B`, unit `771` · 5→20 · higher · 1.25 · quarterly, about 5 months behind
- `globalHouseholdBoom` · Economies in a household credit and house-price boom · fragility · share of about 40 non-US economies where household credit-to-GDP rose at least 7.60 pp and real house prices at least 12.67% (log change) over the same 12 quarters, % · https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q..H.A.M.770.A?format=csv&lastNObservations=13 and https://stats.bis.org/api/v2/data/dataflow/BIS/WS_SPP/1.0/Q..R.628?format=csv&lastNObservations=13 → https://data.bis.org/static/bulk/WS_TC_csv_flat.zip and https://data.bis.org/static/bulk/WS_SPP_csv_flat.zip · run the commands in the household-boom note below; `value` is the share, `asOf` the quarter it prints; with the zips, apply the same rule to household (`H`), all lenders `A`, market value `M`, unit `770`, adjusted `A` rows and real (`R`), index (`628`) rows · 5→30 · higher · 1.0 · quarterly, 5–6 months behind; fewer than 30 economies counted is a failed fetch. The cutoffs are Greenwood, Hanson, Shleifer and Sørensen's (2022); today it is usually 0, which is the evidence: no economy is in a borrowed housing boom
- `nonfinLeverage` · Chicago Fed nonfinancial leverage subindex · fragility · the leverage part of the Chicago Fed's National Financial Conditions Index, for households and non-financial firms; 0 is average, positive is above average · https://fred.stlouisfed.org/graph/fredgraph.csv?id=NFCINONFINLEVERAGE → https://fred.stlouisfed.org/data/NFCINONFINLEVERAGE · latest row · −0.5→2.0 · higher · 1.0 · weekly
- `chinaDebtServiceRatio` · China private-sector debt service ratio (BIS) · fragility · the same ratio for China · https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.CN.P?format=csv&lastNObservations=1 → https://data.bis.org/static/bulk/WS_DSR_csv_flat.zip · as `usDebtServiceRatio`, rows containing `CN: China,P:` · 17.8→20.8 · higher · 0.75 · quarterly, 5–6 months behind; the ratio has trended up since 1999, so the levels are measured from its 2016–2025 average, not its full history
- `shillerCape` · S&P 500 Shiller CAPE ratio · fragility · S&P 500 CAPE (Robert Shiller's own data) · Shiller's `ie_data.xls` from https://shillerdata.com/ → https://www.multpl.com/shiller-pe · the spreadsheet: run the commands in the CAPE note below; multpl: the "Current" value (its timestamp has no year; assume this year) · 17→44.2 · higher · 0.75 · monthly; the newest row is the current month on partial prices; low weight because high valuations alone have not been shown to predict banking crises

Trigger: what has set crises off once debt was stretched: falling bank shares at home and abroad, rate rises after a long easing, an inverted yield curve, banks tightening lending, and market stress.

- `bankEquityDrawdown` · US bank stocks, drop from 12-month high · trigger · how far the Nasdaq US Benchmark Banks index sits below its highest close of the last 365 days, % · https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQUSB3010 → https://fred.stlouisfed.org/data/NASDAQNQUSB3010 · `(1 − latest / highest value in the last 365 days) × 100` · 5→30 · higher · 1.0 · publish only the computed drop; never write the index level itself anywhere on the page, because the index data is licensed
- `nonUsBankDrawdown` · Europe and Japan bank stocks, drop from 12-month high · trigger · the average of two drops: the Nasdaq Developed Europe Banks index and the Nasdaq Japan Banks index, each below its own highest close of the last 365 days, % · https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQDMEU3010 and https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQJP3010 → https://fred.stlouisfed.org/data/NASDAQNQDMEU3010 and https://fred.stlouisfed.org/data/NASDAQNQJP3010 · for each, `(1 − latest / highest value in the last 365 days) × 100`; `value` is the mean of the two, `asOf` the earlier of the two latest dates; if only one index can be read, the reading is a failed fetch · 5→30 · higher · 0.5 · daily, 1–2 days behind; publish only the computed drop, never either index level, because the index data is licensed; put both drops in `detail`, for example "Europe 23.2%, Japan 24.5%"
- `yieldCurve10y3m` · Treasury yield curve, 10-year minus 3-month · trigger · `10 Yr` minus `3 Mo`, percentage points · https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/all/YYYYMM?type=daily_treasury_yield_curve&field_tdr_date_value_month=YYYYMM&page&_format=csv (replace YYYYMM with the current month) → https://fred.stlouisfed.org/data/T10Y3M · Treasury CSV newest row first, `10 Yr` − `3 Mo`; FRED latest row · 1.5→−0.5 · lower · 1.0 · recessions usually start after the curve has re-steepened, so also check the last 365 days of https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10Y3M and, if any day was below zero, write "inverted within the last 12 months" in `detail`
- `fedRateRise3y` · Fed rate rise from its 3-year low · trigger · upper bound of the Fed funds target now minus its lowest value over the last 3 years, in bp · https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU → https://fred.stlouisfed.org/data/DFEDTARU · latest row minus the lowest value on or after the date 1,095 days earlier · 0→300 · higher · 1.0 · `value` is the bp rise; put the current range in `detail`. Rate rises after a long run of cuts are what raise crisis risk; the reading stays high for up to three years after the last hike, even once the Fed is cutting
- `loanStandardsTightening` · Banks tightening business-loan standards (Fed survey) · trigger · net share of US banks tightening standards on loans to large and mid-sized firms, Fed senior loan officer survey, % · https://fred.stlouisfed.org/data/DRTSCILM → https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRTSCILM · latest row · 0→50 · higher · 0.75 · quarterly; it rises before a credit crunch and peaks once it is under way
- `excessBondPremium` · Excess bond premium (Fed) · trigger · the Gilchrist–Zakrajšek excess bond premium, percentage points · https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv → no independent fallback: if it fails, carry the previous reading forward as stale · CSV header `date,gz_spread,ebp,est_prob`; last row, `ebp` column; `asOf` is the row's month · −0.3→1.0 · higher · 0.75 · monthly, posted on the 4th business day; the whole history may be revised
- `ofrFsi` · OFR Financial Stress Index (global markets) · trigger · the OFR's daily composite of credit, equity, funding, safe-asset and volatility stress across the US, other advanced economies and emerging markets · https://www.financialresearch.gov/financial-stress-index/data/fsi.csv → no independent fallback (the St. Louis Fed index is in different units, so do not use it): if it fails, carry the previous reading forward as stale · last row, column `OFR FSI` · −2→5 · higher · 0.75 · daily, 2–3 days behind; it is the basket's one market-stress composite and already contains the euro area, the dollar and the funding spread
- `termPremium10y` · US 10-year term premium (NY Fed) · trigger · the extra yield investors demand to hold a 10-year Treasury instead of rolling short bills, Adrian–Crump–Moench model, percentage points · NY Fed `ACMTermPremium.xls` (see the term-premium note below) → https://fred.stlouisfed.org/graph/fredgraph.csv?id=THREEFYTP10 (the Fed Board's Kim–Wright model, which runs higher: if you use it, score it 0→1.5 instead and write "Kim–Wright model" in `detail`) · ACM: last row of the `ACM Daily` sheet, column `ACMTP10`; Kim–Wright: latest row · 0→2.0 · higher · 0.5 · daily, about a day behind
- `jgb10yChange` · Japan 10-year government bond yield, 12-month change · trigger · the 10-year JGB yield now minus a year earlier, in bp · https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme.csv (this month) and https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv (earlier months) → https://fred.stlouisfed.org/graph/fredgraph.csv?id=IRLTLT01JPM156N (monthly averages) · Ministry of Finance files: rows start `YYYY/M/D`, column `10Y`; skip the title row, the header row and the notes after the last date. Latest 10Y in the current-month file (if it has no date rows yet, the last row of the historical file) minus 10Y on the last date at least 365 days earlier in the historical file, × 100; FRED: latest month minus the same month a year earlier, × 100 · 0→150 · higher · 0.5 · daily, a day behind; a fast rise in Japan's yields can pull money home from abroad
- `dollarChange` · Broad US dollar index, change on a year earlier · trigger · Fed nominal broad dollar index, % change on a year earlier · https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTWEXBGS → https://fred.stlouisfed.org/data/DTWEXBGS · `(latest / value on the last date at least 365 days earlier − 1) × 100` · 0→10 · higher · 0.5 · weekly release, about a week behind
- `fundingSpread` · Financial commercial paper minus 3-month T-bill · trigger · 90-day AA financial commercial paper rate minus the 3-month Treasury bill rate, percentage points · https://fred.stlouisfed.org/graph/fredgraph.csv?id=RIFSPPFAAD90NB and https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTB3 → https://fred.stlouisfed.org/data/RIFSPPFAAD90NB and https://fred.stlouisfed.org/data/DTB3 · on the latest date both series have a value, CP − bill · 0.15→1.0 · higher · 0.5

`eli5` text per indicator, copied verbatim into the file so the wording never drifts between runs. Each is at most 200 characters and reads like an answer to "what is this?" from someone who has never heard of the figure:

- `usCreditGrowth3y`: How much faster US borrowing has grown than the economy over three years. Fast credit booms have come before most banking crises of the past 150 years.
- `usDebtServiceRatio`: The share of their income that US households and companies spend just on interest and repayments. When it climbs high, a small shock can make many borrowers miss payments.
- `realHousePriceGrowth`: How fast US home prices are rising after inflation. Fast house-price booms built on borrowed money have come before the worst banking crises in history.
- `globalUsdCredit`: How fast borrowers outside the US are taking on US-dollar debt. When the dollar later rises or dries up, that debt gets harder to repay everywhere at once.
- `globalHouseholdBoom`: The share of other countries where home loans and house prices have both shot up over three years. When many boom at once, banking crises have tended to follow in several of them.
- `nonfinLeverage`: A Chicago Fed gauge of how much US households and firms are borrowing compared with normal. Above zero means more borrowing than usual, which leaves less room for a shock.
- `chinaDebtServiceRatio`: The share of their income that Chinese households and companies spend on debt payments. China has the world's second-biggest credit system, so strain there spreads worldwide.
- `shillerCape`: Share prices divided by ten years of average company profits, so one good or bad year cannot fool it. The higher it is, the more people are paying for each dollar of profit.
- `bankEquityDrawdown`: How far US bank shares have fallen from their high of the past year. Big falls in bank stocks have come before credit crunches, even when there was no bank run.
- `nonUsBankDrawdown`: How far European and Japanese bank shares have fallen from their high of the past year. It shows whether bank trouble is spreading beyond the US.
- `yieldCurve10y3m`: Long-term US interest rates minus short-term ones. When short rates rise above long rates, the curve has "inverted", which has come before most US recessions of the past 50 years.
- `fedRateRise3y`: How far the Federal Reserve has raised its key rate from its lowest point of the past three years. Rate rises after a long spell of cheap money are what most often expose weak borrowers and banks.
- `loanStandardsTightening`: The share of US banks making it harder for businesses to borrow, from a Fed survey of loan officers. When many tighten at once, a credit crunch is on its way.
- `excessBondPremium`: The part of company borrowing costs not explained by default risk: a gauge of lenders' nerves. When it jumps, banks and investors are pulling back from lending.
- `ofrFsi`: One number summing up stress across world markets: credit, shares, funding, safe-haven demand and volatility. Above zero means more stress than usual.
- `termPremium10y`: The extra interest investors want for lending to the US government for ten years. When it climbs, worries about debt and inflation are rising, and borrowing gets dearer for everyone.
- `jgb10yChange`: How much Japan's 10-year government bond yield has risen in a year. Japanese investors hold a lot abroad; when yields at home jump, they can sell foreign assets fast.
- `dollarChange`: How much the US dollar has risen against other currencies over a year. Much of the world borrows in dollars, so a fast-rising dollar squeezes borrowers everywhere.
- `fundingSpread`: How much more banks and finance firms pay than the US government to borrow for three months. A jump means lenders fear for each other, as in 2008.

`unit` per indicator, written exactly so it never drifts between runs: `usCreditGrowth3y` pp of GDP, 3 yrs · `usDebtServiceRatio` % of income · `realHousePriceGrowth` % y/y · `globalUsdCredit` % y/y · `globalHouseholdBoom` % of non-US economies · `nonfinLeverage` index (0 = average) · `chinaDebtServiceRatio` % of income · `shillerCape` ratio (10-yr real earnings) · `bankEquityDrawdown` % below 12-month high · `nonUsBankDrawdown` % below 12-month high · `yieldCurve10y3m` pp · `fedRateRise3y` bp above 3-yr low · `loanStandardsTightening` net % of banks · `excessBondPremium` pp · `ofrFsi` index · `termPremium10y` pp · `jgb10yChange` bp, 12 months · `dollarChange` % y/y · `fundingSpread` pp.

**Watch tiles (not scored).** Fill `watch` with these four tiles, shaped like signals (`label`, `value` with its unit, `note` ≤ 72, `trend`, `eli5` verbatim from below, `sources`). They lag: they confirm a downturn once it has started, so they are shown, not scored. Fetch each like an indicator (primary, then fallback, never guess); leave out a tile you cannot source.

- Sahm rule (real-time) · three-month average US unemployment rate minus its low of the previous 12 months, pp · https://fred.stlouisfed.org/data/SAHMREALTIME → https://fred.stlouisfed.org/graph/fredgraph.csv?id=SAHMREALTIME · latest row; 0.5 or more has marked the start of US recessions · eli5: "Tracks whether US unemployment has jumped from its recent low. A rise of half a point has marked the start of almost every US recession since 1970."
- Bank loans past due · share of all US commercial-bank loans 30+ days past due, % · https://fred.stlouisfed.org/data/DRALACBS → https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRALACBS · latest row · eli5: "The share of all US bank loans that borrowers are behind on. It rises once a downturn is hurting households and firms, confirming trouble rather than predicting it."
- Commercial property loans past due · share of US commercial real-estate loans (excluding farmland) 30+ days past due, % · https://fred.stlouisfed.org/data/DRCRELEXFACBS → https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRCRELEXFACBS · latest row; in the note, compare with four quarters earlier · eli5: "The share of US office, shop and apartment-block loans that borrowers are behind on. It was the first loan type to turn before 2008."
- Hedge-fund leverage · average gross leverage of the ten largest US hedge funds, from the OFR's Form PF data · https://data.financialresearch.gov/hf/v1/series/timeseries?mnemonic=FPF-ALLQHF_GAVN10_LEVERAGERATIO_AVERAGE → no fallback: carry the previous tile forward with its date · the last `[date, value]` pair; about six months behind · eli5: "How many dollars of positions the biggest hedge funds hold for each dollar of their own money. High leverage means forced selling if markets turn."

Term-premium note: the NY Fed's spreadsheet is a binary `.xls` at a fixed address. Parse it with `xlrd` (installed in the CAPE note below):

```bash
curl -sL https://www.newyorkfed.org/medialibrary/media/research/data_indicators/ACMTermPremium.xls -o /tmp/acm.xls
python3 -c "
import xlrd
s = xlrd.open_workbook('/tmp/acm.xls').sheet_by_name('ACM Daily')
h = s.row_values(0); c = h.index('ACMTP10'); r = s.row_values(s.nrows - 1)
print(r[0], round(r[c], 3))
"
```

It prints the date (for example `15-Dec-2026`) and the 10-year term premium. Cite https://www.newyorkfed.org/research/data_indicators/term-premia-tabs as the source page.

Household-boom note: the two BIS files publish on different days, so the rule fixes one common quarter T (the latest quarter at least 30 economies have in both) and compares it with the quarter 12 earlier, matched by `TIME_PERIOD`. Run:

```bash
curl -s -o /tmp/tch.csv 'https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q..H.A.M.770.A?format=csv&lastNObservations=13'
curl -s -o /tmp/spp.csv 'https://stats.bis.org/api/v2/data/dataflow/BIS/WS_SPP/1.0/Q..R.628?format=csv&lastNObservations=13'
python3 -c "
import csv, math
def load(f, key):
    d = {}
    for r in csv.DictReader(open(f)):
        try: d.setdefault(r[key], {})[r['TIME_PERIOD']] = float(r['OBS_VALUE'])
        except ValueError: pass
    return d
h = load('/tmp/tch.csv', 'BORROWERS_CTY'); p = load('/tmp/spp.csv', 'REF_AREA')
cs = [c for c in h if c in p and c not in {'US', 'XM', '4T', '5A', '5R', 'G2', 'XW'}]
qs = sorted({q for c in cs for q in h[c] if q in p[c]})
T = max((q for q in qs if sum(q in h[c] and q in p[c] for c in cs) >= 30), default=None)
if T is None: raise SystemExit('failed: no quarter with 30 economies in both files')
y, k = T.split('-Q'); T0 = f'{int(y) - 3}-Q{k}'
n = b = 0
for c in cs:
    if all(q in h[c] and q in p[c] for q in (T, T0)):
        n += 1; dh = h[c][T] - h[c][T0]; dp = 100 * math.log(p[c][T] / p[c][T0])
        if dh >= 7.60 and dp >= 12.67: b += 1; print('boom', c, round(dh, 1), round(dp, 1))
print('asOf', T, 'economies', n, 'booms', b, 'value', round(100 * b / n, 1))
"
```

It prints any economy in a boom, then the quarter, the number of economies counted (about 40), the number in a boom and the share. Put the count in `detail`, for example "0 of 39 economies, BIS". Cite the BIS data portal page https://data.bis.org/topics/TOTAL_CREDIT as the source. A line starting `failed`, a traceback or an empty file is a failed fetch: use the zips.

CAPE note: Shiller's spreadsheet is a binary `.xls` whose link changes with every upload, so read the link off the page each run and parse the file with `xlrd`. Install it with `python3 -m pip install --quiet --user xlrd` (add `--break-system-packages` if pip refuses), then run:

```bash
curl -sL "https:$(curl -sL https://shillerdata.com/ | grep -o '//img1\.wsimg\.com/[^"]*/ie_data\.xls[^"]*' | head -1)" -o /tmp/ie_data.xls
python3 -c "
import xlrd
s = xlrd.open_workbook('/tmp/ie_data.xls').sheet_by_name('Data')
rows = [r for r in (s.row_values(i) for i in range(s.nrows)) if isinstance(r[0], float) and isinstance(r[12], float)]
d, cape = rows[-1][0], rows[-1][12]
y = int(d); print(f'{y}-{round((d - y) * 100):02d}', round(cape, 2))
"
```

It prints the month and the CAPE (column M, "CAPE"). `asOf` is the first day of that month. Dates in the sheet are year.month decimals, so `2026.1` is October, not January; the script handles that. Cite https://shillerdata.com/ as the source, not the file link. If the link, the download or the parse fails, use multpl. `excessBondPremium` and `ofrFsi` have a working primary feed but no independent fallback; expect them to go stale when their one source is down. A reading above every prior value in its own history scores 100; describe such a reading as "beyond any prior reading", not as a new move. The BIS series and house prices lag by months, so they will often not change between runs; that is expected.

**2b. Read the news of the last 24–48 hours.** Search for: bank shares and bank results (US, Europe, China, Japan), bank failures or rescues, credit markets, private credit, corporate defaults and large bankruptcies, central-bank decisions and bond yields, sovereign debt and currency stress, property markets, emerging markets, and any named regulator, central banker or economist warning of systemic risk. Open each article and read it. Keep 4–6 news sources that you actually read, each with an https URL, exact title, publisher and publication date. Prefer primary reporting (Reuters, Bloomberg, FT, CNBC, WSJ, central-bank and regulator releases, company filings) over aggregators. Never cite a page you could not open.

**3. Set the pressure (0–100).** Bands: 0–24 Calm, 25–49 Inflating, 50–74 Stretched, 75–99 Critical, 100 Burst (a crisis under way). Start from the baseline. `indicatorScore` from 2a is the anchor: move the baseline toward it by at most 8 points per full day (proportionally less when the previous reading is only hours old), then let the news nudge the result by at most ±3, recorded as `newsAdjustment` with a one-sentence `reason`. Move more only for a genuine shock (a major index drop over 5%, a bank failure or forced rescue, a central bank's emergency action, a sovereign or marquee corporate default). If the indicators and the news agree with the baseline, keeping the score is fine. Put the baseline in `previousPressure`. If the result differs from `previousPressure` by more than 10 points, re-check the inputs that moved before publishing; a jump caused by a mis-parsed figure is not a market move. On the first run on this basket, step 1b replaces this paragraph's baseline rules.

**3b. Write the basket into the file.** `indicators` is an array with one object per indicator you have a reading for, each with `id`, `label` (≤ 56, the label from the basket list), `group` (fragility or trigger), `value` (a number), `unit` (the indicator's unit from the list in 2a), `asOf`, `score`, `previousScore` (the score in the previous file, if it had this indicator and step 1b does not apply), `weight`, `direction`, `trend` (up/down/flat, by score), `stale` when carried forward, `detail` (≤ 64 characters: what the figure measures and where it comes from), `eli5` (the indicator's text from the list in 2a, verbatim) and `sources` (the number of the page you read). Only update `value` and `asOf` when the fetched figure is newer than the `asOf` already in the file; otherwise keep the previous reading exactly and keep its source in the list so the citation still resolves. `composite` is `{ "method": "weighted-mean", "indicatorScore", "fragilityScore", "triggerScore", "newsAdjustment", "reason", "indicatorCount", "missingCount" }`, where `indicatorCount` equals the length of `indicators`; do not write `confirmationScore` (older files had a third group; this basket has none). `watch` holds the four unscored tiles listed in 2a. `fundamentals` holds 1–3 tiles shaped like signals, `eli5` included, for the readings the score ignores on purpose — the reassuring side: US bank capital ratios (FDIC Quarterly Banking Profile or the Fed's stress-test results), household net worth or debt relative to income, corporate earnings growth, federal interest payments as a share of federal receipts (https://fred.stlouisfed.org/graph/fredgraph.csv?id=A091RC1Q027SBEA divided by https://fred.stlouisfed.org/graph/fredgraph.csv?id=FGRECPT, same quarter), or a similar sourced figure from 2b.

**4. Write the copy.** Respect every limit; the build rejects anything over.
- `headline`: ≤ 70 characters, answers the question directly. No hype words, no exclamation marks.
- `summary`: ≤ 260 characters, what happened and what it means.
- `signals`: 3–4 tiles. `label` ≤ 36, `value` ≤ 18 (a number with a unit, e.g. `$50B`, `3.75–4%`), `note` ≤ 72, `trend` up/down/flat, `sources` listing the source numbers that back the value. At least two tiles show basket readings from 2a — the ones that moved most since the previous run or sit furthest into crisis territory — with the indicator's score in the note. Every tile also carries `eli5` (≤ 200 characters): what the figure is and why it matters, in one or two plain sentences a newcomer can follow, no jargon and no numbers. For a tile that shows a basket reading, reuse that indicator's `eli5` text; write a fresh one for anything else. The page shows it when the reader hovers the tile's label.
- `analysis`: 2–3 paragraphs, each ≤ 520 characters. The first gives `indicatorScore` and the fragility and trigger means, and names which indicators are furthest into crisis territory and which are calm. Each paragraph ends with the citations that support it, written as `[1]`, `[2][4]` and so on. Every number in the text must be traceable to a cited source. Close with one sentence on why the score is where it is.
- `sources`: the list the citations point into, 1-based, at most 30 entries. Cite one page per indicator, even where it reads two series, and reuse one entry for indicators from the same page; if the list would still pass 30, drop the weakest news sources first. Every source must be cited somewhere (by a paragraph, a signal, a watch tile, a fundamentals tile, the summary or an indicator). Every citation must point at an existing source.
- `updatedAt`: the current UTC time in ISO 8601, e.g. `2026-10-13T08:45:00Z`. It must not be in the future. `generatedBy`: your model id.
- When you refer to an event by weekday, give the date too ("on Thursday 8 October"), because the page is read on later days.

Do not invent numbers, names or quotes. If you cannot source a figure, leave it out. Do not keep the previous news sources unless you re-checked that they are still the best available.

**5. Check.** Run:

```bash
npm run validate
npm test
npm run build
```

Fix every reported problem and run the three commands again until all pass. `validate` recomputes the weighted means and will name the indicator or sub-score that is off. Never commit content that does not validate.

**6. Publish.** Stage only `content/status.json` and the new history file (never anything under `src/`). Commit with the message `status: <updatedAt>, <pressure>/100 <Band>` and run `git push origin HEAD:main`. Cloudflare Pages rebuilds from the push; do not run any deploy command yourself. If the push to `main` is rejected, do not force it: push your commit to a branch named `status/<updatedAt with colons removed>` instead, open a pull request against `main` with `gh pr create --fill`, and say so in the report.

**7. Report.** Reply with the timestamp, the new pressure and band, `indicatorScore` with the fragility and trigger means, the three indicators that moved most, any indicators that are stale or could not be fetched, the headline, and the list of sources used.

**8. If no new data is available to update the page, simple update the date/time in the header to this check's date and time
