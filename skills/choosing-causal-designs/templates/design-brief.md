# Design brief

Written for the team's causal inference notebook, before any estimate
exists: after a launch that shipped without randomisation, or before one
that will ship to everyone at once. The header comes from the route record
(`routing-questions` defines each field); the must-show list is what
`checking-results` holds the result to.

```text
DESIGN BRIEF      <the change, in one line, and the outcome it is read on>

ROUTE             <in words: what came in · what kind it is · why it lands here>
DECISION          <who decides what, by when; what each answer would change>
KNOWN             <what the lookup found, linked, or "none found">
TRUST             <the outcome metric's status, and the date it was checked>
READ-BACK         <when the result comes back, and who brings it>

GATHERS
  change          <what changed · its date · how units got it: by date, market, self-selection, a list someone picked, everyone>
  comparison      <the candidates: untreated units · a twin · a donor pool · a long pre-period>
  design          <from the selection table, chosen before any estimate: its | did | synthetic_control | matching | iv | none>
  other shocks    <campaigns, price changes, releases, calendar events inside the window, and which units each reached; asked, not assumed>
  post-window     <the window to read, fixed now, matched to the mechanism's timescale>
  decision rule   if the effect's whole interval is better than <X>, <keep>; if all of it is worse than <Y>, <revert>; anything between, <named action>; fixed before any estimate
                  every condition has a number: pre-trend within <limit>, each guardrail within <limit>
                  a guardrail past its limit: <revert>, or <who>'s recorded call to keep it; a failed check: no result, nothing released
  before launch   <for a planned launch with no flag: the comparison chosen before it ships>

MUST SHOW
  [ ] the counterfactual in one sentence, and the data that stands in for it
  [ ] the identifying assumption in the requester's words
  [ ] the falsification checks the design's reference lists, run and passed
  [ ] what would change the answer: the threat the design cannot exclude
  [ ] the effect with its interval, wider than its standard error where assumption risk dominates

OPEN              <each line nobody has answered, and who fills it, or "none">

COMES BACK        through routing door B to checking-results; recorded under its own design, never as an experiment
```

The design line and the decision rule are filled before anyone looks at the
outcome after the change; changing either after the estimate exists is a
deviation, dated and said out loud. When the design is `none`, the brief is
not sent: the question takes the exit no defensible number, and the refusal
is filed.
