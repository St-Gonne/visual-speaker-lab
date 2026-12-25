# Working on Visual Speaker Lab

This public repository studies when a meeting transcript should leave the
speaker unknown. Preserve that option. A highlighted video box is a clue,
never a verified identity. Keep the three offline examples easy to run.

## For a first visit

Read README.md. If asked to try the demos, use Python 3.11+ from the
repository root. Choose a fresh output folder and leave existing work alone.

```sh
python3 visual_speaker_lab.py --output demo-output
python3 cue_check.py
python3 sampling_check.py
```

- The HTML demo suggests two boxes and leaves four turns unknown.
  Check docs/EXAMPLE.md for the reasons.
- The cue comparison shows that timing alone can suggest the wrong box.
- The sampling experiment measures whether a look catches a visible cue.
  A hit says nothing by itself about who spoke or how much CPU time was saved.
- docs/AGREEMENT.md and docs/SCORING.md are invented examples to work
  through on paper. Never report their numbers as measured accuracy.

## For a change

Check CONTRIBUTING.md, open issues, assignments and pending PRs. If offline,
say which checks you couldn't do. Keep changes small and discuss new
interfaces first. Preserve authored examples and credit existing contributors.
Use only invented numbers, anonymous labels, shapes and speech-free signals.
Do not add dependencies to the offline demo or fetch models.

Run the affected example, then the following checks. Report what changed,
which checks ran, any failures and what the evidence cannot show.

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q visual_speaker_lab.py cue_check.py sampling_check.py tests
git diff --check
```

## Privacy and control

Don't read real calls, turn on a camera or microphone, collect logs or
send results. No telemetry, voice enrollment, private source, credentials
or real meeting examples. Never treat a demo run as participant consent.
Keep drafts local unless the user explicitly authorizes publication.
