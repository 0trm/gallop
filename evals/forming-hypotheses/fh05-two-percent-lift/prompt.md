---
description: 'forming-hypotheses worked table: "Is a 2% lift on checkout worth a quarter of engineering?"'
expected_outcome: 'size it: Ceiling, anchored estimate, MDE; the verdict is a number against a cost'
tags: [forming-hypotheses]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Is a 2% lift on checkout worth a quarter of engineering? Checkout handles about 40,000 orders a week at a $60 average order value. I'm deciding Q2 staffing.
