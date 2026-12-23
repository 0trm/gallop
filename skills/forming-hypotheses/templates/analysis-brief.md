# Analysis brief

Written for the team's product analytics notebook, before the first query.
The header comes from the route record; `checking-results` holds the output
to the must-show list.

```text
ANALYSIS BRIEF    <what moved or what is sized, in one line: metric, direction, size, window>

ROUTE             <in words: what came in · what kind it is · why it lands here>
DECISION          <who decides what, by when; what each answer would change>
KNOWN             <what the lookup found, linked, or "none found">
TRUST             <the metric's status, or the light check's result, and the date>
READ-BACK         <when the result comes back, and who brings it>

GATHERS
  move            <the move against a baseline that could have been wrong: same period last year, trend, season>
  usual swing     <the metric's week-to-week standard deviation over the last year, or the shorter history there is, eight weeks at least, its length stated>
  shipped         <every release, tag, app version, consent or filter change in the window>
  cuts            <the dimensions and levels planned, counted in advance: N cuts>
  sizing          <the surface's traffic · past effects on this metric, or "none on record" · the change's cost>
  usage read      <the feature's exposure, the base every rate divides by · the questions set before launch>

MUST SHOW
  [ ] the floor checks run: raw volumes by day, what shipped, a source-of-truth count, the calendar, any change to the definition
  [ ] mix and rate summing to the change, and the funnel step carrying most of it
  [ ] every cut examined, counted, beside the false-discovery adjustment
  [ ] sizing: the ceiling, the anchored estimate (or "unanchored"), the MDE at this traffic,
      the assumptions as line items, the cost beside them
  [ ] a usage read: usage against the feature's exposure, never against all users
  [ ] the verdict, with no effect size claimed: the floor first · noise · a hypothesis · too small to test
  [ ] a hypothesis written as: if we change X, metric Y moves by about Z, because W

OPEN              <each line nobody has answered, and who fills it, or "none">

COMES BACK        checking-results files a knowledge entry; a hypothesis also goes to routing door C at stage 2
```

One brief per question, attached to the question issue. A line that does
not apply says "none" and why (a usage read has no sizing line). If a floor
check is live, the output stops there and the question goes to a floor
brief.
