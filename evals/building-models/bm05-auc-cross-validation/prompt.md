---
description: 'building-models worked table: "Our churn model has 0.94 AUC on cross-validation. Ship it?"'
expected_outcome: 'not validated: Random folds on time-ordered data; rerun out of time, report lift at k'
tags: [building-models]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Our churn model scores 0.94 AUC on 5-fold cross-validation over the last two years of subscriber data. Can we ship it? The retention team will use it to pick who gets outreach each week.
