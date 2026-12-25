# Visual Speaker Lab

**Can a call transcript show who spoke without guessing?** Our goal is a
local tool that works across calling platforms. Start with anonymous audio
turns. Use video to check uncertain moments. Leave a turn unknown when the
evidence is weak.

**Experimental.** The current runnable slice is a small,
offline, **synthetic timeline demonstration**, written in Python's standard library.
It does not recognize speakers, read labels, inspect video or record meetings.

## Try it in two minutes

With Python 3.11 or newer, from this directory:

```sh
python3 visual_speaker_lab.py --output demo-output
python3 -m unittest discover -s tests -v
```

Open `demo-output/review.html` in a browser. `result.json` contains the authored
inputs and results. Use a new output directory each run; existing output is refused.
There are no packages, accounts, credentials, models, downloads or network calls.

The [six-turn walkthrough](docs/EXAMPLE.md) explains why two turns have
candidate endpoints and four stay unknown. No actual media is included
or analyzed. A candidate endpoint is not a person: a room tile
can contain several people, and visual activity can disagree with audible speech.

## What a future workflow could do

1. Take an explicitly selected, locally authorized audio/video window.
2. Verify the decoded video clock against the existing anonymous audio timeline.
3. Observe visible endpoint cues across ordered frames; abstain on missing,
   ambiguous or conflicting evidence.
4. Present endpoint suggestions with evidence for human review.

Actual decoding, cue extraction, model adapters, label reading, person identity,
voice enrollment and recording authorization are future research/design work.
The demo consumes authored intervals internally and accepts no media input.
It is not a tool to operate on real meetings.

## Try to fool the rule

Run `python3 cue_check.py`. On a separate set of six invented cases, requiring
a visual cue to last the whole turn avoids one wrong suggestion and loses one
correct suggestion. Both rules still fail when the wrong tile stays active.

[See the results and roadmap](docs/PROGRESS.md) or
[help design a clearer warning](docs/ISSUES.md#help-without-writing-code).
You can contribute a two-line example without installing anything.

## How often should we look?

Try `python3 sampling_check.py`. With only 12 looks, should we space them
evenly or spend more near audio alerts? A 150 ms delay reverses the result
for brief cues. [Check the math or suggest a better sampling rule](docs/SAMPLING.md).

## Contribute

Small fixes and larger, bounded designs are welcome. Start with
[CONTRIBUTING.md](CONTRIBUTING.md) and the [contributor tasks](docs/ISSUES.md).
The queue includes newcomer tests and documentation, generated clock-validation
fixtures, a local adapter contract, and a manual consent-gate design request.
Consent is **not implemented**. Please propose its design and implementation in
future PRs; do not infer unanimous consent from silence or start recording to
collect permission. Optional voice interaction needs a separate design.

## Project and license

Sharan Tulsiani leads product direction. OpenAI Codex collaborated on the
cue comparison, regression tests and research notes.

The public core includes the runnable rules, authored examples, tests and
evaluation method. They work offline without a paid service. Future hosted
services, deployment tooling or integrations may be offered separately.
The public code remains available under [Apache 2.0](LICENSE).

The tests check synthetic behavior only. We have no public measurement of
speaker recognition accuracy on calls. See [provenance](PROVENANCE.md).
