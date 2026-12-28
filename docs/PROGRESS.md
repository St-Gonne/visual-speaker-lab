# When the wrong tile stays active

A listener can move for the entire time someone else speaks. Would requiring
a longer visual cue make an attribution trustworthy?

## Reproduce the comparison

Run `python3 cue_check.py` from the repository root with Python 3.11 or newer.
No setup or media is required. This is a separate experiment from the HTML demo.

Each case has one anonymous second of speech in a fixed layout. The reference
is the invented tile that supplied the audio. Both rules see the same visual
intervals. Neither sees the reference. The baseline accepts one cue of any
length. The [demo rule](../visual_speaker_lab.py) requires full coverage.
Both leave zero or multiple cues unknown in these cases.

| Visual observation | Reference | Any length | Full turn |
| --- | --- | --- | --- |
| A active for 1 second | A | A | A |
| A active for 300 ms | A | A | Unknown |
| B active for 300 ms | A | B | Unknown |
| A and B both active throughout | A | Unknown | Unknown |
| No cue | A | Unknown | Unknown |
| A active for 1 second | B | A | A |

| Rule | Correct | Wrong | Unknown |
| --- | ---: | ---: | ---: |
| Any length | 2 | 2 | 2 |
| Full turn | 1 | 1 | 4 |

The first and last rows have identical inputs and different answers. No
duration threshold can separate them. Requiring more coverage also discards
a useful brief cue. We chose the examples to expose these trade-offs. Their
frequencies tell us nothing about typical calls or model accuracy.

## Follow-up experiment

[When should we look at a video frame?](SAMPLING.md) compares two ways
to spend 12 observations and shows how a small display lag can reverse
the result. Run `python3 sampling_check.py` to reproduce the table.

## What we will try next

1. **Audio first.** Preserve anonymous turns, including short interjections.
   Build a synthetic example in which a speaker returns after a gap. Check
   whether the earlier audio evidence changes the candidate for that turn.
2. **Check uncertain moments.** Compare audio alone with one additional
   local observation. Include a misleading observation and an overlap.
   Report wrong, correct and unresolved speaker-time together, counting
   each speaker separately during overlap.
3. **Measure the cost of review.** Test whether a reviewer can spot the
   ambiguity and choose when to replay. Track minutes spent per hour.
   Stop adding steps if they save no review time and prevent no errors.

Our eventual goals are at least 95% correct speaker-time, at most 1% wrong,
at most 5% unresolved and under three minutes of review per hour. These are
design targets. The experiment above measures only tile suggestions and
cannot validate any of those goals. Person identification requires separate
evidence. An honest unknown is preferable to a confident false quote.

## Review wording for unknown speakers

When the highlighted box does not confirm who spoke, show this next to the
attributed sentence instead of a name:

- **Message:** Speaker uncertain. Replay this part before naming anyone.
- **Why:** A highlighted box can show a listener reacting, not the person
  who spoke. Replay to verify before writing a name in the meeting notes.

The message is under twelve words, reads aloud without a picture or icon,
and avoids blaming the highlighted person or raising unnecessary alarm.

[Help design the next test or the review wording](ISSUES.md#help-without-writing-code).
