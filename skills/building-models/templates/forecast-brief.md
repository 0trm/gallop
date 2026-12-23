# Forecast brief

Written for the team's forecasting notebook, before any model is fitted.
The header comes from the route record (`routing-questions` defines each
field); the must-show list is what `checking-results` holds the forecast
to.

```text
FORECAST BRIEF    <the metric, its grain and the horizon, in one line>

ROUTE             <in words: what came in · what kind it is · why it lands here>
DECISION          <who decides what, by when; what each answer would change>
KNOWN             <what the lookup found, linked, or "none found">
TRUST             <the metric's status today, or the light check's result, and the date>
READ-BACK         <when the result comes back, and who brings it>

GATHERS
  plan it sets    <the number the plan reads: the point, or a quantile and why>
  horizon         <how far ahead · the cutoff date · the grain: day, week, region>
  history         <full seasons available · the seasonal cycle: week, year>
  known changes   <every launch, price or policy change inside the horizon, each its own route record at door C>
  loss            <the cost of forecasting low against forecasting high, when the forecast sets an allocation>

MUST SHOW
  [ ] a point and an interval per period, assuming nothing changes
  [ ] the interval widening with the horizon; about nine in ten out-of-time actuals inside a 90% band
  [ ] the error against the seasonal naive: MASE for one step, the naive made at the cutoff for a longer horizon; at 1 or above, the naive is the forecast
  [ ] each known change outside the forecast, never folded into it
  [ ] below several full seasons: the naive, an interval from its past errors, and the history at which a model becomes checkable

OPEN              <each line nobody has answered, and who fills it, or "none">

COMES BACK        no prior record; checking-results files the forecast as a knowledge entry, and the actual goes beside it when the window closes
```

A line that does not apply says "none" and why ("loss: none, the forecast
sets a target, not stock"), never blank. A miss against the forecast is
never read as an effect: that is a design brief's question, at door C.
