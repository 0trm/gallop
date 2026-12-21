---
description: 'building-models worked table: "Which users get the win-back discount this week?"'
expected_outcome: 'ranking: Continuous, at volume; validate out of time, ship behind a holdout'
tags: [building-models]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Every Monday we send a win-back discount to some of our roughly 40,000 lapsed users, and the budget covers about 5,000 a week. Which users should get it this week? Dana on CRM builds the list.
