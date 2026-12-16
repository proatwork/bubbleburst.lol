# Q7. Is the US-heavy weighting defensible?

Research date 2026-12-17. Tags: [published test], [official narrative], [judgment].

## Takeaway
Half defensible. The trigger group can stay US-centred: published tests find that US financial conditions (VIX, US spreads, US short rates) predict banking crises in other countries about as well as foreign credit does. The fragility group should not stay US-centred: the same tests find US credit growth is *not* a significant predictor of crises elsewhere, while the global share of countries in a credit-and-house-price boom predicts a country's crisis more strongly than its own boom does. Most crisis waves since 1970 started outside the US. The 55–60% fragility share can stay; what should change is how much of the fragility weight looks beyond the US. [judgment, resting on the published tests below]

## Cited findings
- **Where waves start.** Laeven & Valencia (IMF WP/18/206) list 151 systemic banking crises in 1970–2017 and say such crises "are rarely single-country events" [official narrative]. From their Appendix Table 1, of six multi-country waves (early-1980s Latin America, transition economies, Nordic 1991, Tequila 1994–95, Asia/Russia 1997–98, 2007–08), five began outside the US. The US is the origin only of 2007–08, dated jointly with the UK (UK Sep-07, US Dec-07), and of the borderline 1988 savings-and-loan crisis, which did not spread. LV date the euro-periphery crises (Greece, Ireland, Italy, Portugal, Spain) to 2008, not 2011 [official narrative; wave count is judgment]. Rows for the gauge's panel were checked against the PDF by me (`scripts/lv_crisis_starts.csv`). See `literature.md` Q5.
- **But US conditions often fire them.** Cesa-Bianchi, Martin & Thwaites (BoE SWP 644 / JIE 2019): US corporate spreads, the VIX, US real short rates and US broker-dealer leverage each predict non-US banking crises; US credit growth does not [published test]. The authors read the US variables as signals of global, not US-specific, risk [official narrative].
- **Global booms beat local ones.** Greenwood et al. (JF 2022, Table 7): the share of countries in the R-zone predicts a country's crisis within 3 years with a coefficient of 116% (business) and 76.6% (household), against 18.3% and 14.3% for the country's own R-zone [published test]. On this audit's BIS panel the household version gives 0.89 against 0.11 (`breadth_backtest.md`) [judgment]. Bluwstein et al. (BoE SWP 848) rank global credit and the global yield-curve slope as the top two predictors [published test].
- **The OFR FSI is more global than its label in the basket implies.** Its three regional parts sum to the index. Over 2000-01-03 to 2026-12-14 (daily), the covariance shares of the index's variance are: United States 44%, other advanced economies 47%, emerging markets 8% (`fsi.csv`, columns `United States`, `Other advanced economies`, `Emerging markets`; computed in `scripts/btp.py`). In November 2011 the "other advanced economies" part was 3.33 of the 5.28 total. [judgment]

## The basket's geography, before and after the proposal

Classification: US-only = a US series; non-US = explicitly about other economies; global = a composite with non-US content. [judgment]

| | ROUTINE.md basket (17 slots, weight 17) | proposed (19 slots, weight 18.25) |
|---|---|---|
| US-only weight | 13.25 (78%) | 12.5 (68%) |
| non-US weight | 2.5 (15%): `globalUsdCredit` 1.25, `chinaDebtServiceRatio` 0.75, `jgb10yChange` 0.5 | 4.5 (25%): adds `globalHouseholdBoom` 1.5, `nonUsBankDrawdown` 0.5 |
| global composites | 1.25 (7%): `ofrFsi` 0.75 (≈56% non-US by variance), `dollarChange` 0.5 | 1.25 (7%), unchanged |
| fragility, of which non-US | 9.5, of which 2.0 (21%) | 10.5, of which 3.5 (33%) |
| trigger, of which non-US | 7.5, of which 0.5 (7%) | 7.75, of which 1.0 (13%) |
| fragility share of total | 55.9% | 57.5% |

US-only weights in the proposal: fragility `usCreditGrowth3y` 2.0 (from 2.5), `usDebtServiceRatio` 2.0, `realHousePriceGrowth` 1.25, `nonfinLeverage` 1.0, `shillerCape` 0.75; trigger `bankEquityDrawdown` 1.0 (from 1.25), `yieldCurve10y3m` 1.0, `fedRateRise3y` 1.0, `loanStandardsTightening` 0.75, `excessBondPremium` 0.75, `termPremium10y` 0.5, `fundingSpread` 0.5.

## Should a "world" gauge use a different group balance?
No. The published global-boom evidence supports the same 1–3-year fragility logic the prior audit used to set fragility at 55–60%, and the triggers that lead crises abroad are mostly US price signals the trigger group already holds. Changing the group split would move the score without new evidence; changing what fills the fragility group is where the evidence points. [judgment]

## Gaps
- No test here of whether a non-US-heavier basket would have scored past crises better as a whole: most trigger feeds lack pre-2011 history (the prior audit's open item).
- The wave count depends on the chronology: BVX treat 2011 euro-area crises as separate episodes, JST merge them with 2008 (see `literature.md`).
