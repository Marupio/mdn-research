"""Read integer totals from the layer sweep. Compare the same three heat tests."""
from fractions import Fraction
from math import factorial
from pathlib import Path

from rules import ORDINARY, SEVEN, EIGHT, TWENTY_FOUR, reflected, sweep, verify

RULES = {2: ORDINARY, 7: SEVEN, 8: EIGHT, 24: TWENTY_FOUR}


MATCHED = {
    4: reflected((1,1,1),(3,1,2),(5,5,1),(6,0,12),(6,4,2)),
    6: reflected((1,1,1),(3,1,2),(5,5,1),(6,0,6),(6,2,4),(6,4,1)),
    8: TWENTY_FOUR,
}


def last_row(u,v,w,x):
    """Rank-two base 90 rules with common destinations on layers one to five."""
    return reflected((1,1,1),(3,1,1),(3,3,1),(4,2,9),(5,5,1),
                     *((6,d,c) for d,c in zip([6,4,2,0],[u,v,w,x]) if c))


SINGLE = {4:last_row(2,1,20,18),6:last_row(1,6,9,32),8:last_row(2,0,24,12)}


def evaluate(digits, degree):
    """Independent explicit heat scores on a sparse grid of final cells."""
    return sum(value*sum(factorial(degree)//(factorial(i)*2**i*factorial(degree-2*i))
                         * (x-y)**(degree-2*i)*(-x-y)**i for i in range(degree//2+1))
               for (x,y),value in digits.items())


def comparison(path,matched=False):
    print('order' if matched else 'base','input depth width absolute_error improvement')
    previous={}
    checked=0
    for line in Path(path).read_text().splitlines()[1:]:
        b,M,n,width,moves,cells,firing,total,degree,defect,*scores=map(int,line.split())
        rule=(SINGLE if b==90 else MATCHED)[degree] if matched else RULES[b]
        key=degree-2 if matched else b
        if matched:
            assert b in (24,90) and sum(rule.values())==b and evaluate(rule,2)==0
            expected=[2,0,4,0,2,16] if b==24 else [2,0,4,18,2,64]
            assert [sum(w for p,w in rule.items() if sum(p)==j) for j in range(1,7)]==expected
        assert total == moves*sum((i+j)*v for (i,j),v in rule.items())
        assert evaluate(rule,degree)==defect and scores[degree//2-2]==defect*moves
        if M<=8192:
            raw={(0,0):M}
            result=sweep(raw,rule,n+1,b)
            verify(raw,rule,result,b)
            digits,rest,trace=result
            assert not rest and sum(digits.values())==M
            assert [max(map(sum,digits)),max(abs(i-j) for i,j in digits),
                    sum(trace.values()),len(digits),len(trace)]==[n,width,moves,cells,firing]
            assert scores==[evaluate(digits,j) for j in (4,6,8)]
            checked+=1
        power=M.bit_length()-1
        if power%3:
            continue
        denominator=2**(power//3)
        assert denominator**3==M
        errors=[abs(Fraction(score, M*denominator**j*factorial(j)))
                for j,score in zip((4,6,8),scores)]
        worst=max(errors)
        ratio=previous[key]/worst if key in previous else None
        print(key,M,n,width,f'{float(worst):.8e}',f'{float(ratio):.5f}' if ratio else '-')
        previous[key]=worst
    print('independent sparse comparisons',checked)
    assert checked==(24 if matched else 32)


if __name__=='__main__':
    from sys import argv
    name='one-row.txt' if '--one-row' in argv else 'matched.txt' if '--matched' in argv else 'scaling.txt'
    comparison(Path(__file__).with_name(name),name!='scaling.txt')
