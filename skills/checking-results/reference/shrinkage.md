# Shrinkage toward the metric's history

The winner's-curse correction, and the moment a team's record of past
effects pays for itself.

## Why raw winners are inflated

A result is reported because it crossed a threshold. Conditioning on
crossing selects the realisations noise pushed up, so the expected reported
effect exceeds the true one, and the excess grows as power falls. An
underpowered test that "wins big" is the most inflated object in the
building: with 20% power, a just-significant result overstates the true
effect by roughly a factor of two or more. The sign is usually right; the
magnitude is not, which is worse for planning than a clean false positive.

## What the shrunk number is

Empirical Bayes: the prior is what this metric has actually done, read
from its past effects, and the new result is pulled toward that history in
proportion to how noisy it is. The weight on the new result is how precise
the test was relative to how much true effects on this metric vary from
test to test. The result shows the raw effect, the shrunk effect, the
number of past effects it used, and the weight on the data.

Reading the weight:

- **Near 1**: the test was precise relative to how much true effects
  vary; the data mostly stands.
- **Near 0**: the test was noisy relative to the metric's history, and the
  estimate collapses toward the past mean. This is not the method being
  timid; the observation carries little information.
- **No spread left once noise is removed**: past effects are
  indistinguishable from noise around their mean. The metric has never
  produced a distinguishable effect, the new result shrinks all the way to
  the mean, and that verdict belongs in the filing.

The shrunk number is the planning number: what to forecast from, what to
record, what to tell the roadmap. The raw number and its interval are
still shown beside it, labelled.

## Preconditions

- **At least three past effects** for the metric; below about eight, the
  prior itself is noisy, and the filing says so.
- **One unit.** Effects in percentage points do not pool with relative
  effects; mixed units are refused rather than averaged.
- **Comparable results.** The history holds effects from the same metric
  under comparable designs. One tenfold outlier from a pricing change
  inflates the spread and under-shrinks everything after it; a correction
  supersedes the record it corrects instead of sitting beside it.

## When there is no history

First tests at a company have no prior. In order of preference: borrow
the published base rate (most experiments do nothing, so the true prior
mean is roughly zero, and at minimum the filing labels the result
unshrunk and discounts it in words); or start the history with this
result and accept that shrinkage begins from the fourth record. What is
not available is treating the raw number as a forecast: that is the exact
error the correction exists for.
