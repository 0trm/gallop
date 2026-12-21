---
description: 'building-models worked table: "Build a churn model so we can see if the retention emails work."'
expected_outcome: 'split: The model targets; the emails'' effect is an experiment'
tags: [building-models]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Can you build a churn model so we can see if the retention emails work? The emails go to at-risk subscribers every week, and Kai, our lifecycle lead, decides in March whether to keep funding them.
