"""Independent checks of the Remark 6 proofs. Run python3 -B review.py."""

from collections import Counter
from functools import cache
from itertools import combinations, product


def cuts(word):
    """Return all proper nonempty border lengths by literal comparisons."""
    return frozenset(i for i in range(1, len(word)) if word[:i] == word[-i:])


@cache
def lights(q, n):
    """All length-n one-lamp factors by decimation at multiples of q."""
    if n <= 1:
        return {bytes([0]), bytes([1])} if n else {b''}
    found = set()
    for offset in range(q):
        for shorter in lights(q, len(range(offset, n, q))):
            w = bytearray(n)
            w[offset::q] = bytes(1-x for x in shorter)
            found.add(bytes(w))
    return found


def modulus(q, b):
    """Least q-power strictly larger than b/q², including 1."""
    m = 1
    while q*q*m <= b:
        m *= q
    return m


def two_prime():
    """Intersect the two factor languages at the level of border sets via CRT."""
    counts = {}
    for n in range(1, 201):
        a, b = lights(2, n), lights(3, n)
        left, right = set(map(cuts, a)), set(map(cuts, b))
        sets = {x & y for x in left for y in right}
        universe = sorted(frozenset.union(*sets) | {n})
        for i, j in combinations(universe, 2):
            assert (j-i) % (modulus(2, i)*modulus(3, i)) == 0
            assert 36*(j-i) > i*i
        assert len(a)*len(b) >= n*n//36
        counts[n] = len(sets)
        if n == 100:
            periods = {tuple(sorted(n-t for t in s)) for s in sets}
            assert len(a)*len(b) == 23944
            assert periods == {(), (96,), (96, 99), (98,), (99,)}
            print('Two lights at 100:', len(a)*len(b), 'factors;', sorted(periods))
    assert counts[167] == max(counts.values()) == 21
    print('Cross-window divisibility, lengths 1..200 passed. Peak 21 at 167.')


def reserved(j):
    """Residue class displaying bit j for j>=5, found by inverting the bit rule."""
    r = 1 << ((j-4).bit_length()-1)
    return 4*r*(2*(j-4-r)+1), 8*r*r


def binary():
    """Test all fitting starts of many shifts by intersecting bit masks."""
    n = 2**17
    word = bytearray([2])*n
    for j in range(2, 5+n//2):
        first, step = ((1, 4), (3, 4), (2, 4))[j-2] if j < 5 else reserved(j)
        for i in range(first, n+1, step):
            assert word[i-1] == 2
            word[i-1] = (i >> j) & 1
    assert 2 not in word
    bits = int(''.join(str(x) for x in reversed(word)), 2)
    for p in range(1, 2**14+1):
        a = (p & -p).bit_length()-1
        run = 32 if a < 2 else 4 if a < 5 else reserved(a)[1]
        assert run <= 32*(a+1)**2 and run & (run-1) == 0
        mask = ~(bits ^ (bits >> p)) & ((1 << (n-p))-1)
        width = 1
        while width < run and mask:
            mask &= mask >> width
            width *= 2
        assert not mask
    for a in range(5, 4097):
        i, m = reserved(a)
        assert 1 <= i < m <= min(8*a*a, 1 << a)
        for odd in (1, 3, 5, 13, 321):
            for x in (i, i+11*m, i+(7 << a), i+(1 << 4135)):
                y = x + (odd << a)
                assert y % m == i and ((x ^ y) >> a) & 1
    print('Binary: 131072 letters, shifts 1..16384, reserved bits 5..4096 passed.')


def doubling(name, mu, sizes):
    """Recover exact languages and recurrence lengths for two primitive substitutions."""
    @cache
    def expand(w, t):
        for _ in range(t):
            w = b''.join(mu[i] for i in w)
        return w

    first = expand(b'0', 7)
    pairs = {first[i:i+2] for i in range(len(first)-1)}
    assert all(w[i:i+2] in pairs for p in pairs
               for w in [expand(p, 1)] for i in range(len(w)-1))

    @cache
    def samples(n):
        """Each n-factor meets at most two aligned images at this scale."""
        t = 0
        while min(len(expand(bytes([a]), t)) for a in mu) < n:
            t += 1
        return [expand(pair, t) for pair in pairs]

    @cache
    def language(n):
        return {w[i:i+n] for w in samples(n) for i in range(len(w)+1-n)}

    @cache
    def recurrence(n):
        """Scan backwards. The oldest dictionary entry is the furthest first hit."""
        m = 2*n
        while True:
            needed = n
            for w in samples(m):
                seen = {}
                for i in range(len(w)-n, -1, -1):
                    v = w[i:i+n]
                    seen.pop(v, None)
                    seen[v] = i
                    if i <= len(w)-m:
                        if len(seen) < len(language(n)):
                            needed = m+1
                            break
                        needed = max(needed, seen[next(iter(seen))]+n-i)
                        if needed > m:
                            break
                if needed > m:
                    break
            if needed <= m:
                return needed
            m *= 2

    count = Counter()
    for s in sizes:
        U = recurrence(s)
        V = recurrence(U)
        L = recurrence(s+V)
        M = recurrence(L)
        t = 1
        while len(expand(b'0', t)) < 8*M:
            t += 1
        x = expand(b'0', t)
        expected = {cuts(w) for w in language(s)}
        before = count['cases']
        for d in range(1, M-L+2):
            if x[:L] != x[d:d+L]:
                continue
            B = next(i for i in range(L, len(x)-d) if x[i] != x[i+d])
            assert B+d+V <= len(x)
            A = x[B-U:B]
            assert A == x[B+d-U:B+d]
            assert {A[i:i+s] for i in range(U-s+1)} == language(s)
            for delta in range(U, V+1):
                if x[B+d+delta-U:B+d+delta] != A:
                    continue
                r = s+delta
                N = d+r
                assert d > s+V and s < N <= M
                old = x[B-L:B]
                assert {old[i:i+r] for i in range(L-r+1)} == language(r)
                paired = set()
                for i in range(B-U, B-s+1):
                    code = cuts(x[i:i+s])
                    if code in paired:
                        continue
                    paired.add(code)
                    start = B-L+old.index(x[i+d:i+d+r])
                    absent = cuts(x[i:i+N])
                    present = cuts(x[start:start+N])
                    assert r not in absent and r in present
                    for profile in (absent, present):
                        assert {b for b in profile if b < s} == code and s in profile
                    if name == 'Fibonacci' and (s, d, delta) == (5, 144, 21):
                        print('  start and borders:', start, sorted(present), i, sorted(absent))
                assert paired == expected
                count['cases'] += 1
                count['multiple'] += len(expected) > 1
                count['overlap'] += d < L
                count['both'] += d < L and len(expected) > 1
                count['delta=U'] += delta == U
                count['delta=V'] += delta == V
        assert count['cases'] > before
        if name == 'Fibonacci' and s == 5:
            assert (U, V, L, M, len(expected)) == (17, 50, 198, 574, 4)
            assert len(language(170)) == 171
            assert len(set(map(cuts, language(170)))) == 40
    print(name, dict(count))
    return count


def component_check(rows):
    """Check the idempotent-power construction on a reachable binary transition table."""
    def advance(table):
        return tuple((table[a] | table[b]) for a, b in rows)

    def first(table):
        return tuple(table[a] for a, _ in rows)

    # The test is about the state word, so all output codings share this check.
    identity = tuple(range(len(rows)))
    support = tuple(frozenset([a]) for a in identity)
    reachable = support[0]
    for _ in rows:
        support = advance(support)
        reachable |= support[0]
    if len(reachable) != len(rows):
        return 0
    support = tuple(frozenset([a]) for a in identity)
    lead = identity
    for h in range(1, 50):
        support = advance(support)
        lead = first(lead)
        if all(frozenset.union(*(support[b] for b in s)) == s for s in support) and all(
                lead[b] == b for b in lead):
            break
    else:
        raise AssertionError('No common idempotent power found within test bound')

    images = tuple(bytes([i]) for i in identity)
    for _ in range(h):
        images = tuple(images[a]+images[b] for a, b in rows)
    assert tuple(map(frozenset, images)) == support
    assert tuple(w[0] for w in images) == lead
    for D in set(support):
        if len(D) != min(map(len, support)):
            continue
        assert all(support[a] == D for a in D)
        fixed = [a for a in D if images[a][0] == a]
        assert fixed
        # Compute the full pair language by adjoining all image boundaries.
        inside = {w[i:i+2] for a in D for w in [images[a]] for i in range(len(w)-1)}
        pairs = inside.copy()
        for _ in range(len(D)**2+1):
            new = pairs | {images[a][-1:]+images[b][:1] for a, b in pairs}
            if pairs == new:
                break
            pairs = new
        # Independent direct forward iteration of first/last letters and pairs.
        summary = {a: (a, a, set()) for a in D}
        for _ in range(len(D)**2+3):
            nxt = {}
            for a in D:
                w = images[a]
                ab = set().union(*(summary[b][2] for b in w))
                ab.update(bytes([summary[b][1], summary[c][0]]) for b, c in zip(w, w[1:]))
                nxt[a] = summary[w[0]][0], summary[w[-1]][1], ab
            summary = nxt
            if all(summary[a][2] == pairs for a in D):
                break
        assert all(summary[a][2] == pairs for a in D)
    return h


def components():
    """Exhaust reachable 1–3 state machines over binary digits with zero-loop start."""
    counts = Counter()
    for size in range(1, 4):
        for tail in product(range(size), repeat=2*size-1):
            cells = (0,)+tail
            rows = list(zip(cells[::2], cells[1::2]))
            h = component_check(rows)
            if h:
                counts[h] += 1
    assert counts[1] and any(h > 1 for h in counts)
    print('Extraction:', sum(counts.values()), 'reachable tables; powers', dict(counts))


def slides():
    """Exercise the periodic branch on coded machines with hidden digit-sum parity."""
    counts = Counter()
    for q in (3, 5, 7, 9):
        # Leading-zero start S = 2q. Other states encode (phase, digit sum parity).
        S = 2*q
        transitions = [2*((2*p+d) % q)+(h ^ d) for p in range(q)
                       for h in (0, 1) for d in (0, 1)]+[S, 0]
        state = bytes([S])
        for _ in range(12):
            state = bytes(transitions[2*s+d] for s in state for d in (0, 1))
        for n in range(1, len(state)):
            index = n-(1 << (n.bit_length()-1))
            assert state[n] == 2*(index % q)+(index.bit_count() % 2)
        for mask in range(1 << q):
            w = bytes(48+((mask >> p) & 1) for p in range(q))
            if any(w == w[p:]+w[:p] for p in range(1, q)):
                continue
            counts['automata'] += 1
            x = bytes(w[s//2] if s != S else 48 for s in state)
            z = w*(len(x)//q+1)
            for u in (q, 2*q+1, 4*q+1, 10*q+2):
                for phase in range(q):
                    i = x.index(z[phase:phase+u])
                    length = u
                    while x[i+length] == z[phase+length]:
                        length += 1
                    B = x.index(x[i+length-u:i+length+1])+u
                    alpha = (phase+length) % q
                    assert x[B-u:B] == z[phase+length-u:phase+length] and x[B] != w[alpha]
                    J = x.index(z[:B+1+2*u])+B+1
                    beta = (B+1) % q
                    N = J+2*u-B
                    assert J > B and B >= u
                    witnesses = []
                    for t in range(q, u+1):
                        window = x[B-t:J+2*u-t]
                        assert len(window) == N
                        assert (window[:t] == window[-t:]) == ((t+alpha-beta-2*u) % q == 0)
                        if window[:t] != window[-t:]:
                            continue
                        borders = tuple(b for b in range(1, u+1) if window[:b] == window[-b:])
                        assert max(borders) == t
                        witnesses.append(borders)
                        counts['windows'] += 1
                    assert len(set(witnesses)) == len(witnesses) >= (u-q+1)//q
                    counts['instances'] += 1
                    if q == 3 and mask == 1 and u == 32 and phase == 0:
                        assert (B, J, N) == (64, 321, 321)
                        assert [max(b) for b in witnesses] == list(range(4, 32, 3))
    assert counts == Counter(automata=666, instances=22344, windows=76363)
    print('Periodic subsystem:', dict(counts))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to keep all assertions enabled')
    components()
    slides()
    total = doubling('Fibonacci', {48: b'01', 49: b'0'}, range(1, 7))
    total.update(doubling('Thue-Morse', {48: b'01', 49: b'10'}, range(1, 5)))
    assert total == Counter(cases=73, multiple=60, overlap=18, both=15,
                            **{'delta=U': 1, 'delta=V': 3})
    binary()
    two_prime()
    print('All Remark 6 checks passed.')
