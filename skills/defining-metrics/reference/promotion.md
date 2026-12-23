# The promotion checklist

A metric moves from `provisional` to `trusted` only when every item below
passes. Trusted is the status that licenses a metric as an experiment's
primary; a guardrail without it is a mark on the result. Each item is a line
the floor brief's result must show. Record the date the checklist passed,
and run it again after any definition change.

## 1 · Definition closed

Someone who has never seen the codebase can rebuild the metric from the
written definition and match the number within rounding. When the stakes
justify it, the result shows this literally: a second person computed
yesterday's value from the source of truth, and the two agree.

## 2 · One source of truth

Exactly one table or model is named. Every surface that shows the metric
(dashboard, recurring report, experiment result) reads from it or from a
documented derivative. If two surfaces currently disagree, promotion is
blocked until one of them is fixed or killed; a metric with two values is
not a metric.

## 3 · Instrumentation validated end to end

The events the metric is built on were traced from the client (or the
service) to the source table at least once, by someone, on purpose. The
result shows:

- The event fired in a test environment and landed in the source table
  with the expected fields.
- Volume by platform and by market against expectation. The failure that
  hides best is an event that stopped firing for one platform or one
  country; the total looks plausible while a segment is dark.
- The identity join confirmed. A metric per user is only as good as the
  mapping from event to user, across devices and sessions.

## 4 · Gaming statement written

The gaming line is filled in with a plausible mechanism, and the guardrail
that would catch it exists or is explicitly declined with a reason. See
[gaming.md](gaming.md).

## 5 · Owner named

One person answers for the definition. Not a team: a person. The owner is
who arbitrates the next disagreement and who signs off on version changes.

## 6 · Stability known

Enough history exists to know the metric's normal variance: week-over-week
movement under no intervention, the shape of its seasonality, and the size
of day-level noise. Without this, no experiment on the metric can be sized
honestly and no move on it can be told from noise. The result shows at least
eight weeks of daily values and records the typical week-over-week swing
beside the definition, with the length of history it comes from.

## 7 · Sensitivity plausible

The metric can move at the traffic and timescale a test actually has. A
metric that is 95% determined by behaviour outside the product's control,
or that responds to change with a six-week lag, can be a guardrail but
should not be a primary. If the answer is "this cannot detectably move in
a two-week test", promote a nearer proxy as primary instead, keep this one
directional, and say so beside the definition.

## While provisional

A metric that fails any item above stays `provisional`, and the item it
failed is written beside it, by number: "3, scroll events never traced from
client to source table; owned by the web platform team". Paired with the
reason, `blocked` or `deferred`, that turns the provisional metrics into
ranked floor work instead of a list nobody got round to. The conditions
under which a question may run on one of them are in the skill body, under
the provisional exit.

## Demotion

Deprecate, never delete. A deprecated metric keeps its definition and
dates so old results stay interpretable. Deprecation triggers: the
definition was superseded, the instrumentation broke irrecoverably, or the
gaming statement came true and the guardrail did not hold.
