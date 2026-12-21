# Repo conventions

gallop is a system: seven agent skills in markdown and the docs site that
presents them. It routes a request, writes the brief its method's tool needs,
and checks and files the result; it never computes. Seven skills sit on six
positions, and causation carries two (`designing-experiments`,
`choosing-causal-designs`). It installs as a Claude Code plugin from
`.claude-plugin/` and holds no package or server. `evals/` is a test suite for
the skills, not a harness that runs analyses.

The plugin carries no version, so every merge to `main` reaches every installed
copy on its next update. A change therefore proves itself before it merges:

- `bash scripts/check.sh` runs every check. A Stop hook runs it before Claude
  ends a turn in this repository, and CI runs it on every pull request.
- The `verify` skill (`.claude/skills/verify/SKILL.md`) proves a change by using
  gallop from a fresh clone.
- `REVIEW.md` says what a review of a pull request reports.

A rule a check holds is not repeated here: its failure message says why.

## Rules

- A skill proposal that needs a seventh position is refused, not accommodated,
  because the six positions (routing, the measurement floor, description,
  causation, prediction, the knowledge ceiling) are the gate every skill passes.
- A skill that outgrows 500 lines loses coverage rather than splitting in two,
  because a split adds a skill, and only the taxonomy adds skills.
- A skill states the method (the test, the threshold, what the result must
  show), never a command or a computation to run, because the team's own tools
  compute and a command or a formula to run ties a skill to one stack.
- A skill names kinds of tool (a semantic layer, an experimentation platform),
  never a vendor, because the team's stack profile in `routing-questions` holds
  its real tool names. bluML, the sibling plugin, is the one tool named.
- Every brief template carries the header `routing-questions` defines (Route,
  Decision, Known, Trust, Read-back), then what it gathers, then what the
  result must show, because `checking-results` holds every result to its
  brief's must-show lines and a brief without them cannot be read back.
- A reference file is named for its content (`interference.md`, not
  `advanced.md`), because its name is all Claude sees before deciding to open it.
- A change to a fact that another file also states (a hand-off in
  `docs/orchestration.md`, an install line, a figure) changes every copy in the
  same pull request, because nothing checks that the copies agree.
- Claude does not edit `evals/` (a deny rule holds it), so a change to a
  worked-requests table names the eval case a maintainer must change, because a
  case Claude can rewrite no longer tests Claude's changes.
- Nothing of unclear provenance enters the history: a font arrives with its
  licence, and no inlined font data or icon of borrowed lineage enters at all,
  because git history is permanent and deleting a file later does not remove it.
- No text, label, registry line or task id from a holdout enters the
  repository, a pull request or a note, because the repository is public and
  holdout material is private work.
- Prose is flat and declarative (the finding, the evidence, the fix, no hype
  adjectives), because an agent reads every sentence as an instruction and an
  adjective gives it nothing to do.
- Commit messages follow the house style of the files, no em dashes and no
  emoji, because `git log` is read beside the files and no check reads it.
