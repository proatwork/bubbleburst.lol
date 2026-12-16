# Update routine

Give this to the scheduled Claude routine as its prompt. It assumes the routine runs in a checkout of this repository with network access, `npm` and `python3` with `pip` available. Section 2a carries the indicator basket; change the basket here, in `README.md` and in the page together. The research behind the basket, with the evidence for each indicator and its reference levels, is in `docs/research/financial-crisis-indicators.md`.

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

**2a. Ingest the indicator basket.** For each indicator below fetch the latest published figure from the primary source, then the fallback if that fails, and record `value`, `asOf` (the date the figure refers to, not today) and the page you read. Score it: direction higher → `clamp((value − calm) / (crisis − calm), 0, 1) × 100`; direction lower → `clamp((calm − value) / (calm − crisis), 0, 1) × 100`; round to one decimal. A figure outside three times its historical range, or in the wrong unit, is a failed fetch. If both sources fail and the previous `status.json` has the indicator, carry its `value`, `asOf`, `score` and source forward unchanged and set `stale: true`; if there is no previous reading either, leave the indicator out and count it in `missingCount`. Never guess a figure. `indicatorScore` = weighted mean of the listed indicators (stale ones included). Also compute the three group means for `fragilityScore`, `triggerScore` and `confirmationScore`; the build recomputes all four and rejects the file if they are off by more than one point.

Reading the feeds: in a FRED CSV (`fredgraph.csv?id=…`) a missing value is an empty field, and on a FRED `/data/` page it is `.`; skip those rows. "Latest" means the last row with a value. Where an indicator is computed from a series, use the full series from the same feed.

Basket — `id` · label · group · figure · primary → fallback · how to read it · calm→crisis · direction · weight:

Fragility: how much debt, debt cost and asset-price froth has built up (slow; says how far there is to fall, not when).

- `bisCreditGap` · US credit-to-GDP gap (BIS) · fragility · BIS US credit-to-GDP gap, percentage points · https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.US.P.A.C?format=csv&lastNObservations=1 → https://data.bis.org/static/bulk/WS_CREDIT_GAP_csv_flat.zip · CSV line 2, `OBS_VALUE` and `TIME_PERIOD`; in the zip, the latest `TIME_PERIOD` on the row for `US`, private sector `P`, all lenders `A`, gap `C` · 2→10 (the Basel III buffer guide points) · higher · 1.75 · quarterly, 5–6 months behind
- `usDebtServiceRatio` · US private-sector debt service ratio (BIS) · fragility · interest and principal paid by US households and non-financial companies, % of income · https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.US.P?format=csv&lastNObservations=1 → https://data.bis.org/static/bulk/WS_DSR_csv_flat.zip · CSV line 2, `OBS_VALUE` and `TIME_PERIOD`; in the zip, the latest `TIME_PERIOD` on the rows containing `US: United States,P:` · 15.6→18.5 · higher · 1.25 · quarterly, 5–6 months behind
- `chinaDebtServiceRatio` · China private-sector debt service ratio (BIS) · fragility · the same ratio for China · https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.CN.P?format=csv&lastNObservations=1 → https://data.bis.org/static/bulk/WS_DSR_csv_flat.zip · as `usDebtServiceRatio`, rows containing `CN: China,P:` · 15.0→18.0 · higher · 0.75 · quarterly, 5–6 months behind
- `realHousePriceGrowth` · US real house prices, change on a year earlier · fragility · BIS real residential property prices for the US, % change on four quarters earlier · https://fred.stlouisfed.org/graph/fredgraph.csv?id=QUSR628BIS → https://fred.stlouisfed.org/data/QUSR628BIS · `(latest / value four rows earlier − 1) × 100` · 2→10 · higher · 1.0 · quarterly, about 7 months behind
- `shillerCape` · S&P 500 Shiller CAPE ratio · fragility · S&P 500 CAPE (Robert Shiller's own data) · Shiller's `ie_data.xls` from https://shillerdata.com/ → https://www.multpl.com/shiller-pe · the spreadsheet: run the commands in the CAPE note below; multpl: the "Current" value (its timestamp has no year; assume this year) · 17→44.2 · higher · 1.0 · monthly; the newest row is the current month on partial prices
- `baaCorporateSpread` · Baa corporate bond spread over 10-year Treasury · fragility · Moody's Baa corporate yield minus the 10-year Treasury yield, percentage points · https://fred.stlouisfed.org/data/BAA10Y → https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAA10Y · latest row · 2.3→1.5 · lower · 0.75 · read as complacency: a very low spread means lenders are pricing risk aggressively, which has come before crises

Trigger: what has historically set crises off once debt was stretched (rates, funding, the dollar, bank shares, market stress).

- `yieldCurve10y3m` · Treasury yield curve, 10-year minus 3-month · trigger · `10 Yr` minus `3 Mo`, percentage points · https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/all/YYYYMM?type=daily_treasury_yield_curve&field_tdr_date_value_month=YYYYMM&page&_format=csv (replace YYYYMM with the current month) → https://fred.stlouisfed.org/data/T10Y3M · Treasury CSV newest row first, `10 Yr` − `3 Mo`; FRED latest row · 1.5→−0.5 · lower · 1.25 · recessions usually start after the curve has re-steepened, so also check the last 365 days of https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10Y3M and, if any day was below zero, write "inverted within the last 12 months" in `detail`
- `fedFundsRate` · Fed funds target, 12-month change · trigger · upper bound of the Fed funds target, scored on its change versus 12 months earlier, in bp (clamp at 0 if cuts) · https://fred.stlouisfed.org/data/DFEDTARU → https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU · latest row and the row ~365 days earlier · 0→150 · higher · 0.75 · `value` is the bp change; put the current range in `detail`
- `excessBondPremium` · Excess bond premium (Fed) · trigger · the Gilchrist–Zakrajšek excess bond premium, percentage points · https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv → no independent fallback: if it fails, carry the previous reading forward as stale · CSV header `date,gz_spread,ebp,est_prob`; last row, `ebp` column; `asOf` is the row's month · −0.3→1.0 · higher · 1.0 · monthly, posted on the 4th business day; the whole history may be revised
- `dollarChange` · Broad US dollar index, change on a year earlier · trigger · Fed nominal broad dollar index, % change on a year earlier · https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTWEXBGS → https://fred.stlouisfed.org/data/DTWEXBGS · `(latest / value on the last date at least 365 days earlier − 1) × 100` · 0→10 · higher · 0.75 · weekly release, about a week behind
- `fundingSpread` · Financial commercial paper minus 3-month T-bill · trigger · 90-day AA financial commercial paper rate minus the 3-month Treasury bill rate, percentage points · https://fred.stlouisfed.org/graph/fredgraph.csv?id=RIFSPPFAAD90NB and https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTB3 → https://fred.stlouisfed.org/data/RIFSPPFAAD90NB and https://fred.stlouisfed.org/data/DTB3 · on the latest date both series have a value, CP − bill · 0.15→1.0 · higher · 0.75
- `bankEquityDrawdown` · US bank stocks, drop from 12-month high · trigger · how far the Nasdaq US Benchmark Banks index sits below its highest close of the last 365 days, % · https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQNQUSB3010 → https://fred.stlouisfed.org/data/NASDAQNQUSB3010 · `(1 − latest / highest value in the last 365 days) × 100` · 5→30 · higher · 1.25 · publish only the computed drop; never write the index level itself anywhere on the page, because the index data is licensed
- `ofrFsi` · OFR Financial Stress Index (global markets) · trigger · the OFR's daily composite of credit, equity, funding, safe-asset and volatility stress across the US, other advanced economies and emerging markets · https://www.financialresearch.gov/financial-stress-index/data/fsi.csv → no independent fallback (the St. Louis Fed index is in different units, so do not use it): if it fails, carry the previous reading forward as stale · last row, column `OFR FSI` · −2→5 · higher · 1.0 · daily, 2–3 days behind
- `euroAreaCiss` · ECB euro-area systemic stress indicator (CISS) · trigger · the ECB's 0–1 composite of stress in euro-area money, bond, equity, bank and currency markets · https://data-api.ecb.europa.eu/service/data/CISS/D.U2.Z0Z.4F.EC.SS_CIN.IDX?format=csvdata&lastNObservations=1 → no working fallback: if it fails, carry the previous reading forward as stale · `TIME_PERIOD` and `OBS_VALUE` · 0.05→0.6 · higher · 0.75 · daily, 2–3 days behind

Confirmation: lagging series that only confirm a crisis already under way; low weight by design.

- `sahmRule` · Sahm recession indicator (real-time) · confirmation · the three-month average US unemployment rate minus its low of the previous 12 months, percentage points · https://fred.stlouisfed.org/data/SAHMREALTIME → https://fred.stlouisfed.org/graph/fredgraph.csv?id=SAHMREALTIME · latest row · 0→0.5 · higher · 0.5 · monthly
- `bankLoanDelinquency` · US bank loan delinquency rate, all loans · confirmation · share of all US commercial-bank loans 30+ days past due, % · https://fred.stlouisfed.org/data/DRALACBS → https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRALACBS · latest row · 1.5→3.5 · higher · 0.5 · quarterly, about 2 months behind
- `loanStandardsTightening` · Banks tightening business-loan standards (Fed survey) · confirmation · net share of US banks tightening standards on loans to large and mid-sized firms, Fed senior loan officer survey, % · https://fred.stlouisfed.org/data/DRTSCILM → https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRTSCILM · latest row · 0→50 · higher · 0.5 · quarterly

`eli5` text per indicator, copied verbatim into the file so the wording never drifts between runs. Each is at most 200 characters and reads like an answer to "what is this?" from someone who has never heard of the figure:

- `bisCreditGap`: How far US borrowing has run ahead of its long-term trend relative to the economy. Bank regulators watch it: above 2 points they start building safety buffers.
- `usDebtServiceRatio`: The share of their income that US households and companies spend just on interest and repayments. When it climbs high, a small shock can make many borrowers miss payments.
- `chinaDebtServiceRatio`: The share of their income that Chinese households and companies spend on debt payments. China has the world's second-biggest credit system, so strain there spreads worldwide.
- `realHousePriceGrowth`: How fast US home prices are rising after inflation. Fast house-price booms built on borrowed money have come before the worst banking crises in history.
- `shillerCape`: Share prices divided by ten years of average company profits, so one good or bad year cannot fool it. The higher it is, the more people are paying for each dollar of profit.
- `baaCorporateSpread`: The extra interest that solid but not top-rated companies pay over the US government. When it is very low, lenders are relaxed about risk, which has often come before a crisis.
- `yieldCurve10y3m`: Long-term US interest rates minus short-term ones. When short rates rise above long rates, the curve has "inverted", which has come before most US recessions of the past 50 years.
- `fedFundsRate`: How much the Federal Reserve has raised its key interest rate over the last year. Fast rate rises are what most often expose weak borrowers and banks.
- `excessBondPremium`: The part of company borrowing costs not explained by default risk: a gauge of lenders' nerves. When it jumps, banks and investors are pulling back from lending.
- `dollarChange`: How much the US dollar has risen against other currencies over a year. Much of the world borrows in dollars, so a fast-rising dollar squeezes borrowers everywhere.
- `fundingSpread`: How much more banks and finance firms pay than the US government to borrow for three months. A jump means lenders fear for each other, as in 2008.
- `bankEquityDrawdown`: How far US bank shares have fallen from their high of the past year. Big falls in bank stocks have come before credit crunches, even when there was no bank run.
- `ofrFsi`: One number summing up stress across world markets: credit, shares, funding, safe-haven demand and volatility. Above zero means more stress than usual.
- `euroAreaCiss`: The European Central Bank's 0-to-1 gauge of stress in euro-area markets: banks, bonds, shares and currencies. It jumps when several of them are in trouble at once.
- `sahmRule`: Tracks whether US unemployment has jumped from its recent low. A rise of half a point has marked the start of almost every US recession since 1970.
- `bankLoanDelinquency`: The share of all US bank loans that borrowers are behind on. It rises once a downturn is hurting households and firms, confirming trouble rather than predicting it.
- `loanStandardsTightening`: The share of US banks making it harder for businesses to borrow, from a Fed survey of loan officers. When many tighten at once, a credit crunch is under way.

`unit` per indicator, written exactly so it never drifts between runs: `bisCreditGap` pp · `usDebtServiceRatio` % of income · `chinaDebtServiceRatio` % of income · `realHousePriceGrowth` % y/y · `shillerCape` ratio (10-yr real earnings) · `baaCorporateSpread` pp · `yieldCurve10y3m` pp · `fedFundsRate` bp · `excessBondPremium` pp · `dollarChange` % y/y · `fundingSpread` pp · `bankEquityDrawdown` % below 12-month high · `ofrFsi` index · `euroAreaCiss` index 0–1 · `sahmRule` pp · `bankLoanDelinquency` % of loans · `loanStandardsTightening` net % of banks.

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

It prints the month and the CAPE (column M, "CAPE"). `asOf` is the first day of that month. Dates in the sheet are year.month decimals, so `2026.1` is October, not January; the script handles that. Cite https://shillerdata.com/ as the source, not the file link. If the link, the download or the parse fails, use multpl. `excessBondPremium`, `ofrFsi` and `euroAreaCiss` have a working primary feed but no independent fallback; expect them to go stale when their one source is down. A reading above every prior value in its own history scores 100 (in testing, `chinaDebtServiceRatio` was); describe such a reading as "beyond any prior reading", not as a new move. The BIS series and house prices lag by months, so they will often not change between runs; that is expected.

**2b. Read the news of the last 24–48 hours.** Search for: bank shares and bank results (US, Europe, China, Japan), bank failures or rescues, credit markets, private credit, corporate defaults and large bankruptcies, central-bank decisions and bond yields, sovereign debt and currency stress, property markets, emerging markets, and any named regulator, central banker or economist warning of systemic risk. Open each article and read it. Keep 4–6 news sources that you actually read, each with an https URL, exact title, publisher and publication date. Prefer primary reporting (Reuters, Bloomberg, FT, CNBC, WSJ, central-bank and regulator releases, company filings) over aggregators. Never cite a page you could not open.

**3. Set the pressure (0–100).** Bands: 0–24 Calm, 25–49 Inflating, 50–74 Stretched, 75–99 Critical, 100 Burst (a crisis under way). Start from the baseline. `indicatorScore` from 2a is the anchor: move the baseline toward it by at most 8 points per full day (proportionally less when the previous reading is only hours old), then let the news nudge the result by at most ±3, recorded as `newsAdjustment` with a one-sentence `reason`. Move more only for a genuine shock (a major index drop over 5%, a bank failure or forced rescue, a central bank's emergency action, a sovereign or marquee corporate default). If the indicators and the news agree with the baseline, keeping the score is fine. Put the baseline in `previousPressure`. If the result differs from `previousPressure` by more than 10 points, re-check the inputs that moved before publishing; a jump caused by a mis-parsed figure is not a market move. On the first run on this basket, step 1b replaces this paragraph's baseline rules.

**3b. Write the basket into the file.** `indicators` is an array with one object per indicator you have a reading for, each with `id`, `label` (≤ 56, the label from the basket list), `group` (fragility/trigger/confirmation), `value` (a number), `unit` (the indicator's unit from the list in 2a), `asOf`, `score`, `previousScore` (the score in the previous file, if it had this indicator and step 1b does not apply), `weight`, `direction`, `trend` (up/down/flat, by score), `stale` when carried forward, `detail` (≤ 64 characters: what the figure measures and where it comes from), `eli5` (the indicator's text from the list in 2a, verbatim) and `sources` (the number of the page you read). Only update `value` and `asOf` when the fetched figure is newer than the `asOf` already in the file; otherwise keep the previous reading exactly and keep its source in the list so the citation still resolves. `composite` is `{ "method": "weighted-mean", "indicatorScore", "fragilityScore", "triggerScore", "confirmationScore", "newsAdjustment", "reason", "indicatorCount", "missingCount" }`, where `indicatorCount` equals the length of `indicators`. `fundamentals` holds 1–3 tiles shaped like signals, `eli5` included, for the readings the score ignores on purpose — the reassuring side: US bank capital ratios (FDIC Quarterly Banking Profile or the Fed's stress-test results), household net worth or debt relative to income, corporate earnings growth, or a similar sourced figure from 2b.

**4. Write the copy.** Respect every limit; the build rejects anything over.
- `headline`: ≤ 70 characters, answers the question directly. No hype words, no exclamation marks.
- `summary`: ≤ 260 characters, what happened and what it means.
- `signals`: 3–4 tiles. `label` ≤ 36, `value` ≤ 18 (a number with a unit, e.g. `$50B`, `3.75–4%`), `note` ≤ 72, `trend` up/down/flat, `sources` listing the source numbers that back the value. At least two tiles show basket readings from 2a — the ones that moved most since the previous run or sit furthest into crisis territory — with the indicator's score in the note. Every tile also carries `eli5` (≤ 200 characters): what the figure is and why it matters, in one or two plain sentences a newcomer can follow, no jargon and no numbers. For a tile that shows a basket reading, reuse that indicator's `eli5` text; write a fresh one for anything else. The page shows it when the reader hovers the tile's label.
- `analysis`: 2–3 paragraphs, each ≤ 520 characters. The first gives `indicatorScore` and the fragility and trigger means, and names which indicators are furthest into crisis territory and which are calm. Each paragraph ends with the citations that support it, written as `[1]`, `[2][4]` and so on. Every number in the text must be traceable to a cited source. Close with one sentence on why the score is where it is.
- `sources`: the list the citations point into, 1-based, at most 30 entries. Every source must be cited somewhere (by a paragraph, a signal, a fundamentals tile, the summary or an indicator). Every citation must point at an existing source.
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
