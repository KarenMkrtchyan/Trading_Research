---
name: interactive-research-dashboard
description: How to build research and decision dashboards (stocks, options, valuation, any "help me decide" page) for this repo. Use whenever making or updating a page, chart, or visual analysis in Trading_Research, or when the user asks for a dashboard, chart, or decision page. Every chart is a real JS chart with hover tooltips, drag-to-zoom, zoom out, and hoverable events; answers come from math and Monte Carlo simulation, not gut feel.
---

# Interactive research dashboards

The user wants pages they can explore. They should be able to answer their own follow-up questions by hovering, zooming and moving sliders, without asking. They like the look and the breakdowns of the existing pages. They trust math and simulation, and they distrust guessing.

**Canonical example:** `nvda-decision/scripts/template.html`. Its chart engine (`makeChart`), calculator and Monte Carlo are the reference implementation. Copy the engine into new pages rather than reinventing it. `goog-valuation/` is the earlier style reference.

## Non-negotiables

1. **Every chart is a real JS chart.** No static images and no charts without hover.
   - **Hover:** a crosshair and tooltip anywhere on the plot, showing the exact values at that x (`spec.hover`), plus derived numbers that answer the next question: day change, distance from high, chance above or below, P/L at that price.
   - **Drag to zoom:** click and drag across the plot to zoom into that x range. The y axis refits to the visible data.
   - **Zoom back out:** a "Zoom out" button (pops a zoom stack, labeled with the current range). Double-click resets fully.
   - **Events are hoverable:** any dated event, reference line, band, bar, dot or label gets a tooltip with the details: what happened, the price, the % move, and why it matters (`ctx.tip(node, html)`). Give hit targets bigger than the mark.
   - A table view (in a `<details>`) backs every chart, for exact values and accessibility.
2. **Math over guessing.** Any probability or "likely" claim comes from a stated model:
   - Lognormal or Black-Scholes closed forms.
   - Implied vol backed out of option prices; implied event moves from the term structure (for example, a filing-day σ from total variance minus baseline variance).
   - Realized vol from actual returns.
   
   Show the formula or method in a "How this works" `<details>`. Never invent probabilities for scenarios: compute them, and let the user switch the inputs (for example, a vol toggle) to see how sensitive the answer is.
3. **Simulations over gut feel.** When the question is "what could happen", run a Monte Carlo in the page:
   - Use a seeded RNG (mulberry32) so results are reproducible, with a "re-run with new seed" button.
   - Step daily on real trading days (skip weekends and exchange holidays).
   - Offer at least two models: parametric (lognormal) and bootstrap of the asset's own recent returns. Bootstrap keeps fat tails.
   - Model known events as explicit jumps, mean-preserving N(−σ²/2, σ), with the size defaulting to what options imply.
   - Center drift on the user's view so the simulation answers "given what I believe".
   - Report the standard error of every simulated mean, and badge results as beyond or within noise (z vs SE). Compare to the closed form side by side.
   - Charts: a fan chart (5–95 and 25–75 bands, median, sample paths, event markers) and an outcome histogram (hover shows the chance of doing worse or better). Cut off-scale spikes, such as "expires worthless", and label them, so the rest stays readable.
4. **The user's view is an input.** Sliders for expected price, volatility, quantity and contract. Outputs update live: cost, breakeven, max loss, chance of profit (market vs yours), expected P/L, and the expected price you'd need to break even. Add a verdict badge (✓/≈/✕) driven by numbers, not opinion.
5. **Ask for data rather than guess.** If a question can't be answered well with the data at hand, say what's missing and ask the user to get it. They're happy to pull from paid sources (S&P Capital IQ, broker data) or free ones. Never fill gaps with made-up numbers. Label anything unverified in a "Not checked" note.
6. **Not advice.** Pages are research tools. The footer always says it isn't investment advice and nothing recommends buying or selling. Present the case for and against and a pre-trade checklist, never a recommendation.

## Look and structure

- **Design tokens:** copy the `:root` block from the canonical template.
  - Fonts: Familjen Grotesk for display, Inter for body, IBM Plex Mono for data.
  - Palette:
    - Series: s1 blue `#2a78d6`, s2 orange `#eb6834`, s3 green `#1baf7a`. Green has a contrast WARN, so direct-label it.
    - Status: good, warn and crit, each with icon + text, never color alone.
  - A dark-mode block with its own validated steps.
- **Theme-safe colors:** set colors as CSS variables via `style.setProperty` (the `el()` helper does this for `var(...)` values). Pre-rendered SVG then follows light/dark.
- **Page shape:**
  1. Header: eyebrow with data date, h1 as a question or claim, lede, an interaction hint, a `<noscript>` note.
  2. A 4-tile headline figure row.
  3. Numbered sections, each with: a one-paragraph intro that says what to hover; a card with title, source, legend and chart; a table in `<details>`; a bold takeaway line.
  4. Then case for/against, calendar, checklist, and a footer with sources, "not checked" and not-advice.
- **Chart details:**
  - Thin marks, 2px lines, recessive grid, one y axis (never dual-axis).
  - Direct labels for the few lines that matter.
  - Label lanes so reference labels don't collide.
- **Validate new palettes** with the dataviz skill's `validate_palette.js` in light and dark.

## Engine contract (`makeChart(container, spec)`)

```
spec: label, height (num|fn), margin {l,r,t,b}, full [x0,x1], minSpan, clipPlot,
      xTicks(a,b,w) -> [{v,l}]  or  xFormat(v), zoomLabel(a,b), hint, noXGrid,
      draw(ctx)        -> draw into ctx.g (clipped) and ctx.top (labels); y = ctx.yAxis(lo,hi,fmt)
      hover(ctx, xv)   -> {x, html, dot:{y,color}} | null
ctx:  x(v), xinv(px), a, b, w, h, m, g, top, grid, tip(node, html), yAxis(...), y
api:  render(), reset(), setFull([x0,x1]), container, lastW
```

- The engine creates the `.chart-tools` row (hint + Zoom out) and the `.tip` div, and reuses them on re-runs.
- It re-renders on width change only, not on every `resize` (mobile URL bars fire resize).
- Set `data-ready="1"` on `<html>` once every chart has drawn and any simulation has run.

## Data and build

- **Self-contained:** data goes inline as `window.<NAME>_DATA = {...}` in the template. No fetches from local files: the desktop preview and `file://` block them.
- **Pre-render:** `scripts/build_page.mjs` opens the template in headless Edge/Chrome over the DevTools protocol, waits for `data-ready` and the expected chart count, checks marker strings, and writes `index.html`.
  - Charts then show even where JS is off. The Claude desktop pane shows local HTML without running scripts, so hover only works in a real browser or on GitHub Pages.
  - Edit `scripts/template.html`, never `index.html`. Update the chart count and markers in the build script when adding charts.
- **Provenance:** every number traces to a source named in the footer and README, with the as-of date. Be careful with licensed data (Capital IQ) on public pages: publish aggregates and derived figures, not raw exports.

## Verify before shipping

Use a headless-Edge CDP script (see `nvda-decision/scripts/build_page.mjs` for the launch/close pattern):

1. **Console:** zero exceptions or errors.
2. **Hover:** `Input.dispatchMouseEvent` over each chart; assert that `.tip` is displayed with sensible values.
3. **Event hover:** move onto an event marker; assert that its tooltip appears.
4. **Drag-zoom:** press, move, release across a range; assert that Zoom out is visible with the right range label and that fewer events show. Click Zoom out; assert the full view is back.
5. **Controls:** toggle model and vol switches and sliders; outputs change, with no duplicate options or tool rows.
6. **Screenshots:** light, dark, and JS-disabled (`Emulation.setScriptExecutionDisabled`). Look for label collisions, clipped marks, and off-scale bars.

Wait about 300 ms after a full-page screenshot before hovering, because the capture can fire a resize.

## Repo workflow

- One folder per study (`<ticker>-<topic>/`) with `index.html`, `scripts/`, `README.md` (what's on the page, key numbers, data and method, files, rebuild), and a thumbnail SVG. Add a card to the root `index.html` and a row to the root `README.md`.
- Work on a branch, commit, and push. GitHub Pages serves `main` at `https://karenmkrtchyan.github.io/Trading_Research/`, so a page goes live only when merged; ask before merging.
