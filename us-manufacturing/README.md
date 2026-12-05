# US manufacturing: where are the better-priced opportunities?

Research notes as of Dec 1, 2026 (prices are Dec 1 intraday; selloff data are daily closes through Nov 30). Analysis of public data, not investment advice.

## Verdict

1. **The theme is real in the numbers, but it is not cheap.** Latest-quarter revenue growth is +11% to +28% for the best-run names (RTX, GE, Caterpillar, Eaton, GE Vernova), and most trade at 31x to 39x earnings. Only Caterpillar (about 22x to 23x) is below 30x, and that is still 44% above its own 2021-25 median.
2. **Ranking by merit (single names, ordered by risk-adjusted value):** 1) **Eaton (ETN)**, 2) **RTX**, 3) **Caterpillar (CAT)**. GE Aerospace is next in line but is the most expensive of the quality group (about 39x).
3. **Why these three:** ETN has the fastest growth (+28%) at a multiple only ~16% above its own median and is already 27% off its 52-week high. RTX is the only name whose multiple matches its own history (32.5x vs 31.5x median) and it fell least in the selloff (-3.9%). CAT is the cheapest multiple with +17% growth, but it is the highest-risk of the three (cyclical, tariff-exposed, fell 15% in the week). Order reflects risk, not upside.
4. **Lower-risk ETF route:** VIS (0.09% fee, ~396 holdings, top 10 = 29%) is the broadest option and can stand in for, or complement, single names. XLI is the alternative (0.08%) but it is a subset of the S&P 500, so it only reweights large-cap index exposure.
5. **Not favored now:** Micron (a peak-cycle trap, see below), GE Vernova (about 62x core earnings by estimate), Emerson and Rockwell (32x to 35x for +5% to +8% growth).
6. **Overlap matters more than the pick.** Several of these names trade with the AI-capex story and chip stocks. In the Nov 13-20 selloff, ETN, CAT and GEV fell 12% to 15%, while RTX, GE and the broad industrials ETFs fell 4% to 8% (VOO -8.3%). RTX showed the least overlap with large-cap index funds and AI-capex names.

## Single names

Trailing P/E = price / sum of last four reported quarterly diluted EPS (Webull). "Current-FY P/E" uses three or four reported quarters plus Webull's next-quarter estimate for calendar-year companies, or the just-reported fiscal year for ROK, EMR and MU. **It is not a true forward P/E:** Webull gives only the next-quarter estimate, and I could not get a reliable FY2027 consensus (see caveats). Own-history P/E is the median of year-end price / annual EPS for 2021-2025 (approximate).

| Ticker | Bucket | Price | Trailing P/E | Current-FY P/E | Own median P/E | Rev growth | Below 52w high | Nov 13-20 | Nov 23 squeeze |
|---|---|---|---|---|---|---|---|---|---|
| RTX | Aerospace/defense | 200.16 | 32.5x | 30.8x | 31.5x | +11.1% (Q3 y/y) | -11% | -3.9% | +2.4% |
| GE | Aerospace/defense | 335.96 | 38.8x | 39.1x | n/a | +15.9% (Q3) | -14% | -6.7% | +3.8% |
| ETN | Electrical/grid | 347.55 | 34.7x | 33.0x | 30.0x | +28.0% (Q3) | -27% | -11.8% | +8.0% |
| GEV | Electrical/grid | 790.01 | 62x core (est.) | 48x core (est.) | n/a | +26.8% (Q3) | -34% | -12.9% | +8.2% |
| CAT | Machinery | 590.66 | 23.2x | 22.0x | 16.1x | +17.3% (Q3) | -45% | -15.0% | +7.2% |
| ROK | Automation | 407.93 | 32.5x | 32.5x (FY Sep actual) | 30.3x | +7.8% (FY26) | -17% | -9.7% | +5.7% |
| EMR | Automation | 168.08 | 35.1x | 35.1x (FY Sep actual) | 32.8x | +5.4% (FY26) | -2% | -9.3% | +4.9% |
| MU | Domestic memory fabs | 720.26 | 9.7x | 9.7x (FY Aug actual) | 17.7x | +256% (FY26) | -43% | -23.6% | +19.0% |
| *Reference:* NVDA | | | | | | | | -22.9% | +31.5% |
| *Reference:* VOO | | | | | | | | -8.3% | +4.5% |

Full table: `data/stocks.csv`, `data/pe_history.csv`, `data/nov2026_selloff.csv`. The week is the Nov 13 close to the Nov 20 close; the squeeze is the Nov 20 close to the Nov 23 close.

**Notes per name**

- **ETN (rank 1).** Q3 revenue $8.95B vs $6.99B a year earlier. Q3 GAAP EPS $2.77 ($2.90 before extra items). The next-quarter estimate ($3.42) implies a step up, but Eaton missed its estimate in each of the last three reported quarters (Q3: $2.77 vs $2.98), so the growth is not translating into upside surprises. Risks: data-center spending is the same cycle as AI-chip names such as NVDA; 34x leaves little room for a miss; also held by GRID (7.5%) and, at 2.2%, by VIS.
- **RTX (rank 2).** Q3 revenue $24.97B (+11.1%), GAAP EPS $1.89 vs $1.52 estimate; it beat in each of the last four quarters. Trades in line with its own history. Risks: government budget and program timing, supply chain, a 32x multiple is high for a prime contractor (its 2021-2025 range was 27x to 36x).
- **CAT (rank 3).** Q3 revenue $20.7B (+17.3%), EPS $7.13 vs $7.09 estimate, but Q4 consensus ($6.50) is below Q3, and the stock is 45% below its 52-week high of $1,069. I did not find out why from the data I pulled; treat that drop as unexplained until the Q3 call is reviewed. Caterpillar's own tariff filing asks USTR not to stack Section 301 duties on steel/aluminum products already under Section 232 ([S&P Global](https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/5/metals-industry-backs-new-us-tariff-actions-clashes-on-targets-101477494)), which shows the input-cost exposure.
- **GE Aerospace.** Q3 revenue $14.1B (+15.9%), EPS $2.20 vs $2.01 estimate. The best business here, priced for it (39x), and its history is not comparable (reverse split and two spin-offs). Also 6.4% of XLI and 21% of ITA.
- **GE Vernova.** Reported trailing EPS of $38.16 is not usable: Q4'25 includes a $2.6B tax benefit and Q1'26 a $4.3B gain (operating line "unusual" item of -$4.25B). **My** approximation of core EPS removes both (trailing about $12.7; 2026E about $16.6, using Webull's Q4 estimate of $6.95, which looks high next to Q3's $4.82). This is an estimate, not a reported number. Even so it is the most expensive stock here.
- **ROK, EMR.** Neither is cheap for its growth. ROK missed its September-quarter estimate ($3.11 vs $3.54); EMR's fiscal-2027 first-quarter estimate is $1.24 vs $1.07 a year ago. Both are rate- and capex-cycle sensitive.
- **MU (avoid for this theme).** It does build in the US, but this is a memory-price cycle, not steady manufacturing growth. FY2026 revenue was $133.2B vs $37.4B and EPS $74.34 vs $7.59 a year earlier; the 9.7x P/E is on peak earnings, and in 2024 the same stock showed 120x on trough earnings. It also fell 23.6% in the chip selloff (most similar to NVDA and the SOXX chip ETF). Micron's Q4 report (revenue $54.2B, adjusted EPS $33.42, guidance of about $61.5B next quarter) matches Webull ([Micron prepared remarks](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf), [IBTimes](https://www.ibtimes.com/microns-earnings-beat-estimates-again-ai-demand-remains-high-its-stock-plunging-anyway-3808101)).
- **Left out:** Intel (negative trailing EPS, -$2.39), Corning (47x), Quanta (58x), Howmet (44x), Honeywell (Webull's 10.5x P/E rests on a trailing EPS of $22 inflated by spin-off gains; not usable). Their snapshots are in my notes, not in the CSVs.

## ETFs

| ETF | Fee | AUM | Holdings | Top 10 | Concentration note | Nov 13-20 | Squeeze |
|---|---|---|---|---|---|---|---|
| XLI | 0.08% | $30.4B | 82 | 36.5% | GE 6.4%, RTX 5.1%, CAT 4.9%, GEV 3.7%; includes rails, Uber, ADP | -7.4% | +3.9% |
| VIS | 0.09% | $8.2B | 396 | 29.1% | Broadest; mid and small caps included | -7.6% | +4.1% |
| ITA | 0.37% | $11.7B | 49 | 77.3% | GE 21.4% + RTX 17.0% = 38% | -7.5% | +3.5% |
| PAVE | 0.47% | $13.1B | 101 | 34.8% | Materials, rails, equipment; no single name above 3.9% | -7.7% | +4.8% |
| MADE | 0.40% | $0.05B | 116 | about 38% | Closest to a US manufacturing index, but tiny | -9.1% | +5.8% |
| AIRR | 0.69% | unverified | 52 | 33 to 40% | Small/mid-cap cyclicals | -10.7% | +5.1% |
| GRID | unverified | unverified | unverified | 57% | Holds ABB, Schneider, National Grid, E.ON: mostly not US manufacturing | -9.3% | +6.1% |
| ROBO | unverified | unverified | unverified | 18% | Global; includes Fanuc, Hexagon | -13.2% | +6.6% |
| *VOO* | | | | | None of the stocks above is in its top 10 | -8.3% | +4.5% |

- **Overlap with VOO:** XLI's holdings are S&P 500 members, so buying it is a sector overweight, not new exposure. VIS and PAVE add some mid caps that VOO lacks. I did not verify VOO's industrials weight (commonly cited as roughly 8-9%).
- **No ETF in this group beat VOO in the selloff week** except by a small margin (XLI -7.4%, VIS -7.6%, ITA -7.5% vs VOO -8.3%): the "manufacturing is a shelter" idea did not hold up strongly in this episode, and one week is a small sample.
- **MADE** (the closest to the theme) is worth watching but too small ($52M) to hold as a main route. RSHO (Tema American Reshoring) did not come back from the Webull instrument lookup, so I could not verify that it exists. BOTZ and XAR were not examined beyond a price quote.
- ETF P/E: Webull's ETF P/E field is not trustworthy (ITA shows 16.6x while its two biggest holdings trade at 32x and 39x), so I did not use it.

## Risks that apply to the whole theme

- **Rates:** a Fed hike on Dec 9 (given in the brief; not verified) raises the discount rate for 30x+ stocks and hits capital-spending demand with a lag. ETN, GE, RTX, ROK and EMR all trade at 31x to 35x trailing, so multiple compression is a bigger risk than a revenue miss.
- **Tariff input costs:** steel, aluminum and copper tariffs raise costs for machinery and electrical equipment makers. A June 2026 proclamation lowers some derivative-product tariffs through Dec 31, 2027, and BIS proposed adding 14 more derivative articles in August 2026 ([KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/08/us-bis-section-232-tariffs-derivative-articles.html), [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/06/annexed-opportunity-proclamation-provides)). Whether Section 301 duties stack on top of Section 232 is unresolved. Section 301 comments are due Jan 5, 2027 (from the brief; not independently confirmed).
- **Cyclicality:** ISM Manufacturing at 55.4 on Dec 1, 2026 (given in the brief; not independently confirmed) is an expansion reading; earnings of machinery names like CAT peak with it. CAT's EPS fell from $22.05 in 2024 to $18.81 in 2025 before this year's rebound.
- **Correlation with AI-capex names:** ETN, GEV and CAT trade with the AI-capex theme (NVDA, SOXX), so holding them alongside chip stocks does not diversify away the chip risk.

## Checks I ran

| Check | Result |
|---|---|
| Webull `pe_ratio` = price / `eps_ttm` | Matches for GE, RTX, ETN, CAT, ROK, EMR, MU, GEV |
| Sum of four quarterly EPS vs Webull trailing EPS | GE, RTX, ETN, CAT, ROK, EMR match to the cent; MU within 0.1 (share-count rounding) |
| Revenue growth recomputed from statement rows | Done for all eight (Q3 y/y, or fiscal-year for ROK, EMR, MU) |
| Micron Q4 FY26 revenue and EPS vs a second source | Webull $54.23B and $32.90 GAAP; Micron remarks and press give $54.23B and $33.42 adjusted. Consistent |
| ETF fees vs a second source | Two search results per fund; XLI 0.08/0.09, VIS 0.09/0.10, ITA 0.37/0.39, AIRR 0.69/0.70. Differences are rounding or dates |
| Holdings weights | Webull top 10 only; XLI Zacks article shows 38.3% (older) vs 36.5% (Webull today) |
| Own-history P/E | Prices are dividend-adjusted, so older P/Es are slightly understated; fiscal years of ROK, EMR, MU do not match the December price date |
| Zero rows of Webull `place_*` or watchlist tools called | Confirmed: only read-only market-data tools used |

## Could not verify

- **FY2027 consensus EPS and a true forward P/E** for any name. Web searches returned undated pages (for GE, an undated page shows a 2027 average near $8.75, about 38x, not used). The current-FY P/E column above is a proxy.
- stockanalysis.com is not reachable from this session (network allowlist), so its fund pages were replaced with Webull data plus other sites.
- **Section 301 comments due Jan 5, 2027, the ISM reading of 55.4 and the Dec 9 hike**: taken from the research brief; searches did not confirm the Jan 5 date. Check regulations.gov.
- Expense ratio and AUM for GRID, ROBO, SHLD; AUM for AIRR; the Tema reshoring ETF.
- Why CAT is 45% below its 52-week high and why GEV's Q4 estimate ($6.95) is so far above Q3; neither was investigated in earnings calls.
- My GE Vernova core-EPS figures are derived approximations (tax rate assumed 25%).

## Sources

- Webull market-data API (read-only), pulled Dec 1, 2026: snapshots, daily bars Nov 9-30, quarterly and annual income statements, next-quarter EPS estimates, fund briefs and holdings.
- ETF fees and holdings counts: [etfcentral XLI vs ITA](https://www.etfcentral.com/compare-etfs/XLI-vs-ITA), [XLI vs VIS](https://www.etfcentral.com/compare-etfs/XLI-vs-VIS), [walnutinvest XLI](https://walnutinvest.com/etf/xli), [etfbff VIS](https://etfbff.com/etf/vis/), [BlackRock MADE](https://blackrock.com/us/individual/products/337989/ishares-u-s-manufacturing-etf), [etfdb MADE](https://etfdb.com/etf/MADE/), [etfdb AIRR](https://etfdb.com/etf/AIRR/), [Seeking Alpha AIRR](https://seekingalpha.com/symbol/AIRR/expenses), [Zacks XLI](https://www.zacks.com/stock/news/2768001/should-you-invest-in-the-industrial-select-sector-spdr-etf-(xli)).
- Micron: [Q4 FY26 prepared remarks](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf), [IBTimes](https://www.ibtimes.com/microns-earnings-beat-estimates-again-ai-demand-remains-high-its-stock-plunging-anyway-3808101).
- Tariffs: [S&P Global](https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/5/metals-industry-backs-new-us-tariff-actions-clashes-on-targets-101477494), [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/08/us-bis-section-232-tariffs-derivative-articles.html), [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/06/annexed-opportunity-proclamation-provides).
- GE consensus search (not used in tables): [stockanalysis GE forecast](https://stockanalysis.com/stocks/ge/forecast/), [TIKR](https://www.tikr.com/blog/general-electric-stock-forecast-where-analysts-see-the-stock-going-by-2027).

## Rebuild

`python3 scripts/build_tables.py` regenerates `data/stocks.csv`, `data/pe_history.csv` and `data/nov2026_selloff.csv` from the figures hard-coded in the script. `data/etfs.csv` was written by hand from the sources above.

Nothing here is investment advice.
