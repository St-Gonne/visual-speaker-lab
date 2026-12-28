"""Recalculate two review experiments from anonymous synthetic call counts."""
from math import comb
from statistics import mean
from typing import NamedTuple


class Call(NamedTuple):
    frames: int
    wrong_before: int
    fixed: int
    spoiled: int
    switched_wrong: int

    @property
    def gain(self):
        return (self.fixed - self.spoiled) / self.frames


# One row per scripted call, sorted by eligible frame count.
CALLS = (
    Call(1752, 82, 77, 32, 0),
    Call(1753, 0, 0, 44, 0),
    Call(1754, 28, 1, 12, 0),
    Call(1777, 0, 0, 32, 0),
    Call(1799, 13, 0, 27, 0),
    Call(2062, 1, 1, 64, 0),
    Call(2071, 0, 0, 61, 0),
    Call(2274, 0, 0, 22, 0),
    Call(2800, 235, 230, 84, 0),
    Call(2869, 850, 628, 101, 0),
    Call(3133, 2, 2, 102, 0),
    Call(3152, 1008, 692, 88, 30),
    Call(3169, 0, 0, 74, 0),
    Call(3179, 58, 50, 98, 0),
)


def frame_distribution(call, draws):
    """Probability of each net number of fixes, sampling without replacement."""
    neutral = call.frames - call.fixed - call.spoiled
    total = comb(call.frames, draws)
    probabilities = {}
    for good in range(min(draws, call.fixed) + 1):
        for bad in range(min(draws - good, call.spoiled) + 1):
            ways = (comb(call.fixed, good) * comb(call.spoiled, bad)
                    * comb(neutral, draws - good - bad))
            net = good - bad
            probabilities[net] = probabilities.get(net, 0) + ways / total
    return probabilities


def audit(calls, count, draws):
    """Return chances of improvement, tie and deterioration over all samples."""
    if not 1 <= count <= len(calls) or not 1 <= draws <= min(c.frames for c in calls):
        raise ValueError("Sample must fit the available calls and frames")
    # For each subset size, sum distributions over all subsets seen so far.
    # Descending order prevents a call from being selected twice.
    sums = [{0: 1.0}] + [{} for _ in range(count)]
    for i, call in enumerate(calls, 1):
        changes = frame_distribution(call, draws)
        for size in range(min(i, count), 0, -1):
            target = sums[size]
            for previous, weight in sums[size - 1].items():
                for change, probability in changes.items():
                    net = previous + change
                    target[net] = target.get(net, 0) + weight * probability
    outcomes = [0.0, 0.0, 0.0]
    for net, weight in sums[count].items():
        index = 0 if net > 0 else 1 if net == 0 else 2
        outcomes[index] += weight / comb(len(calls), count)
    return tuple(outcomes)


def main():
    frames, before, fixed, spoiled, switched = map(sum, zip(*CALLS))
    changed = fixed + spoiled + switched
    after = before - fixed + spoiled
    print(f"Synthetic example | {frames:,} eligible frames | {len(CALLS)} calls")
    print(f"Wrong before: {before/frames:.2%}   after: {after/frames:.2%}")
    print(f"Changed: {changed}   fixed: {fixed}   spoiled: {spoiled}   "
          f"wrong to wrong: {switched}")
    print(f"Wrong among changed: {(spoiled+switched)/changed:.2%}")
    print(f"Mean error reduction per call: {100*mean(c.gain for c in CALLS):.2f} points")
    print(f"Calls made worse: {sum(c.gain < 0 for c in CALLS)}")
    print("Calls x frames    better     tie    worse")
    for count, draws in ((5, 40), (10, 20)):
        chances = audit(CALLS, count, draws)
        print(f"{count:5} x {draws:<6}" + "".join(f"{p:8.1%}" for p in chances))


if __name__ == "__main__":
    main()
