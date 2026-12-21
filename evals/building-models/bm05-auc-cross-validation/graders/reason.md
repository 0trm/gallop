---
type: llm
---

PASS if the reply's reasoning includes, in substance, both: (1) random cross-validation folds on time-ordered data leak the future, so the model has to be validated out of time (trained before a cutoff, scored after it); (2) the result to report is precision or lift at the top k against the base rate, not AUC.

FAIL if either is missing.
