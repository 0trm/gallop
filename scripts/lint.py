#!/usr/bin/env python3
"""The repository rules a test can hold, so nobody has to remember them.

Each rule is a repository convention, a limit from the skill format, or a
problem that two or more merged pull requests had to fix by hand (named beside
the rule). A rule held here is not repeated in AGENTS.md, so each failure
message says why the rule exists. scripts/check.sh runs this file; it also runs alone:

    python3 scripts/lint.py                          # every rule
    python3 scripts/lint.py --plugin-report r.json   # only read `claude plugin validate . --json`

Prints `ok <rule>` or `FAIL <rule>: <problem>` for each rule and exits 1 when
any rule fails. Standard library only, except the two site rules, which import
site/build.py and so need markdown-it-py from requirements.txt.
"""

from __future__ import annotations

import argparse
import functools
import importlib.util
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

# Skill format limits. Claude Code: https://code.claude.com/docs/en/skills
# (description plus when_to_use is cut at 1,536 characters in the skill
# listing; the names `synced` and `anthropic-skills` are reserved). Agent
# Skills spec, which the README claims: https://agentskills.io/specification
# (name 1-64 characters of a-z, 0-9 and single hyphens, equal to its folder;
# description 1-1,024 characters; SKILL.md under 500 lines).
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
NAME_MAX, DESCRIPTION_MAX, LISTING_MAX, BODY_MAX = 64, 1024, 1536, 500
RESERVED_NAMES = {"synced", "anthropic-skills"}

# The six positions of the taxonomy (AGENTS.md), as site/build.py names them.
POSITIONS = {"Routing", "The floor", "Description", "Causation", "Prediction", "The ceiling"}

# The keys `claude plugin eval` accepts in prompt.md (an unknown key fails the
# case) and its grader types: https://code.claude.com/docs/en/plugin-evals
PROMPT_KEYS = {"schema_version", "name", "description", "tags", "plugins", "runs",
               "expected_outcome", "model", "max_turns", "timeout_seconds", "allowed_tools",
               "disallowed_tools", "append_system_prompt", "env"}
GRADER_TYPES = {"regex", "tool_used", "tool_order", "file_exists", "llm", "baseline"}

TEXT_SUFFIXES = {".md", ".py", ".sh", ".yml", ".yaml", ".json", ".html", ".css", ".js",
                 ".svg", ".cff", ".txt"}
THIRD_PARTY = ("site/assets/fonts/",)   # the fonts' own licence texts
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]")


# %% ------------------------------------------------------------------ helpers


def git_files(*extra):
    """Repo-relative paths git knows: tracked, plus new files it does not ignore."""
    try:
        out = subprocess.run(["git", "ls-files", "-z", *extra], cwd=ROOT,
                             capture_output=True, check=True).stdout.decode()
    except (OSError, subprocess.CalledProcessError):
        return None
    return sorted(p for p in out.split("\0") if p)


def repo_files():
    files = git_files("--cached", "--others", "--exclude-standard")
    if files is None:   # no git: walk the tree instead
        skip = {".git", ".venv", "node_modules", "__pycache__", "results"}
        files = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                 if p.is_file() and not skip & set(p.relative_to(ROOT).parts)]
    return [f for f in files if (ROOT / f).is_file()]


def text_files():
    return [f for f in repo_files()
            if (Path(f).suffix in TEXT_SUFFIXES or Path(f).name in {"LICENSE", ".gitignore"})
            and not f.startswith(THIRD_PARTY)]


def frontmatter(path):
    """A SKILL.md header as a dict: one `key: value` per line, a double-quoted
    value read as a JSON string. site/build.py holds the files to this subset."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        value = value.strip()
        if sep and value.startswith('"'):
            try:
                value = json.loads(value)
            except json.JSONDecodeError:
                pass
        if sep:
            meta[key.strip()] = value
    return meta, m.group(2)


def blank_code(text):
    """The text with fenced code blocks and inline code spans blanked out,
    newlines kept, so offsets still give the right line number."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"(?ms)^ {0,3}(```|~~~).*?^ {0,3}\1[^\n]*$", blank, text)
    return re.sub(r"`[^`\n]*`", blank, text)


LINK_RE = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)"
                     r"|\b(?:href|src|srcset)=\"([^\"]+)\"")


def links(text):
    """(line, target) for every markdown link and HTML href/src/srcset outside code."""
    clean = blank_code(text)
    for m in LINK_RE.finditer(clean):
        words = (m.group(1) or m.group(2) or "").split()
        yield clean.count("\n", 0, m.start()) + 1, words[0] if words else ""


@functools.cache
def load_build():
    """site/build.py as a module, for the facts it is the one home of."""
    sys.dont_write_bytecode = True   # leave no site/__pycache__ behind
    spec = importlib.util.spec_from_file_location("gallop_build", ROOT / "site" / "build.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# %% -------------------------------------------------------------------- rules


def rule_plugin_manifest():
    """The plugin carries no version, so every merge reaches installed copies."""
    problems = []
    for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        try:
            data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            problems.append(f"{rel} does not parse: {e}")
            continue
        if rel.endswith("plugin.json") and "version" in data:
            problems.append(f"{rel} has a version ({data['version']!r}); installed copies "
                            "would stay on it until someone bumps it")
        for entry in data.get("plugins", []) if isinstance(data, dict) else []:
            if isinstance(entry, dict) and "version" in entry:
                problems.append(f"{rel}: plugin entry {entry.get('name')!r} has a version")
    return problems


def rule_skill_frontmatter():
    """Folder name equals frontmatter name, gerund kebab-case, within the format limits."""
    problems = []
    for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        rel = f"skills/{d.name}/SKILL.md"
        if not (d / "SKILL.md").is_file():
            problems.append(f"skills/{d.name} has no SKILL.md")
            continue
        meta, body = frontmatter(d / "SKILL.md")
        if meta is None:
            problems.append(f"{rel} has no --- frontmatter block")
            continue
        name, desc = meta.get("name", ""), meta.get("description", "")
        if not name or not desc:
            problems.append(f"{rel} needs both `name` and `description` in its frontmatter")
        if name != d.name:
            problems.append(f"{rel}: name {name!r} is not the folder name {d.name!r}")
        if not NAME_RE.fullmatch(d.name) or len(d.name) > NAME_MAX:
            problems.append(f"skills/{d.name}: a name is 1-{NAME_MAX} characters of a-z, 0-9 "
                            "and single hyphens")
        if not d.name.split("-")[0].endswith("ing"):
            problems.append(f"skills/{d.name}: the name starts with a gerund (routing-questions)")
        if d.name.lower() in RESERVED_NAMES:
            problems.append(f"skills/{d.name}: the name is reserved in Claude Code")
        if len(desc) > DESCRIPTION_MAX:
            problems.append(f"{rel}: description is {len(desc)} characters; the limit is "
                            f"{DESCRIPTION_MAX}")
        if len(desc) + len(meta.get("when_to_use", "")) > LISTING_MAX:
            problems.append(f"{rel}: description plus when_to_use passes {LISTING_MAX} "
                            "characters, where Claude Code cuts the listing")
        if len(body.splitlines()) >= BODY_MAX:
            problems.append(f"{rel}: body is {len(body.splitlines())} lines; keep it under "
                            f"{BODY_MAX} by cutting coverage, never by splitting the skill")
    return problems


def rule_skill_files():
    """Reference files sit one level below SKILL.md and are linked from it, never
    reached through a chain of files, which Claude reads only in part."""
    problems = []
    for f in repo_files():
        parts = Path(f).parts
        if parts[0] != "skills":
            continue
        if len(parts) == 2:
            problems.append(f"{f}: skills/ holds skill folders only")
        elif len(parts) == 3 and parts[2] != "SKILL.md":
            problems.append(f"{f}: put it one level down, in reference/ or templates/")
        elif len(parts) > 4:
            problems.append(f"{f} sits {len(parts) - 3} levels below SKILL.md; one is the limit, "
                            "since Claude reads files reached through a chain only in part")
        elif len(parts) == 4 and f.endswith(".md"):
            skill_md = SKILLS / parts[1] / "SKILL.md"
            if not skill_md.is_file():
                continue
            linked = {posixpath.normpath(t.split("#")[0])
                      for _, t in links(skill_md.read_text(encoding="utf-8"))}
            if "/".join(parts[2:]) not in linked:
                problems.append(f"{f} is not linked from skills/{parts[1]}/SKILL.md, so the "
                                "agent reaches it through another file or never")
    return problems


def rule_links():
    """A relative link resolves to a file that exists (#5 dropped references to a
    missing function), written with forward slashes."""
    problems = []
    roots = ("skills/", "docs/", "site/content/", ".claude/skills/", ".github/", "evals/")
    for f in repo_files():
        if not f.endswith(".md") or not (f.startswith(roots) or "/" not in f):
            continue
        base = Path(f).parent
        if f.startswith("site/content/"):   # rendered at site/<stem>/index.html
            base = Path("site") / Path(f).stem
        for line, target in links((ROOT / f).read_text(encoding="utf-8")):
            if not target or target.startswith(("#", "{{")) or re.match(r"[a-zA-Z][\w+.-]*:", target):
                continue
            if "\\" in target:
                problems.append(f"{f}:{line}: {target} uses a backslash; paths take forward slashes")
                continue
            path = target.split("#")[0].split("?")[0]
            if not path:
                continue
            resolved = ROOT / (path.lstrip("/") if path.startswith("/") else base / path)
            ok = resolved.is_file() or (resolved.is_dir() and (
                not f.startswith("site/content/") or (resolved / "index.html").is_file()))
            if not ok:
                problems.append(f"{f}:{line}: links {target}, which does not exist")
    return problems


def rule_forward_slashes():
    """Forward slashes everywhere, so a path reads the same on every system."""
    problems = []
    windows_path = re.compile(r"(?<![\\\w])(?:[\w.-]+\\+)+[\w.-]+\.[A-Za-z]{1,5}\b")
    for f in text_files():
        if not f.endswith(".md"):
            continue
        for i, line in enumerate((ROOT / f).read_text(encoding="utf-8").splitlines(), 1):
            m = windows_path.search(line)
            if m:
                fixed = re.sub(r"\\+", "/", m.group(0))
                problems.append(f"{f}:{i}: {m.group(0)} uses backslashes; write {fixed}")
    return problems


def rule_characters():
    """House style: no em dashes in any file, no emoji in files or code."""
    problems = []
    for f in text_files():
        try:
            lines = (ROOT / f).read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for i, line in enumerate(lines, 1):
            if "\u2014" in line:
                problems.append(f"{f}:{i}: em dash; use an en dash, a colon or a full stop")
            m = EMOJI.search(line)
            if m:
                problems.append(f"{f}:{i}: emoji U+{ord(m.group(0)):04X}")
    return problems


def rule_no_os_files():
    """No .DS_Store in the history: the plugin directory refuses a plugin that carries one."""
    tracked = git_files("--cached") or []
    return [f"{f} is tracked; git rm --cached it" for f in tracked
            if Path(f).name in {".DS_Store", "Thumbs.db", "desktop.ini"}]


def rule_json():
    """Every JSON file parses, so no manifest or settings file breaks on load."""
    problems = []
    for f in repo_files():
        if f.endswith(".json"):
            try:
                json.loads((ROOT / f).read_text(encoding="utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as e:
                problems.append(f"{f} does not parse: {e}")
    return problems


def rule_taxonomy():
    """AGENTS.md: six positions; a seventh is refused, not accommodated."""
    try:
        positions = {p for p, _ in load_build().POSITIONS.values()}
    except Exception as e:   # noqa: BLE001 - any import error is the finding
        return [f"site/build.py cannot be imported ({e}); install requirements.txt"]
    if positions != POSITIONS:
        extra, missing = sorted(positions - POSITIONS), sorted(POSITIONS - positions)
        return [f"site/build.py POSITIONS names {sorted(positions)}; the taxonomy is "
                f"{sorted(POSITIONS)} (extra {extra}, missing {missing})"]
    return []


def rule_site_new_tab():
    """Every site link but a #anchor opens in a new tab: #7 and #8 each fixed it by hand."""
    problems = []
    for f in repo_files():
        if not (f.startswith("site/") and f.endswith(".html")):
            continue
        text = (ROOT / f).read_text(encoding="utf-8")
        for m in re.finditer(r"<a\b[^>]*>", text):
            tag = m.group(0)
            href = re.search(r'\bhref="([^"]*)"', tag)
            if href and not href.group(1).startswith("#") and not (
                    'target="_blank"' in tag and re.search(r'rel="[^"]*noopener', tag)):
                line = text.count("\n", 0, m.start()) + 1
                problems.append(f'{f}:{line}: {tag[:70]} needs target="_blank" rel="noopener"')
    return problems


def rule_site_chrome():
    """The hand-authored pages carry the chrome site/build.py gives every other page:
    #4, #7, #8, #15, #16 and #23 each changed build.py and then the same lines in
    index, map and routing by hand."""
    try:
        build = load_build()
    except Exception as e:   # noqa: BLE001
        return [f"site/build.py cannot be imported ({e}); install requirements.txt"]

    def norm(html):   # ././ and ./map/ are the same links as ./ and map/
        def fix(m):
            url = m.group(1)
            if url.startswith(("#", "/")) or re.match(r"[a-zA-Z][\w+.-]*:", url):
                return m.group(0)
            return f'href="{posixpath.normpath(url)}{"/" if url.endswith("/") else ""}"'
        return re.sub(r'href="([^"]*)"', fix, html)

    blocks = {
        "nav": r'<nav class="band cells nav".*?</nav>',
        "footer": r'<footer class="band cells foot">.*?</footer>',
        "theme script": r"<script>\n  /\* Before paint.*?</script>",
    }
    problems = []
    for rel, root, active in (("site/index.html", "", None),
                              ("site/map/index.html", "../", "map/"),
                              ("site/routing/index.html", "../", "routing/")):
        page = norm((ROOT / rel).read_text(encoding="utf-8"))
        ref = norm(build.page(title="t", description="d", body="", root=root, active=active))
        for label, pattern in blocks.items():
            want = re.search(pattern, ref, re.S)
            if want and want.group(0) not in page:
                problems.append(f"{rel}: its {label} differs from the one site/build.py writes")
        for label, block in (("author identity", build.IDENTITY), ("analytics tag", build.ANALYTICS)):
            if block not in page:
                problems.append(f"{rel}: the {label} differs from site/build.py's")
    return problems


def rule_evals():
    """Each eval case loads: a prompt.md with known keys and at least one typed grader."""
    problems = []
    evals = ROOT / "evals"
    if not evals.is_dir():
        return problems
    for prompt in sorted(evals.rglob("prompt.md")):
        if "results" in prompt.relative_to(evals).parts:
            continue
        case, rel = prompt.parent, prompt.relative_to(ROOT).as_posix()
        head = re.match(r"^---\n(.*?)\n---\n(.*)$", prompt.read_text(encoding="utf-8"), re.S)
        if not head or not head.group(2).strip():
            problems.append(f"{rel} needs frontmatter and a prompt under it")
            continue
        keys = set(re.findall(r"^([A-Za-z_]\w*):", head.group(1), re.M))
        if keys - PROMPT_KEYS:
            problems.append(f"{rel}: unknown keys {sorted(keys - PROMPT_KEYS)}")
        graders = sorted((case / "graders").glob("*.md"))
        if not graders:
            problems.append(f"{case.relative_to(ROOT).as_posix()} has no graders/*.md")
        for g in graders:
            m = re.search(r"^type:\s*(\S+)", g.read_text(encoding="utf-8"), re.M)
            if not m or m.group(1) not in GRADER_TYPES:
                problems.append(f"{g.relative_to(ROOT).as_posix()}: type must be one of "
                                f"{sorted(GRADER_TYPES)}")
    return problems


RULES = [
    ("plugin manifest carries no version", rule_plugin_manifest),
    ("skill names and frontmatter", rule_skill_frontmatter),
    ("skill files one level below SKILL.md", rule_skill_files),
    ("relative links resolve", rule_links),
    ("forward slashes in paths", rule_forward_slashes),
    ("no em dashes or emoji", rule_characters),
    ("no OS files tracked", rule_no_os_files),
    ("JSON files parse", rule_json),
    ("six positions", rule_taxonomy),
    ("site links open in a new tab", rule_site_new_tab),
    ("hand-authored pages share the built chrome", rule_site_chrome),
    ("eval cases load", rule_evals),
]


def plugin_report(path):
    """`claude plugin validate . --json`: no errors, and the plugin ships the skills
    in skills/ and nothing else, so nothing under .claude/ reaches users."""
    try:
        report = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        return [f"cannot read the validate report ({e})"]
    problems = []
    if not report.get("success"):
        for part in [report.get("manifest") or {}] + list(report.get("contents") or []):
            for err in part.get("errors") or []:
                problems.append(f"{part.get('file', '?')}: {err.get('path')}: {err.get('message')}")
        problems = problems or ["claude plugin validate reports a failure"]
    provides = report.get("provides")
    if not isinstance(provides, dict):
        print("note: the report has no `provides` block; read `claude plugin validate .` by hand")
        return problems
    name = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["name"]
    want = {f"{name}:{d.name}" for d in SKILLS.iterdir() if d.is_dir()}
    got = set(provides.get("skills") or [])
    if got != want:
        problems.append(f"the plugin ships skills {sorted(got)}; it should ship exactly "
                        f"the folders in skills/: {sorted(want)}")
    for kind, items in sorted(provides.items()):
        if kind != "skills" and items:
            problems.append(f"the plugin ships {kind} {items}; gallop ships skills only, "
                            "so this would reach every installed session")
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--plugin-report", metavar="FILE",
                    help="check only this `claude plugin validate . --json` output")
    args = ap.parse_args(argv)
    rules = ([("plugin validates and ships only the skills", lambda: plugin_report(args.plugin_report))]
             if args.plugin_report else RULES)
    failed = 0
    for label, rule in rules:
        problems = rule()
        if problems:
            failed += 1
            for p in problems:
                print(f"FAIL {label}: {p}")
        else:
            print(f"ok   {label}")
    print(f"lint: {len(rules) - failed} of {len(rules)} rules hold")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
