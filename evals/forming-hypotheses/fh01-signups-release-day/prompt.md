---
description: 'forming-hypotheses worked table: "Signups dropped 18% since Tuesday. Root cause by tonight?"'
expected_outcome: 'the floor first: Every funnel step fell together on a release day with flat step rates; tracking or arrivals, not the flow'
tags: [forming-hypotheses, defining-metrics]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Signups dropped 18% since Tuesday, which was a release day. Every step of the signup funnel fell by about the same share, and the step-to-step conversion rates look flat. Root cause by tonight? I'm the growth PM, and I decide whether the team drops its sprint to work on signup.
