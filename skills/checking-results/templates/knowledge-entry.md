# Knowledge entry

One entry per question, in the team's knowledge base, attached to the
question rather than the feature ticket. Routing's lookup reads these, so
an entry is written for someone searching in a year.

```text
<The question, phrased so two answers were imaginable>

FILED             <date · surfaces · route record id · status: settled | decision pending: <who decides, by when> | superseded by <link>>

DECISION          <what changed on the answer, and who made the call: a named person, a named choice>
METHOD            <the brief it ran under and the design: experiment · its · did · synthetic_control · matching · iv · analysis · dashboard · forecast · scenario · model · no measurement; one line on why>
THE NUMBER        <the shrunk effect, unit, interval, n, dates; for a null, the interval and the MDE;
                   for a refusal, why no number exists; for a forecast, the point, the interval and
                   the baseline it beat, and the actual beside them once the window closes>
THE BELIEF        <the sentence that outlives the ticket: the lever, one step wider than the variant tested ("friction at payment",
                   not "the new card form"), its magnitude, conditions, and the event that expires it>
EXPIRES WHEN      <the concrete ship or shift that invalidates this entry; whoever ships it should trip over this line>
PROXY BRIDGE      <if the metric is a proxy: what this result is assumed to be worth in the outcome cared about; else "none">
DIFFERENTLY       <one or two lines: the design choice that cost a week, the covariate that should have been logged,
                   the segment that should have been registered>
COST              <traffic-weeks and the surface it occupied, so the next prioritisation knows what answers cost here>
HYPOTHESES OPENED <anything from unregistered cuts, phrased as next questions, not results; else "none">

PRIOR RECORD      <for an effect: its id in the prior store, or the record's fields, verbatim, when the team keeps none;
                   for any other result, "none">
```

Filing rules: one entry per question. Label it with every surface it
touches, so "every coupon question ever asked" is one search. Losses,
nulls, broken tests and refusals get the same care as wins. A number from
a provisional metric gets no entry: it is a hypothesis with an expiry,
stated on the question.
