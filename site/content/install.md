# Install

As a Claude Code plugin, for every session:

```
/plugin install gallop --marketplace 0trm/gallop
```

The seven skills then load as `gallop:<name>`. Update with
`claude plugin update gallop@gallop`.

A skill is a directory of markdown, so any agent can take it as files. Clone
the repo and copy all seven into your agent's skills folder:

```
git clone https://github.com/0trm/gallop
mkdir -p .claude/skills
cp -r gallop/skills/* .claude/skills/
```

Or copy one, by its name on [the skills page](../skills/):

```
cp -r gallop/skills/checking-results .claude/skills/
```

Works with anything that reads Agent Skills, and reads fine as prose:
each `SKILL.md` is the procedure, the `reference/` files one level down are
the depth, and the `templates/` files are the briefs.
