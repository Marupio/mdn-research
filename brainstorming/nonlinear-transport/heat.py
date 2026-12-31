"""Integer streaming, one periodic sample of a repeated frontier. Python 3 only."""
from math import cos, sin, pi, exp, fsum


def close(a,b,fifths):
    """X and Y counts after closing. fifths is 0, 1 or 5. The remainder is a digit."""
    s = a+b
    if not s:
        return 0,0
    d = abs(a-b)
    den = 10*s*s
    num = 5*s**3 + fifths*d**3
    q,r = divmod(num,den)
    if s%2:
        big = q-int(r==0)
    else:
        big = q+int(2*r>=den)
    small = s-s%2-big
    return (big,small) if a>=b else (small,big)


def simulate(n,fifths,scale):
    """Start on even positions and stream to the other parity at each step."""
    steps = n*n//64
    h = 2*pi/n
    east = [round(scale*(2+cos(k*h))/2) for k in range(0,n,2)]
    north = east[:]
    start = sum(east)+sum(north)
    deposits = []
    for t in range(steps):
        right,left = [],[]
        row = []
        for a,b in zip(east,north):
            u,v = close(a,b,fifths)
            right.append(u)
            left.append(v)
            row.append(a+b-u-v)
        deposits.append(row)
        if t%2:
            east,north = right[-1:]+right[:-1],left
        else:
            east,north = right,left[1:]+left[:1]
    assert start == sum(east)+sum(north)+sum(map(sum,deposits))
    return east,north,deposits


def predicted(end,samples=128):
    """Numerical quadrature for the first cosine of v_lambda minus v_zero."""
    def forcing(t):
        amp = exp(-t/2)
        terms = [(sin(x)**4)/(2+amp*cos(x))**2 for x in angles]
        return -0.2*exp((t-end)/2)*amp**3*2*fsum(terms)/samples
    angles = [2*pi*i/samples for i in range(samples)]
    dt = end/samples
    vals = [forcing(i*dt) for i in range(samples+1)]
    return dt/3*(vals[0]+vals[-1]+4*fsum(vals[1:-1:2])+2*fsum(vals[2:-1:2]))


def test():
    end = pi*pi/16
    expected = predicted(end,256)
    assert abs(predicted(end)-expected)<1e-10
    print('Predicted cosine difference divided by h^2:',expected)
    print('N    steps   mean abs error    scaled cosine diff    abs discrepancy')
    for n in (16,32,64,128,256):
        h = 2*pi/n
        scale = n**6
        a,b,rows = simulate(n,1,scale)
        u,v,_ = simulate(n,0,scale)
        density = [x+y for x,y in zip(a,b)]
        change = [d-x-y for d,x,y in zip(density,u,v)]
        modes = [cos(k*h) for k in range(0,n,2)]
        err = 2*fsum(abs(d/scale-2-exp(-end/2)*m) for d,m in zip(density,modes))/n
        signal = 4*fsum(d*m for d,m in zip(change,modes))/(n*scale*h*h)
        print(f'{n:3d} {len(rows):6d} {err:17.9g} {signal:21.10f} {abs(signal-expected):16.7g}')
    assert abs(signal-expected)<0.00005


if __name__=='__main__':
    test()
