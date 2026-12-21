# Interrupted time series

One unit (often the whole product), one switch date, no untreated twin. The
counterfactual is the pre-period's own trajectory, projected forward; the
effect is the level (and possibly slope) break at the switch.

## When it fits

- The change hit everyone at once on a known date: a migration, a policy
  change, a redesign shipped to 100%.
- The pre-period is long enough to establish trend and seasonality: as a
  rule of thumb, several full seasonal cycles of the metric, and never less
  than three times the post-period you intend to read.
- Nothing else big happened at the same date. This is the assumption that
  usually fails: launches ship with marketing pushes, and ITS attributes
  the sum to the switch.

## What the result must show

- **The pre-period modelled on its own**: trend and seasonality, weekly at
  minimum and annual if the history supports it. A transparent model is
  worth more here than a better fit.
- **The projection across the switch and the post-period gap**: an
  immediate level change, a slope change, or both, whichever the mechanism
  predicted before anyone looked.
- **Uncertainty from the projection, not from the residuals alone.**
  Autocorrelated series make naive standard errors far too small; the
  interval accounts for autocorrelation and widens with the horizon.
- **Placebo dates**: the same read at several pre-period dates where
  nothing happened, with effects near zero. Their spread is a floor on the
  real effect's uncertainty.
- **A control series**, if any exists, even an imperfect one (another
  market, a metric the change could not touch): if it jumps at the same
  date, the jump is the environment, not the change.
- **A post-window fixed in the brief**, matched to the mechanism's
  timescale. Extending the window until significance is peeking with extra
  steps.

## What breaks it

- **Simultaneous shocks** (the marketing push, a price change, a competitor
  event, a pandemic). ITS cannot separate them; the result names the ones
  in the window.
- **Slow ramps.** A rollout over six weeks has no interruption; either the
  ramp is modelled against exposure share or the staggered rollout is read
  as a DiD instead. A staggered rollout is better data than a clean
  switch; check for one before settling on ITS.
- **Metric drift**: a definition change near the switch date is
  indistinguishable from an effect. Check the definition's version history
  first.

## Stating the result

"Deliveries ran 4.1% above the pre-trend projection for the eight weeks
after the migration (placebo dates: −0.5% to +0.9%), assuming the
pre-period trend would have continued and noting the June price change sits
inside the window." Effect, falsification range, assumption, known threat,
one sentence each.
