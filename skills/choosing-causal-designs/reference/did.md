# Difference-in-differences

Some units got the change, some did not, and both are observed before and
after. The counterfactual for the treated units is their own pre-period
level plus the *untreated units' change over time*. The effect is (treated
after − treated before) − (untreated after − untreated before).

## When it fits

- Assignment varied across units for reasons unrelated to the outcome's
  trajectory: a rollout by market, a policy that hit one country, some CRM
  waves getting the change earlier.
- The identifying assumption: **parallel trends**. Absent treatment, the
  treated units would have moved like the untreated ones. Untestable
  directly; the pre-period is the evidence.

## What the result must show

- **Both groups' pre-trends, plotted before any estimate.** If they were
  not moving together before, the design is dead on arrival, and no fixed
  effect resurrects it. The plot goes in the result.
- **The event-study path**: a per-period effect relative to the switch,
  not one pooled number. Pre-period coefficients near zero are the
  parallel-trends check made visible; the post-period path shows whether
  the effect grows, fades, or is a one-time level shift.
- **Standard errors clustered at the assignment unit** (market, country,
  wave). With few clusters (under about 20) the asymptotic errors are
  fiction: the result uses a wild-cluster bootstrap or says plainly that
  the inference is weak. With two units the design still stands and the
  inference is what weakens; the result says so in words.
- **For staggered adoption**, an estimator that compares each cohort with
  not-yet-treated units (Callaway and Sant'Anna's construction is one),
  never the classic two-way fixed-effects estimate,
  which mixes already-treated units into the control group and can flip
  sign when effects vary over time.
- **Falsification**: a placebo outcome the treatment could not touch, and
  a placebo date in the pre-period.

## What breaks it

- **Selection into treatment on the trajectory.** If the markets chosen to
  get the feature first were chosen *because* they were trending up, the
  design measures the selection. Ask how the rollout order was actually
  decided; the answer is usually in a planning doc.
- **Spillovers**: untreated units affected through shared supply or word
  of mouth make the control dirty and bias the effect toward zero (or
  beyond).
- **Composition shifts**: if the change alters who shows up in each unit
  (new-user influx in treated markets), the units are not the same units
  after.

## Stating the result

"Redemptions rose 2.3pp more in the provinces that got the feature than in
those that did not (event study: flat pre-trends for 8 weeks, effect stable
from week 2), assuming the provinces would have moved in parallel; rollout
order was alphabetical, which supports it." Effect, check, assumption, and
why the assumption is plausible in this instance.
