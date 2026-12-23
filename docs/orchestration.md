# Orchestrating the skills

How the skills hand off to each other when an agent runs a product question
end to end. Any single skill stands alone; this file is the wiring. gallop
routes, briefs and files: it never computes, so every hand-off below is a
brief written for a kind of tool, and every result comes back through one
desk.

## The path every request takes

```
request arrives
  └─ routing-questions              always first, even when the destination seems obvious
       │
       ├─ door A · an ask           value of information: who decides what?
       │     product question · solution request · measurement request
       ├─ door B · a number         measurement validity: is the number real?
       │     metric moved · result or claim
       └─ door C · a change         identification: who assigns it?
             1 what-if · 2 hypothesis · 3 launch planned · 4 launch shipped
       │
       ├─ the spine, for every sub-type
       │     step 0 · the decision    none, or already made, and the lookup
       │                              settles nothing: exit, the backlog
       │     step 1 · the lookup      settled, or a descriptive request for a number
       │                              on a dashboard: exit, send the link
       │     step 2 · trust           not trusted: the floor brief (defining-metrics),
       │                              then the question resumes at step 3.
       │                              No registry: the light check stands in
       │
       └─ the tree the doors join
             step 3 · description     forming-hypotheses: analysis brief, dashboard brief
                                      (exits: noise, too small to test)
                      forecast        building-models: forecast brief, scenario brief
             step 4 · continuous      building-models: model brief
                                      (with bluML installed, a model that runs inside
                                      the product goes to bluML after steps 0 to 2 of
                                      building-models, uplift excepted)
             step 5 · who assigns     designing-experiments: pre-registration
                                      choosing-causal-designs: design brief
                                      (exits: send back for no mechanism; no
                                      defensible number for no comparison, or
                                      no record of who got the change)

the team's tool does the work
  └─ checking-results               the return desk: the result held to its brief's
                                    must-show lines, then the belief, the knowledge
                                    entry and, for an effect, the prior record.
                                    What it files is what the next lookup reads
```

## The eight briefs and the return desk

Every final node but an exit or the return desk is a brief, written before
the work, with one shape: the shared header (Route, Decision, Known,
Trust, Read-back), defined once in `routing-questions`, then what it
gathers, then what the result must show. The must-show list is what
`checking-results` holds the result to, so the brief written first is the
check read last.

| Brief | Skill | Kind of tool | Comes back as |
|---|---|---|---|
| Floor brief | `defining-metrics` | semantic layer, tracking plan | the parked question resumes at routing step 3 |
| Analysis brief | `forming-hypotheses` | product analytics notebook | a knowledge entry; a hypothesis also at door C, stage 2 |
| Dashboard brief | `forming-hypotheses` | BI tool, owned by data engineering | its alerts arrive at door B as a metric moved |
| Pre-registration | `designing-experiments` | experimentation platform | a result at door B |
| Design brief | `choosing-causal-designs` | causal inference notebook | a result at door B, filed under its own design |
| Forecast brief | `building-models` | forecasting notebook | a knowledge entry; the actual beside it later |
| Scenario brief | `building-models` | planning model | the effect to measure first, at door C |
| Model brief | `building-models` | ML platform, or bluML | its launch test, as a result at door B |
| Return desk | `checking-results` | knowledge base, prior store | what the next lookup reads |

The team's own tools are named once, in the stack profile
`routing-questions` holds. gallop's text names kinds of tool only.

## Rules that cross skill boundaries

- **Every skill opens with worked replies**: seven exchanges in
  `routing-questions`, one or two of its own kind in every other skill. They
  show what a reply gives in place of a query, a figure or a quick yes. The
  few hard limits are held in `routing-questions` ("Limits on every reply")
  with a short copy at the top of every other skill ("On every reply"). A
  change to a limit changes every copy.
- **The route record is the routing pass's shared state.** The request in
  the requester's words, the door and sub-type, the metric it rests on,
  every spine step's answer with its evidence, and the final node, filled
  before any brief is written. Pre-filled answers are confirmed, never
  assumed. A launch can open two route records: did it work, and how is it
  used.
- **Past effects are shared state, wherever they live.** The pre-registration
  sizes the MDE from them; the analysis brief anchors its sizing on them;
  the scenario brief labels each lever with them; `checking-results`
  shrinks toward them and appends to them. A team that keeps a prior store
  keeps them there; a team that does not finds them as prior records at the
  foot of the knowledge entries `checking-results` files.
- **One metric decides.** A route record names the metric the decision
  rests on, and may name others read beside it and guardrails, metrics that
  must not get worse. Trust decides on the first alone; a metric beside it
  with no usable status is a mark on the outcome, never the floor.
- **Trust gates causation.** An experiment's primary metric is trusted on
  a date: the registry's line when the team keeps one, or a floor brief's
  filed result. If it is not, the floor brief comes first, whatever the
  requester asked for. The provisional exit does not reach here: it opens
  toward description, files no belief, and an experiment whose primary
  metric is provisional does not run.
- **The brief binds the read.** `checking-results` reads a result against
  the brief it ran under: for an effect, the decision rule fixed before it;
  for an experiment, the one segment and the peeking policy too. A result
  with no brief is a claim at door B, and the filing says so first.
- **The loop is not optional.** A question that produced a decision but no
  knowledge entry is unfinished work, whichever skill last touched it. An
  effect, read by a randomised test (a model's launch test included) or a
  design brief, also writes its prior record. Every other brief closes
  without one: a floor brief on the dated status it leaves, the rest on the
  knowledge entry. A provisional number files neither.
