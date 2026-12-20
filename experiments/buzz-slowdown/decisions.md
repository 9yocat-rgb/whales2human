# Decisions · T-402

## Before forecasts

[First commit](https://github.com/9yocat-rgb/whales2human/commit/999d00297e9938127748818854a1ef4f0d781d45)
and [draft #402](https://github.com/DenisSergeevitch/whales2human/pull/402)
preceded pairing any click feature with B's outcome. I used published
scores, inspected field definitions, headers and time and position
coverage. S148M has no coordinates on any of the three 2005 tags.
S299R will supply an estimated track check for 2017 only.

**Replace the half-second movement inputs before scoring.** On
the three development tags I checked whether the half-second bins
were available at fixed times. All 10,077 full bins agreed with
independent detection counts. But the first partial bin was 10 ms
plus the remainder of the *eventual* audited duration modulo 500 ms
in all 125, 191 and 217 series with bins. The final edge fell 10 ms
past the marked end. A 7.6 s mark began with 110 ms and a 7.2 s mark
with 210 ms. Forty marks longer than five seconds had no bins.
Even choosing only completed bins would require an end-dependent
schedule. No score using the planned binned motion has been computed.

Use [S148M](../../SOURCES.md#s148m-norwegian-minute-records)
instead. At each onset take the latest minute start at or before it,
first depth there and changes from the two preceding boundaries.
Use only completed minutes for stroke, pitch, regular clicking and
buzz count. Require two complete minutes in the wearer's own record.
Use the team's recording clock and keep the original joint windows
for the forecast. This costs sub-minute motion resolution. Use S243C
detections in fixed onset-relative intervals as planned. No later
quality or class filter. Keep dates, score, cue and thresholds fixed.

**Test the clock problem separately.** Before checking any other
deployment, predict the same remainder rule for *every* buzz with
an exact onset match and a following full bin inside the release
window, allowing its 10 ms overhang. Compare against assigning the
next such width cyclically within tag, by start time. Count missing
bins, singletons, wrong remainders and tags. One exception disproves
an exact rule. Test on all 21 other tags first, keeping the four
2017 test tags sealed until the forecast run. Only the measurement
check uses those 21 tags. No cross-tag inference about behavior.
Also check the arithmetic consequence at age 9.9 s. With duration
in tenths, any ending in (9.9,10] requires first width 10 ms if
the rule holds. Count misses and false alarms beside rotated widths.
This uses hindsight and cannot be a legitimate forecast.

**Other pre-score checks.** Keep repeated B histories together by
wearer, recompute after retaining only the first B per donor, and
break down by B already slowing versus stable or faster. Check
estimates on prefixes without clipped detections. Check the original
T-246 timing with audited ends and last available individual
detections separately. A positive timing margin cannot show hearing.

The first `phase.py` run stopped before comparison on unassigned
`NA` rows in `btab`. Skip and count rows with all named fields
missing. No change to eligibility or the predicted remainder.
