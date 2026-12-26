# When should we look at a video frame?

A transcript has an uncertain moment. Should we spend a scarce video check
there or keep looking at regular intervals? This experiment tests the choice
with a fixed budget. It uses only invented times. Run from the repository root
with Python 3.11 or later.

```sh
python3 sampling_check.py
```

## The experiment

We can look 12 times in 12 seconds. A hit means at least one look lands
inside a visible cue, including its start and excluding its end.

- **Uniform** takes one look per second.
- **Guided** keeps one look every two seconds and spends six looks 100 ms
  after six audio alerts. Five alerts precede a cue by exactly 50 ms, one
  is false and two cues get no alert. This deliberately favors good timing.
- **Guided with lag** keeps the same looks and moves all visible cues 150 ms
  later. The uniform average stays the same across phases.
- **Missed alerts** isolates the two cues without an alert in the original
  guided run. It shows what the overall average hides.

| Cue length | Uniform | Guided | Guided with lag | Missed alerts |
| --- | ---: | ---: | ---: | ---: |
| 100 ms | 10.0% | 72.9% | 5.0% | 5.0% |
| 300 ms | 30.0% | 75.7% | 15.0% | 15.0% |
| 800 ms | 80.0% | 82.9% | 48.6% | 40.0% |

The [script](../sampling_check.py) enumerates every starting offset on a
10 ms grid within a sampling period. An offset is shared by all periodic
looks in one run. A collision moves the periodic look to the next free
grid point in the same period. Each cell counts hits divided by all
event-offset pairs for that column. The offsets reuse the same timeline.
They are not independent calls or a basis for confidence intervals.

## Check one result by hand

With a uniform random phase, a single continuous 300 ms cue covers 30 of
100 possible offsets at one look per second. More generally, for an
unclipped cue of length L and regular spacing T on this grid, the chance
of seeing it is `min(1, L / T)`. There is no exponential jump in this model.

The guided schedule catches five cues directly. The other two only get
the slower periodic check. For 300 ms cues that gives
`(5 + 2 × 0.15) / 7 ≈ 75.7%`. When the visible response lags, those
targeted looks can arrive too early. A late false alert or an unrelated
nearby look can also happen to land on a different cue.

## Decision and open question

Keep a periodic fallback. Before relying on alerts, measure lag and the
cost of missing unflagged speech. A frame inside a cue may still show
[the wrong tile](PROGRESS.md). A fixed number of timestamps also says
nothing about decoding cost, model time or power use.

**Can you improve the worst case with the same 12 looks?** Propose a timing
rule using only the alerts available so far and the clock. Give one reason
it could fail. Compare all three widths at both delays, including the two
unflagged events. Report the lowest coverage across those conditions.
Do not tune to the hidden onsets. A fresh timeline should test any promising
idea. A worked example on paper is welcome. No private media is needed.

[What clue would you look for if the first voice never stops?](https://github.com/St-Gonne/visual-speaker-lab/discussions/15) A short example in the discussion is welcome.
