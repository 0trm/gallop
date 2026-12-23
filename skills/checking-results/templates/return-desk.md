# Return desk

Filled when a result comes back from the team's tool, before anyone acts
on it. The header comes from the route record (`routing-questions` defines
each field); the must-show list is what the filing has to hold before the
ticket closes.

```text
RETURN DESK       <the question, in one line, and the brief it came back from>

ROUTE             <in words: what came in · what kind it is · why it lands here>
DECISION          <who decides what, by when; what each answer would change>
KNOWN             <what the lookup found, linked, or "none found">
TRUST             <the metric's status today, and the date it was checked>
READ-BACK         <when the result came back, and who brought it>

GATHERS
  brief           <the brief the work ran under, linked; "none" makes it a claim, held to what its brief would have required>
  decision rule   <a pre-registration's or a design brief's, verbatim, written before the result; any other brief, "none">
  result          <the output as the tool produced it, linked, unedited>

MUST SHOW
  [ ] each of the brief's must-show lines, met or answered "none" with a reason
  [ ] a verdict: passes and clears the rule · passes and misses it · no result, back to its brief · salvaged, labelled;
      with no rule: passes · no result
  [ ] the belief: the lever one step general, the shrunk size, the conditions, the expiry event
  [ ] a knowledge entry on the question, losses, nulls and refusals written with the care of wins; for a floor brief, its dated status
  [ ] for an effect only, a prior record: a randomised test's result, a model's launch test included, or a design brief's

OPEN              <each line nobody has answered, and who fills it, or "none">

COMES BACK        what it files is what the next lookup reads
```

For a pre-registration the brief's lines are read in a fixed order: the
trust gate, the guardrails, the effect under the licence held, the
registered segment, the shrunk effect. A line the output cannot meet is a
verdict of no result, not a footnote.
