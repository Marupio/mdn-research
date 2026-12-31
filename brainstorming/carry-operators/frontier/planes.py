"""Compute the three-axis binary front plane by plane, retaining the upper boundary."""
from math import log
from rules import ORDINARY, sweep, verify


def plane(incoming):
    """Process one horizontal plane. Its quotient grid is the next plane's input."""
    B=sum(incoming.values())
    n0=max(map(sum,incoming))
    w0=max(abs(x-y) for x,y in incoming)
    r=1
    while r**3<B:
        r+=1
    limit=2*n0+4*r*r+2
    digits,rest,above=sweep(incoming,ORDINARY,limit)
    verify(incoming,ORDINARY,(digits,rest,above))
    assert not rest and sum(digits.values())==B
    assert sum((i+j)*v for (i,j),v in digits.items())==(
        sum((i+j)*v for (i,j),v in incoming.items())+2*sum(above.values()))
    width=max(abs(i-j) for i,j in digits)
    assert width<=w0+2*r
    return digits,above


def by_plane(seed,stop,limit=1_500_000):
    raw={(0,0):seed}
    result=[]
    last=-1
    print('seed z input last_layer slab_last width sent_up sent_per_B53 logB_normalized')
    for z in range(stop+1):
        B=sum(raw.values())
        if not B or B>limit:
            break
        digits,raw=plane(raw)
        end=max(map(sum,digits))+z
        width=max(abs(i-j) for i,j in digits)
        last=max(last,end)
        up=sum(raw.values())
        print(seed,z,B,end,last,width,up,f'{up/B**(5/3):.6f}',f'{log(B)/(5/3)**z:.6f}',flush=True)
        result.append((B,end,last,width,up))
    return result,raw


if __name__=='__main__':
    from sys import argv
    stop=5 if '--large' in argv else 4
    rows,top=by_plane(12,stop)
    assert [r[2] for r in rows]==[7,14,29,84,505,11472][:stop+1]
    assert sum(top.values())==rows[-1][-1]
