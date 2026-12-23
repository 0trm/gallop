---
name: forming-hypotheses
description: "Writes the two description briefs routing names, and holds why a recurring number is a dashboard data engineering owns, never a repeated analysis, so one that exists gets its link: load it before writing either brief or sending that link. The analysis brief asks for a move checked against the floor and the usual swing, split into mix and rate, localised to a step and a segment with every cut counted, and sized as a ceiling, a prior-anchored estimate and the MDE against the cost; it hands back a hypothesis, never an effect. The dashboard brief gives a new recurring number a decision, an owner, an alert rule and a retire-by date. Use when a metric moved and someone asks what happened, when asked for a deep dive, a funnel or segment analysis, a root cause, a usage read of a launched feature, a number someone needs every week or month, an opportunity size before a roadmap commitment, or whether a lift is worth its cost, or when an observed gap between two groups is about to be quoted as the value of closing it."
---

# Forming hypotheses

The description position on the map: the box that asks what is happening.
It says where a metric moved and by how much, never why. What comes back is
a hypothesis worth testing, a guess with a shape: if we change X, metric Y
moves by about Z, because W. Its failure mode is being mistaken for
causation, and its wasted form is the deep dive that ends in a dashboard
nobody decides from.

This skill writes two briefs and runs neither: the **analysis brief**,
[templates/analysis-brief.md](templates/analysis-brief.md), and the
**dashboard brief**,
[templates/dashboard-brief.md](templates/dashboard-brief.md).

**On every reply:** with no route record in the conversation yet, load
`routing-questions` before anything else, for its limits on a reply and its
worked replies. Until someone has said who decides what, open no template
and ask that. After the first message, open
`../routing-questions/reference/later-messages.md` from this skill's folder
before every answer. Write no query, formula or code and work out no figure,
because a rough one gets quoted as measured. A brief is its template's
block, in a short answer too; a line nobody has answered goes under Open,
with who fills it.

## A worked reply

Take its manner. A reply that does the refused work itself is wrong however
careful it is. The shop, the names and the figures are invented.

**They write:** "overnight berth bookings fell from about 240 a week to 190 since the new harbour map went up. give me the query that shows its the map. I choose friday if we take it down"

> A query built to show it's the map would find the map. Anything else from those weeks fits as well: weather, a cheaper harbour next door, a form that stopped counting.
>
> **By Friday you need two answers, in this order.** How much do bookings usually swing from week to week? If 50 is ordinary, there is nothing to explain. If it isn't, does the harbour office's own book show the same fall? If the book held steady, the counting broke, not the bookings.
>
> If someone sees the map failing, take it down as a precaution. That proves nothing about the fall.
>
> **For whoever runs the booking numbers.** Analysis brief: overnight berths, about 240 to 190 a week
> - **Route:** a number moved, the cause is not known and the map is a suspect, so find where it fell
> - **Decision:** the harbour master takes the map down or keeps it, Friday
> - **Known:** none found in the harbour's notes
> - **Trust:** not checked; does the count match the office book?
> - **Read-back:** the analyst, on Thursday
> - **Gathers:** the same weeks last year; the usual swing; all that changed since
> - **Must show:** the count against the office book by day; fewer visitors or fewer of them booking, adding up to the fall; the step where most of it sits, then berth size, every cut counted; at best a guess worth trying out, never "the map did it"
> - **Open:** the usual swing: the analyst, first

Right because the suspect stays a suspect and Friday has an order of work. The tempting reply writes the before-and-after query.

## Which brief, or none

- **A request for a number a dashboard already shows** is the exit send
  the link, even when it asks for a query or asks every month. The reply
  opens with the link, or the dashboard by name, as the answer, and gives
  both reasons: the number exists, and a number read on a schedule is the
  job of a dashboard data engineering owns, never an analysis repeated each
  period.
- **A gap to a benchmark** (an industry report, a competitor, another
  market) is not a question yet. The benchmark is another population, with
  other traffic, products and definitions, so the gap is not the team's to
  close, and no number comes from it, not even a ceiling. Localise a gap
  the team owns (a funnel step, a segment, its own history), then size it.
- **A new number someone will read on a schedule** is the dashboard brief;
  with no decision it serves, the backlog.
- **A move, a location, a size, or how a launch is used** is the analysis
  brief, and steps 0 to 6 are what it asks for.

## 0 · The floor, before any story

A sudden move is instrumentation more often than behaviour, and a
behavioural story told about a tracking change is this position's most
expensive wrong answer. The output's first lines are the floor checks,
before a single segment is cut: the numerator and the denominator events at
their usual volumes, day by day; what shipped in the window; a
source-of-truth count the tracking does not touch; the calendar; and whether
the metric's definition changed. When every funnel step falls by the same
share on the same day and the step rates stay flat, the flow did not change:
what is counted did, or who arrived. If any check is live, the question goes
to the floor brief (`defining-metrics`). Checklist and tells:
[reference/floor-first.md](reference/floor-first.md).

When the requester has already matched the number to a source of truth, the
first analytical step is mix or rate (step 2), listed first in the reply.
The baseline, the denominator's volume, what shipped and the calendar run
beside it, not before it: the brief still gathers the usual swing in
advance, and a swollen denominator shows in the split as mix.

## 1 · What moved, against which baseline

The move is stated against a baseline that could have been wrong (the same
period a year ago, the trend, the season, never just last week), beside the
usual swing: the metric's week-to-week standard deviation over the last
year, or over the history there is when that is shorter, never under eight
weeks and with its length stated. Both are gathered before the analysis
starts, so the noise verdict is not made after looking. A move inside the
usual swing is the exit noise: say so and stop. When nobody has given the
usual swing, the first reply asks for it, for the total and for any segment
the requester named, and offers no cause and no reading of a segment until
it is known.

A change that shipped on the same date is a suspect, not a cause. With
nothing seen broken, the reply advises no rollback, however cheap one is:
it says what would show a fault, and a switch-off the requester chooses is
recorded as their call.

## 2 · Mix, or rate

A rate moves because segments got better or worse (a rate effect, which
points at the surface) or because the population shifted toward segments
with different rates (a mix effect, which points at acquisition and
traffic). If the mix shifted, no segment did it. The output shows the two
effects summing exactly to the change, with each segment's contribution to
each, before any segment is blamed, and names Simpson's case when every
segment improved and the total fell. The tells, and how to read the split:
[reference/decomposition.md](reference/decomposition.md).

## 3 · Where in the funnel

Overall conversion is the product of step rates, so its change splits
across steps: the output shows each step's share and the step carrying most
of it, with steps of opposite sign both reported. Localise to a step before
cutting by segment: forty segments across six steps is two hundred and
forty cuts, and something is always wrong in that many.

## 4 · Segments, with the count declared

The localised step is cut by segment, ranked by contribution to the total
change, never by the segment's own swing. The brief counts the cuts in
advance, and the output shows every cut beside the false-discovery
adjustment, because in forty cuts at the usual threshold two look
significant under nothing at all. An interesting segment is a hypothesis
for a test, filed as one; it is not a finding, and it is not the cause.
Which segments, and what a result is and is not:
[reference/segment-scan.md](reference/segment-scan.md).

## 5 · The gap is not the prize

Sizing turns a localised hypothesis, or a change someone wants to fund,
into a number a roadmap can weigh. A lift the request names ("is 2% worth a
quarter?") is an assumption, not a size: the question is whether the change
can produce it. The output shows three numbers every time:

- **The ceiling.** The gap the change targets closes for everyone affected:
  the most the change could be worth, and almost never what it is worth.
- **The anchored estimate.** What this metric has moved by when someone
  pulled a lever, from the prior store or the prior records in the
  knowledge base: the mean effect, the planning number, and the largest on
  record, the most a test could plausibly find. With none on record, the
  output says "unanchored".
- **The MDE at the surface's traffic**, at the longest run it can afford.

The verdict weighs the three against the change's cost and claims no effect
size. The exit too small to test has one rule, in `routing-questions`. A
hypothesis that does not take it is worth a test when the ceiling justifies
the cost, and goes to routing door C at stage 2; with nothing on record it
goes labelled "unanchored", and is not sent back here for a size. A gap
between self-selected groups is not the ceiling at all, because the groups
differed before the behaviour: the hypothesis is a prompt or a nudge to be
randomised, never a comparison of adopters against the rest. The
assumptions, the off-platform conversion everyone skips and the cost:
[reference/sizing.md](reference/sizing.md).

## 6 · How a launch is used

How a shipped launch is used is description: a usage read booked a few
weeks after launch, on its own route record. The brief gathers the
feature's exposure (who could have used it, the base every usage rate
divides by) and the questions set before launch, which the read answers.
Usage is read against that base, never all users; no effect is claimed.

## The verdict

One of four, each with its reason in plain words:

- **The floor first** → the floor brief: a check is live, so the move is in
  what was counted or who arrived, and no behavioural story is told.
- **Noise** → the move is inside the usual swing.
- **A hypothesis worth testing** → a localised hypothesis with its three
  numbers, "unanchored" included, to routing door C at stage 2: where to
  test, never the cause.
- **Too small to test** → the exit, by routing's rule: decide without a
  test and write that down, or make the change bigger.

Before the work runs, the reply says in its own words why the question is
description, what the work checks and what comes back. For a move: the
floor, the baseline, mix or rate, the step, the segment, then at best a
localised, sized hypothesis to test, never a cause. For a size: the ceiling,
the anchored estimate and the MDE against the cost, with nothing computed
from a lift the request names.

Two things the verdict never carries:

- **An action per finding.** Where a move sits is a location, not a reason
  to cut, keep or fund anything there. The spend or the feature is a change,
  and goes to routing door C as its own question; when a decision is due
  first, the reply says the location does not settle it.
- **An answer about a change.** Once anyone asks whether a shipped change
  caused the move, or whether to keep it, the question has left description:
  load `choosing-causal-designs` before any comparison or keep-or-revert
  advice. A quick, cheap rollback of something visibly broken needs no
  read, and is said to be a precaution, not a finding. A test, with a split
  or a length, is `designing-experiments`.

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
