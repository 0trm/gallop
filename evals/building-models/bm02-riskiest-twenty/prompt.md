---
description: 'building-models worked table: "Score users by churn risk and send the riskiest 20% the discount."'
expected_outcome: 'uplift, not propensity: Sure things and lost causes top a propensity list; randomise the offer first'
tags: [building-models]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Plan for Q1: score every subscriber by churn risk and send the riskiest 20% a 30% discount. Can you build the scoring? Lee in finance approves the discount budget next week.
