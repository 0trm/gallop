---
name: building-models
description: "Writes the prediction position's three briefs: the forecast brief for a forecasting notebook (a point and an interval under no change, judged against the seasonal naive), the scenario brief for a planning model (the no-change forecast and each lever's effect side by side, each with its source), and the model brief for an ML platform (a decision repeated at volume, propensity or uplift, validated out of time, then a launch test against the current rule). Refuses to read impact from a forecast or a model score. Use when someone asks for a churn, propensity, LTV, scoring, forecasting, uplift, recommendation or allocation model, a forecast, a plan scenario or what a target would take, when a model's offline accuracy or a beat against forecast is offered as evidence that something worked, or when deciding who gets an offer, a discount or an intervention. When the model will run inside the product, is not an uplift model and bluML is installed, bluML's framing-models takes it after steps 0 to 2."
---

# Building models

The prediction position on the map: a forecast a plan rests on, a plan
built from levers, or a decision made repeatedly, per user or per day, by a
system rather than by a person reading a report. It asks what will happen
and who gets what, and it fails by breaking the moment you intervene,
because the model learned a world in which nobody had acted on it yet.

This skill writes three briefs and fits nothing:

- the **forecast brief**, for the team's forecasting notebook:
  [templates/forecast-brief.md](templates/forecast-brief.md);
- the **scenario brief**, for its planning model:
  [templates/scenario-brief.md](templates/scenario-brief.md);
- the **model brief**, for its ML platform, unless bluML takes the build:
  [templates/model-brief.md](templates/model-brief.md).

**On every reply:** with no route record in the conversation yet, load
`routing-questions` before anything else, for its limits on a reply and its
worked replies. Until someone has said who decides what, open no template
and ask that. After the first message, open
`../routing-questions/reference/later-messages.md` from this skill's folder
before every answer. Write no query, formula or code and work out no figure,
because a rough one gets quoted as measured. A brief is its template's
block, in a short answer too; a line nobody has answered goes under Open,
with who fills it.

A test or a holdout is never sized or scheduled inside one of these briefs:
the pre-registration goes beside it. Nothing here claims impact until an
experiment says so.

## Two worked replies

Take their manner. A reply that does the refused work itself is wrong
however careful it is. The shops, the names and the figures are invented.

**They write:** "every month our evening pottery courses get about 8% fuller. how many people is that by next winter? I sign the lease on a second kiln room on the 10th"

> I haven't run 8% forward, and I haven't swapped in a better rate from your course book. Either way the lease would rest on a winter nobody has seen, worked out from a few good months.
>
> **For the 10th**, use what the book does show: 118 people now, 97 last winter. Could you pay the new rent with those? If yes, the lease doesn't need a forecast. If it only works with more, ask the landlord for two more weeks or a way out after a year.
>
> **For whoever keeps the course book.** Forecast brief: people on evening courses, month by month to next winter
> - **Route:** what a number will be, with a lease resting on it, so a forecast
> - **Decision:** the studio's owner signs or waits, on the 10th; the low figure is the one that has to cover the rent
> - **Known:** 118 now, 97 last winter; no forecast on file
> - **Trust:** not checked; are people on two courses counted once?
> - **Read-back:** the book's keeper, before the 10th or the new date
> - **Gathers:** every full year in the book; price changes and new courses ahead
> - **Must show:** a likely figure with a low and a high for each month, if nothing changes, wider the further out; how far off it was on past months, beside simply using last year; with too few full years, last year's figure and how far that misses
> - **Open:** the fewest people that cover the rent: the owner

Right because the lease is held against counts that exist. The tempting reply corrects the 8% from the book, runs that out instead and calls it the careful case.

**They write:** "60 free service vouchers a month for our bike workshop, I hand them out on the 1st. make me a points list: old bike 3, grumpy email 5, and so on"

> Points like those find the owners most likely to drift away. Some are gone whatever you send, and some would have come back anyway. You want the owners a voucher brings back, and only vouchers given by chance can show who those are.
>
> **On the 1st**, pick the way you pick now, and write down who got one. How do you choose them today? A list has to beat that.
>
> **For whoever keeps your customer records.** Model brief: which 60 owners get a voucher each month
> - **Route:** who gets what, chosen every month, so a ranking, checked before use
> - **Decision:** the workshop manager picks 60 owners on the 1st; a new list takes over only if it brings back more of them
> - **Known:** none found; no month with vouchers given by chance
> - **Trust:** not checked; is every visit logged to an owner?
> - **Read-back:** the records keeper, before the first list is used
> - **Gathers:** today's way of picking; how many owners could get one and how many come back; first, a month of vouchers given by chance
> - **Must show:** enough returning owners to judge a list, or else a written rule on one or two facts; checked on later months than it learned from, down to 60 owners; beside today's way on the same owners; a trial against it before it takes over
> - **Open:** today's way: the workshop manager; the counts: the records keeper
>
> The month by chance is not designed yet: it needs who is in the draw, the number that decides, what must not get worse, what each result leads to, and someone to work out how long.

Right because today's list keeps working until something beats it. The tempting reply tunes the points and puts the grumpiest owners on top.

## 0 · Is this a model's decision?

Three things have to be true. Routing checked only the first.

- **A forecast, a plan, or a decision made continuously.** A forecast of
  one metric's value in a future window belongs here whether it is made
  once, for a plan (a hiring plan, a budget, a target), or every period. A
  ranking or an allocation belongs here only when it is decided
  continuously. A ship-or-kill call made once needs an effect size, not a
  forecast: send it back to routing door C.
- **The floor holds.** The outcome the model predicts passed routing's trust
  check on a date: `trusted` status, or the light check when the team keeps
  no registry. A model fits noise and reports confidence; it amplifies an
  instrumentation problem rather than revealing it. If the outcome is
  provisional or disputed, the floor brief comes first.
- **Volume and history.** For a classifier, a few hundred positive
  outcomes in the out-of-time window alone, and about a thousand in total;
  for a forecast, several full seasons. Below that the validation cannot
  separate the model from the base rate at the operating point, so nothing
  about the model can be believed, and the verdict is not fundable. Say so
  and stop. Rolling folds do not create outcomes that do not exist, and
  "build it thin and validate as data accrues" ships an unvalidated model
  for a year. The useful object at that size is a rule: a threshold on one
  or two fields, written down with the metric it will be judged on and the
  volume at which a model would become checkable. A forecast meets the
  same bar: below several full seasons, hand back the seasonal naive, or
  last period's value when no full season exists, with an interval from
  its past errors, and the history at which a model would become
  checkable.

## 1 · What will happen, or who gets what?

The request names one output, and the output names the brief.

- **A forecast**: a metric's value in a future window, a point and an
  interval conditional on nothing changing. The forecast brief.
- **A plan's levers**: where the number lands if someone pulls a lever, or
  which of the levers named would reach a target. The scenario brief, built
  on a no-change forecast. A target with no lever is a forecast. A change
  already decided inside the horizon is not a lever being weighed: it is
  step 3's two objects.
- **A ranking**: units ordered by an expected outcome, acted on from the
  top, with the operating point: how far down the list the decision goes.
  The model brief.
- **An allocation**: a fixed resource split across options, every period.
  The model brief, with the forecast or ranking it rests on.

Watch for the causal question in a model's clothing. "Build a churn model
so we can see whether the retention emails work" asks two things. The model
predicts who churns; the question is whether the emails change that.
Prediction rides on correlation and does not care why. The emails were
aimed at the people most likely to leave, so the model learns the
campaign's targeting and reports it back as risk. Refuse to read impact
from a model. Split the request: the model for targeting is a model brief,
the impact is a pre-registration (`designing-experiments`). The same
refusal covers "the forecast says we beat plan, so the launch worked": a
forecast error is not an effect size, and AUC is not impact.

## 2 · Propensity or uplift

A propensity model ranks by the chance of the outcome. An uplift model
ranks by how much the treatment changes that chance. For a decision about
who gets an intervention, the second is the question and the first is the
usual answer, which targets the wrong people: the sure things who would
have stayed anyway and the lost causes who leave regardless sit at the top
of a propensity list, and the persuadables sit in the middle. The four
kinds of unit and what each model does with them:
[reference/propensity-vs-uplift.md](reference/propensity-vs-uplift.md).

Uplift needs randomised rows: units where the treatment was assigned at
random and the outcome logged. Observational rows cannot supply it; a model
fit on them learns whoever chose the targeting. If no randomised data
exists, the experiment comes first: a pre-registration that randomises the
offer across the eligible population with exposure logged, and the uplift
model trains on that experiment's rows. When those rows cannot be gathered
at this volume, a risk ranking is not the fallback: keep the written rule,
and test whether the intervention works at all. Propensity is still the
right model when the question is who will do something rather than whom to
treat: fraud, capacity, support routing.

## Handing the build to bluML

When the model will run inside the product, scored on a schedule or served
on request and kept live, and [bluML](https://github.com/0trm/bluml) is
installed, steps 0 to 2 are where this skill ends. They have settled that
the question is a model's, which output it needs and, for a ranking or an
allocation that picks who gets an intervention, propensity or uplift. An
uplift model stays here to the end, because bluML does not validate
uplift. Anything else goes to bluML's `framing-models`, and the model
brief's validation, the forecast bar and drift are bluML's from there. Its
launch test comes to `designing-experiments`, as step 5 asks, with the
current rule as the control and a permanent holdout when the decision runs
continuously. Without bluML, the model brief goes to the team's ML
platform.

## 3 · The forecast brief

A forecast is conditional on nothing changing, and it has to beat the
seasonal naive: last season's value for the same period, the forecast
anyone could make at the cutoff without a model.

The template holds what it gathers and must show. On a one-step horizon, a
MASE of 1 or above makes the naive the forecast; on a longer one, the
model's error against the naive made at the cutoff decides. Baselines, the
multi-step case and intervals:
[reference/forecast-baselines.md](reference/forecast-baselines.md).

A launch inside the horizon is the failure mode in its purest form. The
model has never seen one and cannot see through it. Hand back two objects:
the forecast under no change, and the launch's effect as its own route
record at door C, with a holdout if the plan is still open. A forecast that
"includes the launch" is a guess with an interval drawn round it. When the
change has not shipped, the reply offers to hold a slice back or stagger it. When the
plan takes one number, it takes the no-change forecast, labelled "excludes
the launch", and the launch goes on its own line as unmeasured or as an
assumed range. Writing it in at zero is still writing it in.

**Comes back**: no prior record, since a forecast has no effect size;
`checking-results` files a knowledge entry with the forecast, its interval
and the plan it set, and the actual goes beside the forecast when the
window closes.

## 4 · The scenario brief

A plan often rests on more than a forecast: a target, a budget, a
headcount, and the levers someone could pull to change where the number
lands. A scenario is not a forecast, because it assumes changes, and not an
effect, because nobody has measured them. Its failure mode is one blended
number that mixes what the forecast knows with what someone hopes a lever
will do, and then gets read back as if it were measured.

The template holds what it gathers and must show: the no-change forecast and
each lever's effect side by side, each effect with its source, an assumed
one as a range, and the value at which the decision changes.

A lever with a measured effect is planned on its shrunk size, never on the
raw win. Levers that compete for the same users or budget are not added:
the scenario states how they interact, or treats them as alternatives.

**Comes back**: the effect worth measuring first goes to routing door C as
a hypothesis. When the window closes, a miss against the scenario is not
an effect size: it mixes forecast error with every lever's error, and reads
no lever's effect.

## 5 · The model brief

A model already built, offered on an offline score, gets this brief too:
the score is held to the must-show lines before any launch test.

Ask what decides today before writing the brief, or the experiment that
comes before an uplift model: a rule, a habit or someone's judgement. That
is the current rule, and random targeting never stands in for it. A
deadline does not swap in a simpler score to ship meanwhile: today's rule
stays until something has been compared with it on later rows.

**Must show**:

- validation out of time: fit before a cutoff, scored after it, with a gap
  the length of the label horizon; random folds on time-ordered data are
  not a validation;
- when the decision covers new units, the error on units held out whole,
  beside the error on known ones;
- leakage screened: every feature that separates the outcome
  near-perfectly on its own, explained or removed, before any number
  counts;
- lift over the base rate at the operating point, never AUC alone: AUC
  averages over every cut-off, and no decision acts on the whole ranking;
- calibration if scores are read as probabilities, and the Qini curve
  against random targeting for uplift, where precision at k means nothing;
- when the model feeds a choice (a price, a stock level, a budget split),
  each recommended choice against the range the training data covered, and
  the share at a boundary;
- the model against the current rule on the same rows;
- a launch test against the current rule, with a permanent holdout when it
  runs continuously;
- below the volume bar, a written rule instead.

The number reported reads "at the top 10% the precision is 31% against a
base rate of 8%, a lift of 3.9, out of time on July", never "AUC 0.91". A
lift of 1.0 is the base rate wearing a model. The order of the checks and
the leakage taxonomy: [reference/validation.md](reference/validation.md).

Offline validation says the ranking beats the base rate. It does not say
that acting on the ranking moves the metric. That claim belongs to the
launch test: a pre-registration with the model as the treatment and the
current rule as the control, never no rule at all, randomised at the unit
the decision acts on, exposure logged, the metric the model exists to move
as the primary. When the decision runs continuously, a small slice is
never scored, permanently, so the model's contribution can be read at any
time and drift shows as the gap closing.

**Comes back**: the launch test returns through routing door B as a
result. Offline scores never enter the prior store: an offline metric is
not an experiment result.

## 6 · Drift and expiry

What ships changes the data. A model in production is scored on the
population it changed, and its calibration decays from the day it goes
live; production scores are compared with realised outcomes at the label's
horizon, on a schedule. The knowledge entry names the expiry event as a
retrain trigger: calibration drift past a stated bound, the holdout gap
closing, or a product change to a feature's source. A model without a
stated expiry is a stale belief automated at volume.

## The verdict

One of four, stated with the evidence beside it:

- **Not a model's decision** → route back: a ship-or-kill call made once
  needs an effect size (routing door C); an untrusted outcome needs a
  floor brief first.
- **Not fundable at this volume** → a rule, written down, with the metric
  it is judged on and the volume at which a model becomes checkable. Not a
  thinner model with a warning attached: that is the failure this verdict
  exists to prevent, and the rule's effect is read by a holdout like any
  other policy. For a forecast, the rule is the seasonal naive, or last
  period's value, with an interval from its past errors.
- **A brief** → the forecast, scenario or model brief. A model's impact is
  still unmeasured: it ships behind a holdout and its launch test is a
  pre-registration. A forecast made once, for a plan, ships nothing.
- **Impact measured** → `checking-results` files the result, the belief
  and the prior record, from the experiment's numbers.

## Worked requests

| The request as it arrives | Verdict | Why |
|---|---|---|
| "Build a churn model so we can see if the retention emails work." | split | The model targets; the emails' effect is an experiment |
| "Score users by churn risk and send the riskiest 20% the discount." | uplift, not propensity | Sure things and lost causes top a propensity list; randomise the offer first |
| "Which users get the win-back discount this week?" | ranking, by uplift | Continuous, at volume; a discount is an intervention, so uplift on randomised rows; validate out of time, ship behind a holdout |
| "Forecast Q4 signups. New pricing lands in November." | two objects | A forecast under no change, and the pricing effect as a causal question |
| "Our churn model has 0.94 AUC on cross-validation. Ship it?" | not validated | Random folds on time-ordered data; rerun out of time, report lift at k |
| "We have 300 conversions a month and three months of history. Build a propensity model." | not fundable | Too few outcomes to separate a model from the base rate; hand back a rule |
| "Build a demand forecast for the regional warehouse." | forecast | Beat the seasonal naive or ship the naive; intervals widen with horizon |
| "The forecast beat plan by 8%, so the campaign worked." | refuse | A forecast error is not an effect size; route to the causal branch |
| "We need 12,000 paid signups next year. What would it take: more ad spend, a price cut, or both?" | scenario | The no-change forecast and each lever's effect side by side, each with its source; the range that flips the plan, and which effect to measure first |
