# Dashboard brief

Written for the BI tool data engineering owns, for a recurring number that
does not exist yet. A number that already exists gets its link instead. The
header comes from the route record (`routing-questions` defines each
field); the must-show list is what `checking-results` holds the build to.

```text
DASHBOARD BRIEF   <the recurring number, and the review it serves>

ROUTE             <door · sub-type · path taken>
DECISION          <who decides what from it, at what cadence; what a move would change>
KNOWN             <the dashboards and numbers that exist already, linked, or "none found">
TRUST             <each metric's status, and the date it was checked>
READ-BACK         <when the build is checked, and who brings it>

GATHERS
  decision        <the decision it serves and its cadence; none means the backlog>
  owner           <the person who acts on it · the data engineering owner of the build>
  metrics         <each metric, as defined on the floor: trusted, or a floor brief first>
  usual swing     <each metric's usual week-to-week swing>
  alert rule      <the move that fires an alert, set against that swing, and who receives it>
  retire-by       <the date it is reviewed>

MUST SHOW
  [ ] each tile names the decision it serves
  [ ] only trusted definitions, each linked to where it is defined
  [ ] alerts fire at the stated swing
  [ ] a review booked on the retire-by date, and removal if nobody decides from it

COMES BACK        its alerts arrive at routing door B as "metric moved"
```

A tile with no decision is cut before it is built, not after it goes
stale. A dashboard earns its place only while someone decides from it; the
retire-by review is where that is checked, and removal is the default
answer when nobody can name the decision.
