"""Compare two endpoint rules on invented timelines. Run with Python 3.11+."""
from collections import Counter

from visual_speaker_lab import associate


# Each tuple holds a case, reference endpoint and visual observations.
# Times are milliseconds, with one anonymous audio turn from 0 to 1000.
# Reference endpoints are used only for scoring.
CASES = (
    ("clear", "A", (("A", 0, 1000),)),
    ("brief correct cue", "A", (("A", 0, 300),)),
    ("brief distractor", "A", (("B", 0, 300),)),
    ("two active tiles", "A", (("A", 0, 1000), ("B", 0, 1000))),
    ("no visual evidence", "A", ()),
    ("sustained distractor", "B", (("A", 0, 1000),)),
)


def compare():
    for case, reference, observations in CASES:
        turn = dict(start=0, end=1, cluster="cluster-0")
        cues = [dict(start=start/1000, end=end/1000, endpoint=tile, epoch="fixed")
                for tile, start, end in observations]
        # The baseline accepts a single visible cue even if brief.
        brief = cues[0]["endpoint"] if len(cues) == 1 else None
        strict = associate([turn], cues)[0]["endpoint"]
        yield case, reference, brief, strict


def score(rows, column):
    counts = Counter()
    for row in rows:
        prediction = row[column]
        outcome = "unknown" if prediction is None else "correct" if prediction == row[1] else "wrong"
        counts[outcome] += 1
    return counts


if __name__ == "__main__":
    rows = list(compare())
    print("Synthetic endpoint check | one second per case")
    print(f"{'case':24} {'reference':>10} {'any length':>12} {'full turn':>12}")
    for name, reference, brief, strict in rows:
        print(f"{name:24} {reference:>10} {brief or '?':>12} {strict or '?':>12}")
    for column, label in ((2, "any length"), (3, "full turn")):
        counts = score(rows, column)
        print(f"{label}: {counts['correct']} correct, {counts['wrong']} wrong, "
              f"{counts['unknown']} unknown")
    print("? = unknown. These invented cases cannot estimate real accuracy.")
