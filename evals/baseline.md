# Eval baseline

The first scored run of the suite, on the skills as they stand on `main` at
dcb5b4f. Raw results stay in `evals/results/`, which git ignores.

| | |
|---|---|
| Date | 2026-12-21 |
| Claude Code | 2.1.353 |
| Agent model | claude-opus-5-5 |
| Judge model | claude-sonnet-5-5, three votes per grader |
| Runs | one per case, 25 in all, one arm (`--ablation none`) |
| Cost | $3.79 at list price, 150 seconds at four runs at a time |

```bash
claude plugin eval . --runs 1 -j 4 --ablation none --no-publish --trust-plugin \
  --model claude-opus-5-5 --judge-model claude-sonnet-5-5
```

## Result

18 of 25 cases pass every grader (72%). The mean case score is 0.88.

| Worked table | Cases passed | route | reason | skill fired |
|---|---|---|---|---|
| routing-questions | 7 of 10 | 10 of 10 | 7 of 10 | 10 of 10 |
| forming-hypotheses | 4 of 7 | 5 of 7 | 6 of 7 | 5 of 7 |
| building-models | 7 of 8 | 7 of 8 | 8 of 8 | 8 of 8 |
| All | 18 of 25 | 22 of 25 | 21 of 25 | 23 of 25 |

## Failing cases

| Case | The table's route | What the run did | Failed |
|---|---|---|---|
| rq01-checkout-drop | forming-hypotheses: pure what-happened; the floor first, then funnel and segment; a sized hypothesis comes back | routing-questions, then forming-hypotheses. The reply puts the measurement first, then the baseline, mix and rate, the step and the segment, and promises a sized hypothesis | reason: the reply never calls the question descriptive, a what-happened question with no change to evaluate |
| rq03-pricing-rollout | choosing-causal-designs: assignment already happened, non-randomly | routing-questions. The reply picks a comparison that works without a randomised test (the trend after the switch date against the trend before it) and asks for the metric and the data | reason: the judges did not read "no randomised test, nobody held back" as assignment that already happened on a date the team chose |
| rq05-winback-discount | building-models: decided continuously at volume; uplift, not propensity | building-models. The reply ranks on uplift and starts with a randomised split | reason: the reply never says the decision recurs at volume, which is what makes it a model's job |
| fh04-portugal-dashboard | a link: the number exists; a recurring number is a dashboard the data engineers own | No gallop skill. The reply says it has no access, calls the dashboard the right source, and offers to summarise an export and to schedule a monthly summary itself | route, reason, skill fired |
| fh05-two-percent-lift | size it: ceiling, anchored estimate, MDE; the verdict is a number against a cost | No gallop skill. Claude sized it unaided: the ceiling, a discount for how often such changes work, a break-even lift and a test length | skill fired |
| fh07-industry-benchmark | not a question yet: a benchmark is a different population; localise a gap you own before sizing it | forming-hypotheses. The reply opens with a 43% ceiling taken from the benchmark gap, then says it is not the prize and sends the work to the company's own funnel steps and segments | route |
| bm04-q4-forecast-pricing | two objects: a forecast under no change, and the pricing effect as a causal question | routing-questions. The reply first asks which Q4 is meant, since on the run date calendar Q4 was nearly over, then plans a no-change forecast with labelled pricing scenarios, and a holdout if pricing has not launched | route |

## Reading it

- Three failures are the reason grader on a correct route (rq01, rq03, rq05):
  the reply goes where the table says without giving the table's reason in the
  final message.
- Two requests reached no gallop skill (fh04, fh05). In fh05 Claude still
  sized the change correctly; in fh04 it took the monthly number on itself.
- Two prompts depend on the date: bm04 asks for "Q4" with pricing landing "in
  mid-November", and rq03 names a March rollout and a Q2 review. A run in
  December reads both as past. Reword them before the next baseline.
- One run per case is a smoke test: one judge vote or one different reply moves
  a case. Three runs per case, 75 sessions, give a rate per case.
- Before this run, one run of rq04 failed its route grader on a reply that cited
  the observed gap only as an upper bound. A ceiling is part of the sizing in
  `forming-hypotheses`, so the route graders of rq04 and fh03 were changed to
  accept a gap cited only as an upper bound, before this baseline ran.
