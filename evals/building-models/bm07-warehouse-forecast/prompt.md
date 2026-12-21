---
description: 'building-models worked table: "Build a demand forecast for the regional warehouse."'
expected_outcome: 'forecast: Beat the seasonal naive or ship the naive; intervals widen with horizon'
tags: [building-models]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Can you build a demand forecast for the regional warehouse? Rita in operations sets weekly stock orders from it, 12 weeks ahead. We have four years of daily order history.
