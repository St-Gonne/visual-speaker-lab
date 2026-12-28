# Visual Speaker Lab

**The transcript got every word right. Did it credit the right person?**

Imagine someone says “I approve the extra $50,000” during a video call.
The screen highlights a listener just as they react. Should the meeting
notes say that listener approved the money?

Visual Speaker Lab studies one part of **meeting transcription** called
**speaker diarization** — working out who spoke when. We want to help
tools that already transcribe meetings decide when video can fix a speaker
label and when it's safer to say **“speaker unknown.”**

**What works today** — You can run offline Python experiments on
invented examples or read the results below. The demos don't record calls,
process meeting files, transcribe speech or identify people. We haven't measured
accuracy on real meetings in this public project.

## Start with a question

| Question | What we found in the example |
| --- | --- |
| [Can a highlighted video box tell us who spoke?](docs/PROGRESS.md) | Two cases look identical. The speaker differs. Waiting longer can't tell them apart. |
| [When should we check the video?](docs/SAMPLING.md) | An audio hint helped us catch brief highlights. A 150 millisecond delay reversed the advantage. |
| [How often did a correction go wrong?](docs/REVIEW.md#when-a-correction-goes-wrong) | 4.28% of eligible labels were wrong overall, but 34.13% of changed labels were wrong. |
| [How many calls should we check?](docs/REVIEW.md#how-many-calls-should-we-check) | Errors fell on average, yet 10 of 14 scripted calls got worse. |
| [What if audio and video both agree?](docs/AGREEMENT.md) | If the app uses sound to pick the highlighted box, the same error can show up twice. |
| [Can more “unknown” labels make a score look better?](docs/SCORING.md) | Hiding a mistake can make a score look perfect while leaving speech unaccounted for. |

The first four links describe runnable experiments. The last two are short
worked examples you can check on paper.

## Try it in two minutes

With Python 3.11 or newer, open a terminal in this repository and run:

```sh
python3 visual_speaker_lab.py --output demo-output
```

Open `demo-output/review.html` in a browser. A *turn* is a stretch of speech.
A *cluster* groups turns that may come from the same voice. An *endpoint*
is a video box, which might show several people. The software suggests a
box for two turns and leaves four unknown. [Walk through all six](docs/EXAMPLE.md).

The same results are in `demo-output/result.json`. To repeat the demo, pick
a new folder name. The program keeps the first result intact.

Try the comparisons and run the tests:

```sh
python3 cue_check.py
python3 sampling_check.py
python3 review_check.py
python3 -m unittest discover -s tests -v
```

These commands need no additional packages, accounts, models or network access.

## What would you do?

Imagine someone says “yes” while a colleague is still talking.
[Would you rather the notes miss it or credit the wrong person?](https://github.com/St-Gonne/visual-speaker-lab/discussions/14)
A sentence about why is enough. Two more questions are open in [Discussions](https://github.com/St-Gonne/visual-speaker-lab/discussions).

- [How would you notice the interruption if the first voice never stops?](https://github.com/St-Gonne/visual-speaker-lab/discussions/15)
- [If the audio and the highlighted picture agree, could both be wrong?](https://github.com/St-Gonne/visual-speaker-lab/discussions/16)

Use made-up situations only. No code needed.

## Help with a specific task

- **Use words.** [What warning would stop someone quoting the wrong person?](https://github.com/St-Gonne/visual-speaker-lab/issues/9)
- **Use maths.** [You have 12 chances to look at a video. When would you look?](https://github.com/St-Gonne/visual-speaker-lab/issues/11)
- **Use statistics.** [Design a fair test of whether video adds useful evidence](docs/AGREEMENT.md#what-would-change-our-minds).
- **Use code.** [Pick an available task](docs/ISSUES.md) and read [how to contribute](CONTRIBUTING.md).

A single counterexample can change our approach. Please use invented
scenarios only. Keep real meetings, recordings and logs out of GitHub.

**Trying this with an AI assistant?** Ask it to “Read [AGENTS.md](AGENTS.md),
run the offline examples in a fresh folder and explain one case where the
speaker should stay unknown. Don't publish anything.”

## Where we're headed

Our goal is to work locally across calling platforms. Start with anonymous
audio turns, check video only where it might help, then count both the
mistakes corrected and the new ones introduced. We would rather leave a
short interruption unresolved than confidently assign it to the wrong person.
[Read the plan and evaluation targets](docs/PROGRESS.md#what-we-will-try-next).

Sharan Tulsiani leads the project. OpenAI Codex collaborated on the
experiments, tests and documentation, including writing the sampling
extension and the review calculations. [Eljees contributed the six-turn
walkthrough](https://github.com/St-Gonne/visual-speaker-lab/pull/7).

Codex contributed code and tests for the [sampling experiment](https://github.com/St-Gonne/visual-speaker-lab/pull/10)
and drafted the [weighted example](https://github.com/St-Gonne/visual-speaker-lab/pull/17)
using [HRtech-lab’s automated contribution](https://github.com/St-Gonne/visual-speaker-lab/discussions/16#discussioncomment-20756807).

The public core runs independently under [Apache 2.0](LICENSE).
Future services or integrations may be offered separately.
[See what is included and where it came from](PROVENANCE.md).
