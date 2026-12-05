# Building an international equity sleeve (illustrative target about 30%)

Research note, 2026-12-01. Analyst view only, not financial advice. Percentages only, no dollar amounts. Written for a US-based investor in general; the 30% sleeve size is an illustration, not a recommendation.

## Verdict

1. **Core: VXUS is the best fit for a low-cost broad core.** It is the cheapest single ticket that covers developed, emerging and small caps (0.05%, about 8,976 holdings, top 10 = 13.8%), and it passes foreign taxes through on the 1099-DIV. Nothing else checked is clearly better after fees, taxes and effort. In a 30% sleeve it would be about 27% of the portfolio.
2. **Optional satellite: INDA (India), capped at about 3% of the portfolio, added only after the core position is established.** The reason is diversification, not valuation. It was the only fund in this study that rose in the Nov 13-20 selloff (+2.8%, while VTI fell 8.4%), and it holds no chip names in its top 10. Cost: 0.62% fee (unverified), a weak 3-year record, and no verified valuation. A reasonable fallback for those who prefer to skip a pricey single-country fund is to hold the 3% in VXUS too.
3. **Do not expect VXUS to hedge US chip/AI exposure.** In the Nov 13-20 week VXUS fell 8.8%, VTI fell 8.4%. International was no shelter. The chip-heavy markets (Taiwan, Korea) fell far more (EWT -23.2%, EWY -13.7%). Chip-heavy names in VXUS's top 10 alone are about 8.5% of the fund (TSMC 4.02, Samsung 1.75, ASML 1.41, SK hynix 1.35), and more sit below the top 10.
4. **Tilts: no big country tilt now.** Korea/Taiwan funds (EWY/EWT) would double down on the same chip/AI risk already common in US portfolios. Europe (VGK) and Japan (EWJ/DXJ) are reasonable but add little over VXUS, which already holds about 37% Europe and a large Japan weight. India is the only tilt that diversifies the chip risk, hence the capped satellite.
5. **Path:** building a large international weight without selling takes sustained new buying (see section 6 for an illustration). In a taxable account, funding it with new money rather than selling US holdings keeps the cost basis clean.

## 1. The fund menu

Fees and holdings counts are as found; "unverified" means I could not confirm the number in this session (issuer sites and StockAnalysis could not be fetched, so most figures come from web-search result snippets and the Webull MCP). Full CSV: `data/fund_menu.csv`.

| Fund | Index | Fee | Holdings | Includes EM? | Korea? | Taiwan? | Top 10 | Webull 1y / 3y (cum.) |
|---|---|---|---|---|---|---|---|---|
| VXUS | FTSE Global All Cap ex US | 0.05% | 8,976 | Yes | Yes (FTSE counts Korea as developed) | Yes | 13.8% | 9.9% / 56.5% |
| VEA | FTSE Developed All Cap ex US | 0.03% | about 3,850 (Dec 2025 fact sheet) | No | **Yes** (Samsung 2.4%, SK hynix 1.8%) | No (FTSE: Taiwan is EM) | 13.0% | 11.9% / 59.7% |
| IXUS | MSCI ACWI ex USA IMI | 0.07% | about 4,250 (Jul 2026) | Yes | Yes (about 7.4%, Jul 2026) | Yes (about 8.9%, Jul 2026) | 12.6% | 10.0% / 57.3% |
| SPDW | S&P Developed ex-US BMI | 0.03% | about 2,420-2,440 | No | Yes | No | 11.4% | 12.1% / 60.0% |
| IEFA | MSCI EAFE IMI | 0.07% | not found | No | **No** (MSCI counts Korea as EM) | No | 11.9% | 9.0% / 53.0% |
| SPEM | S&P Emerging BMI | 0.07% | 2,724 (State Street, Nov 27) | Yes | Yes | Yes | 25.0% | 5.6% / 50.0% |
| IEMG | MSCI EM IMI | 0.09% | about 2,860 (Jul 2026) | Yes | Yes | Yes | 30.9% | 11.9% / 60.3% |
| VWO | FTSE EM All Cap China A Incl. | 0.07% (0.06% on some pages) | about 6,150 | Yes | **No** (FTSE: Korea is developed) | Yes (TSMC 15.3%) | 28.7% | 4.4% / 47.8% |
| ACWX | MSCI ACWI ex USA | 0.32% (unverified) | not found | Yes | Yes | Yes | 14.5% | 10.5% / 57.4% |
| VTI (reference) | CRSP US Total | n/a | n/a | n/a | n/a | n/a | n/a | 8.7% / 66.0% |

What this shows:

- **The dividing line is index provider, not fund company.** FTSE (Vanguard) treats Korea as developed, so VEA contains Samsung and SK hynix and VWO has none. MSCI (iShares) treats Korea as EM, so IEFA has none and IEMG has a lot. The earlier note that "VEA has no EM" is true, but VEA is not chip-free: its top 3 holdings are Samsung, ASML and SK hynix (6.1% together).
- **The lowest-chip broad option is IEFA** (top holding ASML 2.1%, no Korea, no Taiwan). It also lagged on 1y returns (9.0% vs VEA 11.9%), which is mostly the Korea rally it missed. That is hindsight, not a forecast.
- **The "just use two funds" alternative (VEA + VWO)** is roughly VXUS split in two, at a similar blended fee, with two tickers to rebalance. It gives no advantage unless separate EM sizing is wanted.
- **IXUS vs VXUS:** near-identical results (1y 10.0 vs 9.9, 3y 57.3 vs 56.5), IXUS costs 0.02% more and holds about half the names. Not worth switching, and a switch in a taxable account realises gains.
- **Yields:** Webull's snapshot yields are inconsistent across funds (for example VEA 0.98% vs IEFA 3.49%), so I do not rely on them. VXUS about 2.5% matches the StockAnalysis figure (2.48%).
- **ACWX** is the same idea as IXUS at roughly 4-6 times the fee (0.32% is from memory, unverified). No reason to use it.

## 2. Tilts and what they do to chip/AI concentration

Return data and top-10 weights are from Webull, 2026-11-30. Details: `data/performance_to_2026-11-30.csv`, `data/top10_concentration.csv`.

| Tilt (ticker) | Top-10 concentration | Chip/AI exposure | 1y / 3y annualised | Nov 13-20 | View |
|---|---|---|---|---|---|
| Europe (VGK) | 19.6% | Low: ASML 3.9% is the only chip name in the top 10; rest is pharma, banks, energy, consumer | 8.0% / 15.0% | -7.2% | Reasonable, cheap. Already about 37% of VXUS, so a tilt adds little |
| Japan (EWJ) | 29.7% | Medium: Advantest 2.5%, Tokyo Electron 2.3% in the top 10, plus Sony, Hitachi | 13.0% / 16.3% | -9.1% | Fine, but not a chip diversifier. Fee 0.50% (unverified) |
| Japan hedged (DXJ) | n/a (holdings call returned cash/forward lines) | Medium: Tokyo Electron 2.7% | 25.7% / 27.6% | -9.5% | The yen hedge helped when the yen fell. It hurts if the yen rebounds, and the hedge cost rises as US rates rise. Fee 0.48% |
| EM broad (VWO / IEMG) | 28.7% / 30.9% | High: TSMC 15.3% (VWO) or TSMC 13.5% + Samsung 5.2% + SK hynix 3.8% (IEMG) | 4.4% / 13.9% (VWO); 11.9% / 17.0% (IEMG) | -10.2% / -11.4% | Highest chip share of the broad funds. Fell most and rebounded most |
| Korea (EWY) | 57.2% | Very high: Samsung 21.2% + SK hynix 20.5% | 64.6% / 34.9% | -13.7% | Concentrated bet on memory chips. Not a diversifier |
| Taiwan (EWT) | 51.2% | Very high: TSMC 24.1% + MediaTek 6.7% + Hon Hai 3.5% | 49.3% / 31.6% | -23.2% | Same, with the biggest drawdown. Not a diversifier |
| India (INDA) | 36.6% | None in the top 10 (HDFC, ICICI, Reliance, Bharti, Infosys) | -1.5% / 5.7% | **+2.8%** | The one real diversifier here. Weak record, fee 0.62% (unverified) |

Takeaways:

- US portfolios already carry chip risk through shared AI-spending exposure. Korea and Taiwan add the same factor. In this study they fell 14-23% in one week.
- VXUS is a modest, not zero, version of that factor. Roughly 8.5% of the fund is just four chip names; Tokyo Electron, MediaTek, Advantest and others sit below the top 10, so the true share is higher (not measured).
- For deliberate exposure to the AI-silicon theme, EWY/EWT are the direct way, but that is a trade-sized satellite, not part of a "diversification" sleeve. It is not recommended as the sleeve's satellite.
- India's 1m return on Webull is +12.7%, but the daily bars show only +3.9% from Nov 13 to Nov 30. The 1m figure's window may differ from mine, so treat it as unreconciled.

## 3. Valuation gap, and the Nov 2026 selloff

### Valuation (sources differ in date and index; do not subtract across rows)

| Measure | Value | Date | Source |
|---|---|---|---|
| S&P 500 forward P/E | 18.3 (low of 17.7 on Nov 5; 22.0 at start of year) | Nov 13 | FactSet Earnings Insight |
| S&P 500 trailing P/E | 25.4 (5y avg 24.4) | Nov 13 | FactSet Earnings Insight |
| MSCI USA forward P/E | 18.7 | Oct 30 | alphio.ai quoting MSCI factsheets (secondary) |
| MSCI EAFE forward P/E | 14.5 | Oct 30 | same (secondary) |
| MSCI Europe / Japan forward | 14.1 / 14.6 | Oct 30 | same (secondary) |
| MSCI EM forward P/E | 8.7 | Oct 30 | same (secondary) |
| MSCI EAFE trailing / forward | 17.4 / 14.6 | Sep 2026 | Western & Southern monthly |
| IEFA trailing P/E (iShares) | 18.4-18.7 | Nov 11-27 | iShares page via search |
| IEMG trailing P/E (iShares) | 17.9 | Nov 11 | iShares page via search |
| VXUS P/E (StockAnalysis) | about 14.3-14.6 (page about 3 months old; other snapshots 15.9-17.6) | stale | StockAnalysis via search |
| MSCI ACWI ex USA forward vs S&P 500 | 13.8x vs 21.0x | May 2026 | Redwheel note |

- **Gap:** Forward P/E, developed ex-US versus US, is roughly 14.5 vs 18.7, a discount of about 22% (Oct 30 MSCI data). In May it was about 34% (13.8 vs 21.0). The gap has narrowed mainly because US forward earnings estimates rose about 34% year to date (FactSet) while US prices rose about 7%, not because international rallied.
- **Caveat on mix:** The gap is partly composition. The US index is more tech-heavy and more concentrated (top 10 about 38-40% of the S&P 500 vs about 14% for the MSCI international index, per Motley Fool/Kiplinger). VXUS is 23.1% financials, 18.7% tech, 15.2% industrials (Vanguard fact sheet, Sep 30). Financials and materials trade at lower multiples everywhere. Part of the "discount" would remain even in a sector-by-sector comparison, but a smaller part than the headline suggests. I did not find a sector-matched comparison.
- **EM at 8.7x is not a bargain signal on its own.** Korea trades near 7x forward after an 86% year-to-date run (iShares, about 174 days old, stale) because memory-chip earnings are at a cyclical high. Low multiples on peak earnings are the usual trap.
- **Trailing vs forward:** US trailing (25.4) vs forward (18.3) shows how much earnings growth the US market is priced for. Ex-US trailing vs forward is smaller (EAFE 17.4 vs 14.6). I found no clean trailing/forward pair for the same date and index, so the gap estimates carry roughly +/- 5 points of uncertainty.

### Nov 2026 selloff (Webull daily closes, `data/selloff_nov2026.csv`)

| Fund | Nov 13 to Nov 20 | Nov 20 to Nov 23 (Monday squeeze) | Nov 13 to Nov 30 |
|---|---|---|---|
| VXUS | -8.8% | +3.8% | -3.1% |
| VEA | -8.4% | +3.1% | -3.5% |
| IXUS | -8.9% | +3.9% | -3.2% |
| IEFA | -7.6% | +2.6% | -3.5% |
| VGK | -7.2% | +2.4% | -4.0% |
| EWJ / DXJ | -9.1% / -9.5% | +4.2% / +4.0% | -2.0% / -2.4% |
| IEMG / VWO | -11.4% / -10.2% | +7.2% / +5.8% | -1.9% / -2.4% |
| EWY | -13.7% | +10.1% | +1.4% |
| EWT | -23.2% | +18.0% | -6.6% |
| INDA | +2.8% | -1.4% | +3.9% |
| VTI (reference) | -8.4% | +4.5% | -2.7% |
| SOXX (US chips, reference) | -17.4% | +13.6% | -7.6% |
| UUP (dollar proxy) | +0.4% | +0.5% | +1.1% |

- **International did not diversify the drawdown.** Broad developed and total-international funds fell about the same as VTI. This was an AI/chip/rate-driven move that hit everything with chips or high-beta exposure, and ex-US funds hold a lot of both.
- **Monday's squeeze helped chip-heavy markets most** (EWT +18%, EWY +10%, IEMG +7%). Pure Europe/Developed funds recovered least (VGK recovered about 44% of the loss by Nov 30; VXUS 65%; VTI 68%).
- I did not find news coverage that pins the Nov 20 low or Nov 23 rebound to a specific event; the price data above is the evidence.

### 1-year and 3-year picture (Webull, to 2026-11-30)

| | 1y | 3y cumulative | 3y annualised |
|---|---|---|---|
| VTI | 8.7% | 66.0% | 18.4% |
| VXUS | 9.9% | 56.5% | 16.1% |
| VEA | 11.9% | 59.7% | 16.9% |
| IEFA | 9.0% | 53.0% | 15.2% |
| IEMG / VWO | 11.9% / 4.4% | 60.3% / 47.8% | 17.0% / 13.9% |
| EWY / EWT | 64.6% / 49.3% | 145% / 128% | 34.9% / 31.6% |

International has roughly matched the US over 1 year and trailed it by about 2 points a year over 3 years. The big winners (EWY, EWT, DXJ) are the chip/yen stories, and that history says nothing about the future.

## 4. Currency and the Fed hike cycle

- **Now:** Dollar index about 104.2 on Dec 1, just under a 20-month high of 104.6 hit on Monday. The 10-year yield touched about 5.0%. A 25 bp hike on Dec 9 is priced at about 93-96% (CME FedWatch, via press). The yen is close to 160 per dollar, a level where Japanese intervention is a watch item. (Source: Kitco/Reuters-type wires and investing.com via search; headline figures, not independently checked.)
- **During the selloff:** UUP rose 3.0% from Nov 9 to Nov 30 (28.97 to 29.83), so a US-dollar investor in unhedged funds lost a bit more than local-currency investors in those weeks. This is a small effect next to the equity move.
- **What a hike cycle has meant:** BofA expects higher US rates and a stronger dollar to weigh on EM in a potentially volatile Q1, with a weaker dollar later in 2027 as a tailwind (via press summary). As background (from my own memory of 2022, not verified in this session): a rapid hiking cycle coincided with a strong dollar and weak ex-US dollar returns, especially EM and Japan. That is one episode, not a law.
- **Hedging:** A US investor who hedges foreign currency pays roughly the US-minus-foreign interest rate gap. With the Fed hiking, hedging gets more expensive. DXJ (hedged Japan, 0.48%) is the only hedged fund I looked at. Because the hedge is a bet against the yen, it hurts if intervention pushes the yen up.
- **Practical view:** Do not time the dollar. Currency is a risk held on purpose in a large international sleeve; over decades it has been roughly neutral, and a stronger dollar today also means ex-US assets are cheaper to buy in dollars. Keep unhedged for the core.

## 5. Tax notes for US taxable investors

Not tax advice; confirm with the 1099-DIV and a preparer.

- **Foreign tax credit:** foreign tax withheld inside a fund shows in Box 7 of the 1099-DIV and can be claimed on a US return, but not in an IRA/401(k). Source: IRS Form 1116 instructions and practitioner threads found via search.
- **Simplified election:** if total creditable foreign tax is no more than $300 ($600 joint) and all of it is reported on a payee statement such as a 1099-DIV, it can be claimed directly without Form 1116 (the Form 1116 instructions I found are for 2025; confirm 2026). A small international sleeve will often be under the limit; a large sleeve in a growing portfolio may exceed it, and Form 1116 would then be required.
- **VXUS reporting:** Vanguard publishes an annual foreign tax credit worksheet per fund (ftcws, links below). Community-reported VXUS figures are about 88-90% foreign-source income and about 64.5% qualified (older tax years, unofficial). Foreign qualified dividends for the credit and for the lower tax rate follow different rules, so do not assume they match.
- **Withholding varies by country** (for example Switzerland's statutory 35% is reduced by treaty to 15%, and only the treaty-rate amount is creditable). A fund cannot always reclaim the excess. Rates for Japan, Korea, Taiwan and India were not confirmed in this session.
- **Holding period (from memory, unverified here):** the foreign tax credit and qualified-dividend treatment need a minimum holding period around the ex-dividend date (generally 16 days for common stock). Weekly buying in a long-term fund does not usually create a problem.
- **Fund-level taxes:** India's own capital gains taxes are borne inside INDA and reduce NAV, not creditable on a US return (from memory, unverified). One more small reason to cap the satellite.
- **Taxable-account implication:** funding the sleeve by selling appreciated US holdings realises gains. Using new money only keeps the cost basis clean.

## 6. Generic illustration: new buying needed without selling

Pure arithmetic (`data/staging_math.csv`, built by `scripts/build_tables.py`): for a portfolio that is 5% international today, with no sales and equal returns, the new international buying needed to reach each target weight, as a percentage of today's total portfolio value, is:

| Target international weight | New international buying needed (% of today's portfolio) |
|---|---|
| 10% | 5.6% |
| 15% | 11.8% |
| 20% | 18.8% |
| 25% | 26.7% |
| 30% | 35.7% |

In words: a portfolio that is 5% international today needs new international buying equal to about 36% of its current value to reach 30% without selling. The formula is (target - start) / (1 - target). The build is a multi-year process, not a one-step switch. If US assets keep outperforming, the number grows; if international outperforms, it shrinks.

General points on pacing (rules based on calendar or weight, not price):

- Where new contributions are small relative to the portfolio, a more modest interim target (for example 20%) is more practical than selling US winners in a taxable account.
- Lump-sum investing has historically beaten staged entry about two-thirds of the time (general finding, not verified here), so staging is a comfort choice that costs little in expected return.
- If used, the optional INDA satellite fits as a small fixed share (about 10%) of each international purchase until it reaches about 3% of the portfolio.
- Rebalance with new money rather than sales while the holding is in a taxable account.

Sleeve at a 30% target: VXUS about 27%, INDA about 3% (or all VXUS 30%).

## 7. What would change this view

- **Less AI concentration desired:** replace part of VXUS with IEFA or VGK (both have no Korea/Taiwan); this gives up EM and Korea breadth.
- **Valuation gap closes:** if the developed ex-US forward discount to the US falls below about 10% (it is about 22% on MSCI Oct 30 data), the case for accelerating weakens; pace the build at the speed of new contributions only.
- **Hawkish surprise:** a 50 bp hike or dollar index above about 110 favours slowing EM (VWO/IEMG) buying; core VXUS buying continues.
- **Korea/Taiwan earnings downgrades:** memory-chip earnings are cyclical. A downgrade cycle would hit VXUS's chip names and the chip tilt hard.
- **India valuation or fee:** verify INDA's valuation and fee on the issuer page; skip the satellite if the premium looks large or the fee is higher than 0.62%.
- **Tax threshold:** foreign tax above $300/$600 shifts a filer to Form 1116.
- **Index changes:** FTSE or MSCI reclassifying Korea or adding China A shares would change which funds hold what.

## Caveats

1. **Most fund facts came from web-search summaries, not issuer pages.** StockAnalysis, iShares, IRS and Motley Fool pages could not be fetched in this session (network allowlist). Expense ratios for VXUS, VEA, IXUS, SPDW, SPEM, IEFA, IEMG, VWO and DXJ were found in search results; ACWX, VGK, EWJ, INDA, EWY, EWT are from memory and unverified.
2. **Webull data:** performance end date Nov 30, top-10 only, some lines are cash or derivative placeholders. Yields and P/E on the snapshot (P/E 0.0) were unusable.
3. **Valuation rows mix indexes and dates** (S&P 500 data is Nov 13, MSCI is Oct 30 via a secondary site, VXUS P/E is a stale StockAnalysis snapshot). Treat the gap as roughly 20-25%, not precise.
4. **Hedge/FX history, holding-period rule, India fund-level tax and the lump-sum-vs-staging statistic are from memory**, not checked here.

## Sources

- Webull MCP (read-only): get_fund_performance, get_fund_holdings, get_stock_bars, get_stock_snapshot, 2026-12-01.
- VXUS holdings, P/E, top 10: https://stockanalysis.com/etf/vxus/ and https://stockanalysis.com/etf/vxus/holdings/ (via search snippets)
- VXUS sectors/countries: https://workplace.vanguard.com/iippdf/pdfs/FS3369R.pdf (snippet); holdings count 8,882 (Sep 30): https://www.trackinsight.com/en/fund/VXUS/holdings
- VEA: https://fund-docs.vanguard.com/F0936.pdf ; https://etf.pionline.com/fund/VEA
- IXUS: https://www.ishares.com/us/products/244048/ishares-core-msci-total-international-stock-etf ; https://etf.pionline.com/fund/IXUS
- IEFA, IEMG: https://www.blackrock.com/us/individual/products/244049/IEFA ; https://www.ishares.com/us/products/244050/IEMG
- SPDW/SPEM: https://etfdb.com/tool/etf-comparison/SPDW-SPEM/ ; https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-portfolio-emerging-markets-etf-spem
- VWO and Korea classification: https://www.morningstar.com/funds/this-vanguard-fund-offers-affordable-emerging-market-exposure ; https://investor.vanguard.com/etf/profile/vwo
- DXJ: https://www.wisdomtree.com/us/investments/etfs/equity/dxj
- S&P 500 valuation: https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_111326.pdf
- ex-US valuation: https://www.redwheel.com/uploads/2026/07/fd92adaad43f234cc1a70ea48e15678a/redwheel_value___income___the_case_for_international_value___june_2026.pdf ; https://alphio.ai/blog/international-stocks-vs-us-stocks-2026-strong-dollar-guide ; https://www.westernsouthern.com/-/media/files/touchstone/fund-literature/tsf-international-equities-monthly.pdf ; https://www.lazardassetmanagement.com/docs/113614/WhyInternationalEquities.pdf
- Concentration: https://www.fool.com/investing/2026/06/30/these-3-tailwinds-could-make-international-stocks/
- MSCI EM weights: https://www.msci.com/indexes/markets-in-motion/visualizations/taiwan-at-the-top-msci-em-weight-breakdown
- Fed/dollar: https://www.kitco.com/news/off-the-wire/2026-12-01/world-stocks-kick-december-gains-dollar-eases ; https://www.investing.com/analysis/fed-rate-hike-december-2026-what-it-means-for-stocks-ai-and-bitcoin-into-2027-200692511
- Tax: https://www.irs.gov/instructions/i1116 ; https://investor.vanguard.com/content/dam/retail/us/en/pdfs/taxes/ftcws-012026.pdf ; https://www.simplysafedividends.com/foreign-dividend-withholding-tax/

Files: `data/fund_menu.csv`, `data/performance_to_2026-11-30.csv`, `data/selloff_nov2026.csv`, `data/top10_concentration.csv`, `data/staging_math.csv`, `scripts/build_tables.py`.

Nothing here is investment advice.
