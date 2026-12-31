"""Read a fixed selection of bits per sensor. Test the no-waste condition."""
from itertools import combinations
from random import Random
from snapshot import split, contribution, paths


def record(field, k):
    """Keep bits j through k-1 at sensors congruent to j modulo k."""
    return [(v % (1 << k)) >> (i % k) for i, v in enumerate(field)]


def reconstruct(records, k):
    """Decode only the bits of the fixed masks. None denotes a lost sensor."""
    # Contributions missing below j cannot affect an observed bit in the
    # current row, because we subtract that bit of the predicted prefix.
    N = len(records)
    assert 1 <= k <= N and N & (N-1) == k & (k-1) == 0
    known = []
    for t in range(k):
        digits = []
        for j in range(t+1):
            votes = []
            for i in range(j, N, k):
                if records[i] is not None:
                    bit = (records[i] >> (t-j)) & 1
                    votes.append(bit ^ ((contribution(known, N, i, 2) >> t) & 1))
            margin = 2*sum(votes)-len(votes)
            if not margin:
                raise ValueError("Tied or missing residue")
            prior = sum(d*paths(k-1-t, j-l) for l, d in enumerate(digits))
            digits.append((int(margin > 0)-prior) % 2)
        known.append(digits)
    predicted = record(split(known, N), k)
    for j in range(k):
        present = [i for i in range(j, N, k) if records[i] is not None]
        if 2*sum(predicted[i] == records[i] for i in present) <= len(present):
            raise ValueError("No strict agreement in one residue")
    return known


def check():
    """Exhaust the 10-bit case and check larger sizes, bursts and errors."""
    from test_walk import histories
    keys = [set() for _ in range(5)]
    for history in histories(4):
        data = record(split(history, 8), 4)
        for s, seen in enumerate(keys):
            seen.add(tuple(data[s:s+4]))
            erased = [v if s <= i < s+4 else None for i, v in enumerate(data)]
            assert reconstruct(erased, 4) == history
    assert all(len(s) == 1024 for s in keys)
    print("5,120 fixed-mask recoveries, using 10 bits per strip")
    rng = Random(1612)
    for k in (2, 4, 8, 16):
        N = 4*k
        history = [[rng.randrange(2) for _ in range(t+1)] for t in range(k)]
        data = record(split(history, N), k)
        for s in range(N-k+1):
            erased = [v if s <= i < s+k else None for i, v in enumerate(data)]
            assert reconstruct(erased, k) == history
        for i in range(N):
            bad = data.copy()
            bad[i] ^= rng.randrange(1, 1 << (k-i%k))
            bad[(i+k)%N] = None
            assert reconstruct(bad, k) == history
    print("94 complete strips and 120 error-plus-erasure checks across four sizes")
    # Independent exhaustive attack on the impossibility at k=3,N=8.
    # Even for the first window, ask which six-bit subsets work, by
    # directly projecting all histories. Keep all possible masks.
    k, N = 3, 8
    rows = [split(w, N) for w in histories(k)]
    valid = []
    for s in range(N-k+1):
        choices = set()
        for subset in combinations(range(k*k), 6):
            mask = tuple(sum(1 << t for t in range(k) if i*k+t in subset) for i in range(k))
            if len({tuple(row[s+i] & m for i, m in enumerate(mask)) for row in rows}) == 64:
                choices.add(mask)
        valid.append(choices)
    prefixes = valid[0]
    for choices in valid[1:]:
        prefixes = {prefix+(c[-1],) for prefix in prefixes for c in choices if prefix[-2:] == c[:2]}
    assert not prefixes
    print("N=8, k=3, good 6-bit masks per strip", [len(v) for v in valid],
          "compatible fixed arrays", len(prefixes))


if __name__ == "__main__":
    check()
