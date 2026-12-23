# What gallop is

gallop is a routing and context-gathering companion for the product data
scientist. It routes a vague product request to the method it deserves,
writes the brief that method's tool needs, then checks the result against
its brief and files what was learned. It never computes: the team's own
tools run every query, test and model.

## Route, brief, file

- **Route.** Every request enters through `routing-questions`: one of three
  doors (an ask, a number, a change), then the spine (the decision, the
  lookup, trust), then the tree to a final node or an exit.
- **Brief.** Each final node but an exit or the return desk is a brief for a
  kind of tool, written before the work: a shared header, what it gathers,
  and what the result must show. Five skills hold the eight brief templates.
- **File.** `checking-results` holds the result to the brief's must-show
  lines, then files the belief, the knowledge entry and, for an effect, the
  prior record, which the next lookup reads.

| Position | Skill | Briefs |
|---|---|---|
| Routing | `routing-questions` | the door table, the spine, the shared header, the stack profile |
| The measurement floor | `defining-metrics` | floor brief |
| Description | `forming-hypotheses` | analysis brief, dashboard brief |
| Causation | `designing-experiments` | pre-registration |
| Causation | `choosing-causal-designs` | design brief |
| Prediction | `building-models` | forecast brief, scenario brief, model brief |
| The knowledge ceiling | `checking-results` | the return desk |

gallop names kinds of tool, never vendors: a team records its own tools in
the stack profile. A metric registry and a prior store are what a team may
keep, not requirements; without them, a light trust check and the
knowledge entries `checking-results` files stand in.

## Licence

Everything in this repository is open source under the
[MIT licence](../LICENSE): the skills and the docs site. Nothing in it is
paid, and no file in it carries another licence.

## Your data

gallop is markdown. It runs no code, makes no network calls and stores nothing;
whatever your agent does with a skill happens in your own project.

## Contributions

gallop is open source, not open contribution. Bug reports and ideas are welcome
as issues; pull requests from outside the project are not accepted. See
[CONTRIBUTING.md](../CONTRIBUTING.md).
