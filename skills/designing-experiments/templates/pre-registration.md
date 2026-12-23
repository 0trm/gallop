# Pre-registration

The analysis plan for the team's experimentation platform, written before
the flag flips and attached to the ticket that launches the test. Its
purpose is to make the result a comparison against commitments rather than
a negotiation with hindsight. Everything in it is short; all of it is
binding. The header comes from the route record (`routing-questions`
defines each field); the must-show list is what `checking-results` holds
the result to.

```text
PRE-REGISTRATION  <experiment name · ticket · flag>

ROUTE             <in words: what came in · what kind it is · why it lands here>
DECISION          <who decides what, by when; what each answer would change>
KNOWN             <past tests on this surface and metric, linked, or "none found">
TRUST             <primary metric: trusted, checked on YYYY-MM-DD>
READ-BACK         <the report date, and who brings the result>

GATHERS
  mechanism       if we change <X>, <metric> moves because <Z>
  unit            randomised on <unit>; analysis aggregates to <unit>
  interference    shared resource: <named, or "none">; design: <user | cluster | switchback | budget or slate split>
  arms & split    <arms and intended ratio>
  primary metric  <name, as defined on the floor>
  MDE             <the platform's figure for this unit and split; until it is run, a line under OPEN with who runs it> (<source: n past effects on this metric | unanchored>)
                  a randomised prompt: read against <extra take-up it causes> times <plausible effect per adopter>
  power / alpha   0.80 / 0.05 unless stated
  duration        <days, the platform's figure, or a line under OPEN>, from <units/day>; calendar events in window: <named>
  covariate       <pre-period covariate, fixed before first exposure | none>
  exposure event  <event>; fires when <moment>; both arms; volume alert owned by <who>
  guardrails      <crashes · latency · refunds · unsubscribes · the metric's gaming guardrail: each with its limit, and "untrusted" where its metric is; or "none" and why>
  segment         one, chosen from the mechanism: <segment>
  peeking         <none: one read at the horizon | always-valid bounds | group-sequential, k looks>
  decision rule   for the decider: "<keep it> if the report's low estimate is still above <X>; otherwise <take it out>"; report from <tool or person>
                  for the platform: if the whole interval is better than <X>, ship; else <kill | iterate>
                  guardrail breach: rollback, result still filed

MUST SHOW
  [ ] sample ratio within the intended split (alpha 0.001); exposure equal across arms; both under-exposed: the diluted effect beside the exposed-only one
  [ ] analysed at the randomisation unit, or with a variance clustered on it (delta method, bootstrap over units)
  [ ] guardrails read before the primary, in the order above, an untrusted one marked as such
  [ ] the effect and its interval under the licence actually held
  [ ] a randomised prompt: take-up by arm, and the effect per complier when the decision needs it
  [ ] the registered segment only; anything else listed as hypotheses opened
  [ ] the effect shrunk toward this metric's past effects, beside the raw one

OPEN              <each line nobody has answered, and who fills it, or "none">

COMES BACK        through routing door B as a result, to checking-results
```

## The rules the template encodes

**The decision rule is a number, not a mood.** "If the whole interval is
above a 0.2pp lift we ship" survives contact with an ambiguous result;
"significant and meaningful" does not. Write the rule so that both possible
results lead to a named action.

**The peeking policy is part of the design.** If the platform will show
anyone a curve before the horizon, the test is sequential from day one
(always-valid bounds if looks are unscheduled, group-sequential if they are
fixed), and the plan says which. The social half of the rule matters as
much: nothing counts as a result until the scheduled read, whatever the
curve does on day three.

**One segment.** Chosen because the mechanism predicts a difference there,
not because the platform offers eleven cuts. Anything found in an
unregistered segment is a hypothesis for the next test, never a result of
this one.

**Guardrails are read before the primary.** The order is part of the plan:
trust gate, guardrails, then the primary metric. A win on the primary with
a guardrail breach is a rollback, not a negotiation.

**Amendments are dated.** Reality intervenes: traffic shifts, a bug forces
a restart. Amend the plan in writing, with the date and the reason, before
the result. An amended plan is honest; a retrofitted one is fiction.

## Why this is worth a page of ceremony

Five of the six steps of an experiment can hand back a wrong number without
the result looking any different. Every line above pins one of those steps
to a commitment made while nobody knew the answer. Written after the
numbers are visible, the same lines are only the story of what happened;
the entire value is in the timestamp.
