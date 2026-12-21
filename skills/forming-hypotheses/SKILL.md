---
name: forming-hypotheses
description: "Writes the description position's two briefs. The analysis brief asks the team's product analytics notebook for a move checked against the measurement floor first, set against a baseline and its usual swing, split into mix and rate, localised to a funnel step and a segment with every cut counted, and sized as a ceiling and a prior-anchored estimate against the MDE; it hands back a hypothesis, never an effect. The dashboard brief asks the BI tool for a new recurring number tied to the decision it serves, an owner, an alert rule and a retire-by date. Use when a metric moved and someone asks what happened, when asked for a deep dive, a funnel or segment analysis, a root cause, a usage read of a launched feature, a number someone needs every week or month, or an opportunity size before a roadmap commitment, or when an observed gap between two groups is about to be quoted as the value of closing it."
---

# Forming hypotheses

The description position on the map: the box that asks what is happening.
It tells you that checkout completion fell nine points for mobile users in
Germany. It cannot tell you why, and it is not supposed to. What comes back
is a hypothesis worth testing, a guess with a shape: if we change X, metric
Y moves by about Z, because W. Its failure mode is being mistaken for
causation, and its wasted form is the deep dive that ends in a dashboard
nobody decides from.

This skill writes two briefs and runs neither. The **analysis brief** goes
to the team's product analytics notebook:
[templates/analysis-brief.md](templates/analysis-brief.md). The
**dashboard brief** goes to the BI tool data engineering owns:
[templates/dashboard-brief.md](templates/dashboard-brief.md). Each says
what the work needs before anyone starts and what its output must show;
`checking-results` holds the output to that list.

## Which brief, or none

- **A number that already exists** on a dashboard is answered with the
  link, even when the request asks for a query: the exit send the link.
- **A new number someone will read on a schedule** is the dashboard brief.
  With no decision it serves, it goes to the backlog.
- **A move, a location, a size, or how a launch is used** is the analysis
  brief, and steps 0 to 6 are what it asks for.

## 0 · The floor, before any story

A sudden move is instrumentation more often than behaviour, and a
behavioural story told about a tracking change is the most expensive wrong
answer this position produces. The first lines every analysis must show
are the floor checks, before a single segment is cut:

- **Raw volumes, not the rate.** The numerator event and the denominator
  event, each at its usual volume, day by day. A rate hides a denominator
  that halved. When every step of a funnel falls by the same share on the
  same day and the step rates stay flat, the flow did not change; what is
  counted did, or who arrived.
- **What shipped.** A tracking release, a tag published, an app or SDK
  version, a consent banner, a redirect, a bot filter, anywhere in the
  window. A step change on a release day with no product change is
  tracking until proven otherwise.
- **A source of truth.** A count the tracking does not touch: orders in
  the database, accounts created, revenue booked. Flat there while the
  measured number fell means the number fell and nothing else did.
- **The calendar.** Partial days, a timezone boundary, late-arriving data,
  a backfill that has not landed.

If any of these is live, the question belongs to the floor brief
(`defining-metrics`), and there is no behavioural story yet. The checklist
and the tells: [reference/floor-first.md](reference/floor-first.md).

## 1 · What moved, against which baseline

The brief states the movement against a baseline that could have been
wrong: the same period a year ago, the trend, the seasonal pattern, never
just last week. Beside it goes the usual swing: the metric's week-to-week
standard deviation over the last year. A move inside the usual swing is
the exit noise: say so and stop. A move outside it gets a date range, a
direction, and the steps below. Gathering both before the analysis starts
keeps the noise verdict from being made after looking.

## 2 · Mix, or rate

A rate metric moves for two reasons that call for different owners: the
segments got better or worse (a rate effect), or the population shifted
toward segments with different rates (a mix effect). A mix move points at
acquisition and traffic, not at the surface; a rate move points at the
surface. The output shows the two effects summing exactly to the change,
with each segment's contribution to each, before any segment is blamed.
Simpson's case is named when it appears: every segment improved and the
total fell, because traffic shifted toward a low-converting segment. One
tell before believing a rate move: a rate effect of about the same size in
every cell of a view is a mix shift in another dimension, seen from the
wrong side. What the split must show and how to read it:
[reference/decomposition.md](reference/decomposition.md).

## 3 · Where in the funnel

Overall conversion is the product of step rates, so its change splits
across steps. The output shows each step's share of the change and the
step that carries most of it, with steps of opposite sign both reported.
Localise to a step before cutting by segment: forty segments across six
steps is two hundred and forty cuts, and something is always wrong in two
hundred and forty cuts.

## 4 · Segments, with the count declared

The localised step is cut by segment, ranked by contribution to the total
change, never by the size of the segment's own swing: a small segment that
halved moved the total less than a large one that slipped a point. The
brief counts the planned cuts in advance, and the output shows every cut
examined beside the false-discovery adjustment, because in forty cuts at
the usual threshold two look significant under nothing at all. Behavioural
segments (what users did) beat demographic ones (who they are): the first
suggests a mechanism, the second a stereotype. What a segment result is
and is not: [reference/segment-scan.md](reference/segment-scan.md).

An interesting segment is a hypothesis for a test, filed as one. It is not
a finding, and it is not the cause.

## 5 · The gap is not the prize

Sizing turns a localised hypothesis, or a change someone wants to fund,
into a number a roadmap can weigh. The output shows three numbers every
time:

- **The ceiling.** The whole gap closes for everyone affected. It is the
  most the change could be worth, and it is almost never what the change
  is worth.
- **The anchored estimate.** What this metric has moved by when someone
  pulled a lever, from the prior store or the prior records in the
  knowledge base: the mean effect, which is the planning number, and the
  largest ever recorded, which is the most a test could plausibly find.
  With none on record, the estimate is unanchored, and the output says so
  in that word.
- **The MDE at the surface's traffic**, at the longest run the surface can
  afford.

The verdict follows from the three, and claims no effect size. Largest
recorded effect at or above the MDE: a test is worth funding, and the
hypothesis goes to routing door C at stage 2. Ceiling below the MDE: the
exit too small to test; decide without a test and write that down, or
make the change bigger. Gap between self-selected groups: the ceiling is
not the gap at all, because the groups differed before the behaviour, and
the hypothesis is a prompt or a nudge to be randomised, never a comparison
of adopters against the rest. Assumptions stay visible as line items, so
that when the result lands under the estimate the argument is about which
assumption was wrong. The rest, including the off-platform conversion
everyone skips and the cost on the same page:
[reference/sizing.md](reference/sizing.md).

## 6 · How a launch is used

A shipped launch asks two questions, and the second, how it is used, is
description: a usage read booked a few weeks after launch, on its own route
record. The brief gathers the feature's exposure (who could have used it,
the base every usage rate divides by) and the questions set before launch,
so the read answers those rather than whatever looks interesting. The
output shows usage against that base, never against all users, and claims
no effect: whether the launch moved the metric is the design brief's or the
pre-registration's question.

## The analysis brief

**Gathers**: the move against a baseline that could have been wrong, and
the usual swing; what shipped in the window; the cuts planned, counted in
advance; for sizing, the surface's traffic and past effects on this metric;
for a usage read, the feature's exposure and the questions set before
launch.

**Must show**: the floor checks run; mix and rate summing to the change,
and the step carrying most of it; the number of cuts examined beside the
false-discovery adjustment; for sizing, the ceiling, the anchored estimate
and the MDE; the verdict, with no effect size claimed.

**Comes back**: a hypothesis goes to routing door C at stage 2, with its
size; anything else is filed by `checking-results`.

## The dashboard brief

A recurring number that does not exist yet is not an analysis run every
week: it is a dashboard data engineering owns. The brief replaces "build it
once and hand over the link" for a new number; a number that already exists
still gets the link. A dashboard without a decision is the deep dive's
wasted form on a schedule.

**Gathers**: the decision it serves and its cadence (no decision: the
backlog); the owner who acts on it; each metric, from the floor (trusted,
or a floor brief first); the usual swing and the alert rule; a retire-by
date.

**Must show**: each tile names its decision; only trusted definitions;
alerts fire at the stated swing; a review on the retire-by date, and
removal if nobody decides from it.

**Comes back**: its alerts arrive at routing door B as "metric moved".

## The verdict

One of four, stated plainly:

- **The floor first** → the floor brief; no behavioural story until the
  measurement is cleared.
- **Noise** → the move is inside the usual swing.
- **A hypothesis worth testing** → sized, with its three numbers, to
  routing door C at stage 2.
- **Too small to test** → decide without a test, written down, or a bigger
  change proposed.

A number already on a dashboard never reaches a verdict: it is the link.

## Worked requests

| The request as it arrives | Verdict | Why |
|---|---|---|
| "Signups dropped 18% since Tuesday. Root cause by tonight?" | the floor first | Every funnel step fell together on a release day with flat step rates; tracking or arrivals, not the flow |
| "Conversion fell from 3.5% to 3.2%. Which segment did it?" | decompose first | If the mix shifted, no segment did it; rank by contribution, declare the cuts |
| "Users who add a payment method convert 4x. Size making it mandatory." | the gap is not the prize | Self-selection; anchor on what onboarding changes have moved, randomise the step |
| "How did the adoption pages do in Portugal last month?" | a link | The number exists; a recurring number is a dashboard the data engineers own |
| "Is a 2% lift on checkout worth a quarter of engineering?" | size it | Ceiling, anchored estimate, MDE; the verdict is a number against a cost |
| "Mobile checkout fell four points. What happened?" | a hypothesis | Floor, baseline, mix or rate, step, segment; then a sized hypothesis to test |
| "Our conversion is below the industry benchmark. Opportunity?" | not a question yet | A benchmark is a different population; localise a gap you own before sizing it |
| "Can we get trial-to-paid by channel every Monday for the growth review?" | a dashboard brief | A new recurring number: the decision it serves, an owner, an alert at the usual swing, a retire-by date |
