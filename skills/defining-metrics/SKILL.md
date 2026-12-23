---
name: defining-metrics
description: "Writes the floor brief for a team's semantic layer or tracking plan: what a metric or an event needs pinned down before anyone builds or trusts it (the computation, unit, source of truth and direction; for two numbers that disagree, both queries; for tracking, the event, when it fires in both arms and who owns its volume alert; how it will be gamed and the guardrail that catches it), and what the result must show before the metric is trusted. Use when defining a north-star or guardrail metric, when two dashboards disagree on the same number, when a metric, an event or an exposure log needs tracking, when a launch changed what is measured, or when a report depends on a metric nobody has validated. Load it mid-conversation too, once a second figure for the metric or a broken or renamed event comes up."
---

# Defining metrics

The floor. Not a stage: everything above it inherits its errors, and a
wrong definition does not raise an error, it returns the wrong number.
This skill writes the **floor brief**, for the team's semantic layer or
tracking plan: what the metric needs pinned down before anyone builds it,
and what the result must show before anyone stands on it. The team's tools
compute the metric; this skill computes nothing. Template:
[templates/floor-brief.md](templates/floor-brief.md).

**On every reply:** with no route record in the conversation yet, load
`routing-questions` before anything else, for its limits on a reply and its
worked replies. Until someone has said who decides what, open no template
and ask that. After the first message, open
`../routing-questions/reference/later-messages.md` from this skill's folder
before every answer. Write no query, formula or code and work out no figure,
because a rough one gets quoted as measured. A brief is its template's
block, in a short answer too; a line nobody has answered goes under Open,
with who fills it.

A metric is ready to carry a decision when four things exist: a
computation, a source of truth, a statement of how it will be gamed, and a
status someone checked on a date.

## A worked reply

Take its manner. A reply that does the refused work itself is wrong however
careful it is. The shop, the names and the figures are invented.

**They write:** "how do I work out active researchers for our family history archive? the trustees set the opening hours on it in june, it goes in my sheet"

> The sum comes last. "Active" can mean signed in, opened a record or saved something, and each could give the trustees different hours. If the hours are for the reading room, the people to count may be those who walk in.
>
> **Today, with one of the trustees,** finish this sentence: "someone is active if, in the past [how long], they [did what]". Then ask which count would make them open longer, and which shorter.
>
> **For whoever keeps the archive's records**, who builds it once so every page shows the same number. Floor brief: active researchers
> - **Route:** a number to define, with a decision on it, so it is pinned down first
> - **Decision:** the trustees set the opening hours in June
> - **Known:** no written meaning found in the archive's notes
> - **Trust:** not trusted yet: no meaning, no owner
> - **Read-back:** the records keeper, two weeks before the meeting
> - **Gathers:** what someone did, in how many days, each person once, staff left out; the one list it is read from
> - **Must show:** the number rebuilt from the words alone, matching; a year of it, so a normal month is known; how it could rise with nobody helped, and what would show that; one owner, by name
> - **Open:** the meaning, and the counts that change the hours: the trustees

Right because the person gets the sentence that decides the number. The tempting reply picks 30 days and a sign-in, and writes it as a cell formula.

## When the floor brief is written

- A measurement request (`routing-questions` door A): track it, define it,
  or two numbers disagree, and a decision will read it.
- The trust check fails (routing step 2), or the light check finds a dead
  or changed event.
- A planned launch has no exposure log: log exposure first.
- A shipped launch changed what is measured: record the break.
- The floor checks in `forming-hypotheses` come back live.

The question that sent it here is parked, not answered "in the meantime".

## When two numbers disagree

The most common entry point: the same metric shows different values in two
places and nobody trusts either. Do not average them, and do not pick the
one closer to expectations. The brief gathers both queries, verbatim, and
the result traces each to its definition. The difference is almost always
one of five things, checked in this order:

1. **Window**: 7-day vs 28-day, calendar vs rolling, and the timezone the
   day boundary uses.
2. **Filter**: bots, internal traffic, test accounts, one market, one
   platform; applied in one query and not the other.
3. **Unit and dedup**: users vs sessions vs events, and whether repeats
   within the window count once or every time.
4. **Join**: a join that drops units with no activity, turning a rate's
   denominator into "active units" without anyone deciding that.
5. **Freshness**: one source lags the other; the numbers were never
   computed over the same days.

The result names the discrepancy mechanically ("A excludes bounced
sessions, B does not") and keeps the one definition that serves the
decision the metric exists for. The other query is updated or deleted, not
left as a second opinion.

## Writing the definition

A definition is precise enough when someone could rebuild the number from
the text alone and match it. It states:

- **The computation.** Numerator, denominator, window, dedup rule, filters.
  "Activation rate: users who completed at least one core action within 7
  days of signup / users who signed up, excluding internal and bot
  accounts, UTC days."
- **The unit of analysis.** What one observation is: user, session, order,
  day. This is also what experiments randomise on, so a mismatch here
  becomes a broken analysis later.
- **The source of truth.** One table or model, named. When a dashboard and
  the source disagree, the source is right by definition and the dashboard
  is a bug.
- **The direction.** Which way is better. Guardrails and alerts need it
  explicit.

## The proxy bridge

Most product metrics stand in for an outcome the product cannot observe (a
purchase in someone else's store, long-run retention, revenue attributed
weeks later). If this metric is a proxy:

- **Name the bridge in every result.** One sentence: this result is a
  change in X, here is what we currently believe X is worth in Y, and here
  is the assumption doing the work.
- **Validate the proxy on a schedule**, against something real: cohorts,
  panel data, whatever exists. Once a year, off-roadmap, non-negotiable.
- **Prefer metrics whose outcome you own.** Given two candidate framings of
  similar value, take the one that ends inside your own instrumentation.

## How it will be gamed

Before the metric judges anything, write down how a well-meaning team hits
the number without creating the value it stands for. Every metric has at
least one way; a metric whose gaming nobody can describe is a metric nobody
has thought about. The brief carries one or two sentences, plus the
guardrail metric that would catch it. Patterns and a worked statement:
[reference/gaming.md](reference/gaming.md).

## Events, exposure and breaks

An event is part of the definition. The brief names it, the moment it
fires, and who owns the alert on its volume. For an experiment or a
launch, the exposure event fires when a unit actually experiences the
surface, identically in both arms: the control fires it on seeing the
control surface. Logging who was eligible instead of who was exposed
dilutes every later effect toward zero, and nothing downstream flags it.
The two failures that ruin tests from below, an event that stops firing on
one platform and an exposure log that drifts, both show in volume within a
day when someone owns the alert.

A launch that changed what is measured (a consent banner, a renamed event,
a tag published in the window, a surface nobody instrumented) is a break.
The result records its date and size where every later read sees it, and
the numbers before and after are read as two series.

## The promotion gate

A metric is **trusted**, fit to be an experiment's primary, only when the
checklist in [reference/promotion.md](reference/promotion.md) passes:
definition closed, one source of truth, instrumentation validated end to
end, gaming statement, owner, stability known, sensitivity plausible. Until
then it is **provisional**: usable for exploration, barred from decisions
and from the prior store. Retired definitions become **deprecated**, kept so
old results stay interpretable.

## The provisional exit

Barring provisional metrics from decisions is the rule. A rule with no exit
gets ignored rather than followed, and an ignored rule leaves no record of
what it failed to stop. This exit is narrow, and it is logged. Work may
proceed on a provisional metric when all three hold:

- **A person signs off.** Named, not a team: whoever would own the metric
  once it is promoted.
- **The defect is bounded and cannot change the answer.** Name the defect,
  bound it, and show the conclusion holds at both ends of the bound. Two
  sources 8% apart on the level do not stop "which segment is largest";
  they do stop "did it decline". An unreconciled discrepancy is not a
  bounded defect: until the diff is traced to a filter or a broken join,
  nobody knows which end is which. If the question turns on the quantity
  the defect touches, the exit is closed and the floor work is the work.
- **Nothing is filed.** The result carries an expiry, not a belief: no
  prior record and no knowledge entry. It answers one decision and dies
  with it.

The exit opens toward description only, where a hypothesis is the hand-back
anyway. An experiment's primary metric is trusted or the experiment does not
run; `designing-experiments` has no equivalent hatch, and this one does not
reach it. An untrusted guardrail does not stop the experiment: it is a mark
on the result.

## The exit's backlog

Every use of the exit writes its reason where the metric's status lives:

- **`blocked`**: the promotion work cannot be done now. The
  instrumentation is missing, the source table does not exist, no owner
  exists to arbitrate the definition. The fix belongs to someone who is
  not in this conversation; the unmet checklist item and who owns closing
  it are written beside it.
- **`deferred`**: the promotion work could be done and has not been ranked
  high enough to do. Nobody is blocked; the metric has not been worth the
  week.

The split makes the provisional list a backlog instead of a leak. The
`blocked` lines are a dependency list to take to the team that owns the
fix. A `deferred` line that keeps carrying questions is the argument for
ranking its promotion, and one nobody uses is correctly ignored.

## Where the status lives

A metric registry is what a team may keep, not a requirement. When the
team keeps one, the floor brief's result is the metric's line, field by
field in [reference/registry-schema.md](reference/registry-schema.md), and
the trust check reads it. A team that defines its metrics in a semantic
layer reads each metric where it is defined, and reviews owner, direction
and the gaming guardrail there. Without a registry, `checking-results`
files the status the brief leaves, dated, in the knowledge base, and
routine reads run the light check in `routing-questions` step 2.

Either way an experiment's primary metric needs `trusted` status recorded
on a date, and the light check never stands in for it. That single rule is
what makes the floor hold: it turns every definition argument into a
one-time cost instead of a per-result one.

## Maintenance

The definition of success is maintained continuously, like calibrating a
scale you weigh things on every day, not set once in January:

- **Every ship changes the data.** A launched feature changes user mix and
  event volume; after a significant ship, check that the metric still
  means what it meant.
- **Version changes.** When a definition changes, it gets a new version,
  the change date goes on any chart spanning it, and numbers before and
  after are different series. Metric drift in the catalogue is how last
  year's numbers stop matching without anyone deciding anything.
- **Alert on the floor, not the ceiling.** Alert on event volume, not only
  on metric values.

## The floor brief

The template holds what it gathers and must show, down to the status it
leaves: trusted, provisional or deprecated.

**Comes back**: the parked question resumes at `routing-questions` step 3,
on a floor that holds, with what changed (the definition, the source, or
both), the corrected current value, and which past results, if any, are now
suspect.
