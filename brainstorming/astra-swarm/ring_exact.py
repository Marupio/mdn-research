"""No cutoff in the evolution. Keep a formal integer polynomial in the X step, Y=2-X."""
from collections import defaultdict


def trace(size, swapped, steps):
    """Full outgoing streams at the origin after each tick, before the next collision."""
    state = {(0, 0, 0): 1}
    for _ in range(steps):
        out = defaultdict(int)
        for (site, incoming, degree), weight in state.items():
            # 0 is motion to the right. Send all incident weight straight,
            # then reroute a polynomial part of it to the reverse channel.
            turn = (2, -1) if incoming ^ (site in swapped) else (0, 1)
            for direction in range(2):
                dest = (site + (1 - 2*direction)) % size
                sign = 1 if direction != incoming else -1
                if sign < 0:
                    out[dest, direction, degree] += weight
                for extra, factor in enumerate(turn):
                    out[dest, direction, degree + extra] += sign * weight * factor
        state = {k: v for k, v in out.items() if v}
        assert sum(state.values()) == 1 and sum(v for k,v in state.items() if k[2]==0) == 1
        total = defaultdict(int)
        home = defaultdict(int)
        for (j,d,i),v in state.items():
            total[i]+=v
            if not j:
                home[d,i]+=v
        assert {i:v for i,v in total.items() if v}=={0:1}
        yield dict(home)


def project(reading, summed):
    coeff = defaultdict(int)
    for (d, i), v in reading.items():
        coeff[0 if summed else d, i] += v
    return {k:v for k,v in coeff.items() if v}


def compare(m):
    """Return first difference in either stream and in their settled sum."""
    cases = list(zip(trace(m, set(), 3*m),trace(m,{m//2},3*m)))
    first=[]
    for summed in (False,True):
        first.append(next((t for t,(p,q) in enumerate(cases,1)
                           if project(p,summed)!=project(q,summed)), None))
    assert first==[m, m if m%4==0 else None]
    p,q = cases[m-1]
    for summed in (False,True):
        s,t = project(p,summed),project(q,summed)
        difference = {k:t.get(k,0)-s.get(k,0) for k in set(s)|set(t)}
        if m in (4,6):
            print(m, 'sum' if summed else 'split', {k:v for k,v in difference.items() if v})
        order = min((i+(v & -v).bit_length()-1 for (d,i),v in difference.items() if v),default=None)
        assert order==((2 if m%4==0 else None) if summed else 1), (m,summed,order)
    print('sites',m,'first observed change, channels then sum',first)


if __name__=='__main__':
    for size in range(4,23,2):
        compare(size)
