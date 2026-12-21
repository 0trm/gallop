# The knowledge ceiling

The band across the top of [the map](../map/), drawn as a band because every
brief comes back to it. It is not a method: it is where a team keeps what
each result taught. [`checking-results`](../skills/checking-results/), the
return desk, writes to it; the lookup at step 1 of
[routing](../routing/) reads it before any brief is written. That read is
how the loop closes.

Everything else on the map answers a question and stops. The ceiling is the
one object in the system that gains value the longer a team runs it, so a
quarter is measured by the decisions produced and the entries filed, not by
wins. It lives in the team's own files; gallop keeps none of it.

## What a result leaves

A result is held to the brief it ran under and gets one of four verdicts:
passes and clears the rule, passes and misses it, no result, or salvaged.
Only a pre-registration and a design brief carry a rule; any other brief
passes or is no result. Every verdict is filed. Nulls, losses, broken tests
and refusals are written with the care of wins: an archive of wins is a
marketing document, and an archive of what did not work stops the team
paying twice for the same lesson.

Filing writes the belief, the knowledge entry and, for an effect, the prior
record. The lookup reads all of them. An entry that settles a question sends
the link and ends the route; an entry whose expiry event has happened gives
the next brief a prior instead of a blank page.

## The belief

The result's number dies with the ticket. What survives is one sentence:
not "variant B won, +2.1% on checkout completion" but "this product responds
to friction removal at the payment step, worth about two points, and it held
for six weeks". It carries:

- **The lever**, one step more general than the variant tested.
- **The magnitude**, shrunk, as an expectation for planning.
- **The conditions** it held under: season, mix, market, ramp.
- **The expiry event**, named concretely, because a stale belief keeps
  answering a question nobody asked again.

When the metric is a proxy, a second sentence states the proxy bridge: what
the result is assumed to be worth in the outcome the team cares about.

## The knowledge entry

One entry per question, in the team's knowledge base, attached to the
question rather than the feature ticket: tickets get archived, and the
question is what someone searches for in a year. It holds:

- **The question**, phrased so that two answers were imaginable.
- **The decision** it unblocked, and who made the call.
- **The method**: the brief it ran under and the design.
- **The number**, shrunk, with its interval; for a null, the interval and
  the MDE; for a refusal, why no number exists; for a forecast, the point,
  the interval and the baseline it beat, then the actual once the window
  closes.
- **The belief** and its expiry event, and what the team would do
  differently.

## The prior record

One record per effect, appended, never edited. Only a randomised test (a
model's launch test included) and a design brief read an effect, so only
their results write one. It is read twice: when the next pre-registration
sets its MDE against what the metric has actually moved by, and when the
next result is shrunk toward that history. When the team keeps a prior
store, the record goes there; when it does not, the same fields go at the
foot of the knowledge entry.

- **The shrunk effect** is recorded, with its standard error. Recording raw
  winners re-inflates the history that exists to deflate them.
- **Nulls and losses are recorded too.** Most experiments move nothing, so
  the prior mean is near zero, and only the losses keep it there.
- **Corrections supersede.** A reanalysis adds a new record that names the
  one it replaces.
- **The design is named as it ran**, so later sizing can weight it.
- **Every other brief writes none.** A location, a forecast and an offline
  score are not effects: they close on the knowledge entry, and a floor
  brief on its dated status. A forecast's entry holds the forecast and,
  later, the actual. A number from a provisional metric is a hypothesis with
  an expiry, and gets no entry either.

With fewer than three comparable past effects in the same unit, a result is
labelled unshrunk, and the raw number is never the forecast.
