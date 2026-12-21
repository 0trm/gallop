# Sizing

The number a roadmap weighs, and the three ways it goes wrong: the whole
gap is assumed to close, the estimate is anchored on nothing, and the size
is quoted without the traffic that would be needed to see it.

## Reading the three numbers

- **The ceiling** is presented as an upper bound, in the same sentence: "if
  mobile checkout matched desktop, that is 1,900 orders a month, at most".
  It belongs to a change: the gap at the step or segment the change
  targets, in the team's own data. A gap with no change behind it, such as
  the distance to an industry benchmark, has no ceiling.
- **The anchored estimate** is usually a small fraction of the ceiling, and
  sometimes zero. A change that would need to beat every effect this metric
  has ever produced is priced as a long shot, whatever the ceiling says. A
  lift the requester names is checked against it in the same way: it is a
  guess until past effects on the metric say it is common.
- **The MDE** comes from the surface's traffic, not from the size anyone
  hopes for. Sizing a change nobody could measure is sizing a belief.

The usual case is an anchored mean near zero under a large ceiling: the
opportunity is real and the lever is unproven. The mean does not decide
whether to test, because the rule for the exit too small to test, in
`routing-questions`, never reads it. Short of that exit, the test is worth
funding if the ceiling justifies the traffic, and the expectation stays at
the anchored mean until the result says otherwise. At the low end, a copy
tweak on a surface with a sixteen percent MDE is a hope, not a hypothesis.

## The gap is not the prize

"Users who add a payment method in their first session convert at 41%
against 9%." The 32-point gap multiplied by every signup is not the value
of forcing the step: the ones who added a card had already decided. The
realistic size comes from what onboarding changes have moved before, or
from nothing, and the hypothesis is the step, randomised, with signups as a
guardrail, because a mandatory step also loses people. This is the trap
case from `routing-questions`, seen from the sizing side, and the most
common way a roadmap number is wrong by an order of magnitude.

## Assumptions visible

An opportunity estimate is a chain of assumptions, and the output lists
them as line items with their values: the affected share, the capture
share, the conversion from the on-platform metric to the business number,
the horizon. When the result lands under the estimate, the conversation is
then about which assumption was wrong rather than whether the estimate was
right. The line everyone skips is the last conversion: on-platform
behaviour into an off-platform business claim (sessions into sales, signups
into revenue, redemptions into retained customers). It is usually the least
certain number in the chain and it belongs on the page with its source.

## Cost on the same page

A sized opportunity is half a decision. The other half is what the change
costs: engineering time, the surface it occupies, the tests it displaces,
the guardrail it risks. The verdict a product manager needs is the two side
by side, and it is the product data scientist's to write, because nobody
else in the room has both numbers.
