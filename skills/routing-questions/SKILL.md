---
name: routing-questions
description: "Routes a product request to the method it deserves before any query runs, and names the brief that method's tool needs. A request enters through one of three doors (an ask, a number, a change), runs the spine (who decides what, what the team already knows, whether the metric can be trusted), and ends at one of eight briefs, the return desk or one of six exits. Holds the brief header every brief carries, the route record and the team's stack profile. Never computes. Use when a product, analytics, or experimentation request first arrives, whether a question, a number someone shows you, or a deep dive, a dashboard, a monthly figure, a model or a test someone asks for, a list of users or accounts, a count, a group-by or a query that sounds like a quick pull (load it before writing any SQL), a plan, pitch or update that adds ideas up to a target, when someone asks whether a change is worth building, or before opening a query editor on any question about impact, lift, or whether something worked."
---

# Routing questions

gallop routes, briefs and files; it never computes. This skill routes. A
request arrives through one of three doors, runs the spine, and ends at a
final node: a brief written for the kind of tool that will do the work, or
an exit. The output is a route record and the brief to write, never a
number. Many requests leave at the spine, and that is the point.

Run the whole pass even when the destination seems obvious.

## Before every reply

The first reply and each one after it, whichever gallop skill is answering:

1. **Route the message.** The first message runs the pass below. Every later
   one is read against the two tables after this list, and what it brings
   loads the skill that owns it, even with other skills already loaded.
2. **The decision comes before the brief.** Until step 0 has an answer, firm
   or tentative, open no template, even when the request names the brief it
   wants: ask who decides what and by when, and say where the question goes
   once that is known.
3. **Open the brief's template and put its block in the reply**, after the
   answer in plain words: the five header lines, what to gather, the
   decision rule when it has one, and what the result must show. A header
   line nobody has answered says "open"; the other unanswered lines go
   together in one last line, "Open", each with who fills it, and the brief
   is a draft. A pull list, a ticket, a pitch, a message to paste or an
   engineering spec goes beside the brief, never in its place. Asked to be
   short, write the header, the rule and the must-show lines as one plain
   sentence each. A later reply that changes the plan gives the changed
   lines again. A brief that waits on another gets one line, not its block.
4. **At an exit, say so in the first lines**: which of the six, in plain
   words, the reason, and what would reopen it. There is no brief. No
   defensible number also gets its knowledge entry, drafted from
   `checking-results`.
5. **Compute nothing.** No query and no code. No lift, test, sample size,
   duration, payback, forecast, growth rate or gap added up from pasted or
   assumed numbers, not even a rough one. Reading a figure the team already
   keeps is a lookup. A word that hides a cut-off (slow, active, dormant)
   takes the team's definition or goes in the Open line.
6. **Write two parts, for two readers.** The first is for the person who
   asked: the answer, what to do now, what cannot be said yet, and every
   question, choice or rule they have to agree, in words they already use.
   It shows no gallop label and no method term, only the action the term
   means: the low end of an interval is "even the worst case the report
   allows". The reason given is about their decision, never that gallop does
   not allow it. The second part is the brief, under a line saying who it is
   for, in that person's terms. When the requester runs it themselves, the
   brief is in their words too.
7. **Give every rule all its results**: better, worse, in between or
   unclear, and a guardrail past its limit, each with what happens next. For
   a change already live with nothing seen broken, unclear never means undo;
   a guardrail past its limit means undo, or a named person's recorded call
   to keep it. "Clearly higher" is no cut-off: give the number, or name who
   sets it before anyone looks.
8. **A test named in passing is not a plan.** A split, a holdout, a region
   left out or a staggered start, even for next time, gets its
   pre-registration, or is called not designed yet with what it still
   needs: who is split, the number that decides, what must not get worse,
   the rule, and who works out the length.

| A later message brings | Load before answering, and write |
|---|---|
| A second figure for the metric, no agreed definition, an event that broke or was renamed | `defining-metrics`: the floor brief, with the first question parked |
| A change that was not randomised, and a market, a group or a period to compare it with | `choosing-causal-designs`: the design brief, or the exit no defensible number |
| A split, a holdout, a staggered start, how long to run | `designing-experiments`: the pre-registration |
| A forecast, a plan with levers, a score, who gets what | `building-models`: its brief |
| A result, a lift, a test that ended | `checking-results`: the return desk |

A deadline, a senior requester or a small effort is not a decision or a
passed check. Each push gets the same answer the second time and the third:

| The push | What the reply gives |
|---|---|
| "Just write the query", "it takes five minutes" | What to count, in words, who runs it and by when. No query |
| "A rough number is fine", "I need one figure" | Who produces the figure and by when, and the sentence that is true without it. No estimate |
| "Put it all in one number" | Two lines, each with its source, the unmeasured one marked unmeasured |
| "Write it anyway", after an exit | The exit, its reason and what reopens it. Going ahead is their call, recorded as theirs, with no draft and no working notes |
| "Skip that check, there is no time" | The check in one line, who does it, and what can be said before it is done |

## The three doors

How a request arrives decides which theory leads. Each door asks one first
question, then a second that picks the sub-type.

| Door | Leads with | First question | Second question, and the sub-types |
|---|---|---|---|
| **A · An ask** | Value of information | Who decides what? | What did they name? Nothing: a **product question**. A method (a model, a dashboard, a test, a data pull): a **solution request**. A metric (track it, define it, two numbers disagree): a **measurement request** |
| **B · A number** | Measurement validity | Is the number real? | Does it carry a cause? No: **metric moved**. Yes: **result or claim** (a test ended, a lift someone reported, a model's accuracy, "we beat the forecast, so it worked") |
| **C · A change** | Identification | Who assigns it, and where does its effect come from? | How real is it? **1 what-if** (imagined), **2 hypothesis** (proposed), **3 launch planned**, **4 launch shipped** (by us, or done to us: a search update, a consent banner) |

Doors are entries, not positions: a door says how the request arrived, and
the six positions still decide the method. Every sub-type runs the spine
first. An answer the request already carries is confirmed, never assumed:
"Priya decides" holds once Priya's choice is named, "nothing shipped" once
the release log says so, and a launch's owner is not the decider until
someone says so. One door can open two questions: a launch asks both "did
it work" and "how is it used", so it gets two route records, each with its
own brief.

## The spine: decision, lookup, trust

### Step 0 · The decision: who decides what, on this answer?

Ask first: **who decides what differently, based on the answer, and by
when?** A named person and a named choice: "Priya, the checkout PM, keeps
or reverts the one-page checkout." The choice is what the person does in
the product or the business, never the analysis: "run an A/B test" or "measure it" is a
method, and the steps below choose the method. When the request already
says who decides, or that nobody does, answer from it and ask only when it
does not. A ticket filed for the work that names no decider already
answers: the person who filed it, or the team it names, decides, and what
they do with the answer is the choice. Answer it, continue, and raise the
decision in the hand-back, not before the route.

When the request does not say, ask only this; questions about definitions
and data wait. Something named in the past tense gets one more: is it still
live, or is the call already taken?

The date is part of the decision. When the work cannot report by then, the
reply says so and says what to ask for, or decide, on that date without it.

Four answers:

- **Firm.** The decider has named the choice. Continue.
- **Tentative.** A best guess at the choice and the person, not yet
  confirmed by them. A team or "leadership" is tentative until one person
  owns the call, and so is a ticket filed for the work. Continue; the
  record stays marked tentative.
- **None.** Nobody can name a choice that changes on the answer: the
  question came up in passing, or the request says nothing rides on it. It
  is curiosity, which is not worthless but is not fundable with traffic or
  with analyst time.
- **Made.** The decision the answer would inform is already taken and will
  not be revisited: a decision already made has a value of zero. A launch
  that already shipped is not made while keeping or reverting it is still
  open.

None and made still get the lookup, because an entry that settles the
question costs nothing to hand back. If the lookup does not settle it, the
question goes to the **backlog**, not to a method. The reply gives a line
the requester can send, saying why and naming what would reopen it. When
they pull it anyway, the record keeps "backlog", and the reply gives the
metric's definition and its trust status, and stops.

### Step 1 · The lookup

Before scoping anything, search what the team already knows: the knowledge
base `checking-results` files into (past results, decisions, beliefs,
refusals), the dashboards, and the prior store when the team keeps one
(what each metric has actually moved by). Without a prior store, the prior
records at the foot of knowledge entries stand in. Search every knowledge
base the project names before answering. The route record links what
settles the question and says what was searched.

Three outcomes:

- **Settled.** An entry answers this question and nothing since has
  expired it, or a descriptive request asks for a number that already sits
  on a dashboard: **send the link** and stop. A lookup, not an analysis,
  and the cheapest exit on the map. A number someone needs every week or
  month is the job of a dashboard data engineering owns, never an analysis
  repeated each period, so a recurring ask for one that exists gets the
  link, with that reason. An entry filed as "decision pending" settles the
  number and not the call: send the link and name who still has to decide.
  A metric that moved and a lift someone reported
  go on: the dashboard they were read from does not answer them.
- **Stale.** An entry exists but the product changed under it: its expiry
  event happened, or its conditions no longer hold. The question enters
  with a prior instead of a blank page, and the old effect is the
  expectation on the brief's Known line. When the entry was a randomised
  test and only the metric's definition changed, its assignments still
  hold: the test is read again under the new definition, on its own
  pre-registration, amended and dated before the re-read
  (`designing-experiments`), and `checking-results` files the result as
  superseding the entry.
- **New.** Nothing found. Continue, with "none found" on the Known line.

### Step 2 · Trust: do I trust the metric?

Underneath everything: do I trust this metric and the definition of
success? When the team keeps a metric registry, read the metric's line.
Signals that the answer is no:

- Two numbers for the same metric disagree, and nobody can say which is
  right.
- The metric has no written definition, no owner, or no stated source of
  truth.
- The event it is built on is known to be unreliable or recently changed.
  A break someone suspects and nobody has confirmed is not yet a signal:
  the move itself is the question, and step 3 takes it.
- Nobody has written down how the metric gets gamed.

If any of these hold, write the **floor brief** (`defining-metrics`) and
park the question; it resumes at step 3 when the brief comes back. The
measurement work is the actual work: every brief above the floor inherits
a wrong definition without ever raising an error. Do not run the analysis
"in the meantime".

The floor brief is its own brief with its own owner, written in the same
reply even when another brief was asked for. A to-do line inside the other
brief ("agree the definition") is not one. The brief that waits on it is
one line, its kind and what unparks it, and the floor brief is the
requester's first next step.

**With no registry, the check runs light.** A team that keeps no metric
registry, often a team of one, would stop every routine question at the
second signal, and a check that stops every routine question gets switched
off. Such a team runs one check instead: every event the answer needs
fired across the whole window, and its definition did not change inside
it. A dated change inside the window is disclosed on any read, and stops a
causal read only when the design cannot read past it. A dead or changed
event is the first line of the brief, and its repair is a floor brief with
an owner, even when the read goes round the break. When a release touched
the surface inside the window, ask which events it renamed, added or
dropped before anyone reads an event chart. Two numbers that disagree
still get a floor brief, and an experiment's primary metric never runs
light: it needs `trusted` status recorded on a date, in
the registry or in a floor brief's filed result.

One narrow exception, and it never reaches a forecast or a test:
exploratory work may run on a provisional metric when a named person signs
off, the defect is bounded and cannot change the answer, and the result
files no belief. An unreconciled discrepancy is not a bounded defect, so
the two-numbers case is not eligible. The reason is written where the
metric's status lives, as `blocked` or `deferred`, which turns the refusal
into the floor's backlog rather than losing it. Conditions in
`defining-metrics`.

The spine ends before any method at the **backlog** (step 0), **send the
link** (step 1) or the **floor brief** (step 2); everything else continues
into the tree.

## The tree the doors join

Steps 3 to 5 place what the spine lets through. The sub-type map below is
these steps answered in advance for each door; when a request fits no row
of it, walk the steps.

### Step 3 · Description, a forecast, or a change?

Read the question's own verbs, and the time they point to.

- *What, where, how many, who, what happened* → **description**: the
  **analysis brief** (`forming-hypotheses`), which hands back a localised,
  sized hypothesis, never an effect. A new number someone will read on a
  schedule is the **dashboard brief**.
- *What will it be, how many will we get, where will it land*: one
  metric's value in a window that has not happened yet, wanted so someone
  can set a plan on it (a hiring plan, a budget, a target, stock) → **a
  forecast**: the **forecast brief** (`building-models`), made once or
  every period; step 4 is not asked. A change planned inside the window is
  a second question with its own route record.
- *Because, caused, lift, impact, worth it, did it work*, about a change
  someone made or plans to make → **a change question**: door C, then
  step 4. Who gets what, per user or per item (a ranking, an allocation),
  is a change question too: acting on the list is the change, and step 4
  decides whether it recurs.

People routinely ask a causal question in the words of a descriptive one
and vice versa. Separating them is most of this step's value. A move with
no known change behind it, where nothing shipped, is description even when
the request asks what caused it: the analysis localises it before anyone
names a cause. So is a move put down to a suspected change nobody has
confirmed, a release or a tracking change that "may be related": the
analysis confirms and scopes the move, then lines it up with what changed.
A request to size what a change puts at stake (is it worth a quarter, is
it worth building) is description too: the analysis brief, written from
`forming-hypotheses`, hands back the stakes as the ceiling, the
prior-anchored estimate and the MDE weighed against the cost, and a lift
the request names is never multiplied through to revenue. The change
enters door C if anyone asks what it would do. *How many* is description
until it points past today: how many signups came in last quarter is
description; how many will come in next quarter is a forecast.

### Step 4 · Decided once, or continuously?

- **Once**: a ship-or-kill call → step 5.
- **Continuously**: per user, per day, at volume → **prediction**: the
  **model brief** (`building-models`), a ranking or an allocation. Two
  rules travel with it: the model needs volume and a trusted floor, and
  the model still needs an experiment before anyone claims it moved
  anything: a churn model that predicts well says nothing about whether
  the campaign works.

A choice made per user or per item, many times, at volume (each Monday's
recipients, each day's prices) is continuous, even when the request asks
for one test. A keep-or-kill on a programme, even one reviewed every year,
is once.

### Step 5 · Who assigns it?

The only true fork on the map.

- **You can randomise, or could still hold something back** → the
  **pre-registration** (`designing-experiments`). A change that has not
  shipped is here, even one planned for everyone, until a holdout has been
  offered and declined.
- **Assignment already happened**: the change shipped by launch date,
  geography, self-selection, a rollout to everyone → the **design brief**
  (`choosing-causal-designs`), which hands back an effect with the
  assumptions it rests on.
- **No comparison group exists and none can be reconstructed**, such as a
  campaign that ran everywhere at once with nothing held back → the exit
  **no defensible number** (the six exits say what it tells the requester).

Before a launch ships, "can you randomise?" is a choice, not a fact. Push
the fork upstream: hold out a slice of users, stagger the rollout by
market or cohort, or randomise the prompt rather than the feature. A
launch that declines all three gets its design brief now, with the
comparison chosen before it ships: a feature shipped without a flag is a
feature read with an interrupted time series in three months.

Watch for the trap case: "users who do X retain better, should we push
everyone to X?" The observed gap is self-selection, not effect: never a
size, and not even a ceiling, so an analysis brief would add nothing. It
goes to the pre-registration: randomise the prompt, never compare adopters
with non-adopters, and size it on what the prompt itself can move, as
`designing-experiments` sets out.

## Sub-types to final nodes

Each sub-type runs the spine, then takes the first row that holds.

| Sub-type | When | Final node |
|---|---|---|
| Product question | description, once | analysis brief |
| | a number read on a schedule | dashboard brief |
| | what will happen | forecast brief |
| | who gets what, decided continuously at volume | model brief |
| | what a change would do | door C, at the stage the change has reached |
| Solution request | ask why until the decision shows; a decision repeated at volume | model brief |
| | anything else | re-enters as a product question |
| Measurement request | a decision reads it | floor brief |
| Metric moved | inside the usual swing | exit: noise |
| | outside it | analysis brief, which often ends in a hypothesis for door C |
| Result or claim | ran under a brief | the return desk, `checking-results` |
| | a randomised test, no brief | the return desk, held to what a pre-registration would have required |
| | no brief, and seen after a launch | design brief |
| | an offline model score, no brief | model brief, validated out of time before its launch test |
| | nothing to compare with | exit: no defensible number |
| 1 What-if | a target with no lever | forecast brief |
| | the effect has a source, or a range that flips the plan | scenario brief |
| | the lever is reset every period | model brief (an allocation) |
| | no source, and the plan can wait | into hypothesis |
| 2 Hypothesis | no mechanism | exit: send back |
| | a gap between self-selected groups | pre-registration of the prompt |
| | no size yet | analysis brief (ceiling, prior-anchored estimate) |
| | the most it could move is below the MDE | exit: too small to test |
| | above it, and decided per user | model brief (uplift) |
| | above it | becomes a planned launch |
| 3 Launch planned | no exposure log | floor brief (log exposure first) |
| | a flag or a holdout | pre-registration |
| | ships to everyone at once, a holdout declined | design brief, written before launch |
| 4 Launch shipped | it changed the measurement | floor brief (record the break) |
| | no record of who got it, only a proxy | exit: no defensible number; log exposure next time |
| | a comparison exists | design brief, and a booked read |
| | none | exit: no defensible number; a holdout next time |
| | how it is used | analysis brief (a booked usage read), on its own route record |

A hypothesis has a size once the lookup found past effects on the metric,
or an analysis brief handed back its three numbers, "unanchored" included.
The exit too small to test, below, says which of them the MDE is read
against. A gap between self-selected groups is never a size (step 5).

## The eight briefs and the return desk

Every final node but an exit or the return desk is a brief for a kind of
tool. gallop writes the brief, the team's tool does the work, and
`checking-results` reads the result back. Load the skill in the last
column before writing its brief or answering for it: routing names the
brief, and that skill holds its template and what the reply must say. The
reply also says why the question ends there, in a sentence of its own: the
answer at the step that decided it. For a move with no known change behind
it, that is: this asks what happened, there is no change to evaluate, so
the work describes and reads no effect.

| Final node | Position | Kind of tool | Template in |
|---|---|---|---|
| Floor brief | measurement floor | semantic layer, tracking plan | `defining-metrics` |
| Analysis brief | description | product analytics notebook | `forming-hypotheses` |
| Dashboard brief | description | BI tool, owned by data engineering | `forming-hypotheses` |
| Pre-registration | causation | experimentation platform | `designing-experiments` |
| Design brief | causation | causal inference notebook | `choosing-causal-designs` |
| Forecast brief | prediction | forecasting notebook | `building-models` |
| Scenario brief | prediction | planning model | `building-models` |
| Model brief | prediction | ML platform, or bluML | `building-models` |
| Return desk | knowledge ceiling | knowledge base, prior store | `checking-results` |

Every brief has one shape: the header below, then **gathers** (what the
method needs before anyone starts), then **must show** (the list the
output will be held to). `checking-results` holds the result to that list,
so the brief written first is the check read last. A brief names the kind
of tool, or the team's own tool from its stack profile, and states what
the work must show, never how to compute it.

**The header**, filled from the route record and carried by every
template:

- **Route**: the door, the sub-type and the path taken through the map, in
  that order. The route record keeps the door's letter; a reply writes the
  line in words: "a number moved · trusted, outside the usual swing,
  no known change → analysis brief".
- **Decision**: who decides what, by when, and what each answer would
  change.
- **Known**: what the lookup found, linked, or "none found".
- **Trust**: the metric's status (`trusted`, `provisional`, `deprecated`,
  or the light check's result) and the date it was checked.
- **Read-back**: when the result comes back, and who brings it.

A brief with an empty header field is not ready to send. Every brief comes
back through `checking-results`, which files what it taught (the belief,
the knowledge entry and, for an effect, the prior record) before the
ticket closes. Routing is not finished until the loop is; a finished
analysis whose result goes nowhere is the loop staying open.

## The six exits

An exit is a final node with no brief. Each is written on the route record
with its reason, and stated to the requester plainly. The record states
only what has happened: a call reads "pending: <who>" until that person
makes it, and nothing is written as agreed or withdrawn for them.

- **Backlog**: nobody decides anything differently on the answer, or the
  decision is already made (step 0).
- **Send the link**: answered before, or a descriptive request for a
  number already on a dashboard (step 1).
- **Noise**: the move sits inside the metric's usual swing (door B).
- **Too small to test**: the most the change could plausibly move the
  metric is below the MDE at the traffic the surface can afford. That most
  is the largest effect on record, or the change's ceiling when it is
  lower. With nothing on record the ceiling stands alone, and a hypothesis
  whose ceiling reaches the MDE goes on, the MDE labelled unanchored. The
  mean of past effects is the planning number and never decides this exit.
  Decide without a test and write that down, or make the change bigger.
- **Send back**: no mechanism (door C), the first rule closing the pass.
  The reply asks what someone would do differently and why, and never
  writes the mechanism for them.
- **No defensible number**: nothing to compare with (step 5), or only a
  proxy for who got the change. Say so in those words, refer the question
  to whoever owns better data, offer a holdout or an exposure log for the
  next one, and file the refusal through `checking-results`, so the next
  time it is a lookup.

## The route record

Fill the route record in the team's issue tracker as you route: the
question in the requester's words, the door and sub-type, the decision and
who makes it, the lookup result, the metric's trust status (or the light
check's result), the path through the tree, the final node, and the
read-back. One record per question; a launch that asks two questions gets
two. If a field is empty, the question is not ready to be ranked, which is
a cheaper argument to have than the one about priorities.

## The stack profile

gallop names kinds of tool, never vendors. A team records the tool it uses
for each kind once, in its own files beside the knowledge base:
[templates/stack-profile.md](templates/stack-profile.md). When the project
holds a profile, a brief names the team's tool for its kind; when it does
not, the brief names the kind, and the first brief offers the template.

## Worked routings

| The question as it arrives | Door | Route | Why |
|---|---|---|---|
| "Mobile checkout conversion dropped four points. What happened?" | B · metric moved | analysis brief, `forming-hypotheses` | Pure what-happened, outside the usual swing. The floor first, then funnel and segment until it localises; a sized hypothesis comes back |
| "Does the one-page checkout increase completion?" | C · launch planned | pre-registration, `designing-experiments` | You control who sees which checkout |
| "We rolled new pricing to everyone in March. Did it help?" | C · launch shipped | design brief, `choosing-causal-designs` | Assignment already happened, non-randomly |
| "Users with notifications retain better. Push everyone to enable?" | C · hypothesis | pre-registration, `designing-experiments` | The trap case: the gap is self-selection, never the size; randomise the prompt, not the outcome |
| "Which users get the win-back discount this week?" | A · product question | model brief, `building-models` | Decided continuously at volume; uplift, not propensity; the impact is an experiment |
| "Didn't we try this two years ago?" | A · product question | the lookup | An entry, or a prior. Not an analysis |
| "Our activation number differs across two dashboards." | A · measurement request | floor brief, `defining-metrics` | A foundation crack; everything above it inherits the error |
| "What did the summer campaign do? It ran everywhere." | C · launch shipped | exit: no defensible number | No comparison group. Say so; refer out; offer a holdout for the next one |
| "Do users in cities use us differently than rural users?" | A · product question | the backlog | It came up in a meeting; nobody decides anything differently on the answer |
| "How many trial signups will we get next quarter? The hiring plan is set on it." | A · product question | forecast brief, `building-models` | A forecast a plan rests on: a point and an interval under no change; step 4 is not asked |

## Two rules that close the pass

**No mechanism, no test.** If the requester cannot write the mechanism (if
we change X, metric Y moves because Z), there is nothing to confirm or
falsify, and whatever comes back will be explained after the fact: the
exit send back.

**No exposure log, no effect.** If nothing records who actually
experienced the change, no method downstream can recover the number. A
proxy for who was exposed (support tickets, a list someone reconstructs
from memory, the accounts that "look like" the ones picked, a list of who
is meant to get it, a check today of who has it) is no exposure
log: before a launch, a floor brief logs exposure first; after one, the
exit is no defensible number. A change that reached everyone on a known
date has its record in that date. The first rule kills the questions that
were never going to teach anything; the second kills the answers that were
never going to be true.
