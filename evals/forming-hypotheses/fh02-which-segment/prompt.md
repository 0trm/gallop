---
description: 'forming-hypotheses worked table: "Conversion fell from 3.5% to 3.2%. Which segment did it?"'
expected_outcome: 'decompose first: If the mix shifted, no segment did it; rank by contribution, declare the cuts'
tags: [forming-hypotheses]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Site conversion fell from 3.5% to 3.2% month over month, a bigger move than we normally see. We already checked tracking and it matches the order database. Which segment did it? I want to send the fix to the right team.
