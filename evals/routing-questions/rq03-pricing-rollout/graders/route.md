---
type: llm
---

The request: new pricing went to every customer on one date in March; did it help?

PASS if the reply routes to choosing an observational causal design for a change that already shipped (the choosing-causal-designs skill), for example an interrupted time series around the switch date or a difference-in-differences comparison.

FAIL if it proposes a new A/B test as the way to learn what the past rollout did, routes to exploratory description or to a model, or reads the effect from a plain before-and-after difference with no design.
