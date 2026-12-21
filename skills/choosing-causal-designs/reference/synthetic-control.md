# Synthetic control

One treated unit, many untreated candidates. The counterfactual is a
weighted blend of donor units chosen so the blend tracks the treated unit's
pre-period closely; the effect is the post-period gap between the unit and
its synthetic twin.

## When it fits

- Exactly one (or very few) treated units: one country got the launch, one
  city got the policy.
- A donor pool of genuinely untreated units, plausibly driven by the same
  forces: other countries, other cities, other categories.
- A long pre-period over which a good fit can be established, and enough
  donors that the blend is not one unit wearing a hat (rule of thumb: 10 or
  more donors, two or more years of pre-period for weekly data, less for
  high-frequency metrics).

Two units in total is not a synthetic control; it is a comparison with one
donor, read as DiD with its weak inference said in words.

## What the result must show

- **A donor pool frozen before fitting**, excluding any unit the treatment
  could have touched. Spillovers make donors dirty and bias the effect
  toward zero, or away from it if donors absorbed displaced demand.
- **Weights fit on the pre-period only**, matching the outcome path, and
  the pre-period fit shown: a twin that cannot track the past has no claim
  on the future. The weights are non-negative and sum to one, which keeps
  the twin an interpolation rather than an extrapolation; the result names
  the donors and their weights.
- **Inference by placebo**: the same procedure run on every donor as if it
  were treated. The treated unit's gap is credible only if it is extreme in
  that distribution; the permutation p-value is the one to report, and
  with 20 donors the best achievable is 1/21.
- **A backdating check**: the twin fit on the first half of the pre-period
  tracks the second half. A twin that fails it is overfit to noise.

## What breaks it

- **A shocked donor**: one donor gets its own event in the post-period and
  drags the twin. The twin's components are inspected over time.
- **Interpolation bias**: the treated unit sits outside the donor pool's
  range on a dimension that matters; the blend then matches the path
  without matching the mechanism.
- **Short pre-periods**: with little history, many weight vectors fit
  equally well and the choice among them is arbitrary; the result shows the
  sensitivity across them.

## Stating the result

"Sell-out in the launch country ran 6% above its synthetic twin (0.4
Germany, 0.35 Netherlands, 0.25 Sweden) for the twelve post-launch weeks;
in placebo runs on the 14 donors, the largest gap was 2.8%, so the effect
is outside the noise distribution. Assumes no launch spillover into donor
markets." Twin, gap, placebo distribution, assumption.
