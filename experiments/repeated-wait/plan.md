# Does the other click set the next deadline?

@9yocat-rgb with OpenAI Codex · 21 December 2026 · [T02](../../theories/current/shared-rhythm.md)

Two regular sonar trains can sound like a dialogue. Suppose a click
on path A is followed 350 ms later by one on path B. After the next
A click, will B repeat that wait, or stay on its own beat? This is
a timing test on candidate sperm whale search clicks. A and B are
local paths. Neither an identity nor hearing is assumed.

## Freeze before inspecting sound

Use Rychen et al., [WhaleSonic S09](../../SOURCES.md#s09-whalesonic),
bottom FLACs, A1 as reference and A2 and A3 as witnesses. Same
triangle as [#70](../../theories/current/bottom-pressure.md). Its
level test and [#29](../../theories/current/array-pace.md) on buoys
are known. [#301](https://github.com/DenisSergeevitch/whales2human/pull/301)
tested moving toward the middle of a gap. [F01](../../theories/failed/rapid-invitation.md)
and [#68](https://github.com/DenisSergeevitch/whales2human/pull/68)
show why we must check orders at different receivers. I saw their
reports, #70's method, field notes, sensor geometry and timing
documentation. No waveforms, matches or scores for this rule yet.

- Develop detection on **19 and 21 December 2023, 22:00 UTC**,
  ten minutes each. Selected for known pairs in #70. Use 19 December
  22:10 and the simultaneous [S87M](../../SOURCES.md#s87m-norway-annotations)
  human species marks on the buoy recording as a separate check on
  attribution. Never assume a mark on a buoy is a mark on the bottom.
- Transfer once on the same UTC ten minutes of every date from
  1 December 2023 through 10 January 2024 except #70 dates
  (December 16–22 and 29, January 4) and the dated F01 case
  (January 2). Keep all dates including empty ones, all views and
  fragments together. Some dates were used elsewhere on other
  recordings. This is exploratory reanalysis with dates held out
  here, not a replication claim. No learned forecast.
- Require distinct stable pairs of delays on the triangle before
  using interleaving. Reject shared or ambiguous peaks, implausible
  delays and simple delayed copies. Fix the detector, competing
  peak checks and timing precision in this record before scoring
  development. Cross-check source shape within paths and displace
  a witness as a false-match check. Other species, echoes and
  switches may remain. Missing detections cannot establish silence.

## Prediction and challenge

Look for two paths each with at least four consecutive marks, last
three intervals 0.35–1.5 s, each within 15% of its own median.
At the reference the last two marks on each must read b−1, a0,
b0, a1 in that order. Use the first eligible A after b0, once
per b0. At a1 + 250 ms, having allowed for the witnesses, predict
the first verified B return at the reference by b0 + 2 s.
Abstain at recording edges, if the return has already begun at
the reference or either main prediction is due, and report missing
or disputed follow-up. Never match a return by the forecast.

- Own clock predicts b0 plus B's last interval. Repeating the
  previous wait predicts a1 + (b0 − a0), exactly b0 plus A's last
  interval. This equivalence matters. A win can also come from
  shared pace or two independent clocks selected for alternation.
- Compare absolute errors in ms on identical returns. Positive
  saving favors the repeated wait. Also use B's three-gap median,
  a shared-pace forecast averaging both prior medians (A's before
  a1 when available), and A's preceding interval in place of its
  new one. Rotate the A intervals within local recording blocks
  keeping the B histories and outcomes fixed (999 draws, add one).
  Report wins, ties, losses, all misses and single-path influence.
- Test each proposed link at **all three** sensors. A direct acoustic
  reply cannot arrive before its cue at any one of them. Report
  conflicting orders with a 10 ms margin, near ties, returns
  already seen on another sensor and the subset still in order.
  Check dependence on hidden intervening marks, near-doubled gaps,
  and one long run. A consistent order cannot demonstrate reception.

Give each transfer date with scores equal weight. Require at least
three dates with ten scores each and 40 scores total. With that
support a nonpositive mean saving against B's last gap retires this
rule. A candidate requires ≥2 ms saved, a win against all comparisons,
positive gains after dropping each date, positive lower end of a
95% date bootstrap interval, rotation tail ≤.05 and a gain surviving
the order and assignment checks. Otherwise inconclusive. A direct
order contradiction can still rule out that one proposed exchange,
conditional on the marks. Do not equate any result to communication.

Planned replay with Python, NumPy, SciPy and SoundFile, source files
and outputs outside the checkout. Publish hashes and exact commands.
Independently reconstruct the key counts, orders and predictions.

```sh
python -I experiments/repeated-wait/analyze.py "$D" --details
```
