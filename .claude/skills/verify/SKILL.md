---
name: verify
description: "Checks a change to gallop by using it the way an installer would: from a fresh clone, without a screen, through the checks, the rebuilt site in headless Chrome, one routing question to the plugin loaded from the checkout, and the eval cases of the changed skill. Use before opening or merging a pull request in this repository, or when asked to verify, test or prove a change to a skill, the site, the checks or the plugin manifest."
---

# Verify a change

Prove the change by using gallop, not by reading the diff. Work in a fresh
clone of the branch, so nothing on this machine passes the change for it: an
installed copy of the plugin, an old `.venv`, an untracked file.

Every step ends in output. Put the command and the lines that show the result
in the pull request or the reply.

## 0 · A fresh clone of the branch

Commit first: the clone takes the branch as committed.

```bash
branch=$(git branch --show-current)
tmp=$(mktemp -d)
git clone --quiet --branch "$branch" "$PWD" "$tmp/gallop"
cd "$tmp/gallop"
```

## 1 · The checks

```bash
bash scripts/check.sh
```

The last line reads `check.sh: every check passed`. A fresh clone has no
`.venv`, so the first run installs `requirements.txt` into one, which needs the
network once. CI runs the same script on the pull request.

## 2 · The site

Rebuild, and confirm the build changes nothing that is committed:

```bash
.venv/bin/python site/build.py && git status --short
```

Then look at every page the change reaches: `site/skills/<name>/index.html`
for a skill, `site/<page>/index.html` for `site/content/<page>.md`, and the
hand-authored `site/index.html`, `site/map/` and `site/routing/`. Render each
with headless Chrome, at desktop and at phone width, and read both images:

```bash
page="file://$PWD/site/skills/<name>/index.html"
"$CHROME" --headless --hide-scrollbars --window-size=1280,2400 --screenshot="$tmp/desktop.png" "$page"
printf '<body style="margin:0"><iframe src="%s" style="width:390px;height:2400px;border:0"></iframe>' "$page" > "$tmp/phone.html"
"$CHROME" --headless --hide-scrollbars --window-size=500,2400 --screenshot="$tmp/phone.png" "file://$tmp/phone.html"
"$CHROME" --headless --dump-dom "$page" | grep -c "<a phrase the change added>"
```

`$CHROME` is whatever runs headless Chrome on this machine. The phone width
goes through a 390px frame because headless Chrome can refuse a window under
500px wide (it does on macOS) and then crops a wider layout, which looks like
overflow. Look for text running into text, a figure or table overflowing the
page, and a link that went missing. The phone layout broke in #1, #15 and #17,
so never skip that width. The pages open light; a change to the colours also
needs a look in the dark theme in a browser.

## 3 · One routing question

Load the plugin from the clone and ask one question from the changed skill's
worked table, in a product team's words. `--plugin-dir` replaces an installed
gallop for that session, so the clone's skills answer:

```bash
claude --plugin-dir "$tmp/gallop" -p "<the question>" --output-format stream-json --verbose > "$tmp/route.jsonl"
grep -o '"skill":"[^"]*"' "$tmp/route.jsonl" | sort -u
```

A gallop skill fires (`gallop:routing-questions` for a question that has just
arrived), and the final message names the route the table gives. A change to
a skill's `description` decides whether that skill fires at all, so it always
gets this step.

## 4 · The eval cases

Each case in `evals/` is tagged with the skill whose worked table it came from
and the skill it routes to. Run the ones that carry the changed skill's name,
or the routing cases when the skill has none:

```bash
claude plugin eval . --tag <skill> --runs 1 --ablation none --no-publish --trust-plugin \
  --model claude-opus-5-5 --judge-model claude-sonnet-5-5
```

Use the models `evals/baseline.md` names, so the comparison with it holds.
Each run is a full Claude session on your account: `--case <name>` runs one
case. One run per case is a smoke test; three is a measurement. A case that
fails is a finding: report the route it took, and never edit a case to make it
pass.

## 5 · One case that should fail

For each change, show the check or the behaviour refusing a wrong input:

- **A check**: plant the break it exists to catch, in the clone, and show
  `scripts/check.sh` failing on it.
- **A skill**: ask one question that must not reach it, and show where it goes.
- **The site**: render the same page from `main` and show the difference.
- **The manifest**: show `claude plugin validate .` listing the seven skills and
  nothing else, which the last step of `scripts/check.sh` also asserts.

## 6 · Clean up

```bash
cd - && rm -rf "$tmp"
```
