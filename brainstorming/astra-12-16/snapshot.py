"""Reconstruct a forward MDN from selected digits of one split-process snapshot.

Use N for the number of terminal sites and k for the number of source rows.
Rows list digits by increasing X position. The binary split is conservative.
Other bases send 1/base to each child. Intermediate arrays are scaled integers.
"""
from math import comb
from collections import Counter


def split(history, N, base=2):
    """Propagate by local addition. Output is base**(N-1) times the field."""
    assert 1 <= len(history) <= N
    row = []
    for t in range(N):
        row = [x+y for x, y in zip([0]+row, row+[0])]
        if t < len(history):
            assert len(history[t]) == t+1
            row = [x + base**t*d for x, d in zip(row, history[t])]
    return row


def paths(steps, shift):
    """Count paths ending 'shift' cells to the right, zero outside the cone."""
    return comb(steps, shift) if 0 <= shift <= steps else 0


def response(N, t, site):
    """Influence on one sensor of all t+1 inputs in source row t, before scaling."""
    return [paths(N-1-t, site-j) for j in range(t+1)]


def contribution(history, N, site, base):
    """Predict a single scaled observation from an already known source prefix."""
    total = 0
    for t, row in enumerate(history):
        total += base**t * sum(x*c for x, c in zip(row, response(N, t, site)))
    return total


def staircase(field, k, start, base=2):
    """At level t keep digit t at sites start through start+t, low digit first."""
    assert 0 <= start <= len(field)-k
    return [[v//base**t % base for v in field[start:start+t+1]] for t in range(k)]


def solve_mod(matrix, values, base):
    """Solve an invertible square system over Z/base via an exact adjugate."""
    from sympy import Matrix
    A = Matrix(matrix)
    det = int(A.det())
    inv = pow(det, -1, base)
    return [inv*int(x) % base for x in A.adjugate()*Matrix(values)]


def recover(stored, N, start, base=2):
    """Decode only the stored triangle, rejecting a noninvertible observation."""
    known = []
    for t, readings in enumerate(stored):
        sites = range(start, start+t+1)
        A = [response(N, t, i) for i in sites]
        rhs = [(r-contribution(known, N, i, base)//base**t) % base
               for i, r in zip(sites, readings)]
        known.append(solve_mod(A, rhs, base))
    return known


def all_strips(N, k, p):
    """For prime p, do any k consecutive sites suffice modulo p**k (base p)?"""
    assert 1 <= k <= N
    power = p
    while k % power == 0 or N % power == 0:
        power *= p
    return k//power == N//power


def recover_repeated(received, k):
    """Decode power-of-two binary snapshots. None marks an erased sensor.

    At each residue modulo k, correct if twice the errors plus erasures is
    less than N/k. Fail on ties or inconsistency. Outside the bound a
    miscorrection is possible. Input words need only their low k bits.
    """
    N = len(received)
    assert 1 <= k <= N and N & (N-1) == k & (k-1) == 0
    known = []
    for t in range(k):
        votes = []
        for j in range(t+1):
            bits = [(received[i]-contribution(known, N, i, 2)) >> t & 1
                    for i in range(j, N, k) if received[i] is not None]
            majority = Counter(bits).most_common(1)
            if not majority or 2*majority[0][1] <= len(bits):
                raise ValueError("Missing or tied residue class")
            votes.append(majority[0][0])
        # Coefficients of (1+z)^(k-1-t) times the unknown row, low first.
        row = []
        for j, bit in enumerate(votes):
            prior = sum(v*paths(k-1-t, j-u) for u, v in enumerate(row))
            row.append((bit-prior) % 2)
        known.append(row)
    residue = [v % 2**k for v in split(known, N)]
    for j in range(k):
        present = [i for i in range(j, N, k) if received[i] is not None]
        if 2*sum(residue[i] == received[i] % 2**k for i in present) <= len(present):
            raise ValueError("No strict agreement in one residue class")
    return known


if __name__ == "__main__":
    history = [[1], [0, 1], [1, 1, 0], [0, 1, 0, 1]]
    N, k, start = 8, 4, 2
    field = split(history, N)
    stored = staircase(field, k, start)
    print("Terminal row, scaled by 128", field)
    print("Ten bits", stored)
    print("Reconstruction", recover(stored, N, start))
    received = [v % 16 for v in split(history, 16)]
    received[3] = None
    received[11] ^= 13
    print("One erasure and one bad word", recover_repeated(received, 4))
