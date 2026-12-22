---
name: designing-experiments
description: "Writes the pre-registration for a team's experimentation platform around the four choices that cannot be repaired after launch: the randomisation unit and whether units interfere, the minimum detectable effect set against past effects rather than a wish, exposure logging rather than eligibility logging, and a decision rule written before traffic starts. Its must-show list is what the result is held to: sample ratio and exposure pass, guardrails read before the primary, the effect under the licence actually held, the registered segment only, the effect shrunk toward this metric's history. Use when planning, powering, or pre-registering an experiment or a holdout, when deciding whether a question is testable at the available traffic, when a model or a targeting rule needs a launch test, or when a feature is about to ship without a flag. Load it mid-conversation too, once a split, a holdout or a start in a few markets comes up."
---

# Designing experiments

Four choices, none of which a bigger sample can fix afterwards. The output
is the **pre-registration**, attached to the ticket before the flag
exists: [templates/pre-registration.md](templates/pre-registration.md). It
is written for the team's experimentation platform, which assigns, logs and
computes; this skill computes nothing. No pre-registration, no flag.

**Before every reply, the first one and each one after it:**

1. No route record in the conversation yet: load `routing-questions`. Until
   someone has said who decides what, open no template and ask that.
2. The last message brings what another skill owns: load that skill now. A
   second figure or a broken event is `defining-metrics`; something to
   compare an unrandomised change with is `choosing-causal-designs`; a
   split, a holdout or a test length is `designing-experiments`.
3. Open the brief's template and put its block in every reply that proposes
   or changes the work, a short answer or a message to paste included: the
   five header lines (Route, Decision, Known, Trust, Read-back), the
   decision rule when it has one, and what the result must show. The other
   lines nobody has answered go together in one last line, "Open", each with
   who fills it. One brief is written out; a brief that waits on it gets one
   line saying what it waits for.
4. At an exit there is no brief: name the exit, the reason, and what would
   reopen it. No defensible number also gets its knowledge entry, drafted.
5. Write no query, even when asked for one or told it takes five minutes:
   say in words what to count, who runs it and by when. Work out no lift,
   test, sample size, duration, payback or forecast, and add up no gap, not
   even a rough one. A word that
   hides a cut-off (slow, active, dormant) takes the team's definition or
   goes in the Open line.
6. Two parts: first the answer, the next step and whatever the requester
   must agree, in their words, with no gallop label or method term (the low
   end of an interval is "even the worst case the report allows"); then the
   brief, under a line saying who it is for.
7. Every rule covers better, worse, in between or unclear, and a guardrail
   past its limit, each with what happens next. A cut-off nobody has set
   names who sets it before anyone looks. A guardrail once named stays in
   every later version until the decider drops it.
8. A split, a holdout or a region left out that the reply only mentions is
   called not designed yet, with what it still needs: who is split, the
   number that decides, what must not get worse, the rule, and who works out
   the length.
9. A second push gets the first answer: still no query, no rough figure, no
   two things in one number, and no brief or working notes after an exit.

Until every line of the pre-registration is filled, the reply calls the
test "not designed yet". An engineering spec is written from it, never
instead of it.

Three preconditions, each with its own exit:

- **The primary metric is trusted**, on a date: the registry's line when
  the team keeps one, otherwise a floor brief's filed result. The light
  check never stands in for it. Without it, the floor brief comes first.
  The metric and the window the requester named are the ones designed for:
  when a design cannot read them, change the design or put the conflict to
  the requester, never swap in a nearer or shorter metric unasked, and
  never turn a rate into a count to suit the unit.
- **The hypothesis has a mechanism**: if we change X, metric Y moves
  because Z. No mechanism, no test: the exit send back. The mechanism is the
  requester's to give, and the reply never writes one for them.
- **Exposure can be logged.** No exposure log, no effect: the floor brief
  logs exposure first.

## Choice 1 · The randomisation unit, and interference

Pick the unit the treatment actually touches, then check whether treating
one unit changes another unit's experience. The full decision guides are
[reference/randomisation-unit.md](reference/randomisation-unit.md) and
[reference/interference.md](reference/interference.md); the short form:

- Default to the **user** (stable ID, consistent across sessions and
  devices). Randomising sessions or pageviews when the metric is per-user
  breaks the analysis before it starts.
- If units share supply, a feed, a market, an inventory, or each other's
  attention, the control group gets treated through the back door and the
  effect reads larger than it is. That is **switchback or cluster
  randomisation, decided now or never**. No sample size fixes interference,
  and no correction factor does. Ask what the platform can assign, and
  check that the primary and the guardrails can be read by arm under that
  design before the decision date. When they cannot, the reply says the
  test cannot support the decision by then and offers a later date or a
  decision without it. A user split is not the fallback for a named
  shared resource, and a small or cosmetic change does not lift this: a win
  on a user split cannot tell a gain from a transfer between users.
- One live test per surface, in its own layer. Splitting the same scarce
  audience across concurrent tests buys the same answers with wider
  intervals plus an interaction risk nobody will notice.

## Choice 2 · The MDE, against past effects

The minimum detectable effect is a fact about traffic and history, not an
ambition. The pre-registration states it before anyone commits to the
test, beside what this metric has actually moved by across past tests:
the prior store when the team keeps one, the prior records in the
knowledge base otherwise, or "unanchored" when there are none, said in
that word. The verdict is fundable, or the exit too small to test, by the
one rule `routing-questions` holds for it.

The MDE and the duration are the platform's figures for this unit and this
split, clustering included. Ask first for what it needs and the requester
may know: eligible units per week, the base rate, the take-up when only
some will act, and any figure the platform already reports. The reply
states no MDE, duration, split or volume built on an assumed rate, spread
or correlation, and gives no table of them. The line stays open, with who
runs the power calculation, and so does the verdict. The days left before
the decision are a limit on the test, not its length.

Honest priors are humbling: most experiments move nothing, so the prior
mean is roughly zero and typical true effects are a fraction of what gets
proposed. If the MDE at your traffic is a 16% relative lift, a copy tweak
is not a hypothesis, it is a hope. The design responses, in order of
value:

1. **Test a bigger swing.** Propose changes large enough to plausibly
   clear the MDE. Saying which those are, before design work starts, is
   the job.
2. **Spend effort on variance, not on more traffic.** A pre-period
   covariate, a primary metric with a higher base rate, denominators you
   control, targeting the segment where the effect should be largest.
3. **Move the primary metric closer to the change.** Offered to the
   requester, not written in: the nearer metric needs `trusted` status of
   its own and their yes. It is powered; keep the deeper one as a
   directional guardrail and say in the pre-registration that it is
   underpowered.
4. **Decide without a test, and write that down.** The most valuable
   sentence in the quarter: this question is not answerable at our traffic
   in under four months, so make the change bigger, pick a nearer metric,
   or decide it untested and record that we did.

Plan **CUPED** now, not at read time. A pre-period covariate cuts the
standard error by the square root of one minus its squared correlation
with the outcome, so the covariate is named in the pre-registration and
fully determined before the first unit is exposed. A covariate chosen
after launch may overlap the test, and then it subtracts part of the true
effect.

The duration is the run that reaches the MDE at the traffic the surface
has. A test needing seven weeks will contain a holiday or a season;
randomisation handles it, interpretation does not. An effect measured
across Christmas is an effect measured across Christmas, so the calendar
events in the window are named before launch.

## Choice 3 · Log exposure, not eligibility

The most common bug in the chain and the one that survives longest. If the
log records who was *bucketed* rather than who actually *saw* the variant,
the estimate is diluted toward zero and nothing downstream flags it,
because the test looks exactly like a test that ran.

- Define the exposure event now: the moment a unit actually experiences
  the treatment surface, fired identically in both arms (control fires it
  on seeing the control surface).
- Give the data engineers a specification, not a request: event name,
  parameters, when it fires, and the comparison the result will make. "We
  will add tracking later" means the first weeks of data do not exist and
  a six-week test now needs eight.
- Name who owns the alert on event volume. The two failures that ruin
  tests from below are a sample ratio mismatch and an event that stops
  firing on one platform; both are visible in volume within a day if
  anyone is looking.

## Choice 4 · The decision rule, before launch

Written on the ticket before traffic starts, in the form: *if the interval
excludes X, we ship; otherwise we do not.* X is a number the decider
confirmed: ask them first, in product words, how much better or worse it
has to get for them to choose each way, and offer a break-even against the
cost only when they cannot say. That form is for the platform. The decider reads the same rule
first, with no method word in it and the number filled in: "keep it if the
report's low estimate is still above 2 points; otherwise take it out", with
who or what produces that report. A message the decider will paste or
approve carries only that sentence. Plus:

- **Guardrails attached up front**: crashes, latency, refunds,
  unsubscribes, and the gaming guardrail from the metric's definition. A
  guardrail breach means rollback, and a rollback is the system working.
  Each one is listed or answered "none" with a reason, and at least one can
  be read by the decision date.
- **Peeking policy decided now.** If anyone will look before the horizon
  (they will; the platform shows everyone a curve), the test is sequential
  from the start: always-valid bounds for continuous monitoring, or
  O'Brien-Fleming bounds for a fixed look schedule. Deciding this after
  looking is not available.
- **One pre-registered segment**, chosen from the mechanism, not eleven
  chosen from the result.

## What the result must show

The pre-registration's must-show list is the check `checking-results` runs
when the result comes back, in this order:

1. Sample ratio and exposure pass: the trust gate, before any effect.
2. Guardrails, read before the primary.
3. The effect under the licence actually held (one read at a fixed
   horizon, or the sequential boundary declared here), analysed at the
   randomisation unit or with a variance clustered on it (the delta
   method, a bootstrap over units).
4. The registered segment only.
5. The effect shrunk toward this metric's past effects, beside the raw one.

Written before the result exists, the list makes the result a comparison
against commitments rather than a negotiation with hindsight.

## Tests that other briefs send here

- **A model's launch test** (`building-models`): the model as the
  treatment, the current rule as the control, never no rule at all,
  randomised at the unit the decision acts on, the metric the model exists
  to move as the primary, and a permanent holdout when the decision runs
  continuously.
- **Rows for an uplift model**: the offer randomised across the eligible
  population, exposure logged, run until the outcome matures.
- **The trap case** (`routing-questions` step 5): randomise the prompt,
  not the outcome. The prompt moves only take-up, so the MDE is read
  against the intent-to-treat effect: the extra take-up the prompt causes
  times a plausible effect per adopter, from past effects, never from the
  gap between adopters and the rest. The result shows take-up by arm and,
  when the decision needs it, the effect per complier, an instrumental
  variable reading (`choosing-causal-designs`).
- **A planned launch to everyone at once**, or an even split the requester
  turns down: before it ships, offer a holdout slice, a staggered rollout,
  or a randomised prompt. Only when all three are declined or impossible is
  the design brief (`choosing-causal-designs`) written now instead, in the
  same reply that accepts the launch.

## The design review, thirty seconds

Before the flag flips, the pre-registration states: unit and interference
call; MDE, its source, and duration; exposure event and who owns its
alerting; decision rule, guardrails, peeking policy, segment. If any line
is blank, the test is not designed yet. If all are filled, file it on the
ticket. The result comes back through routing door B as a result, and
`checking-results` holds it to exactly this plan.
