# Propensity versus uplift

Two models that look alike on a dashboard and target different people.

## The four kinds of unit

Cross whether a unit responds without the treatment with whether it
responds with it:

| | Responds if treated | Does not respond if treated |
|---|---|---|
| **Responds if untreated** | Sure thing | Sleeping dog |
| **Does not respond if untreated** | Persuadable | Lost cause |

The treatment only earns its cost on persuadables. It is wasted on sure
things, wasted on lost causes, and harmful on sleeping dogs, the users a
retention email reminds to cancel.

A **propensity model** estimates the chance of the outcome. Its top decile
is full of sure things (about to convert anyway) or, for a churn model,
lost causes (leaving whatever you send). Persuadables sit in the middle of
the list, where a top-k policy never reaches them.

An **uplift model** estimates the difference the treatment makes: the
chance of the outcome if treated minus the chance if not, per unit. Its
top decile is the persuadables, and its bottom decile, when negative, is
the sleeping dogs, the people the campaign should skip.

## What uplift needs

Randomised rows. Every unit in the training data was assigned the
treatment or the control at random, and the outcome was logged for both
arms. That is the only data in which the arm is independent of everything
else about the unit, so the model can learn the difference rather than the
targeting.

Observational rows cannot supply it. If marketing sent the offer to
whoever looked risky, the treated and untreated units differ in exactly
the ways that predict the outcome, and a model fit on them learns
marketing's rule. It will confidently reproduce last quarter's targeting.

If no randomised data exists, the experiment comes first: a
pre-registration (`designing-experiments`) that randomises the offer
across the eligible population, logs exposure, and runs long enough for
the outcome to mature. The uplift model trains on those rows. The
experiment doubles as the impact read of the untargeted campaign, which is
the baseline the model later has to beat.

How the model is fitted matters less than how it is validated, and the
model brief leaves the construction to the team's tool.

## What an uplift result must show

- **The Qini curve on the randomised rows.** It ranks the rows by score,
  targets the top share, and counts the outcomes gained over what the
  control rate predicts for that many units. The diagonal is random
  targeting; the area above it is the model's value.
- **Where the curve peaks.** A curve that rises, peaks and falls says the
  bottom of the list holds sleeping dogs: targeting stops at the peak, not
  at a round percentage.
- **No propensity metrics in its place.** Precision at k, AUC and
  calibration measure the chance of the outcome. Reported for an uplift
  model they measure the wrong thing.

## When propensity is still the right model

When the question is who will do something rather than whom to treat:
fraud scoring, demand at a location, support routing, capacity. Nobody
intervenes on the unit scored, so the correlation the model learned is
the one that holds. The line to draw: if the score decides who receives a
treatment meant to change the outcome, the model has to be uplift.
