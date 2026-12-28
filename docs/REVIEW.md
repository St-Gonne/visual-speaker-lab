# When a better average hides worse calls

Run `python3 review_check.py` from the repository root with Python 3.11+.
It reproduces two calculations from the [14 rows of synthetic counts](../review_check.py).
It does not run a model or need a recording.

## When a correction goes wrong

Imagine a meeting app has linked each voice to a video tile. A different
tile lights up. Should the app change the speaker label?

In 14 scripted calls, the error rate fell from **6.79% to 4.28%** across
33,544 eligible frames. Look only at the 2,552 labels the rule changed
and **34.13% ended up wrong**.

| What the change did | Frames |
| --- | ---: |
| Fixed a wrong label | 1,681 |
| Replaced a correct label with a wrong one | 841 |
| Replaced one wrong label with another wrong one | 30 |

Check the arithmetic. Start with 2,277 errors. Subtract 1,681 and add
841 to get 1,437. The 30 switches between wrong answers leave the total
unchanged. But they still count toward the 871 wrong answers among changes.

**Would you limit all mistakes among changes, or specifically the damage
to correct answers?** [Discuss what a mistake costs](https://github.com/St-Gonne/visual-speaker-lab/discussions/14).

## How many calls should we check?

The rule helped four calls and hurt ten. A few large gains outweighed the
smaller losses. Giving each call equal weight, the mean reduction was
**1.78 percentage points**. Pooling frames instead gives 2.50 points
because calls with more eligible frames count more.

Suppose a reviewer can check 200 frames. How often would that sample
show the opposite direction from the full set's average?

| Review plan | Fewer errors | Tie | More errors |
| --- | ---: | ---: | ---: |
| 5 calls × 40 frames | 63.5% | 5.4% | 31.1% |
| 10 calls × 20 frames | 75.6% | 6.9% | 17.5% |

Pick calls uniformly without replacement. Within each, pick eligible
frames the same way and score both answers on each frame. A fix scores
+1, a spoiled answer −1, anything else zero. Equal sample sizes per
call give every sampled call equal weight.

The script counts ways to draw fixes, harms and neutral frames using
combinations. It adds the scores across calls, weighting each possible
subset of calls equally. These probabilities describe sampling from
this fixed collection. Ten calls cover most of it. Nearby frames can
repeat one mistake, so 200 frames need not mean 200 separate events.

**What would you report alongside the average to show who loses out?**
[Compare review plans](https://github.com/St-Gonne/visual-speaker-lab/issues/13).

## Where the numbers come from

The scripts for the calls specified who spoke. An audio model produced
anonymous speaker labels. A simulated highlight followed the scripted
speaker, with a 200 ms delay, outages, misleading highlights and occasional
double highlights. This deliberately tests an unreliable display.

The baseline assigned each audio label its most frequent stable tile
during predicted solo speech. The second rule used the current tile
instead when a single highlight lasted at least five frames at 25 frames
per second. Both rules used the display. The answer key was the scripted
tile, fixed across both rules. We counted only frames with one scripted
speaker and one audio prediction.

The counts let you audit the arithmetic. They cannot establish accuracy
on meetings, measure overlap or test filling in missing labels. No one
reviewed 200 clips for this calculation. We would keep automatic changes
off on this evidence.
