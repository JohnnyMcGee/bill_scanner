# Bill Scanner — Context

Domain glossary for the LADWP bill chart extractor. Implementation details belong
in code and ADRs, not here.

## Glossary

### Billing cycle

The canonical time unit. LADWP bills residential customers bi-monthly, so each
bill covers a ~60-day **billing cycle** with a `cycle_start` and `cycle_end`
date (e.g. `2026-02-05` to `2026-04-06`). The Usage History chart bins data by
billing cycle, **not** by calendar month. "Month" is not a meaningful unit in
this domain — always say "cycle".

### Usage History chart

The bar chart titled `USAGE HISTORY (Total kWh)` on the LADWP statement. Each
bar represents one past [[billing-cycle]] — the current cycle is reported
separately as bill text and is **not** on the chart. Bars are stacked, with one
segment per [[tier]]. The full bar height is that cycle's **total kWh**.

The X-axis labels each bar with a month abbreviation (e.g. `APR`). Years are
marked only at the bottom-left and bottom-right corners (e.g. `24` … `26`).
Year-per-bar is inferred by walking the month labels and incrementing the year
on Dec→Jan wraps.

### Total kWh

The sum of all tier segments in a single bar — i.e. the full height of a
stacked bar in the [[usage-history-chart]]. This is the value the extractor
produces per cycle. Tier breakdown is not in scope.

### Tier

LADWP charges different rates for different consumption bands within a cycle
(Tier 1, Tier 2, Tier 3). The bars in the chart are visually segmented by tier,
but for extraction purposes the tiers are summed; only the total matters.
