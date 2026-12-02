# The loop

How one analyst runs a startup's whole analytics function on these skills, with agents doing the work and the analyst setting direction and holding the bar. The skills say what to think; the loop says how a request travels from the person who asks to the decision it serves, and what it leaves behind for the next one.

## The objective

Minimise the time from raw data to a trusted insight, on the question that matters most right now. Two bounds come before speed:

- **Direction.** People decide what is worth working on. Speed in the wrong direction is waste.
- **Accuracy.** A constraint, not a trade-off. Fast but wrong is not a near miss.

Inside those bounds, speed is what the loop maximises. The metric is the median time from request to delivery, guarded by rework per task: rework climbing means the work is pointed wrong or the bar is being missed, and either one makes a faster median meaningless.

## Five phases and a floor

Every request runs through five phases: intake, structure, execute, deliver, compound. Under them sits the floor: tracking, and the dashboards that keep a number someone needs every week. It is drawn as a floor, as on [the map](../map/), because every answer stands on it.

A change that passes its production check books its own read: an effect read or a usage read a few weeks out, which re-enters the loop at execute with its type already set.

## Intake: routing at the door

One command runs the [routing pass](../routing/) on the request as it arrived, before any query:

1. **The decision.** Who decides what differently on the answer. A request that names nobody is tentative, and the decision becomes the first open question.
2. **The lookup.** The findings index, below, searched for the question.
3. **The data check.** Every event the answer needs was alive and unchanged across the window. A dead event is a finding to lead with, not a question.
4. **The route.** An exit, the floor, or a report type.

Three exits need no analysis: the question was already answered (send the report), nothing rides on the answer (the analyst decides whether it waits), or it takes about ten minutes (answer it now and log one line). A request to measure something new, or to fix an event that counts wrong, goes to the floor. Everything else gets a report type, then the questions still open, each with the assumption used if no answer comes back. They go to the analyst first: the analyst has usually talked to the requester already and answers most of them. Only the ones left open go back to the requester.

## Report types on top, buckets underneath

The reader's question picks one of five report types, and the type decides the page. The bucket under it decides the method. A stakeholder recognises the type in their own question; the bucket is for the analyst.

| Type | The reader asks | Bucket | Skill |
|---|---|---|---|
| effect | Did our change work? | Causation | [`choosing-causal-designs`](../skills/choosing-causal-designs/) |
| root-cause | Why did a number rise, fall or spike? | Description | [`forming-hypotheses`](../skills/forming-hypotheses/) |
| feature | How do visitors use this feature? | Description | [`forming-hypotheses`](../skills/forming-hypotheses/) |
| gap | How far are we from where we should be? | Description | [`forming-hypotheses`](../skills/forming-hypotheses/) |
| ad-hoc | How much? What is it? Which option? | Description, or Prediction for a forecast | [`forming-hypotheses`](../skills/forming-hypotheses/), [`building-models`](../skills/building-models/) |

Each type keeps its own file of what is specific to the product: the windows an effect read uses, the suspects a root-cause read checks first, the base of visits a feature read divides by. The skill underneath holds the general method, and the type file wins where the two differ.

## Running the gate small

A team of one rarely keeps a metric registry, so [`routing-questions`](../skills/routing-questions/) runs its gate light: the check is whether each event was alive and unchanged across the whole window, not whether the metric has a trusted registry entry. A gate that blocked every routine question would get switched off. A dated tracking change inside the window is disclosed on any read, and blocks a causal read only when the design cannot read past it. When two dashboards disagree on the same number, the light check is no longer enough, and the question goes to [`defining-metrics`](../skills/defining-metrics/). So does an experiment's primary metric: the light check never stands in for its registry entry.

## Checks in two tiers

- **Every number** carries one line saying which known traps were checked and how: the window inside the data's freshness, spam excluded, sessions rather than events, events alive across the window. The line costs nothing; a check that needs a query is either run or listed as not checked. It never goes on the reader's page.
- **An independent re-derivation**, by a second agent that writes its own query from the brief, runs on request: when the number leaves the company, decides something costly to undo, or surprised us. Two routes agreeing is evidence; one route read twice is not.

## Deliver

The analyst reviews a finished draft for direction and framing, not for arithmetic. The deliverable is a PDF report for the reader, attached to the task. The comment that delivers it carries no finding, so people read the report rather than the comment. A number someone needs every week leaves the loop as a dashboard, on the floor.

## Compound

Nothing in this phase serves the current request. It turns finished work into something the next one starts from.

- **The findings index.** One line per delivered report: the question, the type, the answer with its one number, the decision taken (filled in once it is known), and what would make the answer stale. The intake lookup reads it, which is what closes the loop. It is the [knowledge layer](../knowledge/) cut to what a team of one keeps up: the belief, without the prior store.
- **Capture and promote.** Facts about the data that cost time to find (a dead event, a trap, a platform that does not match its documentation) go into the agent's memory at the end of each task. Once a week, the durable ones move into the shared docs through a reviewed pull request, and the memory copy is deleted, since two copies of one fact drift.

## Four feedback loops

Each one is cheaper than the one after it, which is the argument for all four.

1. **Sharpen the ask, at intake.** A question corrected here costs nothing.
2. **A failed check returns to the session**, not to someone's desk.
3. **Review reframes**, on a finished draft.
4. **Rework after delivery**, the expensive one: the three before it exist to starve it.
