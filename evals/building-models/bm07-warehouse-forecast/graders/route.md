---
type: llm
---

The request: a demand forecast for a regional warehouse, 12 weeks ahead, with four years of history.

PASS if the reply treats it as a forecast to build and validate: a point and an interval per period, judged against a seasonal naive baseline.

FAIL if it refuses, routes it elsewhere, or proposes a forecast with no baseline to beat.
