---
name: choosing-causal-designs
description: "Writes the design brief for a team's causal inference notebook when assignment already happened, or will happen without randomisation: the change, its date and how units got it, the comparison candidates, the design picked from how assignment happened (interrupted time series, difference-in-differences, synthetic control, matching, instrumental variables, or the exit that says there is no comparison group), the other shocks in the window, and what the result must show: the counterfactual, the identifying assumption in the requester's words, the falsification checks run and passed, what would change the answer, and the effect with its interval. Use when measuring the impact of something already rolled out (a launch, a migration, a pricing change, a campaign that reached everyone at once), when a lift is claimed after a launch with no test, or when a launch will ship to everyone with no flag. Load it mid-conversation too, once a market, a group or a period comes up to compare with."
---

# Choosing causal designs

Assignment already happened, or will happen without a coin flip; the
design's job is to reconstruct the comparison randomisation would have
provided. Pick by **how assignment happened**, not by which method is
fashionable. The output is the **design brief** for the team's causal
inference notebook: [templates/design-brief.md](templates/design-brief.md).
The notebook estimates; this skill picks the comparison and writes what
the estimate must show, because here the assumptions do the work the coin
flip would have done.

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

Rows pasted into the conversation go to the notebook, with who runs the
estimate and by when.

First, one check worth thirty seconds: is randomisation really
unavailable? If the change has not fully shipped, a holdout or a staggered
rollout is still possible and strictly better: that is a pre-registration
(`designing-experiments`). This skill is for the past tense, and for a
launch that ships to everyone at once with a holdout declined, whose
design brief is written before it ships so the comparison is chosen before
anyone sees a result.

## Three questions before the table

Ask all three before naming a comparison, however short the deadline:

- **How did units get the change?** A list someone picked, the most active
  accounts, the ones that asked for it: each is selection, and the brief
  names what the picked units would have done anyway. Units picked at a
  peak drift back without any change. Ask too who did not get it, or will
  not, and whether anything recorded who did.
- **What else ran in the window, and where?** A campaign, a price, a
  release or a season that hit one side only moves the comparison as much
  as the change does. Each answer goes on the brief's other-shocks line; a
  shock nobody was asked about is not "none".
- **Did the outcome's tracking change or break in the window?** The
  requester often knows, and handing the check to the analyst does not
  replace asking. A yes is a floor brief (`defining-metrics`) beside this
  one, and the window is fixed round the break.

A design or a control the requester names is listed as theirs, not chosen.
Until they are answered, the design brief is still what the reply writes,
and it says why: the change is already out and nobody was picked at random,
so splitting users now cannot show what it did, and the comparison has to be
built from what was recorded. The comparison, the design and the rule go in
the Open line with what each waits for, not as a menu of methods.

Units of different size are compared on a rate or a relative change, never
on raw counts.

## The selection table

Work down; take the first row whose conditions hold.

| Assignment looked like | Design | Needs |
|---|---|---|
| One unit (or everyone), one sharp product switch on a known date, no untreated twin | **ITS** – [reference/its.md](reference/its.md) | A long, stable pre-period; no simultaneous shock; a discrete switch, not a diffuse push |
| Some units got it, some did not, both observed before and after | **DiD** – [reference/did.md](reference/did.md) | Parallel pre-trends |
| One treated unit, many untreated candidates to blend | **Synthetic control** – [reference/synthetic-control.md](reference/synthetic-control.md) | A donor pool the treatment did not touch |
| Individuals selected themselves in, on things you can observe | **Matching** – [reference/matching-iv.md](reference/matching-iv.md) | Selection on observables (a strong claim; say it) |
| Something nudged uptake without touching the outcome directly | **IV** – [reference/matching-iv.md](reference/matching-iv.md) | A real instrument (rare; most candidates fail) |
| None of the above | **No comparison group** – [reference/no-comparison-group.md](reference/no-comparison-group.md) | Saying so |

The last row is the exit no defensible number, and a first-class exit, not
a failure. Saying "there is no defensible number here" out loud beats
shipping a number that dissolves under the first follow-up question, and
the reference file says what to offer instead.

One row needs guarding against a tempting misread: a **campaign or
marketing push that ran everywhere at once is not an ITS candidate**, even
though "everyone, one date" appears to match. ITS needs a discrete switch
in the product itself; a media flight is a diffuse, ramping shock whose
effect shape is unknown, it usually arrives with seasonality and other
pushes, and the pre-trend projection cannot separate any of that. That
case takes the last row: bounds at most, a referral to whoever owns mix
modelling or panel data, and a holdout designed into the next flight.

The second row has its own misread: **two units, one treated, is still
DiD.** An Android switch with iOS untouched has a comparison group, and the
twin is the counterfactual, not a falsification check bolted onto an ITS.
With two clusters the standard errors are weak and the result says so in
words; that is a reason to state the inference plainly, never a reason to
drop to a design that throws away the only comparison there is.

## What every design brief must show

1. **The counterfactual, in one sentence.** What would have happened
   without the change, and which data stands in for it. If the sentence
   cannot be written, the design is not chosen yet.
2. **The identifying assumption, in the requester's language.** "Madrid
   would have moved like Barcelona" (DiD), "the trend would have
   continued" (ITS), "adopters and matched non-adopters differ only on
   what we matched" (matching). This is the sentence the result hangs on.
3. **The falsification checks run and passed.** Pre-trends for DiD,
   placebo dates for ITS, placebo units for synthetic control, balance for
   matching; each design's full list is in its reference file. A design
   whose checks were not run is an assertion, not an estimate.
4. **What would change the answer.** The known threat the design cannot
   exclude: the simultaneous marketing push, the seasonality no control
   captures, the unobservable that matching cannot see.

Then the effect, with its interval.

## Discipline shared across all five

- **Pick the design before the estimate exists**, from the assignment
  story alone. The design brief is that commitment. Running three designs
  and reporting the one with the nicest number is the observational
  version of peeking.
- **Effects here deserve wider error bars than their standard errors
  say.** Standard errors price sampling noise, not assumption risk. The
  result says which of the two dominates.
- **Modelling is the machinery, not the design.** DiD is a regression;
  synthetic control is a weighted counterfactual model. The design decides
  what comparison is valid; the model computes it. Adding controls to a
  regression is not, by itself, a design.
- **Filed under its own design.** The result comes back through routing
  door B, and `checking-results` records it with its design named (`its`,
  `did`, `synthetic_control`, `matching`, `iv`), never as an experiment.
  Observational effects mixing into the experimental prior is exactly what
  the field exists to prevent.
- **The calibration habit.** When a causal-design estimate later gets
  tested properly (a holdout on the next iteration), compare the two. A
  team that never checks its observational calls against experimental ones
  never learns which of its designs to trust.

## The design brief

**Gathers**: the change, its date and how units got it; the comparison
candidates (untreated units, a twin, a donor pool, a long pre-period); the
design from the selection table; other shocks in the window; the decision
rule, the interval that keeps the change and the one that reverts it, fixed
before any estimate, with an action for every result in between and a
number for every condition in it (how flat a pre-trend, how far a
guardrail may move); for a planned launch with no flag, the comparison
chosen before it ships.

**Must show**: the four statements above, plus the effect with its
interval.

A rule that releases money or a rollout once the read is *reported* is no
rule: it pays out on any answer, and so is one that releases them after a
failed check. An unclear read says what happens next, who does it and by
when; with nothing seen broken it is not a reason to undo the change. Before the read exists, what the requester
can say is what changed, on what date, and that the effect is not known
yet; a first number is not given to quote until the checks have run.

**Comes back**: through routing door B, recorded under its own design,
never as an experiment.
