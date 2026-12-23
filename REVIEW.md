# Review instructions

gallop is seven skills in markdown and the site that presents them. The plugin
carries no version, so every merge to `main` reaches every installed copy: a
wrong route ships to every session that loads gallop.

## What Important means here

Report these as Important, always:

- A skill change that sends a question to the wrong method or position.
  Compare the changed text with the worked tables in
  `skills/routing-questions/SKILL.md`, `skills/forming-hypotheses/SKILL.md` and
  `skills/building-models/SKILL.md`.
- A statistical or method error stated as the method: a wrong test, threshold,
  formula, assumption or reading of a result.
- A link to a file that does not exist, or a mention of a file, function or page
  the repository does not hold, including one in plain text or code, which the
  link check does not read.
- A `version` in `.claude-plugin/plugin.json` or in a marketplace entry.
- A seventh position, or a skill that traces to none of the six.
- A skill that states a command (a tool, a function, a query) or a computation
  to run instead of the method: the test, the threshold, what the result must
  show.
- A vendor named where a kind of tool belongs (bluML, the sibling plugin,
  excepted).
- A brief template missing a header field (Route, Decision, Known, Trust,
  Read-back), its gathers or its must-show lines, or a brief whose must-show
  lines `checking-results` does not hold results to.
- Text, a label, a registry line or a task id from a holdout.

Style, wording and naming are a Nit at most. Report at most five Nits.

## Evidence

- A claim about what a skill does or says needs the file and line that says it,
  not an inference from a heading or a name.
- When a finding is one case of a pattern, say so and name the other places.

## Always check

- When `skills/routing-questions/SKILL.md` changes, check its worked-requests
  table against the change, its door table and sub-type map against
  `docs/orchestration.md`, and the cases in `evals/routing-questions/` against
  the table. The worked tables of `forming-hypotheses` and `building-models`
  and their folders in `evals/` get the same check.
- A fact the change edits in one file that another file also states (a
  figure and its page, a skill and `docs/orchestration.md` or the loop page,
  the install line in the README and on the install and home pages) changes
  in every copy in the same pull request.
  [#17](https://github.com/0trm/gallop/pull/17),
  [#18](https://github.com/0trm/gallop/pull/18) and
  [#20](https://github.com/0trm/gallop/pull/20) each left a copy behind,
  which [#22](https://github.com/0trm/gallop/pull/22) and
  [#23](https://github.com/0trm/gallop/pull/23) fixed for #20.
- A change to the hand-off between `building-models` and bluML, or a fix bluML
  shares, names its sibling pull request in 0trm/bluml, as
  [#10](https://github.com/0trm/gallop/pull/10) and
  [#11](https://github.com/0trm/gallop/pull/11) did.
- A change to the site's layout (CSS, a figure, the home demo) says what it
  does at phone width. [#1](https://github.com/0trm/gallop/pull/1),
  [#15](https://github.com/0trm/gallop/pull/15) and
  [#17](https://github.com/0trm/gallop/pull/17) each fixed a phone layout.

## Do not report

- Generated output: `site/skills/`, `site/knowledge/`, `site/install/`,
  `site/about/`, `site/loop/` and the README skills table between its
  `skills-table` markers. Review their sources instead: `skills/`,
  `site/content/` and `site/build.py`.
- What `scripts/check.sh` fails on by itself: stale generated pages, em dashes
  and emoji, frontmatter limits, file depth under `skills/`, the shared chrome
  of the hand-authored pages, and links that do not open in a new tab.
- Raw eval results in `evals/results/`, which git ignores.
