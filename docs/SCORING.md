# What does “speaker unknown” cost?

A system can look more accurate simply by answering fewer questions.
Here is a five-second example you can score by hand. A and B are invented
speaker labels. The answer key fixes their meaning throughout the example.

| Seconds | Who speaks | System reports | Count |
| --- | --- | --- | --- |
| 0 to 2 | A | A | 2 correct |
| 2 to 3 | B | A | 1 wrong |
| 3 to 4 | A and B together | B only | 1 correct, 1 missed |
| 4 to 5 | A | Unknown | 1 unknown |

A speaks for four seconds and B for two. That gives us **six seconds of
speech in five seconds of clock time**. When people talk over each other,
each deserves credit. Only count a predicted label once at any instant.

Three seconds are correct, one is wrong and two are unresolved. Keep track
of the difference between missing speech altogether and hearing it but
leaving the speaker unknown. Here one second of each went unresolved.

## Now replace the wrong label with “unknown”

| Measure | Before | After |
| --- | ---: | ---: |
| Correct among labels the system gave | 3/4 | 3/3 |
| Correct out of all speech | 3/6 | 3/6 |
| Wrong out of all speech | 1/6 | 0/6 |
| Unresolved out of all speech | 2/6 | 3/6 |

Someone could say “100% of our labels were correct.” That's true after
the change. Only half the speech was correctly attributed. Avoiding a
false accusation matters, but the reviewer still has work to do.

A fair report shows all three outcomes together. Count extra voices or
speech predicted during silence separately. Check results for each speaker
so the person with the shortest turn doesn't disappear into the average.

This is an invented example with fixed labels. It doesn't measure the
accuracy of a real system or replace the standard diarization error rate.
An anonymous voice label is also different from a verified name.

[What if a second system agrees with the first one?](AGREEMENT.md)

[Which would you fix first, a missed reply or a wrong name?](https://github.com/St-Gonne/visual-speaker-lab/discussions/14) A short example in the discussion is welcome.
