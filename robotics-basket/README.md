# Industrial robotics and automation basket, Dec 1, 2026

Research notes on one investment theme. Prices, financials, fund holdings and instrument status are from the Webull market-data tools on 2026-12-01 (read-only). Web sources are linked per claim. Items that could not be verified are labelled.

## Verdict first

1. **A robotics basket is worth building only as a small, automation-weighted allocation, not as more chip exposure.** Compute names such as NVDA, and semiconductor ETFs such as SOXX, already carry heavy AI-capex risk. In the Nov 13-20 selloff, NVDA fell 24.5% and SOXX 20.4%; the "robotics" names that behaved like chips (OUST, TER, YASKY) fell 20-35%. The names that fell least were the automation and sensing companies (ROK, FANUY, CGNX, ISRG: 9-13%).
2. **Proposed basket: five names, weighted within the basket (sums to 100%):** ROK 25%, CGNX 25%, FANUY 25%, TER 19%, OUST 6%. NVDA is not added (it is the largest single-name overlap with semiconductor ETFs and with every robotics ETF that holds it).
3. **Ranked top 3 for the robotics thesis:** (1) ROK, (2) FANUY, (3) CGNX. Reasons and the case against each are below.
4. **ETF-only alternative:** ROBO and BOTZ together, at roughly 62% and 38% of the sleeve. ROBO has less NVDA/ISRG concentration but a 0.95% fee; BOTZ is cheaper (0.68%) but 57% in its top 10 and 6.2% NVDA.
5. **The valuation is not cheap.** Trailing P/E for the profitable names is 25-38x; VOO's forward P/E was 16.9x as a broad-market reference. The premium is for cyclical industrial growth, with a 25 bp hike expected on Dec 9. The basket fell 14.9% in the selloff versus 8.7% for VOO, so it adds volatility, not diversification.

## 1. ETFs: what exists and is tradable on Webull

All of these returned status `OC` (tradable) in the Webull instrument search. IRBO does not exist any more: BlackRock renamed it iShares Future AI & Tech (ARTY) on Aug 12, 2024 and changed the index, so ARTY is an AI/tech fund, not a robotics fund ([BlackRock/Fintel summary](https://fintel.io/s/us/irbo)). The 0.47% fee often quoted for IRBO is the old fund's.

| ETF | Fee | AUM | Top-10 weight | NVDA weight | Notes |
|---|---|---|---|---|---|
| BOTZ | 0.68% | $2.8B (Webull) | 57.4% | 6.17% | ISRG 10.6%, Keyence 8.7%, Fanuc 8.5%, ABB 7.6%; cap-weighted |
| ROBO | 0.95% | $1.7B (Webull) | 18.4% | below 1.6% (not top 10) | Near equal-weight, industrial automation tilt; one source cites beta 1.40 |
| ROBT | 0.65% | ~$0.71B (secondary) | 20.1% | below 1.8% | 104 holdings; Appian, SentinelOne, Cloudflare: software-heavy, so less of a pure robotics exposure |
| KOID | 0.79% | ~$0.25B (secondary) | 25.7% | below 2.3% | Humanoid/physical AI, China A-shares (Yushu, Inovance) |
| BOTT | 0.35% | ~$0.065B (secondary) | not retrieved | n/a | Tiny and young |
| IBOT | 0.47% | ~$0.10B (secondary) | not retrieved | n/a | VanEck; tiny |
| HUMN | 0.75% | n/a | not retrieved | n/a | Roundhill humanoid |
| ARKQ | 0.75% | $1.89B (Morningstar) | not retrieved | n/a | Active, broader autonomy theme |

Overlap with semiconductor ETFs: SOXX's top 10 are AMD 9.1%, AVGO 8.5%, NVDA 6.9%, MU 6.8%, INTC 6.5%, TXN 5.5%, ADI 4.8%. So buying TXN or ADI as "components" would mostly stack on SOXX (together 10.3% of that fund). BOTZ's NVDA weight is 6.2%; NVDA is a small part of BOTZ, so the overlap is not the main problem with it. The main problem is concentration (ISRG, Keyence, Fanuc, ABB are 35% of the fund) and Japan/Europe-heavy holdings.

Hand-built basket versus ETFs: fees are zero on the singles versus 0.65-0.95% a year, and the weights are chosen directly. The cost is single-name risk and effort. In the selloff the hand basket (-14.9%) landed between BOTZ (-13.0%) and ROBO (-14.2%) and KOID (-14.6%); it did not beat them. Holdings counts for BOTZ/ROBO and full holdings for BOTT/IBOT/HUMN/ARKQ were not retrievable (Webull returns the top 10 only).

Sources: [BOTZ/ROBO/ROBT/KOID/IRBO fee comparison search](https://www.etfcentral.com/compare-etfs/BOTZ-vs-KOID), [ROBT vs KOID](https://www.etfcentral.com/compare-etfs/ROBT-vs-KOID), [BOTT/IBOT/HUMN/ARKQ fees](https://www.morningstar.com/best-investments/robotics-automation-funds), [IBOT vs HUMN](https://www.etfcentral.com/compare-etfs/IBOT-vs-HUMN), [BOTT expenses](https://seekingalpha.com/symbol/BOTT/expenses). Full table: `data/etf_compare.csv`.

## 2. Candidate names

Layer mapping: Compute = chips/test; AI = labs/foundation models (no clean listed pure play, see caveats); Distribution = robot makers and deployers; Components and sensing = sensors, lidar, analog/power chips. Growth is last four reported quarters versus the same quarters a year earlier. Trailing P/E is Webull's (price over last four quarters of diluted EPS). **Forward P/E here is a proxy**: price over four times the next-quarter consensus EPS from Webull, because the sites normally used for annual consensus (StockAnalysis, etc.) were blocked in this session. ROK is the exception, using company FY27 guidance. Treat the proxy as rough, especially for seasonal or lumpy names.

| Ticker | Layer | Price | TTM rev growth | Trailing P/E | Fwd P/E (proxy) | Gross / op margin (latest qtr) | Robotics exposure I could verify | Customer concentration |
|---|---|---|---|---|---|---|---|---|
| NVDA | Compute | 156.75 | +93% | 16.8x | 13.7x | 74.8% / 65.3% | Not broken out; "Physical AI >$25B this year" is from a call summary (unverified) | Not checked |
| TXN | Components | 294.95 | +20% | 38.3x | 28.1x | 64.2% / 47.5% | Industrial = 33% of 2025 revenue; robotics not disclosed | No >10% customer found |
| ADI | Components | 369.03 | +38% | 36.1x | 30.5x | 69.3% / 42.7% | Industrial = 49% of FQ3'26 revenue; robotics not disclosed | Not verified |
| TER | Compute/Distr. | 245.96 | +75% | 28.2x | 29.5x | 59.1% / 30.8% | Robotics segment $89M of $1,083M = 8.2% (Q4'25); rest is chip and product test | Not verified company-wide |
| CGNX | Sensing | 51.58 | +16% | 36.2x | 32.8x | 70.8% / 32.2% | Logistics, packaging, consumer electronics, auto = ~85% of revenue; robot-guidance share not disclosed | Largest customer 15% (~$149M), secondary source |
| OUST | Sensing | 31.40 | +64% | N/M (loss) | N/M | 42.6% / -32.5% | Industrial, robotics, smart infrastructure verticals; no split | 2025: one customer ~21%, another ~11% |
| VPG | Sensing | 53.35 | +12% | N/M (loss) | ~125x | 40.2% / 3.2% | Sensors ~39% of 2023 revenue; robotics not disclosed | Not verified for 2025 |
| ROK | Distribution | 407.93 | +8% (FY26) | 30.4x (adj. EPS 13.42) | 27.2x (FY27 guide midpoint 15.00) | n/a | Factory automation; robotics (AMR) small, not disclosed | Not verified |
| SYM | Distribution | 42.49 | +25% | ~203x | ~132x | 22.6% / 7.0% | ~100% warehouse automation | Walmart ~84% of FY25 revenue, 90.5% in the June-26 quarter (secondary) |
| FANUY | Distribution | 17.49 | +13% (JPY) | 25.6x | n/a | 42.3% / 26.0% | FA division = 26% of Q2 sales; robot-only share not verified | Not verified |
| YASKY | Distribution | 45.98 | +6% (JPY) | 26.3x | n/a | 36.4% / 9.3% | Robot segment ~45% of nine-month sales (sources conflict: 47% elsewhere) | Not verified |
| ISRG | Reference | 421.75 | +21% | 51.0x | n/a | 67.4% / 19.4% | 100% surgical robotics: not industrial | Not verified |

Read-across from the table:
- **Only SYM and OUST are close to pure-play robotics by revenue, and neither is a good buy at size:** SYM gets about 90% of revenue from one customer at a 22.6% gross margin and over 130x forward earnings; OUST is loss-making at about 10x sales.
- **TER's growth is an AI-chip-testing story, not a robotics story.** Robotics was about 8% of Q4'25 revenue. Owning TER is owning more of the same AI-capex cycle as NVDA and SOXX, which is why it gets a small weight.
- **TXN and ADI are cheap relative to their own growth only if the industrial upcycle holds,** and they overlap SOXX; I left them out. ADI's Q4 FY26 print (Nov 24) coincided with a 17% one-day drop; I could not verify the reason (guidance was not retrievable).
- **ROK's trailing EPS in the Webull income statement lagged:** it had no September-quarter row. I used the company's Nov 5 release (FY26 sales $8,989M, +8%; adjusted EPS $13.42; FY27 guide adjusted EPS $14.50-15.50, organic growth 6-9%, with about 1 point from a tariff-refund accrual) ([Rockwell release](https://www.rockwellautomation.com/en-au/company/news/press-releases/Rockwell-Automation-Reports-Fourth-Quarter-and-Full-Year-2026-Results-Introduces-Fiscal-2027-Guidance.html)). Q4 organic growth was only 3%.

Sources: NVDA [Q3 FY27 release](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/); TXN [2025 call/10-K](https://www.fool.com/earnings/call-transcripts/2026/01/27/texas-instruments-txn-earnings-transcript/); ADI [FQ3'26](https://futurumgroup.com/insights/analog-devices-q3-fy-2026-earnings-hit-first-4-billion-quarter-on-ai-demand/); TER [Q4'25 results](https://finance.yahoo.com/markets/stocks/articles/teradyne-ter-q4-2025-earnings-165954145.html); CGNX [2025 10-K](https://s2.q4cdn.com/773500753/files/doc_financials/2025/ar/Cognex-2025-Form-10-K.pdf) and [concentration summary](https://www.panabee.com/news/cognex-earnings-2025-annual); OUST [10-K summary](https://policyrisk.com/world/company/OUST) and [FY25 results](https://www.barchart.com/story/news/518398/ouster-announces-results-for-fourth-quarter-and-full-year-2025); VPG [10-K FY2023](https://www.sec.gov/Archives/edgar/data/1487952/000148795224000006/vpg-20231231.htm); SYM [Walmart exposure](https://www.nasdaq.com/articles/should-investors-worry-about-symbotics-walmart-exposure) and [Robot Report](https://www.therobotreport.com/what-symbotic-growth-with-walmart-teaches-robotics-startups-about-anchor-customers/); FANUC [AJ Bell](https://www.ajbell.co.uk/news/articles/fanuc-raises-outlook-record-highs-following-first-half-profit-jump); Yaskawa [Quartr](https://quartr.com/events/yaskawa-electric-corporation-6506-q2-2027_FkEGQPLu) and [Gyokai Digest](https://www.gyokaidigest.com/en/companies/yaskawa). Full table: `data/candidates.csv`.

## 3. Foreign names on Webull (instrument search, 2026-12-01)

| Name | Symbol | Webull status | Verdict |
|---|---|---|---|
| FANUC | FANUY (ADR, OTC) | Tradable (OC); not fractionable, not marginable | Usable. About 68k shares a day, tight spread |
| Yaskawa | YASKY (ADR, OTC) | Tradable (OC); not fractionable, not marginable | Usable but thin: about 6k shares a day; use limit orders |
| FANUC ordinary | FANUF | Non-tradable (NT) | No |
| Samsung | SSNLF, SSNGY | Non-tradable (NT) | No |
| ABB | ABBNY | Liquidate only (CO) | No new buys |
| Keyence | KYCCF | Non-tradable (NT) | No (it is 8.7% of BOTZ) |
| Roborock | 688169 (Shanghai STAR) | Not found | No US ADR/OTC found; the Webull MCP rejects China/HK lookups so I could not check the app's China access ([Morningstar listing](https://www.morningstar.com.au/investments/security/SHSE/688169)) |

"Tradable" is the instrument flag from the market-data API; whether OTC trading is enabled depends on the individual brokerage account and should be confirmed with the broker. Also, OTC ADRs carry FX risk (yen), ADR fees withheld by the depositary, and Japanese dividend withholding. Samsung is in effect only reachable through ETFs (KOID holds none of it in its top 10; I did not verify any ETF's Samsung weight). Data: `data/webull_access.csv`.

## 4. How each traded: Nov 13-20 selloff and Nov 23 squeeze

Selloff = Nov 12 close to Nov 20 close. Squeeze = Nov 20 close to Nov 23 close. Nov 24 added is the next session. Daily closes from Webull; FANUY and YASKY are OTC ADRs, so their Nov 23 move reflects thin US-session trading while Tokyo was closed (Nov 23 is a Japanese holiday; this is my inference).

| Ticker | Selloff | Mon Nov 23 | Nov 24 | Nov 20 to Nov 30 |
|---|---|---|---|---|
| NVDA | -24.5% | +31.5% | -5.9% | +21.5% |
| SOXX | -20.4% | +13.6% | -8.3% | +11.8% |
| VOO | -8.7% | +4.5% | -0.5% | +5.9% |
| OUST | -35.0% | +17.2% | -10.4% | +24.1% |
| TER | -22.4% | +14.1% | -8.7% | +15.6% |
| YASKY | -20.1% | +9.6% | +0.1% | +17.0% |
| VPG | -18.6% | +7.6% | -8.6% | +16.6% |
| TXN | -15.6% | +10.4% | -11.2% | +7.8% |
| ADI | -15.5% | +9.5% | -17.4% | +1.4% |
| CGNX | -12.5% | +9.3% | -4.1% | +12.3% |
| SYM | -12.2% | +12.4% | +6.9% | +28.6% |
| FANUY | -11.6% | +7.0% | +0.1% | +12.3% |
| ROK | -10.1% | +5.7% | -0.2% | +9.3% |
| ISRG | -9.3% | +4.3% | +4.4% | +7.5% |
| BOTZ | -13.0% | +7.6% | +0.2% | +14.1% |
| ROBO | -14.2% | +6.6% | -1.2% | +10.1% |
| ROBT | -13.6% | +6.1% | -0.7% | +10.5% |
| KOID | -14.6% | +10.0% | -2.2% | +16.2% |
| HUMN | -16.4% | +10.3% | +0.3% | +23.5% |
| ARKQ | -17.6% | +8.3% | -2.7% | +13.4% |
| Proposed basket (weighted) | -14.9% | +9.2% | n/a | n/a |

What this says: the high-beta names (OUST, TER, NVDA) rebounded hardest on Nov 23 but then gave back 6-10% on Nov 24, so the "squeeze" did not fix their drawdowns. ROK, FANUY and ISRG lost about half what NVDA lost and were flat on Nov 24. I could not find a news source explaining Nov 20 or Nov 23 specifically (searches returned earlier November chip selloffs only), so the cause is **unverified**; and I did not test it as a "squeeze" (no short-interest data). Data: `data/selloff_squeeze.csv`.

## 5. Proposed basket

Single names, weighted relative to the basket (weights sum to 100%), no more than 25% in any name.

| Ticker | % of basket | Layer | Role |
|---|---|---|---|
| ROK | 25% | Distribution (automation) | Controls and software for factories; 27x FY27 guide; lowest selloff beta |
| CGNX | 25% | Components and sensing | Machine vision; 70% gross margin, 16% growth; 15% customer |
| FANUY | 25% | Distribution (robot maker) | Largest industrial robot maker; 25.6x; OTC friction |
| TER | 19% | Compute / distribution | AI test cycle plus UR and MiR cobots; growth +75%; only 8% robotics |
| OUST | 6% | Components and sensing | Lidar, high growth, loss-making; a small option-like weight, not a thesis |

Left out on purpose: NVDA (overlaps semiconductor ETFs), TXN and ADI (stack on SOXX), SYM (90% one customer, 22.6% gross margin, 130x+), VPG (loss-making, $0.7B market cap), YASKY (thin, 52-week range 38-95 unexplained), ISRG (surgical, 51x), TSLA (464x trailing).

Layer coverage: Compute is already well covered by NVDA and semiconductor ETFs such as SOXX; Distribution and Components and sensing are what this basket adds. **There is no listed pure-play for the "AI labs / foundation models" layer applied to robotics** that I could verify; Frontier AI lab IPOs are not robotics holdings. Custom AI silicon exposure is already in SOXX (AVGO 8.5%).

**ETF-only alternative:** ROBO about 62% + BOTZ about 38% of the sleeve. ROBO is the better diversifier and has less NVDA; BOTZ is cheaper but concentrated. Skip ROBT (software-heavy), KOID (China A-shares) and the sub-$100M funds (BOTT/IBOT) as core positions.

### Ranked top 3

1. **ROK.** Most direct automation capex exposure, best resilience in the selloff (-10.1%), FY27 guidance of 6-9% organic growth, and 27x on guided adjusted EPS. Case against: Q4 organic growth was 3%, and the beat leaned partly on tariff-refund effects; ARR growth has slowed every quarter.
2. **FANUY.** Best-known robot maker, 26% operating margin, +13% growth, 25.6x trailing, fell 11.6% in the selloff. Case against: OTC ADR with yen risk; the FA division is only 26% of sales and I could not verify the robot-only share.
3. **CGNX.** High-margin sensing that rides on robot and logistics automation. Case against: 36x trailing, a 15% customer (secondary source), and its end markets include consumer electronics and autos.

## Key risks

- **Same cycle as AI-chip holdings.** TER, OUST and any chip-linked name sold off with SOXX; this theme will not diversify an NVDA-heavy position in an AI-capex drawdown.
- **Rates and cyclicality.** A 25 bp hike on Dec 9 (expected) hits long-duration growth names; industrial automation orders are cyclical and depend on factory capex.
- **Valuation.** Most profitable candidates are 25-38x trailing. Several earnings figures are adjusted (ROK) or GAAP-affected by one-offs; the Webull trailing P/E for ISRG, ROK and YASKY mixes bases.
- **Concentration and liquidity.** SYM (Walmart), CGNX (15% customer), OUST (21% customer), and OTC spreads on FANUY/YASKY.
- **Data limits.** See below.

## What would change the view

- **More bullish:** robot-only revenue disclosed at 40% or more of FANUC's or CGNX's sales; ROK organic growth sustained above 6% for two quarters without tariff help; a pullback to the 20-22x forward range with orders still rising; a clean cut of SYM's customer mix below 70%.
- **Less bullish:** FA and robot orders at FANUC and Yaskawa turning down for two quarters; Cognex's top customer rising above 20%; ROK's FY27 guidance cut; the AI-capex trade breaking again (another SOXX leg down) while orders do not hold up; or a broker/OTC change that restricts FANUY.

## Caveats and unverified items

- **Forward P/E is a proxy** (four times next-quarter consensus), not annual consensus; no estimates exist in Webull for FANUY/YASKY (empty result), and the ADI and TER next-quarter figures may be on different bases (GAAP versus adjusted).
- **Customer concentration figures** for CGNX, OUST and SYM come from secondary summaries, not the filings themselves (sec.gov and most data sites were unreachable). VPG's only concentration disclosure I found is from FY2017.
- **Robotics revenue shares** are not disclosed for TXN, ADI, CGNX, ROK, VPG, OUST; FANUC's and Yaskawa's robot shares conflict or were not confirmed. TER's 8% is from Q4 2025, not the latest quarter.
- **ETF holdings** are top-10 only; ETF AUM for several funds is from secondary sources and dated June-September 2026; BOTT/IBOT/HUMN/ARKQ weights not retrieved.
- **The cause of the Nov 20 and Nov 23 moves, and of ADI's Nov 24 drop, was not verified.**
- **Yaskawa ADR's 52-week high of 95 versus 46 now, and FANUY's 26.8 versus 17.5,** are unexplained in my data; a change in ADR ratio, currency, or real drawdowns are all possible.
- Webull's NVDA figures (price 156.75, 16.8x trailing) are taken as given.
- Webull trailing EPS can differ from reported adjusted EPS (CGNX, TER, ROK).

Files: `data/candidates.csv`, `data/etf_compare.csv`, `data/selloff_squeeze.csv`, `data/webull_access.csv`, `data/proposed_basket.csv`; `scripts/build_tables.py` rebuilds them from the hard-coded Webull inputs.

Nothing here is investment advice.
