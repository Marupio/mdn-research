# The binary pile: Pascal's triangle with leaks

[The decimal test](README.md) · [Check](binary.py)

**Question.** In binary two chips leave and two arrive, so firing destroys nothing. Does the Pascal pattern survive there?

**Status, 30 December 2026.** An exact rule is proved below and checked by AI. That the ones thin out completely is a conjecture with numerical support. No human review. One web search found no earlier statement.

![Chips left, Pascal modulo three, and a random pile](binary.png)

## The rule

Start with $M=\lfloor 2^n/q\rfloor$ chips, $q\ge3$ odd. Even $q$ adds nothing, since $\lfloor 2^n/2q\rfloor=\lfloor2^{n-1}/q\rfloor$. Give each cell in rows $0,\ldots,n-1$ an entry $\rho$. Let $r$ be the sum of the two parents' entries, or $2^n\bmod q$ at the start. Then

- the cell keeps **one chip if $r$ is odd and none if $r$ is even**, and
- its own entry is $r/2$ if $r$ is even and $(r+q)/2$ if $r$ is odd.

Its entry is always congruent to $2^{n-1-i}\binom ix$ modulo $q$.

*Proof.* Equation (1) of [the decimal note](README.md) holds for $b=2$ and reads $2\rho=r+qs$ with $s\in\{0,1\}$. As $q$ is odd, $s$ has the parity of $r$. ∎

The decimal argument also needed the entries to stay below a fixed bound. Here they can grow, so a multiple of $q$ need not equal $q$ itself.

## What happens in the empty triangles

Where a cell and both parents are multiples of $q$, write the entries as $qc$, $qa$, $qb$. The rule becomes $c=\lceil(a+b)/2\rceil$, and a chip stays exactly when $a+b$ is odd. If $a$ and $b$ differ by at most one, then **$c$ is the larger parent and a chip stays exactly where they differ**. Steps up and down along a row therefore travel along the two grid directions, leaving a line of ones. Two lines facing each other across a dip meet and vanish. These are the streaks and V shapes in the picture.

For $q=3,5,7$ and 2,187 rows, at least 99.98% of such cells had parents within one step.

## Do the ones thin out?

Adding the rule across a row gives an exact account:

$$2\sum_x\rho_i(x)=(2^n\bmod q)+q\cdot(\text{ones in rows }0,\ldots,i).$$

So if the largest entry grows more slowly than the row number, the share of ones tends to zero.

| rows, $q=3$ | share of ones | largest entry / 3 |
|---:|---:|---:|
| 27 | 0.476 | 5.7 |
| 243 | 0.361 | 33.3 |
| 2,187 | 0.263 | 200.3 |
| 19,683 | 0.188 | 1,244.3 |

Tripling the rows multiplies the largest entry by about 2.5. A proof needs a factor below 3 that persists. The cases $q=5,7$ behave similarly.

**Conjecture.** For every odd $q\ge3$ the share of ones in the first $n$ rows of $\lfloor2^n/q\rfloor$ tends to zero.

## Limits

- The first $n$ rows are a **tiny tip** of the settled pile. For $n=18$ the entire pile has 2,746 rows. The number of rows grows like $M^{2/3}$, exponentially in $n$. In decimal the corresponding ratio stayed near 1.4.
- The rule needs a pile near $2^n/q$. For $2^n$ itself the first $n$ rows are empty.
- The streak rule follows from rounding averages. Whether it is known in the chip-firing literature has not been searched properly.

## Does changing base lose information?

The left edge of a settled pile spells its size in the chosen base, since each edge cell keeps the remainder and passes on the quotient. Thus every base determines the pile. The bases differ in chips: with $d$ directions a firing destroys $b-d$. Binary is the base that conserves chips in two directions, as ternary does in three.
