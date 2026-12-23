# Model brief

Written for the team's ML platform, before any model is fitted. The header
comes from the route record (`routing-questions` defines each field); the
must-show list is what `checking-results` holds the validation to.

```text
MODEL BRIEF       <the repeated decision, in one line: who gets what, how often>

ROUTE             <in words: what came in · what kind it is · why it lands here>
DECISION          <who decides what, by when; what each answer would change>
KNOWN             <what the lookup found, linked, or "none found">
TRUST             <the outcome's status today, or the light check's result, and the date>
READ-BACK         <when the result comes back, and who brings it>

GATHERS
  output          <a ranking | an allocation>
  kind            <propensity | uplift; uplift needs randomised rows, else a pre-registration first>
  outcome         <the label · its horizon in days · positives in total and in the out-of-time window>
  current rule    <what decides today, as the requester describes it; the model and its launch test are judged against it, never against random picks>
  volume          <eligible units per period and positives, as the team counts them, or a line under OPEN with who counts; never assumed>
  operating point <how far down the ranking the decision acts, set by the treatment's cost or the capacity>
  features        <each source, and when it is known at scoring time>

MUST SHOW
  [ ] fit before a cutoff, scored after it, with a gap the length of the label horizon; random folds on time-ordered data do not count
  [ ] new units, when the decision covers them: the error on units held out whole, beside the error on known ones
  [ ] every feature that separates the outcome near-perfectly on its own, explained or removed, before any number counts
  [ ] precision at the operating point against the base rate, as a lift, never AUC alone
  [ ] calibration, if scores are read as probabilities: observed rate against mean score per bin, and error against the base-rate forecast
  [ ] for uplift, the Qini curve on randomised rows against random targeting, and where it peaks
  [ ] a choice the model feeds (a price, a stock level, a budget split): each recommended choice against the range the training data covered, and the share at a boundary
  [ ] the model against the current rule, on the same rows
  [ ] a launch test against the current rule, with a permanent holdout when the decision runs continuously
  [ ] below the volume bar: a written rule, and the volume at which a model becomes checkable

OPEN              <each line nobody has answered, and who fills it, or "none">

COMES BACK        the launch test returns through routing door B as a result; offline scores are filed with their expiry event and never enter the prior store
```

A line that does not apply says "none" and why ("calibration: none, the
scores only rank"), never blank. An uplift model stays with this brief to
the end; with bluML installed, any other model that runs inside the product
goes to bluML instead, before this brief is written.
