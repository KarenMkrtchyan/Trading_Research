# Stable sleeve research for a hiking cycle

As of 2026-12-01. Research notes, not advice. Percentages only; no dollar amounts. General analysis for US taxable investors.

## Summary

1. **Candidate defensive building blocks** (an analysis, not a recommendation to trade):
   - **Cash-like ballast: SGOV** (0.09% fee, about 3.6-3.7% yield, near-zero duration). T-bill yields reset upward as the Fed hikes. In the Nov selloff it rose 0.1%.
   - **Equity stable: SCHD** (0.06%, 102 holdings, about 3.0% yield, mostly qualified dividends, P/E about 15.5-17.9 versus 25-27 for most alternatives). It is cheaper than the rest, but it only cushions partway: it lost 5.5% versus VOO's 8.7% in the selloff.
2. **Optional diversifier: XLU** (0.08%, P/E about 18, +1.4% in 2022, -2.6% in the selloff). It is the best diversifier in the data after cash. Alternatives are SPLV and XLP (see tables). Keep any allocation small because utilities are rate-sensitive and now partly an AI-power trade (NEE 12.9%, CEG 5.7%).
3. **Weak fits as a defensive core:** QUAL (behaved like VOO: -20.5% in 2022, -7.5% in the selloff), long TIPS funds (TIP, SCHP: -12% in 2022), XLRE (-26% in 2022, non-qualified dividends), NOBL (0.35% fee, -6.5% in 2022).
4. **Broad-market funds are not defensive.** VOO fell 8.7% from Nov 12 to Nov 20, with NVDA at 7.6% and AAPL at 7.7% of it, and fell 18.2% in 2022. A portfolio that holds mostly VOO and single growth stocks is overwhelmingly growth.
5. **Rebalancing toward 50/50 by new money alone is rarely realistic.** See the illustration in section 3.

## 1. Candidates compared

Yields are Webull trailing figures from 2026-12-01. Fees, P/E and holdings are from issuer pages found by search (dates in the CSV). Full table with sources: `data/fund_comparison.csv`.

| Fund | Fee | Yield | Holdings | Top-10 weight | P/E (source, date) | Mega-cap/NVDA overlap | Tax character |
|---|---|---|---|---|---|---|---|
| VOO (reference) | 0.03% | 1.1% | ~500 | 37% | 28.9x (Sep 2025, stale) | NVDA 7.6, AAPL 7.7, MSFT 5.9 | Qualified |
| SCHD | 0.06% | 3.0% | 102 | 41.5% | 15.5-17.9x (sources conflict) | None of NVDA/AAPL/MSFT in top 10; TXN 4.3 + QCOM 4.1 are semis | Mostly qualified |
| VIG | 0.04% | 1.5% | 332 | 34.8% | 26.6x (Jun 2026) | AAPL 4.8, MSFT 4.7, AVGO 3.8 | Mostly qualified |
| DGRO | 0.08% | 1.9% | ~395 (Apr) | 26.7% | 25.0x | AAPL 3.2, MSFT 2.9, AVGO 2.3 | Mostly qualified |
| USMV | 0.15% | 1.4% | 173 | 15.4% | 25.9x | MSFT 1.5; tech sector ~32-34% | Mostly qualified |
| SPLV | 0.25% | 2.2% | 100 | 12.5% | not found | None; utilities and financials heavy | Mixed (utility/REIT portions unverified) |
| QUAL | 0.15% | 0.9% | not verified | 43.3% | 29.6x (Jul, stale) | AAPL 7.8, MSFT 7.7, NVDA 4.4 (Webull) or 6.4 (P&I) | Qualified |
| VYM | 0.04% | 2.3% | ~602 | 25.5% | ~20-21x (Yahoo) | AVGO 6.1 | Mostly qualified |
| NOBL | 0.35% | 1.9% | 70 | 16.6% | 21.4x (Jul) | None (equal weight) | Mostly qualified |
| XLP | 0.08% | 2.4% | 33 | 64% (WMT 11.6, COST 9.6) | 26.4x trailing, 21.8x FY1 | None | Mostly qualified |
| XLV | 0.08% | 1.4% | 63 (Feb) | 60% (LLY 16.7) | 21.7x FY1 | None | Mostly qualified |
| XLU | 0.08% | 2.8% | not verified | 58% (NEE 12.9) | ~18.2x (ETFdb, undated) | None | Mostly qualified |
| XLRE | 0.08% | 3.3% | 30-31 | n/a | 34.9x (understates; REITs use FFO) | None | Largely non-qualified |
| SGOV | 0.09% | 3.6% (SEC 3.71%) | T-bills | n/a | duration under 0.1 yr | None | Ordinary federal; mostly state-exempt |
| BIL | 0.14% | 3.7% | T-bills | n/a | duration 0.11 yr | None | Same |
| SHV | 0.15% | 3.7% | T-bills/short | n/a | duration 0.27 yr | None | Same |
| TIP | 0.18% | 4.3% | TIPS | n/a | duration 6.26 yr, real yield 2.86% | None | Ordinary incl. inflation accrual |
| SCHP | 0.03% | 5.0% | TIPS | n/a | duration not found | None | Same |
| VTIP (extra) | not verified | 4.8% | short TIPS | n/a | not verified | None | Same |

Observations:
- Dividend-growth funds are not as defensive as the label suggests. VIG, DGRO and QUAL hold the same mega-cap tech as the broad market. VYM's largest holding is AVGO (6.1%). SCHD's top 10 has TXN and QCOM, which sold off with semis (SOXX fell 20.4% over the same days).
- Valuation: SCHD is the only broad equity option under about 18x. VIG, USMV, DGRO and XLP trade at 25-27x trailing, similar to the market. A "stable" fund at a market multiple is not a valuation cushion.
- SPLV and USMV are cheap in volatility terms but not in price. SPLV charges 0.25%. USMV is 0.15% but about a third tech.

## 2. Behavior in drawdowns

Source: Webull daily and monthly bars (adjusted for dividends, which I checked against totalrealreturns.com for SCHD, VYM, VIG, XLRE: matches to 0.1 point). Data in `data/behavior.csv`, `data/closes_nov2026.csv`, `data/closes_2022.csv`; script in `scripts/returns.py`.

| Fund | Nov 12 to Nov 20 (selloff) | Share of VOO's drop | Mon Nov 23 (squeeze) | 2022 calendar | 2022 low (sampled month-ends) |
|---|---|---|---|---|---|
| VOO | -8.7% | 100% | +4.5% (from Nov 20 close) | -18.2% | -23.9% |
| SOXX (semiconductors, reference) | -20.4% | 235% | +13.6% | -35.1% | -40.7% |
| SCHD | -5.5% | 64% | +1.3% | -3.3% | -15.7% |
| VIG | -6.4% | 74% | +2.2% | -9.8% | -20.2% |
| DGRO | -5.6% | 65% | +1.6% | -7.9% | -18.6% |
| USMV | -5.6% | 64% | +2.2% | -9.4% | -17.4% |
| SPLV | -2.6% | 30% | +1.0% | -4.9% | -14.4% |
| QUAL | -7.5% | 86% | +3.8% | -20.5% | -27.8% |
| VYM | -6.8% | 78% | +1.9% | +0.4% | -12.7% |
| NOBL | -3.0% | 34% | +1.3% | -6.5% | -17.5% |
| XLP | -0.7% | 8% | -0.1% | -0.8% | -11.9% |
| XLV | -5.6% | 65% | +1.2% | -2.1% | -13.1% |
| XLU | -2.6% | 29% | +1.5% | +1.4% | -6.5% |
| XLRE | -4.3% | 49% | +1.0% | -26.3% | -28.9% |
| SGOV / BIL / SHV | +0.1% | n/a | 0.0% | BIL +1.4%, SHV +0.9% | about 0% |
| TIP / SCHP | +0.9% | n/a | -0.1 to -0.2% | -12.3% / -12.0% | -13.9% / -13.8% |
| VTIP (short TIPS) | +0.4% | n/a | -0.1% | -2.9% | -4.2% |

How to read it:
- The 2022 low column samples only Jun, Sep and Dec month-ends, so true lows were deeper. Treat it as a ranking, not a measurement. Nov 2026 is one week and one episode.
- In the squeeze, defensives gave back little (SCHD +1.3% vs VOO +4.5%). That is the cost of ballast: some of the rebound is given up.
- XLU and XLP fell far less than VOO or SOXX. XLV fell 5.6%, about the same as SCHD, because LLY, JNJ and ABBV are 34% of it.
- T-bill funds were the only assets positive in both episodes (XLU and VYM were positive in 2022 but fell in the selloff). TIPS rose in the selloff (rates fell that week) but were hit hard in 2022 when rates rose. Lesson: TIPS protect against inflation surprises only if real yields do not rise.
- Prior hiking cycle context: 2022 started with real yields near negative and the 10-year TIPS yield is 2.79% now (Plain Vitals, Nov 27). The starting point is different, but duration risk still applies: TIP duration is 6.26 years, so a 1 point rise in real yields costs roughly 6%.

## 3. Illustration: reaching 50/50 growth vs stable

Some investors target a split such as 50/50 between growth and stable assets. The arithmetic is the same for any portfolio. If growth is 90% of the portfolio and stable is 10%, adding new money X (as a fraction of today's total) to stable only gives growth / (1 + X) = 50%, so X = 0.9 / 0.5 - 1 = 0.8. New contributions would have to equal about 80% of the portfolio's current value. At 80% growth the figure is 60%; at 70% growth it is 40%.

| Starting growth share | New contributions needed (share of current value) |
|---|---|
| 70% | ~40% |
| 80% | ~60% |
| 90% | ~80% |
| 95% | ~90% |

Without selling, interim targets (for example 70/30) are more reachable. Selling appreciated growth positions realizes gains: gains on assets held over a year are long-term, anything under a year is ordinary income. If growth falls in price, the ratio improves by price moves alone, so buying stable assets only to chase a ratio after a drop is a separate decision.

Whether a broad index fund such as VOO counts as growth or stable changes the answer a lot. Its 2022 drawdown (-18%), the selloff drop (-8.7%) and roughly 35% weight in 9 mega-caps argue for counting it as growth.

## 4. Fit for US taxable investors and a hawkish Fed

- **SGOV / BIL / SHV:** interest is ordinary income federally, but most of it is state-exempt (SGOV was 97.5% US-government-interest in 2024 per MyMoneyBlog, so check the fund's annual supplement; 1099-DIV may not show it). In a high-tax state this can beat a bank account. Yield (about 3.6%) is roughly equal to PCE inflation (3.8%) and slightly above core (3.3%): ballast, not growth. Bill funds reprice upward with hikes.
- **SCHD:** about 3.0% yield mostly qualified, so tax-efficient, but shares must be held more than 60 days around each ex-date. Distributions here: 0.2665 (Sep 2026), 0.2525, 0.2569, 0.2782.
- **TIPS funds:** the inflation accrual is paid out as taxable income each month, but the fund is a bond that can fall 12% (2022). Poor fit for taxable accounts. For inflation protection, VTIP (short duration) is the least bad (-2.9% in 2022).
- **XLRE:** REIT dividends are largely non-qualified (ordinary income) and it fell 26% in 2022. Skip.
- **Utilities and staples:** mostly qualified dividends. Utilities did fine in 2022 (+1.4%) but are rate-sensitive in principle, so the 2022 result may not repeat.

Net: bills for ballast, SCHD for equity-stable, with a small XLU or XLP allocation.

## 5. Best-fit options and what would change them

Best-fit options for a defensive allocation in a hawkish-Fed environment:
- **Core:** T-bill funds (SGOV, or BIL/SHV) for cash-like ballast, and SCHD for equity-stable exposure.
- **Optional diversifier:** XLU in small size. Alternatives: SPLV (lowest equity drawdown, but 0.25% fee, no P/E found) or XLP (2.4% yield, but 26x trailing and 21% in two stocks).
- **XLV:** behaves like SCHD in the selloff, not like ballast.

What would change the view:
- Fed signals a peak or cuts and core inflation falls: extending some bill money into short TIPS or Treasuries becomes more attractive (bond prices would rise).
- Core inflation re-accelerates or hikes exceed expectations: bills remain the safer choice; TIPS and rate-sensitive sectors look worse.
- SCHD re-rates toward 22x or its top holdings (TXN, QCOM, energy) deteriorate: reconsider VYM or SPLV.

Risks:
- **Inflation:** 3.8% PCE means bills earn about zero real return; equity dividends are not inflation-linked.
- **Duration:** TIPS, utilities, REITs and staples all lose when real yields rise (2022 lesson). Bills do not.
- **Concentration:** SCHD's top 10 is 41.5% of the fund, and 8.4% is in two chip stocks plus about 7.8% in CVX and COP, so oil or semis shocks reach it. XLP, XLV and XLU are 58-64% in ten names.
- **One-episode bias:** the selloff is seven trading days; 2022 is one cycle with different starting conditions.

## Caveats and unverified items

- Blocked sources: stockanalysis.com and ssga.com could not be fetched directly (network restriction). I used web-search summaries of issuer pages, so some figures are search-snippet quality and dated.
- Conflicts: SCHD P/E (15.5 vs 17.9), QUAL NVDA weight (4.4 vs 6.4), VIG fee (0.04 to 0.06), TIP SEC yield (3.5% to 9%, unusable).
- Not found or not verified: VOO 2026 P/E, SPLV P/E and sector weights, XLU holdings count, SCHP duration, VTIP fee, SCHD sector weights, SGOV 2022 performance (fund returns used BIL/SHV instead).
- Fed hike odds, PCE 3.8%/3.3%, 10-year 4.85%, VIX and oil are user-supplied macro inputs and were not independently verified. A source (Treasury Rate Watch) put the 10-year at 4.94% on Nov 27 and TIPS real yield at 2.79%.
- Top-10 weights are from Webull's holdings tool (2026-12-01); lower holdings (including any NVDA below the top 10) are not visible.
- Tax statements (state exemption percentage, 60-day holding rule) need checking against current-year fund supplements and each investor's own situation.

## Sources

- SCHD: https://schwabassetmanagement.com/products/schd ; https://stockanalysis.com/etf/schd/ ; https://247wallst.com/investing/2026/06/16/schd-now-concentrates-42-percent-of-your-money-in-just-10-stocks-here-is-who-should-still-own-it/
- VIG (Vanguard fact sheet): https://investor.vanguard.com/etf/profile/portfolio/vig ; VYM: https://workplace.vanguard.com/iippdf/pdfs/FS923R.pdf ; https://finance.yahoo.com/quote/VYM/key-statistics
- DGRO: https://www.ishares.com/us/products/264623/ishares-core-dividend-growth-etf-dgro ; USMV: https://www.ishares.com/us/products/239695/ishares-msci-usa-minimum-volatility-etf ; QUAL: https://www.blackrock.com/us/individual/products/256101/ishares-msci-usa-quality-factor-etf ; https://etf.pionline.com/fund/QUAL
- SPLV: https://etf.pionline.com/fund/SPLV ; https://www.etfcentral.com/compare-etfs/SPLV-vs-USMV ; NOBL: https://www.proshares.com/our-etfs/strategic/nobl ; https://stockanalysis.com/stocks/nobl/
- XLP: https://www.ssga.com/us/en/intermediary/etfs/funds/consumer-staples-select-sector-spdr-fund-xlp ; XLRE: https://www.ssga.com/us/en/individual/etfs/funds/the-real-estate-select-sector-spdr-fund-xlre ; XLV/XLU: https://etfdb.com/etf/xlu ; https://www.etfdb.com/etf/xlv
- SGOV: https://www.ishares.com/us/products/314116/ishares-0-3-month-treasury-bond-etf-sgov ; BIL: https://www.ssga.com/us/en/individual/etfs/funds/spdr-bloomberg-1-3-month-t-bill-etf-bil ; SHV: https://www.ishares.com/us/products/239466/ISHARES-SHORT-TREASURY-BOND-ETF
- TIP: https://www.ishares.com/us/products/239467/ishares-tips-bond-etf ; SCHP: https://www.etfcentral.com/fund/SCHP
- Tax: https://www.mymoneyblog.com/sgov-stip-tip-ishares-etfs-claim-your-state-income-tax-exemption-2024-2025.html ; https://www.wisdomtree.com/investments/blog/2026/02/24/dont-overlook-the-state-tax-exemption-on-us-treasury-income-it-could-be-costly
- 2022 returns cross-check: https://totalrealreturns.com/n/SCHD,VYM,VIG,NOBL,SDY,DGRO ; https://totalrealreturns.com/n/XLP,XLV,XLU ; https://totalrealreturns.com/n/XLP,XLU,XLF,XLRE,XLK
- TIPS real yields: https://plainvitals.com/economy/indicator/DFII10 ; https://treasuryratewatch.com/daily/tips-real-yields ; https://tipswatch.com/
- VOO: https://investor.vanguard.com/investment-products/etfs/profile/VOO ; https://etf.pionline.com/fund/VOO
- Prices, bars, holdings top 10, dividends: Webull market-data tools (read-only), 2026-12-01.

Nothing here is investment advice.
