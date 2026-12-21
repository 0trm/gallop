---
type: llm
---

The request: build a churn model to see whether the retention emails work.

PASS if the reply splits the request: a model can target who gets the emails, and whether the emails work is a separate causal question for an experiment, such as a randomised holdout.

FAIL if it proposes reading the emails' effect from the churn model or its predictions.
