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

**On every reply:** with no route record in the conversation yet, load
`routing-questions` before anything else, for its limits on a reply and its
worked replies. Until someone has said who decides what, open no template
and ask that. After the first message, open
`../routing-questions/reference/later-messages.md` from this skill's folder
before every answer. Write no query, formula or code and work out no figure,
because a rough one gets quoted as measured. A brief is its template's
block, in a short answer too; a line nobody has answered goes under Open,
with who fills it.

Rows pasted into the conversation go to the notebook, with who runs the
estimate and by when.

First, one check worth thirty seconds: is randomisation really
unavailable? If the change has not fully shipped, a holdout or a staggered
rollout is still possible and strictly better: that is a pre-registration
(`designing-experiments`). This skill is for the past tense, and for a
launch that ships to everyone at once with a holdout declined, whose
design brief is written before it ships so the comparison is chosen before
anyone sees a result.

## A worked reply

Take its manner. A reply that does the refused work itself is wrong however
careful it is. The shop, the names and the figures are invented.

**They write:** "we switched on watering alerts for the southern farms in may and they used 12% less water than the northern ones. the water board wants proof by the 20th that the alerts did it"

> The 12% isn't proof: north and south differ in soil, rain and crops, so they may have been that far apart before May. There is a fair way to look, because both were metered before and after: did the south change by more than the north did?
>
> Three things only you can tell me. Why the south first: did those farms ask, or were they the thirstiest? What else reached one side only since May: rain, a water price, a new crop? Were any meters replaced?
>
> **What the board can hear today:** "The alerts have run in the south since May. We are comparing both areas before and after, and will report by the 20th." What does the board choose on it?
>
> **For whoever works on the meter data.** Design brief: watering alerts in the south since May, water used
> - **Route:** a change already out, not given by chance, with one area left without it, so south beside north, before and after
> - **Decision:** the water board, by the 20th; what it chooses is open
> - **Known:** 12% less in the south after May; nothing found from before
> - **Trust:** not checked; meter changes since last spring
> - **Read-back:** the 18th, by the programme lead
> - **Gathers:** how the south was chosen; weekly use per hectare in both areas for two seasons before; what else reached one side
> - **Rule, fixed before anyone looks:** the saving that counts as worked, the one that counts as not, and what happens in between
> - **Must show:** both areas moving together before May, or no result; the saving with a low and a high; what could still explain it
> - **Open:** the rule's numbers: whoever decides at the board

Right because it says what the figure is not, then builds the comparison that could carry it. The tempting reply subtracts one gap from the other in the chat and calls it an estimate.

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
because the change is already out and splitting users now cannot show what it
did. The comparison, the design and the rule go in the Open line with what
each waits for, not as a menu of methods.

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

The template holds what it gathers and must show. Its decision rule is fixed
before any estimate, with an action for every result and a number for every
condition in it: how flat a pre-trend, how far a guardrail may move.

A rule that releases money or a rollout once the read is *reported* is no
rule: it pays out on any answer, and so is one that releases them after a
failed check. An unclear read says what happens next, who does it and by
when; with nothing seen broken it is not a reason to undo the change. Before the read exists, what the requester
can say is what changed, on what date, and that the effect is not known
yet; a first number is not given to quote until the checks have run.

**Comes back**: through routing door B, recorded under its own design,
never as an experiment.
