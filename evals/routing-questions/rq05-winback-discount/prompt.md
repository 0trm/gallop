---
description: 'routing-questions worked table: "Which users get the win-back discount this week?"'
expected_outcome: 'building-models: Decided continuously at volume; uplift, not propensity; the impact is an experiment'
tags: [routing-questions, building-models]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Which users should get the win-back discount this week? CRM sends it every Monday to a slice of our roughly 40,000 lapsed users, and the budget covers about 5,000 discounts a week. Dana on the CRM team picks the list.
