# NVDA calls before the 10-Q: a decision dashboard

**Live page:** https://karenmkrtchyan.github.io/Trading_Research/nvda-decision/

A one-page dashboard for deciding whether NVDA call options make sense going into Monday Dec 7 2026. Nvidia's late 10-Q is due by Wed Dec 9. Data is as of the Fri Dec 4 close, plus after-hours trading to 8 pm ET. This is a research tool, not investment advice.

## What's on the page

1. **Price and events:** daily closes Jun–Dec 2026 with numbered events (board probe, Huang's resignation and reinstatement, Q3 beat, hearings, the NT 10-Q).
2. **Monday-open paths:** three scenarios measured from the $133.60 after-hours price, set against the options-implied one-day (±1σ, ±2σ) and Dec 11 ranges.
3. **Implied vs realized vol:** what calls cost (IV by expiry) against what the stock actually did (10-day to 1-year realized vol).
4. **Call calculator (closed form):** pick one of 10 calls, set your expected price at expiry and your volatility. It shows the estimated cost at Monday's open, breakeven, the chance of profit under the market's and your distribution, expected P/L, and the expected price you'd need just to break even on average.
5. **Monte Carlo simulation:**
   - Daily price paths to expiry, either lognormal or a bootstrap of NVDA's last 60 or 129 daily returns.
   - A mean-preserving 10-Q jump on Dec 9 (default ±8.7%, backed out of the Dec 11 options).
   - Outputs: chance of profit, expected P/L with standard error, a fan chart of paths, and a P/L histogram. Results use a seeded RNG, so they're reproducible.
6. **Case for and against, calendar, and a pre-trade checklist.**

Every chart is interactive:
- Hover anywhere for exact values, and hover the numbered events, reference lines, bars and dots for details.
- Drag across a chart to zoom in.
- Zoom out or double-click to go back.

## Key numbers (Dec 4 2026)

| Measure | Value |
|---|---|
| Close / after hours | $138.81 (−7.8%) / $133.60 |
| Dec 11 ATM implied vol | ~79% (Jan 15: 58%) |
| Expected move by Dec 11 | ±9% (Dec 11 $135 straddle ≈ $12.40) |
| Realized vol, 20-day / 1-year | 127% / 50% |
| Price / next-12-month EPS | 9.6× (32.7× in Jun 2025) |
| SMH / QQQ on Dec 4 | −6.0% / −2.6% |

## Data and method

- **Prices and options:** Webull daily bars (dividend-adjusted) and option snapshots taken after Friday's close (spot $138.81). All inputs are in the `NVDA_DATA` block in `scripts/template.html`.
- **Filing:** NVIDIA Form 12b-25 (NT 10-Q), SEC EDGAR, Dec 4 2026.
- **Consensus aggregates:** forward P/E and revision counts from S&P Capital IQ. The analyst target ($239 mean, 58 analysts) matches Webull's.
- **Model:** lognormal prices at expiry with constant vol. Market view: drift = 3.75% risk-free, σ = option IV. Monday cost = Friday ask + the Black-Scholes value change from moving to the new spot and time, holding IV fixed. Expected P/L is undiscounted. The closed form has no 10-Q jump; the Monte Carlo adds it (method in the page's "How the simulation works").
- **Not checked:** the cause of the Dec 4 sector-wide semis selloff, and a single cause for the Nov 20 −15% day.

## Files

- `index.html`: the built page. Charts are pre-drawn into the HTML so they show even where JavaScript is off (some previews). In a browser the script redraws them with hover and zoom, and runs the calculator and simulation. The Claude desktop preview doesn't run scripts on local files, so open the file in a browser (or the live page) to interact.
- `scripts/template.html`: the source: layout, inline data (`NVDA_DATA`), the shared interactive chart engine (`makeChart`), calculator and Monte Carlo. Edit this, not `index.html`.
- `scripts/build_page.mjs`: renders the template in headless Edge or Chrome and writes `index.html`.
- `nvda-thumb.svg`: thumbnail for the repo index.

## Rebuild

```
node scripts/build_page.mjs
```

Needs Node 22+ and Edge or Chrome installed.
