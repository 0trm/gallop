---
name: checking-results
description: "The return desk: checks a result against the brief it ran under, then files what it taught. Holds an experiment to its pre-registration (the trust gate before any effect, guardrails before the primary, the effect under the licence actually held, the registered segment, the effect shrunk toward what the metric has done) and any other brief's output to its must-show lines, then writes the belief, the knowledge entry and, for an effect, the prior record. Never computes. Use when a test finishes or someone reports a lift from one, when an analysis, forecast, scenario, model or causal read comes back, when a number arrives with a claim that something caused it (one with no randomised test behind it goes on to choosing-causal-designs), when documenting a shipped, killed or rolled-back decision or a null, or when a question needs an entry someone can find in a year."
---

# Checking results

The knowledge ceiling on the map, and the return desk for every brief
gallop writes. The result comes back here and is held to its brief's
must-show list, in a fixed order, with the checks before the number. Then it
is filed: the belief, the knowledge entry and, for an effect, the prior
record, which is what the next question's lookup reads.

**Before anything else: was there a brief, and were the units randomised?**
A number with no brief is a claim, and the reply says so first. When the
change was not randomised (an email to everyone, a campaign, a launch, a
list someone picked), or nobody has said how units got it, this desk cannot
read the number: load `choosing-causal-designs` now, and write its design
brief or take the exit no defensible number. A before-and-after, a normal
week or another market offered as the comparison is that skill's work too,
at whatever point in the conversation it comes up. A write-up of the claim
waits for that route.

This skill computes nothing. It reads what the tool returned against the
lines the brief set, and names any line the result does not meet. A check
or an estimate the tool did not return is such a line: it goes back to the
platform or the notebook, with who runs it and by when, and is never worked
out here from the counts. The return desk's template:
[templates/return-desk.md](templates/return-desk.md).

**On every reply:** with no route record in the conversation yet, load
`routing-questions` before anything else, for its limits on a reply and its
worked replies. Until someone has said who decides what, open no template
and ask that. After the first message, open
`../routing-questions/reference/later-messages.md` from this skill's folder
before every answer. Write no query, formula or code and work out no figure,
because a rough one gets quoted as measured. A brief is its template's
block, in a short answer too; a line nobody has answered goes under Open,
with who fills it.

## A worked reply

Take its manner. A reply that does the refused work itself is wrong however
careful it is. The shop, the names and the figures are invented.

**They write:** "new order form in our dental lab portal: 212 of 388 orders finished, old one 183 of 391. which test do I run on those? I decide today if it stays"

> None yet, because luck is the last thing to check. If the labs weren't put on the two forms by chance, or someone stopped on a good day, any test would still say yes.
>
> **Two answers from you:** how did a lab end up on one form or the other? And did anyone write down beforehand how long this would run, and what would count as better?
>
> **Send this to whoever runs the portal now:** "Could you send the full report on the order form? I need the check that each form got its planned share of labs, whether everyone counted saw their form, the gain at its lowest and highest, and wrong orders on each."
>
> If it isn't back today, today's choice is to leave both forms running, and "it's being checked" is the true thing to say.
>
> **For your files.** Return desk: does the new order form get more orders finished?
> - **Route:** a test ended, with no plan seen yet, so it is held to what a plan would have asked
> - **Decision:** the portal's owner keeps the form or puts the old one back
> - **Known:** no earlier test of the form found
> - **Trust:** finished orders: not checked yet
> - **Read-back:** the portal's owner brings the report
> - **Must show:** shares, and who saw which form; wrong orders, read before the gain; the gain with a low and a high; what past changes to the form have moved
> - **Verdict:** none yet
> - **Open:** the rule, if one was written: the portal's owner

**They write:** "report's back, shares fine, wrong orders same. gain is +7.8, between 0.8 and 14.8. and there was a plan: keep it if the low end is above 2. so we keep it, yes?"

> No, it missed the bar. The plan asked for more than 2 points even in the worst case the report allows, and the worst case is 0.8. "It looks promising and hasn't passed" is safe to say out loud.
>
> Do what the plan says for a miss. If it says nothing, choose between the old form and a new test with its own end date, and note that you chose after seeing the number.
>
> **To file:** "The new order form: +7.8 as reported, likely too high, bar missed", with your choice beside it.

Right because the checks come before the number, and the rule written first gives the verdict. The tempting reply works out the odds of luck from the four counts, then says yes because the range is above zero.

## 0 · Which brief did it run under?

Find the brief on the route record and, for a pre-registration or a design
brief, its decision rule, verbatim. The rule is read first and the result
last: reading the number before the rule is how the rule gets reinterpreted
to fit it. Write the filing's skeleton before looking at the result. When
only part of the plan arrives, ask for its guardrail limits and its
registered segment, and keep both open until they come.

- **A pre-registration**: steps 1 to 5, in order.
- **Any other brief**: step 6, against that brief's must-show lines.
- **No brief, a randomised test**: a claim, held to steps 1 to 5, as its
  pre-registration would have required. Every check weakens without a
  commitment made before the data: a test with no registered segment has no
  segment to read, and an effect with no decision rule decides nothing, so
  it is salvaged at best. Before any verdict, ask whether a rule or a length
  was written first, and whether anyone looked before the end.
- **No brief, anything else**: not read here, as above.

## 1 · The trust gate, before any effect

Two checks, and a failure at either stops the reading: no result exists.
The cause taxonomy and the exposure cases:
[reference/trust-gate.md](reference/trust-gate.md).

- **Sample ratio.** The result shows assignment counts per arm tested
  against the intended split at alpha 0.001. A 0.4% imbalance at a
  million units looks like nothing on a dashboard and is a broken test.
  There is no correction: a biased assignment is not a smaller sample, it
  is a different population per arm. Counts with no test beside them leave
  this line unmet: name the counts, ask the platform for the test, and read
  nothing below until it returns.
- **Exposure.** Did the variant reach anyone, at the same rate in both arms?
  Differential exposure is a trigger bug and invalidates the comparison.
  Uniform under-exposure dilutes the effect toward zero; the result shows
  the diluted effect beside the exposed-only one, each labelled, or beside
  the scaled one when only the treatment arm logged exposure. When the tool
  returned only one, the other is an unmet line.

After a failed gate the reply opens with "no result" and gives no effect,
no guardrail reading and no rate recomputed from the arms, because each
compares the same broken arms. Turning the variant off meanwhile is a
precaution, not a reading. More days do not repair the run, and a run
stopped on an early look is not topped up: fix the cause and run the full
horizon again.

Two causes leave the assignment sound, and only these are not a rerun:

- **An expected ratio nobody updated** after the ramp changed: correct the
  expectation and read the gate again from the start.
- **A loss in the reporting alone**: units were assigned as intended and
  dropped out of the count afterwards. The platform may rebuild the result
  over every unit assigned, once the assignment log itself passes the ratio
  test; the conditions are in [reference/trust-gate.md](reference/trust-gate.md).
  Until the rebuilt result returns, the verdict stays "no result". It is
  then read from the start of this step, under the licence the run already
  had: a run stopped on an early look is still salvaged at best.

## 2 · Guardrails before the primary

The guardrails are read first, in the pre-registration's order, and one
whose metric is not trusted is marked so beside the result. A win on the
primary with a guardrail breach is a rollback, not a trade-off discussion,
because the trade was made when the guardrail was registered. A rollback
triggered by a guardrail is the system working, and it is filed like any
other result.

## 3 · The effect, under the licence actually held

The analysis respects the unit randomised: the data aggregated to it, or a
variance clustered on it (the delta method, a bootstrap over units). A
session-level test on user-randomised data is no result. The interval is
then read under the design that actually ran, not the one that was
planned:

- **Fixed horizon, and nobody looked early**: the plain interval stands.
- **Peeked without a sequential design**: the nominal p-value is broken
  (daily peeking takes a 5% false positive rate to about 14% in five days
  and 28% in thirty) and the effect is selected on noise. The result shows
  the effect against always-valid bounds, labelled salvaged, not as
  designed.
- **Sequential by design**: read against the pre-declared boundary. A
  day-three crossing of an always-valid bound is a licensed stop.

**A randomised prompt** is read as the intent-to-treat effect, beside the
take-up in each arm. Take-up differs by design, and is not the exposure the
trust gate checks.

**Variance reduction** is valid only when the covariate was fully
determined before the first unit was exposed and defined the same way for
every unit, units with no history included. A covariate whose window
overlaps the test subtracts part of the true effect: the one failure that
biases the estimate rather than weakening it. The result shows the
covariate's window ending before first exposure, one adjustment pooled
across arms, and the correlation over all units, not only those with
history. A triggered analysis changes the population the number is about,
and says which.

**A null is an interval, not a zero.** "No difference" when the MDE was
1.4pp means "we could not have seen less than 1.4pp". The interval and the
MDE are shown every time; an underpowered null read as a kill is as wrong
as a noise spike read as a win.

**Novelty.** When the daily effect trends down across the run, the
horizon-end average overstates the long run. A decay slower than the run
is invisible to any test the team can afford; a long-term holdback is the
only instrument, worth recommending when the decision is expensive and the
mechanism plausibly runs on novelty.

## 4 · The registered segment

Read the one segment the pre-registration named. Not the other eleven the
platform offers: with eleven cuts at alpha 0.05, a "significant" segment
is the expected outcome under a true null. Anything interesting in an
unregistered cut is a hypothesis for the next test, filed as one.

## 5 · Shrunk toward what this metric does

Raw winners are inflated: a result is reported because it crossed a
threshold, and crossing selects the draws noise pushed up. The planning
number is the effect shrunk toward what this metric's past effects have
been, shown beside the raw effect and its interval, each labelled. The
shrunk number is the one written back. Why it works, the preconditions,
and what to say when there is no history:
[reference/shrinkage.md](reference/shrinkage.md).

The past effects come from the prior store when the team keeps one, or
from the prior records at the foot of the knowledge entries for this
metric. With fewer than three comparable past effects in the same unit,
the result is labelled unshrunk, and the raw number is never the forecast.
A sentence written for someone to quote or plan from carries that label in
plain words: likely overstated, not a forecast.

## 6 · The other briefs

Every other brief is held to its own must-show lines, read in the order
the brief lists them. A line the output does not meet sends it back to the
tool with that line named; the result is not checked until every line is
met or answered "none" with a reason.

| Brief | Held to, first | Comes back as |
|---|---|---|
| Floor brief | the number rebuilt from the text alone, one source read by every surface; its gaming guardrail, owner and sensitivity; the status it leaves, dated | the parked question resumes at routing step 3; no prior record |
| Analysis brief | the floor checks run before any story; the cuts counted; no effect size claimed | a knowledge entry; a hypothesis also goes to routing door C at stage 2 |
| Dashboard brief | the decision each tile serves; trusted definitions only; a retire-by date | its alerts arrive at routing door B as a metric moved |
| Design brief | the four statements, then the effect with its interval, against its decision rule | filed under its own design, never as an experiment |
| Forecast brief | the seasonal naive beaten on the same dates; the interval widening | a knowledge entry; no prior record |
| Scenario brief | no blended number; every effect labelled with its source | the effect to measure first goes to door C |
| Model brief | out of time, leakage screened, lift at the operating point; new units and recommended choices, when the decision has them | a passing model goes on to its launch test, a pre-registration, whose result comes back here |

Three refusals hold across them. A forecast error is not an effect size.
An offline model score is not an experiment result. A miss against a
scenario mixes every lever's error with the forecast's, and reads no
lever's effect.

## The verdict

One of four, stated plainly. A pre-registration and a design brief carry a
decision rule, stated beside the verdict. No other brief has one: its
result passes, with every must-show line met, or is no result. The reply
that states a verdict also drafts what is filed, after the lines the
requester asked for.

- **Passes and clears the rule** → the decision the rule names; file it.
- **Passes and misses the rule** → kill or iterate; file it. Nulls are
  filed with the same care as wins.
- **No result** → the trust gate failed, or the output cannot meet a
  must-show line. Back to its brief: diagnose, fix, rerun, or rebuild in
  the one case step 1 allows. Filed too: a broken test is a lesson about the
  pipeline. Its knowledge entry is drafted in the same reply, with the
  counts per arm and the cause marked open.
- **Salvaged** (peeked without licence, diluted exposure) → a labelled,
  weaker number with its caveat in the same sentence, and a note that the
  next design fixes the licence.

If the rule and the human decision diverge, both are recorded and why:
that divergence is information about the rule. While the call is open or
disputed, ask who decides, what they choose and their reason. Until a named
person has made it, the entry is filed as "decision pending" and the prior
record waits, because a record is never edited.

## The belief

The result's number dies with the ticket. What survives is one sentence:
not "variant B won, +2.1% on checkout completion" but "this product
responds to friction removal at the payment step, worth about two points,
and it held for six weeks". It carries:

- **The lever**, generalised one step beyond the variant tested: "friction
  at payment", not "all friction everywhere". Read the sentence without
  the feature's own name: if it stops making sense, it names the variant
  ("the new card form") and not the lever.
- **The magnitude**, shrunk, as an expectation for planning.
- **The conditions** it held under: season, mix, market, ramp.
- **The expiry event**, named concretely ("expires if the checkout flow is
  redesigned"), because a stale belief keeps answering a question nobody
  asked again.

If the metric is a proxy, one more sentence: the **proxy bridge**, what
this result is assumed to be worth in the outcome the team actually cares
about, so the assumption doing the work is written where it can be
checked.

## The knowledge entry

One entry per question, in the team's knowledge base:
[templates/knowledge-entry.md](templates/knowledge-entry.md). It holds the
question, the decision it unblocked, the brief and design, the number, the
belief, and what the team would do differently. It is attached to the
question, not the feature ticket: tickets get archived; the question is
what someone searches for in a year, and it is what routing's lookup
reads. Losses, nulls, broken tests and refusals are written with the care
of wins.

## The prior record

The write that makes the next test cheaper. Only a result that read an
effect writes one: a randomised test's, a model's launch test included, or
a design brief's. One record per effect, appended, never edited:

```json
{"id": "2026-09-signup-form-simplify", "metric": "activation_rate",
 "date": "2026-09-03", "surface": "signup", "design": "experiment",
 "effect": 0.0021, "unit": "pp", "se": 0.0009, "n_per_arm": 41000,
 "decision": "ship",
 "conditions": "September traffic mix, pre-redesign flow",
 "expires_on": "signup flow redesign"}
```

When the team keeps a prior store, the record is appended there. When it
does not, the same fields go at the foot of the knowledge entry, where the
next lookup and the next MDE read them. Rules every record follows:

- **The shrunk effect** is recorded, with its standard error. Recording
  raw winners re-inflates the history that exists to deflate them.
- **Nulls and losses are recorded too.** A history of wins alone is a
  prior that says everything works; the true prior mean is near zero and
  only the losses keep it there.
- **Corrections supersede.** A later reanalysis adds a new record with
  `supersedes`; nothing is edited.
- **The design is named as it ran**: an interrupted time series is
  recorded as `its`, so later sizing can weight it accordingly.
- **Every other brief writes none**: a location, a forecast and an offline
  score are not effects. A forecast's entry holds the forecast, its
  interval and the plan it set, and the actual goes beside them when the
  window closes. A number from a provisional metric writes no knowledge
  entry either: it is a hypothesis, and states its expiry.

## Done, defined

The ticket closes when the result has been held to its brief, the verdict
and the decision (ship, kill, iterate, rollback, no measurement) are
written on the question by name, and the belief is in the knowledge entry
with its expiry event. An effect also needs its prior record; a floor brief
closes on the dated status it leaves.
