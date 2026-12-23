# Scenario brief

Written for the team's planning model, when a plan rests on levers someone
could pull. The header comes from the route record (`routing-questions`
defines each field); the must-show list is what `checking-results` holds
the scenario to.

```text
SCENARIO BRIEF    <the plan and its target, in one line: metric, value, date>

ROUTE             <in words: what came in · what kind it is · why it lands here>
DECISION          <who decides what, by when; what each answer would change>
KNOWN             <what the lookup found, linked, or "none found">
TRUST             <the metric's status today, or the light check's result, and the date>
READ-BACK         <when the result comes back, and who brings it>

GATHERS
  no change       <a forecast brief's filed result, or "none: a forecast brief first">
  levers          <each lever · how far it could be pulled · what it costs>
  effects         <each lever's effect and its source: prior store, past test, causal read, or assumed (low to high)>
  limits          <budget · capacity · diminishing returns>
  interactions    <levers that compete for the same users or budget, and how they overlap>

MUST SHOW
  [ ] the no-change forecast and each lever's effect side by side, never one blended number
  [ ] every effect labelled with its source; an assumed effect as a range, a measured one at its shrunk size
  [ ] for each assumption, the value at which the plan changes
  [ ] the assumed effect to measure first: its range crosses that value, and it is the cheapest of those to measure
  [ ] competing levers stated as overlapping or as alternatives, never added

OPEN              <each line nobody has answered, and who fills it, or "none">

COMES BACK        the effect to measure first goes to routing door C as a hypothesis; the rest is filed by checking-results
```

A line that does not apply says "none" and why ("interactions: none, one
lever"), never blank. When the window closes, a miss against the scenario
mixes forecast error with every lever's error: it is filed as a knowledge
entry and never read as any lever's effect.
