# Can audio and video agree on the wrong speaker?

Imagine a call app uses the loudest microphone to highlight a video box.
Someone types loudly while a colleague speaks. The audio system picks the
typist. The highlighted box points to the typist too.

Counting that highlight as a second vote can make one mistake look like
two independent observations. A different signal, such as visible mouth
movement, might help. It could also be misleading.

## Two systems, exactly the same headline scores

Imagine 100 decisions, each with two possible speakers and one correct answer.
Each system gets 90 right. Here are two different ways that could happen.

| Out of 100 decisions | Same mistakes | Different mistakes |
| --- | ---: | ---: |
| Both right | 90 | 80 |
| Only audio right | 0 | 10 |
| Only video right | 0 | 10 |
| Both wrong | 10 | 0 |
| Total | 100 | 100 |

Suppose we keep a label only when both systems agree.

- **Same mistakes.** We keep all 100 labels. Ten are wrong.
- **Different mistakes.** We keep 80 correct labels and leave 20 unknown.
  We avoid ten errors but give up ten correct answers too.

Both examples start with the same two scores. Neither score tells us
where the mistakes overlap. The numbers are invented to show this
difference. They say nothing about the accuracy of any real product.
With more than two speakers, two wrong answers may also disagree.

## What would change our minds?

Imagine you can check only a small part of a meeting. **How would you
test whether video corrects more mistakes than it introduces?**

Our starting plan is to compare the same moments twice, first with audio
alone and then with video available. Keep the reference answers separate
from the two systems. Include some randomly chosen moments where the
audio system felt sure, because otherwise we'd never see its hidden mistakes.

| Question | What to record |
| --- | --- |
| Did video help? | Wrong to right and unknown to right, separately |
| Did it harm? | Right to wrong and unknown to wrong, separately |
| Did we just hide mistakes? | Wrong to unknown and right to unknown |
| Was it worth the cost? | Extra computation and minutes of human review |

Count [all speech time](SCORING.md), including overlaps. Compare results
call by call. A thousand nearby frames from one call don't give us a
thousand independent meetings. If we check uncertain moments more often,
we need to account for that when estimating results for the whole call.

## When the sample gives the opposite answer

In this [invented example from HRtech-lab](https://github.com/St-Gonne/visual-speaker-lab/discussions/16#discussioncomment-20756807),
we draw seconds uniformly at random within each group, without replacement.
All 100 seconds have independent reference labels. No guess changes to or
from unknown in this example.

| Audio confidence | Seconds in call | Checked | Wrong to right | Right to wrong |
| --- | ---: | ---: | ---: | ---: |
| High | 90 | 10 | 0 | 1 |
| Low | 10 | 10 | 3 | 0 |

The checked sample gains two correct seconds. But each checked high-confidence
second represents nine seconds, while each low-confidence second represents
only itself. Our estimate for the call is **3 × 1 − 1 × 9 = −6 correct seconds**.
One observation drives that reversal. Check more high-confidence seconds
before concluding that video hurts.

For [the ten-check question](https://github.com/St-Gonne/visual-speaker-lab/issues/13),
the budget and goal differ. If we only want the change in wrong labels,
identical guesses contribute zero even when both are wrong. Draw ten of
the twenty disagreements uniformly without replacement. Count each sampled
change twice to estimate the total. A wrong guess becoming unknown removes
an error but earns no correct answer. Report those transitions separately.
To estimate errors left across the call, sample agreements too.

If the border itself is the only evidence for a reference answer, leave
that second unscored and report the missing duration. Keep it separate
from a system choosing “unknown” on a second we can score.

**A useful contribution:** propose a way to pick moments to check, explain
how to score them fairly and give one situation where your method would
fail. A tiny invented table is enough. [Check for an existing discussion](https://github.com/St-Gonne/visual-speaker-lab/issues?q=is%3Aissue+audio+video)
before opening a new one. No recordings or real transcripts, please.
