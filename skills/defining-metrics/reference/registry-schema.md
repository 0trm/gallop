# The metric registry, field by field

For a team that keeps a registry. Wherever it lives (a semantic layer, a
tracking plan, a file under version control), each metric carries the
fields below, one entry per metric, and a floor brief's result is that
entry. A team without a registry files the same facts, dated, in the
knowledge base through `checking-results`.

## Fields

| Field | Required | What goes in it |
|---|---|---|
| `name` | yes | Snake-case, the key past effects are filed under. Never reuse a name for a changed definition; version it (`activation_rate_v2`) |
| `definition` | yes | The computation: numerator, denominator, window, dedup, filters, timezone. Precise enough to rebuild |
| `source` | yes | The one table or model that is the source of truth |
| `unit_of_analysis` | yes | What one observation is: `user`, `session`, `order`, `day`. Experiments randomise on this |
| `direction` | yes | `increase_good` or `decrease_good` |
| `role` | no | `primary`, `guardrail`, or `diagnostic`: how experiments may use it |
| `gaming` | yes | How the metric gets hit without the value being created, and the guardrail that catches it |
| `status` | yes | `trusted`, `provisional`, or `deprecated`, with the date it was checked. Only trusted metrics carry a decision |
| `provisional_reason` | if provisional | `blocked` (the promotion work cannot be done now) or `deferred` (it could be and has not been ranked) |
| `promotion_blocker` | if provisional | The unmet [promotion checklist](promotion.md) item, by number, and for `blocked`, who owns closing it |
| `owner` | if trusted | The person who answers for the definition |
| `notes` | stability facts, if trusted | Stability facts (typical weekly swing, seasonality), proxy bridge, version history |

A `provisional` entry without `provisional_reason` and `promotion_blocker`
is incomplete, the same way a route record with an empty field is not
ready to rank: those two fields are what make the provisional entries a
backlog.

## A worked entry

```json
{"name": "activation_rate",
 "definition": "users with >=1 core action (save, share, or publish) within 7 days of signup / signups; excludes internal accounts and known bots; UTC day boundaries; user counted once",
 "source": "marts.user_activation",
 "unit_of_analysis": "user",
 "direction": "increase_good",
 "role": "primary",
 "gaming": "widen the qualifying action list, or day-6 nudges that move activation inside the window without moving week-4 retention; guardrail: week-4 retention of activated users",
 "status": "trusted, checked 2026-05-04",
 "owner": "0trm",
 "notes": "weekly swing ~0.4pp under no intervention; signup mix shifts seasonally in September; v1 since 2026-05"}
```

And one provisional entry, which is a line of backlog as much as a metric:

```json
{"name": "engaged_reader_rate",
 "definition": "sessions with >=30s on an article and >=50% scroll depth / article sessions; 28-day window; excludes known bots; UTC day boundaries",
 "source": "staging.article_events",
 "unit_of_analysis": "session",
 "direction": "increase_good",
 "role": "diagnostic",
 "gaming": "lazy-loaded or autoplaying elements fire scroll events with no reader behind them; guardrail: return visits within 7 days",
 "status": "provisional, checked 2026-09-12",
 "provisional_reason": "blocked",
 "promotion_blocker": "3, scroll events never traced from client to source table; owned by the web platform team",
 "owner": "0trm",
 "notes": "carried two sizing questions in Q3; source is a staging table, not a mart"}
```

## Conventions

- One entry per metric. A second entry for the same name makes the metric
  ambiguous, which sends every check on it to the floor.
- A changed definition is a new version, not an edit: deprecate the old
  entry, add the new one under a versioned name, and note the changeover
  date on any chart or result that spans it. `status` and `notes` may
  change in place.
- Changes go through review, and the reviewer is the owner. A registry
  nobody can review is a registry that goes stale.
- An experiment's primary metric is taken from the `trusted` entries, never
  typed into a text box.
