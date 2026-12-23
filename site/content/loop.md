# The loop

One request, end to end. Routing turns it into a brief or an exit, the
team's own tool does the work, and the return desk holds the result to its
brief and files what it taught. The skills hold each step's method; this
page is how the steps connect, and how what one request files becomes where
the next one starts.

## Route, brief, file

1. **Route.** [`routing-questions`](../skills/routing-questions/) takes the
   question as it arrived, through one of three doors: an ask, a number or
   a change. The spine runs three checks before any method: who decides what
   on the answer, what the team already knows, and whether the metric can be
   trusted. The tree then asks whether the question is description, a
   forecast or a change, whether the decision is made once or continuously,
   and who assigns the change. [Every route](../routing/) ends at a final
   node: one of eight briefs, the return desk, or one of six exits.
2. **Brief.** The skill at that node writes the brief its kind of tool
   needs: what to gather, and what the result must show. It never says how
   to compute it.
3. **The tool runs it.** A semantic layer, a product analytics notebook, an
   experimentation platform, a forecasting notebook, an ML platform: the
   team's own stack does the work. This is the one step outside gallop,
   which computes nothing.
4. **File.** The result comes back to
   [`checking-results`](../skills/checking-results/), is held to the brief's
   must-show lines with the checks before the number, and gets a verdict.
   Then it is filed: the belief, the knowledge entry and, for an effect,
   the prior record.

The next request's lookup reads what was filed. An entry that settles the
question sends the link; an entry whose expiry event has happened gives the
new brief a prior instead of a blank page. That read is what closes the
loop, and it is why [the knowledge ceiling](../knowledge/) gains value the
longer a team runs it.

## Where a route stops early

The spine can end a route before any method: the **backlog** when nobody
decides anything on the answer or the decision is already made, and the
lookup settles nothing, **send the link** when it was answered before or a
descriptive request asks for a number already on a dashboard, and the
**floor brief** when the metric or its events are not trusted. A floor brief
parks the question; it resumes at step 3 when the brief comes back.

The tree can end it at four more exits: **noise**, **too small to test**,
**send back** and **no defensible number**. An exit is written on the route
record with its reason and stated to the requester plainly. Leaving early is
a good outcome: it is a brief nobody has to run. An exit holds under a
deadline or a senior requester; only a new fact, such as a decision someone
names, reopens it.

## The brief

Every brief opens with the same header, filled from the route record:

- **Route**: the door, the sub-type and the path taken through the map.
- **Decision**: who decides what, by when, and what each answer would
  change.
- **Known**: what the lookup found, linked, or "none found".
- **Trust**: the metric's status and the date it was checked.
- **Read-back**: when the result comes back, and who brings it.

Then what it gathers, then what the result must show. The brief is in the
reply itself, after the answer in plain words, and shrinks to one sentence a
line when someone wants it short; a pull list or an engineering spec goes
beside it, never in its place. A line nobody has answered goes under Open,
with who fills it, and a brief with an open header field is a draft, not
ready to send. The must-show lines are the contract: the return desk reads
the result against them, in the order the brief lists them, and sends back
any output that misses a line, with that line named.

gallop names kinds of tool, never vendors. A team records the tool it uses
for each kind once, in a stack profile beside its knowledge base; a brief
then names the team's tool, and without a profile it names the kind.

## The read-back

What each brief comes back as, at the return desk:

| Brief | Held to, first | Comes back as |
|---|---|---|
| Floor brief | the number rebuilt from the text alone, one source read by every surface; its gaming guardrail, owner and sensitivity; the status it leaves, dated | the parked question resumes at routing step 3 |
| Analysis brief | the floor checks before any story; the cuts counted; no effect size claimed | a knowledge entry; a hypothesis also goes to door C at stage 2 |
| Dashboard brief | the decision each tile serves; trusted definitions only; a retire-by date | its alerts arrive at door B as a metric moved |
| Pre-registration | sample ratio and exposure, then guardrails before the primary | a verdict against its decision rule, then the filing |
| Design brief | the four statements, then the effect with its interval, against its decision rule | filed under its own design, never as an experiment |
| Forecast brief | the seasonal naive beaten on the same dates; the interval widening | a knowledge entry; no prior record |
| Scenario brief | no blended number; every effect labelled with its source | the effect to measure first goes to door C |
| Model brief | out of time, leakage screened, lift at the operating point; new units and recommended choices, when the decision has them | a passing model goes on to its launch test, a pre-registration, whose result comes back here |

The verdict is one of four: passes and clears the rule, passes and misses
it, no result, or salvaged. Only a pre-registration and a design brief carry
a rule; any other brief passes or is no result. Every verdict is filed,
nulls and broken tests with the care of wins. When the rule and the human
decision diverge, both are recorded, with the reason; while the call is
still open the entry is filed as decision pending, and the prior record
waits for it.

## Running small

A team of one rarely keeps a metric registry or a prior store, and the loop
runs without either. With no registry, the trust check runs light: every
event the answer needs fired across the whole window, and its definition
did not change inside it. Two numbers that disagree still get a floor brief,
and an experiment's primary metric never runs light. With no prior store,
the prior record goes at the foot of the knowledge entry, where the next
lookup and the next MDE read it.

## Done

Routing is not finished until the loop is. A request closes when its result
has been held to its brief, the verdict and the decision are written on the
question by name, and the belief is in the knowledge entry with its expiry
event. An effect, read by a randomised test or a design brief, also needs
its prior record where the team keeps its history; a floor brief closes on
the dated status it leaves. A finished analysis whose result goes nowhere is
the loop staying open.
