# Does the whale making feeding clicks identify a depth to approach?

2026-12-20 · @9yocat-rgb with OpenAI Codex · [T01](../theories/current/dive-intention.md)

**Exploratory transfer.** Keep [#100's forecast](buzz-depth-plan.md).
In [Norway in 2005](../theories/failed/buzz-depth.md) choosing the
companion with a buzz raised two-minute depth error from 40.53 to
43.39 m. Try to disprove the same prediction in the Gulf of Mexico
on 11 September 2002. Also ask whether moving the printed marks by
one pixel can change the conclusion. A separate 2019 comparison
is in progress. Do not score those whales here.

I read #100, #102 and the Gulf plot methods and related outcomes in
[#174](../theories/failed/gulf-ascent.md) and
[#199](../theories/failed/trio-choice.md), checked source documents,
hashes, captions, printed rates and tag metadata. No Gulf scores for
this rule seen. One previously studied encounter, distinct from #100.
No training, threshold search or splitting directions into separate days.

## What is knowable

Use [SWSS Year 1, S174G](../SOURCES.md#s174g-gulf-trio), GovInfo PDF
page 128, Fig. 5.7.6, Im12 SHA-256
`9502e0911167d043dd2e4a719bbc9123f0108d2c0b50a43028877f582d7ba528`.
Use the [#199 extractor](trio_choice.py), including its panel bounds,
color medians and 31/37 dark pixels. Three panels represent three
separately tagged whales. No assignment from synchrony. Triangles are
**candidate** rapid feeding series. Check against the text and printed
rates. A zero is no detected symbol. No inference of acoustic silence,
exact onset, direct path, individual pulse attribution or hearing.
The three panels share a local clock. A minute spans about three pixels.

At B's minute t require depth ≥50 m and consecutive readable depths
at t−2 through t+2 minutes, using the last two only for scoring.
Each other whale supplies its interval [t−2,t−1), the mean depth of
its two edges and presence of a candidate mark. Require both edges,
exactly one marked companion and predictions at least 10 m apart.
The one-minute buffer guards order but distance and travel time are
unknown. Forecast the recipient's depth at t+2.

Project B's present depth plus half its preceding two-minute change,
floored at zero. Move that estimate by up to 10 m toward each layer
separately. Shared averages the two estimates. Cue selects the marked
one, Swap the other. Predict lower mean absolute error with Cue.
Score Shared minus Cue in metres over informative recipient minutes.
Shared dive phase, prey, airgun exposure and B already approaching
the layer could all mimic success.

## Decision and challenges

Preserve #100's gate of ≥30 informative minutes and ≥5 per recipient.
At that coverage nonpositive saving defeats the rule on the plot.
Candidate only for ≥1 m saved, beating motion, Swap and the mean of
all circular rotations of marked identities among eligible minutes
within recipient, including zero. Require a positive saving for
each recipient, after omitting each local hour, excluding B already
moving toward the marked layer and shifting the two donor clocks
by ±1 minute. The newer comparison spends the buffer. Otherwise
inconclusive. No biological claim from a plotted estimate alone.

- Also report all single positives, both layers ≥50 m, nonoverlapping
  targets per B using each marked minute at most once (earliest t,
  panel order), and dropping each B. Compare to choosing the companion
  with more marked minutes in the **three minutes before** the cue bin,
  ties averaged, with both histories covered. Check windows outside
  the [#174](gulf-ascent-plan.md) exposure interval separately.
- Repeat at 36/37 pixels. At fixed detected columns, allow each column
  to move left or right by one pixel or stay. Rebuild occupied minutes,
  all affected recipients and eligibility together. Find minimum and
  maximum possible mean saving over nonempty schedules and minimum
  support by recipient. A sign spanning zero or a possible coverage
  failure prevents a robust directional conclusion under this model.
  Keep the original result. This checks mark timing alone.
- Reproduce the 2005 score from [S23](../SOURCES.md#s23-norway-sonar-states)
  and [S95T](../SOURCES.md#s95t-norway-deployment-clocks). Freeze code
  before the first Gulf forecast. Independently recount the Gulf cases
  from source and test the bounds on exhaustively enumerable examples.

Run `python -I experiments/buzz_depth.py CSV` and
`python -I experiments/gulf_layer.py PDF --rows`. Report exclusions,
hits and losses, panel and minute locators, predictions, observed
depth and errors. Overlapping windows, panels and alternative readings
are not independent observations. Seek original time-stamped marks
and pressure on several synchronized trios for a biological test.
