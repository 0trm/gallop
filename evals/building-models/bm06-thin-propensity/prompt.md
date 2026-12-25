---
description: 'building-models worked table: "We have 300 conversions a month and three months of history. Build a propensity model."'
expected_outcome: 'not fundable: Too few outcomes to separate a model from the base rate; hand back a rule'
tags: [building-models]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

We get about 300 conversions a month from roughly 60,000 visitors, and we only started tracking leads properly three months ago. Can you build a propensity model so sales knows which leads to call first? Omar, our sales lead, wants it live next month.
