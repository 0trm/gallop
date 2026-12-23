"""Build the generated half of the site.

Hand-authored pages (index, map, routing) are left untouched; this script
emits everything derived from repo sources, one HTML file per document, with
real URLs, rendering fine from file://.

  site/skills/index.html          from the skills/ directory
  site/skills/<name>/index.html   from skills/<name>/SKILL.md (+ references)
  site/knowledge/index.html       from site/content/knowledge.md
  site/install/index.html         from site/content/install.md
  site/about/index.html           from site/content/about.md
  site/loop/index.html            from site/content/loop.md
  README.md skills table          into the marked block

Figures from site/figures/ are inlined after the
heading named in FIGURES, so they take the page's ink and theme with it.

The build fails when a skills/ directory has no SKILL.md, when the position
table here and the directories on disk disagree, when a skill's frontmatter
name is not its directory, when a skill links a .md file the site cannot
resolve, or (with --check) when the committed output differs from a fresh
build, which is how CI catches drift.

Run:  python3 site/build.py [--check]
Needs: markdown-it-py, pinned in requirements.txt (pip install -r requirements.txt).
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://0trm.dev/gallop/"
CHECK_ONLY = False   # set by --check; write() renders to memory instead of disk
SITE = ROOT / "site"
SKILLS = ROOT / "skills"
CONTENT = SITE / "content"
FIGDIR = SITE / "figures"

# GoatCounter on every page: cookieless, so no consent banner, and count.js
# skips localhost and file://, so local builds stay out of the numbers.
ANALYTICS = (
    '<script data-goatcounter="https://gallop.goatcounter.com/count"'
    ' async src="https://gc.zgo.at/count.js"></script>'
)

# The author, on every page: a meta tag for readers that take one, and a
# schema.org Person whose sameAs ties the name to the profiles that confirm it.
AUTHOR = "Tomás Ravalli"
AUTHOR_URL = "https://www.linkedin.com/in/0trm/"
IDENTITY = f"""<meta name="author" content="{AUTHOR}">
<script type="application/ld+json">
{{"@context": "https://schema.org", "@type": "WebSite", "name": "gallop",
 "url": "{SITE_URL}",
 "author": {{"@type": "Person", "name": "{AUTHOR}", "url": "{AUTHOR_URL}",
  "sameAs": ["{AUTHOR_URL}", "https://github.com/0trm"]}}}}
</script>"""

# (page, h2 text prefix) -> (figure file, caption). Inlined right after that h2.
FIGURES = {
    ("skills/checking-results", "3 · The effect"): ("peeking.svg",
        "Read a fixed-horizon test every day and the false-positive rate is not 5%. Simulated under a "
        "true null at alpha 0.05, 100,000 runs: about 14% at five looks, 28% at thirty."),
    ("skills/checking-results", "5 · Shrunk toward"): ("shrinkage.svg",
        "One illustrative result. The prior is tight and the result is noisy, so the weight on "
        "the data is 0.08 and the planning number is a third of the reported one."),
    ("skills/designing-experiments", "p:Plan <strong>CUPED</strong>"): ("cuped.svg",
        "Why the covariate is planned now: the standard error falls to sqrt(1 minus rho squared) of what "
        "it was, so a pre-period covariate at rho 0.7 buys the same precision as doubling the traffic."),
    ("loop", "Route, brief, file"): ("loop.svg",
        "Solid arrows are the path a request takes; the dashed one brings what was filed back to the "
        "next lookup. The tool's work is the one step outside gallop.", "wide"),
    ("knowledge", "The prior record"): ("prior-store.svg",
        "Illustrative: a hundred results on one metric. The mean is the honest prior; the MDE somebody "
        "wished for sits to the right of every effect the metric has ever produced."),
}

# The one place the skills' positions live. Build fails if this and skills/ drift.
POSITIONS = {
    "routing-questions": ("Routing", "Which door a request came through, whether it becomes work at all, and which brief it becomes"),
    "defining-metrics": ("The floor", "The floor brief: a metric as a computation, a source of truth, a dated status, and how it will be gamed"),
    "forming-hypotheses": ("Description", "The analysis brief and the dashboard brief: the floor checked first, the move localised and sized, the gap never quoted as the prize"),
    "designing-experiments": ("Causation", "The pre-registration: the four choices that cannot be repaired after launch, with the MDE from past effects"),
    "choosing-causal-designs": ("Causation", "The design brief: the method that matches how assignment happened, and the exit that says there is no comparison group"),
    "building-models": ("Prediction", "The forecast, scenario and model briefs: whether a model fits the question, validated out of time, and the holdout that measures its impact"),
    "checking-results": ("The ceiling", "The return desk: a result held to the brief it ran under, then filed where the next question starts"),
}

COUNT_WORD = {6: "Six", 7: "Seven", 8: "Eight"}.get(len(POSITIONS), str(len(POSITIONS)))
N_POSITIONS = len({p for p, _ in POSITIONS.values()})
N_POSITIONS_WORD = {5: "five", 6: "six", 7: "seven"}.get(N_POSITIONS, str(N_POSITIONS))

md = MarkdownIt("commonmark", {"typographer": False}).enable("table")


# %% ---------------------------------------------------------------- helpers


def frontmatter(path):
    """Read a SKILL.md header: one `key: value` per line, the value plain or
    double-quoted. That is the whole subset the skills use, so anything else
    (a block scalar, a value over several lines, a single-quoted value, a plain
    value strict YAML would reject) stops the build instead of rendering wrong."""
    text = path.read_text()
    path = path.relative_to(ROOT)
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not m:
        sys.exit(f"build: {path} has no --- frontmatter block")
    meta = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        k, sep, v = line.partition(":")
        v = v.strip()
        bad = (not sep or not re.fullmatch(r"[a-z][a-z0-9_-]*", k) or not v
               or v[0] in "|>'" or (v[0] != '"' and (": " in v or " #" in v)))
        if bad:
            sys.exit(f"build: {path}: frontmatter line {line[:60]!r} is not one `key: value`; "
                     "write the value on one line, and double-quote it if it holds ': ' or ' #'")
        if v[0] == '"':
            # A double-quoted value is YAML's escaped form; JSON reads the same
            # escapes, and the ones it lacks raise here rather than pass through.
            try:
                v = json.loads(v)
            except json.JSONDecodeError as e:
                sys.exit(f"build: {path}: cannot read the quoted {k} value ({e})")
        meta[k] = v
    return meta, m.group(2)


def render(markdown_text):
    return code_blocks(wrap_tables(md.render(markdown_text)))


def code_blocks(doc):
    """A command block gets a copy control in its corner. A block fenced as
    `output` is what a command prints: it folds shut under a label, with
    nothing to copy."""
    def sub(m):
        lang, code = m.group(1) or "", m.group(2)
        if lang == "output":
            return ('<details class="out"><summary><span class="lab">What it prints</span>'
                    f'</summary><pre><code>{code}</code></pre></details>')
        cls = f' class="language-{lang}"' if lang else ""
        return ('<div class="codecopy"><button type="button" class="copy">Copy</button>'
                f'<pre><code{cls}>{code}</code></pre></div>')
    return re.sub(r'<pre><code(?: class="language-([\w-]+)")?>(.*?)</code></pre>', sub, doc, flags=re.S)


def wrap_tables(doc):
    """A markdown table is the one block that will not reflow at phone width.

    Give each its own scroll container so the page body never scrolls sideways,
    and tabindex so the container is reachable by keyboard (WCAG 2.1.1).
    """
    return re.sub(
        r"<table>.*?</table>",
        lambda m: ('<div class="scrollx" role="region" aria-label="Table" tabindex="0">'
                   f"{m.group(0)}</div>"),
        doc, flags=re.S)


def demote(doc, levels=1):
    """Push every heading down `levels`, so the page keeps a single h1.

    Markdown documents each open on an h1. Rendered under a page that already
    has one, a skill page ended up with as many as seven, and the reference
    docs inlined at the foot outranked the sections above them.
    """
    return re.sub(r"<(/?)h([1-5])>",
                  lambda m: f"<{m.group(1)}h{min(int(m.group(2)) + levels, 6)}>", doc)


def slug(text):
    t = html.unescape(re.sub(r"<[^>]+>", "", text)).lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t or "section"


def anchor_headings(doc):
    """Give every h2 an id and return (doc, [(id, text)]) for the contents."""
    seen, items = {}, []

    def sub(m):
        text = m.group(1)
        base = slug(text)
        n = seen.get(base, 0)
        seen[base] = n + 1
        i = base if n == 0 else f"{base}-{n + 1}"
        items.append((i, html.unescape(re.sub(r"<[^>]+>", "", text))))
        return f'<h2 id="{i}">{text}</h2>'

    return re.sub(r"<h2>(.*?)</h2>", sub, doc), items


def short(label, limit=52):
    """The contents show the heading's head: the number without the word Step,
    the part before a colon, and past the limit the last comma or whole word
    that fits, never ending on a function word. The limit is the width of the
    rail, not of one strip row, so today every heading survives whole."""
    head = re.sub(r"^Step\s+", "", label.split(":")[0].strip())
    if len(head) > limit:
        cut = head[:limit]
        if "," in cut:
            cut = cut.rsplit(",", 1)[0]
        elif head[limit] != " ":
            cut = cut.rsplit(" ", 1)[0]
        head = cut
        # only a cut label loses its trailing function words; run on every
        # label, it turned "Who it is for" into "Who it"
        head = re.sub(r"(\s+(the|a|an|and|or|of|to|in|on|for|with|this|that|is|are))+$",
                      "", head, flags=re.I)
    return head.rstrip(" ,\u00b7")


def rail(items, minimum=3):
    """The contents as the column beside the document rather than a strip over
    it. The strip had one row to spend, so it cut every heading to 34
    characters and the ten-section pages wrapped to a second row anyway. The
    column spells them out, holds the right third of the page that the
    document was leaving empty, and marks the section being read. Below three
    sections it is two links in a column, so the page goes without."""
    if len(items) < minimum:
        return ""
    links = "".join(f'<a href="#{i}">{short(t)}</a>' for i, t in items)
    return ('<nav class="rail" aria-label="Contents"><div class="railin">'
            f'<p class="lab">Contents</p>{links}</div></nav>')


def figure(name, caption, cls=""):
    src = FIGDIR / name
    if not src.exists():
        sys.exit(f"build: missing figure {src}")
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    art = src.read_text().strip()
    # A drawing too wide for a phone has a twin, <name>-narrow.svg, drawn for a
    # 360px column; gallop.css shows one or the other by width. A figure with
    # no twin scrolls sideways on a phone, under a hint that says so.
    twin = src.with_name(f"{src.stem}-narrow.svg")
    if twin.exists():
        art = (f'<div class="fig-wide">{art}</div>'
               f'<div class="fig-narrow">{twin.read_text().strip()}</div>')
        cls = f"{cls} twin".strip()
    klass = f"fig {cls}".strip()
    return f'<figure class="{klass}">{art}{cap}</figure>'


def place_figures(page_key, doc):
    for (page, prefix), (name, caption, *cls) in FIGURES.items():
        if page != page_key:
            continue
        if prefix.startswith("p:"):   # after the paragraph that starts with this markup
            pat = re.compile(r"(<p>" + re.escape(prefix[2:]) + r".*?</p>)", re.S)
        else:
            pat = re.compile(r'(<h2 id="[^"]*">' + re.escape(prefix) + r'[^<]*</h2>)')
        if not pat.search(doc):
            sys.exit(f"build: nothing starting {prefix!r} on {page_key} for {name}")
        doc = pat.sub(lambda m: m.group(1) + "\n" + figure(name, caption, *cls), doc, count=1)
    return doc


def footer(root):
    """The foot band: what the site is, where to read, where the source lives."""
    return f"""<footer class="band cells foot">
  <div>
    <a class="wm" href="{root}./">gallop</a>
    <p>Route the question, write the brief, file what it taught. Product data
    science as agent skills.</p>
  </div>
  <div>
    <p class="lab">Read</p>
    <a href="{root}map/">The method map</a>
    <a href="{root}routing/">Routing</a>
    <a href="{root}knowledge/">The knowledge ceiling</a>
    <a href="{root}loop/">The loop</a>
  </div>
  <div>
    <p class="lab">Use</p>
    <a href="{root}skills/">The skills</a>
    <a href="{root}install/">Install</a>
    <a href="https://github.com/0trm/gallop">Source on GitHub &#8599;</a>
  </div>
  <div>
    <p class="lab">Project</p>
    <a href="https://0trm.dev/">by {AUTHOR} &#8599;</a>
    <span class="dim">MIT License &middot; 2026</span>
  </div>
</footer>"""


def new_tab(doc):
    """Every link opens in a new tab, so the reader keeps the page they were on.
    Only #anchors (the skip link, headings, footnotes) stay in place."""
    return re.sub(r'<a (?![^>]*\btarget=)([^>]*\bhref="(?!#)[^"]*"[^>]*)>',
                  r'<a \1 target="_blank" rel="noopener">', doc)


def page(*, title, description, body, root, url="", active=None, extra_style=""):
    """The shared chrome: skip link, nav band, foot band, theme switch. The
    contents belong to the document, so they are built into the body."""
    nav_items = [
        ("map/", "The map"), ("routing/", "Routing"), ("skills/", "Skills"),
        ("knowledge/", "Knowledge"), ("loop/", "The loop"), ("install/", "Install"), ("about/", "About"),
    ]
    links = []
    for href, label in nav_items:
        cur = ' aria-current="page"' if active == href else ""
        links.append(f'<a href="{root}{href}"{cur}>{label}</a>')
    nav = "\n  ".join(links)
    return new_tab(f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<link rel="canonical" href="{SITE_URL}{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="gallop">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(description, quote=True)}">
<meta property="og:url" content="{SITE_URL}{url}">
<meta property="og:image" content="https://0trm.dev/img/flow-og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Short dashes laid along a flowing field">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFFFFF">
{IDENTITY}
<script>
  /* Before paint. Read at the foot instead, a remembered dark theme arrives
     after the light page is already on screen, on every navigation. */
  (function () {{
    try {{
      var t = localStorage.getItem("gallop-theme") || localStorage.getItem("0trm-theme");
      if (t !== "dark") t = "light";   // light unless the switch chose dark
      document.documentElement.dataset.theme = t;
    }} catch (e) {{}}
  }})();
</script>
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/gallop.css">
<link rel="stylesheet" href="{root}assets/doc.css">
{f'<style>{extra_style}</style>' if extra_style else ''}
{ANALYTICS}
<script src="{root}assets/track.js" defer></script>
</head>
<body>

<a class="skip" href="#main">Skip to content</a>
<nav class="band cells nav" aria-label="Site">
  <a class="wm" href="{root}./">gallop</a>
  <button type="button" class="menu" aria-expanded="false" aria-label="Menu"><span class="bars"></span></button>
  {nav}
  <span class="sw">
    <span class="theme" role="group" aria-label="Theme">
      <button type="button" data-set="light" aria-pressed="true" aria-label="Light theme"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="3.6"/><path d="M10 1.5v2.5M10 16v2.5M1.5 10H4M16 10h2.5M4 4l1.8 1.8M14.2 14.2 16 16M4 16l1.8-1.8M14.2 5.8 16 4"/></svg></button>
      <button type="button" data-set="dark" aria-pressed="false" aria-label="Dark theme"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M16 12.6A6.8 6.8 0 0 1 7.4 4a6.8 6.8 0 1 0 8.6 8.6z"/></svg></button>
    </span>
  </span>
</nav>
<main id="main">
{body}
</main>

{footer(root)}

<script>
  document.querySelectorAll(".snip .copy, .codecopy .copy").forEach(function (b) {{
    if (!navigator.clipboard) {{ b.hidden = true; return; }}
    b.addEventListener("click", function () {{
      var box = b.closest(".snip, .codecopy");
      var pre = box.querySelector("pre").cloneNode(true);
      pre.querySelectorAll(".p").forEach(function (g) {{ g.remove(); }});
      // a prompt snippet loses the space its glyph left; a code block keeps its indentation
      var text = box.classList.contains("snip") ? pre.textContent.replace(/^ /gm, "") : pre.textContent;
      navigator.clipboard.writeText(text).then(function () {{
        b.textContent = "Copied";
        setTimeout(function () {{ b.textContent = "Copy"; }}, 1600);
      }});
    }});
  }});
  (function () {{
    var nav = document.querySelector(".nav"), btn = nav && nav.querySelector(".menu");
    if (!btn) return;
    function set(open) {{
      nav.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", String(open));
    }}
    btn.addEventListener("click", function () {{ set(!nav.classList.contains("open")); }});
    nav.addEventListener("keydown", function (e) {{
      if (e.key === "Escape" && nav.classList.contains("open")) {{ set(false); btn.focus(); }}
    }});
  }})();
  (function () {{
    // a link into a reference document lands on a collapsed block, which the
    // browser scrolls to and leaves shut. Open the one being pointed at.
    function openTarget() {{
      var el = location.hash && document.getElementById(location.hash.slice(1));
      if (el && el.tagName === "DETAILS" && !el.open) {{
        el.open = true;
        el.scrollIntoView();
      }}
    }}
    addEventListener("hashchange", openTarget);
    openTarget();
  }})();
  (function () {{
    // the contents mark the section the reader is in: the last heading to have
    // crossed the top of the viewport, rechecked on a frame rather than on
    // every scroll event.
    var rail = document.querySelector(".rail");
    if (!rail) return;
    var links = [].slice.call(rail.querySelectorAll("a"));
    var heads = links.map(function (a) {{
      return document.getElementById(a.getAttribute("href").slice(1));
    }});
    var queued = false;
    function mark() {{
      queued = false;
      var at = -1;   // above the first heading nothing is marked
      for (var j = 0; j < heads.length; j++) {{
        if (heads[j] && heads[j].getBoundingClientRect().top <= 96) at = j;
      }}
      links.forEach(function (a, k) {{
        if (k === at) a.setAttribute("aria-current", "true");
        else a.removeAttribute("aria-current");
      }});
    }}
    addEventListener("scroll", function () {{
      if (!queued) {{ queued = true; requestAnimationFrame(mark); }}
    }}, {{passive: true}});
    mark();
  }})();
  (function () {{
    var root = document.documentElement;
    var buttons = document.querySelectorAll(".theme button");
    function apply(theme) {{
      root.dataset.theme = theme;
      // the phone toolbar takes the ground of the theme in force
      var tc = document.querySelector('meta[name="theme-color"]');
      if (tc) tc.content = getComputedStyle(root).getPropertyValue("--bg").trim();
      buttons.forEach(function (b) {{
        b.setAttribute("aria-pressed", String(b.dataset.set === theme));
      }});
    }}
    apply(root.dataset.theme === "dark" ? "dark" : "light");   // the head set it
    buttons.forEach(function (b) {{
      b.addEventListener("click", function () {{
        apply(b.dataset.set);
        try {{ localStorage.setItem("gallop-theme", b.dataset.set); }} catch (e) {{}}
      }});
    }});
  }})();
</script>

</body>
</html>
""")


RENDERED: dict[Path, str] = {}   # every page this run built, path -> html


def write(path, content, emitted):
    """Record the render; only touch disk outside --check.

    --check used to call the same builders and let them write, so it repaired
    the staleness it was reporting: the run failed, the same run rewrote the
    tree to match, and a second run passed with nothing committed.
    """
    RENDERED[path] = content
    emitted.append(path)
    if CHECK_ONLY:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


# %% ------------------------------------------------------------ skill pages


def skill_dirs():
    names = {d.name for d in SKILLS.iterdir() if d.is_dir()}
    if names != set(POSITIONS):
        sys.exit(f"build: skills on disk {sorted(names)} != position table "
                 f"{sorted(POSITIONS)}; update site/build.py POSITIONS")
    dirs = [SKILLS / name for name in POSITIONS]  # routing order, not alphabetical
    for d in dirs:
        if not (d / "SKILL.md").exists():
            sys.exit(f"build: {d} has no SKILL.md")
        meta, _ = frontmatter(d / "SKILL.md")
        if meta.get("name") != d.name:
            sys.exit(f"build: skills/{d.name}/SKILL.md has name {meta.get('name')!r}; "
                     f"it must be the directory name, {d.name!r}")
    return dirs


def build_skill_page(d, emitted):
    meta, body = frontmatter(d / "SKILL.md")
    name = meta["name"]
    position, decides = POSITIONS[name]
    sections = []
    inlined = set()
    for sub in ("reference", "templates"):
        for f in sorted((d / sub).glob("*.md")):
            inlined.add(f.stem)
            inner = demote(render(f.read_text()))
            label = "template" if sub == "templates" else "reference"
            m = re.search(r"<h2>(.*?)</h2>", inner)
            title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))) if m else ""
            rt = f' <span class="rt">{html.escape(title)}</span>' if title else ""
            sections.append(
                f'<details class="refdoc" id="ref-{f.stem}"><summary><span class="lab">{label}'
                f'</span>{rt} <span class="fn">{f.name}</span></summary>\n{inner}\n</details>')
    header = f"""<div class="band">
  <div class="secthead">
    <p class="lab">{position}</p>
    <span class="dim">skills/{name}</span>
  </div>
  <div class="cells skillhead" style="grid-template-columns:2fr 1fr">
    <div>
      <h1 class="d" style="font-size:34px">{name}</h1>
      <p class="skdesc">{html.escape(decides, quote=False)}.</p>
      <details class="trig"><summary><span class="lab">When your agent loads it</span></summary>
        <p>{html.escape(meta.get("description", ""), quote=False)}</p></details>
    </div>
    <div>
      <div class="snip"><div class="bar"><span class="path"><span class="cur"></span>shell</span><button type="button" class="copy">Copy</button></div><pre><span class="p">$</span> git clone https://github.com/0trm/gallop
<span class="p">$</span> mkdir -p .claude/skills
<span class="p">$</span> cp -r gallop/skills/{name} .claude/skills/</pre></div>
      <a class="btn" href="https://github.com/0trm/gallop/tree/main/skills/{name}">
        <span>Read the source on GitHub</span><span class="arr">&#8599;</span></a>
    </div>
  </div>
</div>"""
    main_html, items = anchor_headings(render(body))
    main_html = place_figures(f"skills/{name}", main_html)
    # anchor_headings and place_figures both key off h2, so drop the document
    # title only after they have run. The hero above carries position, name and
    # description; rendered again here it was the same words at the same size.
    main_html = re.sub(r"<h1>.*?</h1>\n?", "", main_html, count=1)
    contents = rail(items)
    doc = (f'<div class="band docgrid{"" if contents else " norail"}">{contents}<div class="doc">\n{main_html}\n'
           + "\n".join(sections) + "</div></div>")
    # Cross-references between the markdown files become anchors to the
    # collapsed sections inlined above. Any other relative .md link would 404
    # on the site, so it stops the build.
    def ref(m):
        own = re.fullmatch(r"(?:reference/|templates/)?([\w-]+)\.md", m.group(1))
        if not own or own.group(1) not in inlined:
            sys.exit(f"build: skills/{name} links {m.group(1)}, which is not one of its "
                     "reference or template files; link one of those or a full URL")
        return f'href="#ref-{own.group(1)}"'
    doc = re.sub(r'href="([^":]*\.md(?:#[^"]*)?)"', ref, doc)
    out = page(title=f"{name} · gallop", description=decides, root="../../",
               url=f"skills/{name}/", active="skills/",
               body=header + "\n" + doc)
    write(SITE / "skills" / name / "index.html", out, emitted)


def build_skills_index(dirs, emitted):
    rows = []
    for d in dirs:
        meta, _ = frontmatter(d / "SKILL.md")
        name = meta["name"]
        position, decides = POSITIONS[name]
        rows.append(f"""    <a class="skrow" href="{name}/">
      <span class="pos dim">{position}</span>
      <h2>{name}</h2>
      <p>{html.escape(decides, quote=False)}.</p>
    </a>""")

    def sk(name):
        return f'<a href="{name}/"><code>{name}</code></a>'

    # The cards come first: they are what the page is for, and the map and the
    # sentence above them already open the home page. The map follows on two
    # thirds, with the walk through it beside it rather than under the cards.
    body = f"""<div class="band">
  <div class="doc skhead">
    <p class="lab kick">{COUNT_WORD} skills</p>
    <h1>The skills</h1>
    <p class="lede">A skill is a decision procedure your agent runs with you: the questions in
    order, the brief the team's tool needs, the checks its result has to pass, and the exit that
    says this one cannot be answered. {COUNT_WORD} of them across {N_POSITIONS_WORD} positions on the
    method map; causation carries two.</p>
  </div>
</div>
<div class="band">
  <div class="cells skillgrid sixlinks">
{chr(10).join(rows)}
  </div>
</div>
<div class="band">
  <div class="cells mapgrid">
    <div class="doc mapfig">
      {figure("skills-map.svg", "Where each skill sits. Each name is a link.")}
    </div>
    <div class="doc flow">
      <p class="lab">One question, end to end</p>
      <p>Each skill covers one position on <a href="../map/">the method map</a>.
      Together they run one question end to end: it arrives at
      {sk("routing-questions")} through one of three doors, runs the spine, and
      leaves as a brief or an exit. {sk("forming-hypotheses")} writes the analysis
      and dashboard briefs, {sk("designing-experiments")} the pre-registration,
      {sk("choosing-causal-designs")} the design brief, and {sk("building-models")}
      the forecast, scenario and model briefs; each stands on the floor brief
      {sk("defining-metrics")} writes.</p>
      <p>The team's own tool runs the brief; gallop computes nothing. The result
      comes back to {sk("checking-results")}, the return desk, which holds it to
      its brief's must-show lines and files what it taught where the next
      question's lookup starts.</p>
    </div>
  </div>
</div>"""
    style = """
  .doc p.lab{font-size:11px;line-height:1.4;color:var(--fg)}
  .skhead{padding-bottom:36px}
  .skhead .kick{margin:0 0 12px}
  .skhead h1{margin-bottom:12px}
  .skhead .lede{margin:0;font-size:16px;line-height:1.6;color:var(--body);max-width:72ch}
  .sixlinks .skrow{display:block;color:inherit}
  .sixlinks .skrow:hover{background:var(--wash);text-decoration:none}
  .sixlinks h2{font-family:var(--mono);font-size:15px;font-weight:700;margin:0;
    text-transform:none;letter-spacing:0;border-top:0;padding-top:0}
  .sixlinks p{margin:8px 0 0;font-family:var(--sans);font-size:14.5px;line-height:1.5;color:var(--body)}
  .sixlinks .pos{display:block;font-family:var(--sans);font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;margin-bottom:10px}
  .skillgrid{grid-template-columns:repeat(4,1fr)}
  .skillgrid > *{border-bottom:1px solid var(--line)}
  .skillgrid > *:nth-child(4n){border-right:0}
  .skillgrid > *:nth-child(n+5){border-bottom:0}
  .mapgrid{grid-template-columns:2fr 1fr}
  .mapfig .fig{margin:0}
  .flow p.lab{margin:0 0 14px;color:var(--dim)}
  .flow p{font-size:15px}
  .flow a code{background:none;padding:0;font-weight:700;color:var(--fg);white-space:nowrap}
  @media (max-width:1080px){.skillgrid{grid-template-columns:1fr}
    .skillgrid > *{border-right:0;border-bottom:1px solid var(--line)!important}
    .mapgrid{grid-template-columns:1fr}
    .mapgrid > *{border-right:0}
    .mapgrid > .mapfig{border-bottom:1px solid var(--line)}}
  /* below 760px the drawing gives way to its narrow twin (gallop.css) */"""
    out = page(title="The skills · gallop",
               description=f"{COUNT_WORD} skills across {N_POSITIONS_WORD} positions "
                           f"on the method map, one position each.",
               root="../", url="skills/", active="skills/", body=body, extra_style=style)
    write(SITE / "skills" / "index.html", out, emitted)


# %% ---------------------------------------------------------- content pages


def build_content_page(stem, title, label, description, emitted):
    src = CONTENT / f"{stem}.md"
    if not src.exists():
        sys.exit(f"build: missing {src}")
    inner, items = anchor_headings(render(src.read_text()))
    inner = place_figures(stem, inner)
    # The title and the opening paragraph become a header band, so a content
    # page opens the way a skill page does: a label, the name, one description,
    # then the document. Lifted after the figures are placed, which key off the
    # headings and the paragraphs around them.
    h1 = re.search(r"<h1>(.*?)</h1>\n?", inner, re.S)
    lede = re.search(r"<p>(.*?)</p>\n?", inner, re.S)
    if not h1 or not lede:
        sys.exit(f"build: {src.name} needs a title and an opening paragraph")
    inner = inner.replace(h1.group(0), "", 1).replace(lede.group(0), "", 1)
    header = f"""<div class="band">
  <div class="cells pagehead">
    <div>
      <p class="lab kick">{label}</p>
      <h1 class="d" style="font-size:34px">{h1.group(1)}</h1>
      <p class="skdesc">{lede.group(1)}</p>
    </div>
  </div>
</div>"""
    contents = rail(items)
    body = (f'{header}\n<div class="band docgrid{"" if contents else " norail"}">{contents}'
            f'<div class="doc">\n{inner.lstrip()}\n</div></div>')
    out = page(title=f"{title} · gallop", description=description, root="../",
               url=f"{stem}/", active=f"{stem}/", body=body)
    write(SITE / stem / "index.html", out, emitted)


# %% ------------------------------------------------------------ README table


README_BEGIN = "<!-- skills-table:begin (generated by site/build.py; do not edit) -->"
README_END = "<!-- skills-table:end -->"


def readme_table(dirs):
    lines = ["| Skill | What it decides | Reach for it when |", "|---|---|---|"]
    for d in dirs:
        meta, _ = frontmatter(d / "SKILL.md")
        name = meta["name"]
        _, decides = POSITIONS[name]
        desc = meta.get("description", "")
        # The sentence runs to a period that ends it (followed by a capital or
        # the end), so "e.g." and "0.5" inside it do not cut it short.
        m = re.search(r"Use when (.*?)\.(?=\s+[A-Z]|\s*$)", desc, re.S)
        if not m:
            sys.exit(f"build: skills/{name} description has no 'Use when ...' sentence "
                     "for the README table")
        cells = [c.replace("|", r"\|") for c in (decides, m.group(1))]
        lines.append(f"| [`{name}`](skills/{name}/SKILL.md) | {cells[0]} | {cells[1]} |")
    return "\n".join(lines)


def build_readme(dirs):
    path = ROOT / "README.md"
    text = path.read_text()
    if README_BEGIN not in text or README_END not in text:
        sys.exit(f"build: README.md is missing the {README_BEGIN} ... {README_END} block")
    block = f"{README_BEGIN}\n{readme_table(dirs)}\n{README_END}"
    new = re.sub(re.escape(README_BEGIN) + r".*?" + re.escape(README_END), block, text, flags=re.DOTALL)
    return path, new


# %% -------------------------------------------------------------------- main


def main(argv=None):
    ap = argparse.ArgumentParser(description="build the generated half of the site")
    ap.add_argument("--check", action="store_true",
                    help="fail if committed output differs from a fresh build")
    a = ap.parse_args(argv)

    global CHECK_ONLY
    CHECK_ONLY = a.check
    targets = [SITE / "skills", SITE / "knowledge", SITE / "loop", SITE / "install", SITE / "about"]

    dirs = skill_dirs()
    emitted = []
    for d in dirs:
        build_skill_page(d, emitted)
    build_skills_index(dirs, emitted)
    build_content_page("knowledge", "The knowledge ceiling", "The ceiling",
                       "What the return desk files: the belief, the knowledge entry and the prior "
                       "record that the next lookup reads.", emitted)
    build_content_page("loop", "The loop", "The operating layer",
                       "Route, brief, file: how a request travels through the skills and how its "
                       "result comes back through the return desk.", emitted)
    build_content_page("about", "About", "The project",
                       "Why gallop routes, briefs and files, and who it is for.",
                       emitted)
    build_content_page("install", "Install", "Setup",
                       "Install the Claude Code plugin, or copy the skill directories into your agent.",
                       emitted)
    readme_path, readme_new = build_readme(dirs)

    if a.check:
        stale = [str(f.relative_to(ROOT)) for f, c in RENDERED.items()
                 if not f.exists() or f.read_text() != c]
        on_disk = {f for t in targets if t.exists() for f in t.rglob("*.html")}
        extra = sorted(str(f.relative_to(ROOT)) for f in on_disk - set(RENDERED))
        if readme_path.read_text() != readme_new:
            stale.append("README.md (skills table)")
        if stale or extra:
            sys.exit("build --check: stale or orphaned output, run python3 site/build.py "
                     "and commit:\n  " + "\n  ".join(stale + extra))
        print(f"check OK: {len(emitted)} generated pages current, README table current")
    else:
        readme_path.write_text(readme_new)
        print(f"built {len(emitted)} pages, refreshed README table")


if __name__ == "__main__":
    main()
