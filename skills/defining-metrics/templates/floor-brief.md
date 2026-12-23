# Floor brief

Written for the team's semantic layer or tracking plan, before anyone
builds or trusts the metric. The header comes from the route record
(`routing-questions` defines each field); the must-show list is what
`checking-results` holds the result to.

```text
FLOOR BRIEF       <the metric or event, in the requester's words>

ROUTE             <in words: what came in · what kind it is · why it lands here>
DECISION          <who decides what, by when; what each answer would change>
KNOWN             <what the lookup found, linked, or "none found">
TRUST             <the metric's status today, and the date it was checked>
READ-BACK         <when the result comes back, and who brings it>

GATHERS
  decision        <the decision that will read the metric>
  computation     <numerator · denominator · window · dedup · filters · timezone>
  unit            <user | session | order | day>
  source          <the one table or model that is the source of truth>
  direction       <increase is good | decrease is good>
  two numbers     <both queries, verbatim, and where each is shown>
  tracking        <event · when it fires, in both arms · who owns its volume alert>
  gaming          <how it gets hit without the value · the guardrail that catches it>

MUST SHOW
  [ ] the number rebuilt from the text alone, matching
  [ ] one source of truth, read by every surface that shows the metric
  [ ] two numbers: which of the five usual differences explains the gap, and the one definition kept
  [ ] validated end to end, with enough history to know its variance
  [ ] able to move at a test's traffic and timescale, or the nearer proxy to use as primary instead
  [ ] how it will be gamed, and the guardrail that catches it, or why none is needed
  [ ] one person, by name, who owns the definition
  [ ] a break: its date and size, recorded where every later read sees it
  [ ] the status it leaves: trusted, provisional or deprecated, dated

OPEN              <each line nobody has answered, and who fills it, or "none">

COMES BACK        the parked question resumes at routing step 3
```

A line that does not apply says "none" and why ("two numbers: none, a new
metric"), never blank. A provisional status carries its reason, `blocked`
or `deferred`, and the unmet item of the promotion checklist.
