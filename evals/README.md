# Evals

A test suite for the skills: does a product question reach the route gallop's
worked tables give it, for the reason they give, through a gallop skill? It
runs no analysis.

Each case is one row of a worked-requests table, worded the way someone on a
product team would send it:

- `routing-questions/`: the ten rows of the routing table
- `forming-hypotheses/`: seven of its eight worked requests
- `building-models/`: eight of its nine worked requests

A case is a folder holding `prompt.md`, the request with its run limits in the
frontmatter, and three graders. `route.md` and `reason.md` ask a judge model
whether the final reply takes the table's route and gives the table's reason;
`skill-fired.md` passes when Claude called a gallop skill. A case's tags name
the table it came from and the skill the table routes it to.

## Run

From the repository root:

```bash
claude plugin eval . --runs 1 -j 4 --ablation none --no-publish --trust-plugin \
  --model claude-opus-5-5 --judge-model claude-sonnet-5-5
```

Each run is a full Claude session on your account, so one run per case is 25
sessions. `--tag <skill>` or `--case <name>` runs fewer. Results land in
`evals/results/`, which git ignores. `baseline.md` holds the last scored run
with the version and models it used: compare a new run with it, on the same
models. How cases and graders work:
<https://code.claude.com/docs/en/plugin-evals>.

## Rules

- A failing case is a finding about the skills: report the route it took, and
  never edit the case so it passes.
- A change to a worked-requests row changes its case in the same pull request.
- Claude sessions in this repository cannot edit `evals/` (a deny rule in
  `.claude/settings.json`), so a maintainer makes those edits by hand.
