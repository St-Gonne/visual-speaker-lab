"""A fixed-budget sampling experiment on authored intervals, in milliseconds."""
from fractions import Fraction
from itertools import combinations

DURATION = 12_000
STEP = 10
# Visible cue onsets are hidden from the sampler. All intervals are half open.
ONSETS = (550, 1350, 3200, 4850, 7020, 8360, 11010)
# Five approximate alerts, two missed events and one false alarm.
ALERTS = (500, 1300, 3150, 4800, 6970, 9900)
WIDTHS = (100, 300, 800)


def schedule(period, phase, alerts=()):
    """Choose periodic samples and one look 100 ms after each audio alert."""
    chosen = {a + 100 for a in alerts}
    if len(chosen) != len(alerts) or len(chosen) >= period // STEP:
        raise ValueError("need distinct alerts and room for periodic samples")
    for start in range(0, DURATION, period):
        t = start + phase
        # Keep the number of distinct observations fixed on collisions.
        while t in chosen:
            t = start + (t - start + STEP) % period
        chosen.add(t)
    return sorted(chosen)


def rate(period, alerts, width, delay=0, events=ONSETS):
    hits = 0
    phases = range(0, period, STEP)
    for phase in phases:
        samples = schedule(period, phase, alerts)
        for onset in events:
            hits += any(onset + delay <= t < onset + delay + width for t in samples)
    return Fraction(hits, len(phases) * len(events))


def hybrid(width, delay=0, events=ONSETS):
    """Average across all pairs of alert positions and all periodic phases."""
    pairs = list(combinations(ALERTS, 2))
    return sum(rate(1200, pair, width, delay, events) for pair in pairs) / len(pairs)


def main():
    print("Synthetic cue visibility | 12 observations in 12 seconds")
    print("width ms   uniform    guided    guided +150 ms lag    guided missed-alert subset")
    for width in WIDTHS:
        values = (rate(1000, (), width), rate(2000, ALERTS, width),
                  rate(2000, ALERTS, width, delay=150),
                  rate(2000, ALERTS, width, events=ONSETS[-2:]))
        print(f"{width:8}" + "".join(f"{float(v):10.1%}" for v in values[:2])
              + f"{float(values[2]):22.1%}{float(values[3]):31.1%}")
    print("10 periodic + 2 alert checks | original, delayed, unalerted")
    for width in WIDTHS:
        print(f"{width:8} {float(hybrid(width)):9.1%} {float(hybrid(width, 150)):9.1%} "
              f"{float(hybrid(width, events=ONSETS[-2:])):9.1%}")
    print("At least one sample inside a cue. No speaker identity or runtime measured.")


if __name__ == "__main__":
    main()
