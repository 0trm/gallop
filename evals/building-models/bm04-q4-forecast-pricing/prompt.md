---
description: 'building-models worked table: "Forecast Q4 signups. New pricing lands in November."'
expected_outcome: 'two objects: A forecast under no change, and the pricing effect as a causal question'
tags: [building-models]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Can you forecast signups for next quarter? Finance needs the number for next quarter's budget. Heads-up: the new pricing lands halfway through that quarter.
