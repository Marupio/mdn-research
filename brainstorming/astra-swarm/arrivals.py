"""Check the arrival-row statement directly, with the full incoming frontier."""
from collections import defaultdict


def rows(pile):
    """Yield all positive incoming counts at each successive layer."""
    incoming = {0: pile}
    while incoming:
        yield incoming
        pending = defaultdict(int)
        for x,c in incoming.items():
            if c>=2:
                pending[x] += c//2
                pending[x+1] += c//2
        incoming = dict(pending)


def check(pile):
    """Measure the longest final decreasing run with no firing-width assumptions."""
    widths, firing, edges = [], [], []
    for t,a in enumerate(rows(pile)):
        widths.append(len(a))
        assert len(a) == max(a)-min(a)+1
        f = [x for x,v in a.items() if v>=2]
        if t:
            edges.append((a[min(a)],a[min(a)+1]))
            assert widths[-1] == firing[-1]+1
        firing.append(len(f))
    tail=1
    while tail<len(widths) and widths[-tail-1] == widths[-tail]+1:
        tail+=1
    assert tail == max(widths)-1
    for t, edge in enumerate(edges, 1):
        assert (edge in {(1, 1), (1, 2), (1, 3)}) == (t >= len(widths)-tail)
    if pile<=16 or not pile & (pile-1):
        print(pile,len(widths),max(widths),tail, widths if pile<=64 else '')
    return len(widths)


if __name__=='__main__':
    trials = sorted(set(range(2,513)) | {2**k+j for k in range(9,21) for j in (-1,0,1)})
    print("Counters, row count, maximum arrival width, terminal triangle length, small widths")
    print(sum(check(m) for m in trials),'rows in',len(trials),'tests')
