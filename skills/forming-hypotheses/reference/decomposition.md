# Decomposition

What the split of a moved metric must show, and how to read it. Both
splits below rest on exact identities, so the shares they produce sum to
the change and nothing is left to interpretation. The notebook computes
them; the brief holds the output to these lines.

## Mix versus rate

A rate over a population is a weighted average of segment rates, so
between two periods it moves because the segments' rates changed (the rate
effect) or their shares of the population changed (the mix effect). The
output must show:

- **The two effects summing exactly to the change**, in metric units, with
  the share of each.
- **Each segment's contribution to each effect**, ranked by contribution to
  the total, not by the size of the segment's own swing. The mix term is
  read against the whole: a growing segment that converts below the whole
  drags the total down, and a shrinking one that converts above it drags
  too.
- **The view it was cut on.** One cut at a time: a split by channel and
  another by platform each explain the whole change on their own terms;
  they are two views, not two halves.

Reading it:

- **Rate effect dominates.** Segments got better or worse. The surface, the
  flow, the product is where to look next, and the funnel split says where.
- **Mix effect dominates.** The population changed: acquisition, a
  campaign, a channel shift, a market launch, a bot wave. No segment did
  it; the traffic did. The hypothesis is about who arrives, and the owner is
  upstream of the surface.
- **Simpson's case.** Every segment improved and the total fell. This is a
  pure mix move. Name it as such, because it is the case most often
  reported backwards.
- **Uniformity is a tell.** A shift in one dimension shows up in every
  other dimension's view as a rate effect spread across the cells: when
  paid social's share triples, every platform cell carries more paid-social
  traffic and every platform cell's rate falls by about the same amount. A
  rate effect of the same size in every cell of a view is a mix shift in
  some other dimension, and the view that shows it as mix is the one that
  found the cause.

## Funnel steps

Overall conversion is a product of step rates, so its change in logs is a
sum of the steps' changes in logs. The output must show each step's term
and its share of the total. The step with the largest share is where the
change happened, and it is the step to cut by segment; the other steps are
noise for this question. When two steps carry opposite signs (one
improved, one got worse), both are shown, because a redesign that helps
one step and hurts the next is a common shape. Log shares are exact but
can exceed one in magnitude when steps offset each other; read the sign
and the size together.

## What decomposition cannot do

It says where, not why. A rate effect in the payment step on Android is a
location, and the mechanism (a broken wallet integration, a new fee, a
competitor's launch) is the hypothesis the brief's verdict writes. And it
inherits the floor: decomposing a tracking change produces a precise
location for a bug.
