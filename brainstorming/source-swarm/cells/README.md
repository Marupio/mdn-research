# Which single source cells can three blank faces hide?

Put one signed source at a specified cell and measure the field on all
three unity planes. **No single copy can hide. With enough copies,
exactly seven positions can be hidden.** Three are permutations
of the same asymmetric pattern.

Some sources are impossible before taking any measurement. For instance
after eliminating Z, reducing the source operator modulo two leaves
only the mixed derivative. Every surviving exponent is even in both
coordinates. A lone X therefore cannot come from an integer field.

Try the interior field $F=XYZ$. All faces are blank. Each mixed derivative
removes two different shifts, so $-LF=X+Y+Z=2$ by the binary carry.
Two copies at the origin disappear from all three measurements. Hiding
one copy would require half this field, as explained below.

**Proposed proof, unreviewed.** In the exact finite signed integer model of
[the boundary note](../../calculus-swarm/boundary/README.md), a nonzero
$cX^aY^bZ^k$ equals $-LF$ for some field with three blank faces exactly
when its sorted exponents occur here and the indicated number divides $c$.

| Exponents, largest first | Minimum positive copies |
|---|---:|
| (0,0,0) | 2 |
| (1,1,1) | 12 |
| (2,2,2) | 1680 |
| (4,1,1) | 1680 |
| (4,4,4) | 3153150 |

A cell here is a source specified **before** carrying. For example twelve
copies at $(1,1,1)$ are hidden by $XYZ(XY+YZ+ZX)$. Measurements are exact
two-direction carry classes. No truncation or infinite tails are allowed.

## Why other positions fail

Use the carry to write $Z=2-X-Y$. Then $L=\partial_X^2-\partial_X\partial_Y+
\partial_Y^2$. Two blank faces force every field term to contain $XY$.
Look at degree $d$ in the source $Q$ after rewriting. Write $q_i$ for
the coefficient of $X^iY^{d-i}$ multiplied by $i!(d-i)!$, and $u_i$
for the same measurement of $F$ at degree $d+2$. The derivatives now
just move indices. Thus

$$q_i=-u_{i+2}+u_{i+1}-u_i,\qquad u_0=u_{d+2}=0.$$

For example $d=1$ forces $q_0+q_1=0$, ruling out a source $X$.
In general, if $d\equiv1\pmod3$, the same cancellation gives
$\sum_{i=0}^d w_iq_i=0$ for the repeating weights
$(1,1,0,-1,-1,0)$. Interior coefficients cancel by the recurrence of
the weights, and the two ends cancel since $w_0=w_1$ and $w_{d-1}=w_d$.

Expand $X^aY^b(2-X-Y)^k$. At $d=a+b+j\equiv1\pmod3$, $0\le j\le k$,
divide the test by $c(-1)^j2^{k-j}\binom{k}{j}a!b!j!$. With
$H_i(t)=\binom{t+i}{i}$, this leaves

$$\sum_{i=0}^j w_{a+i}H_i(a)H_{j-i}(b)=0.$$

Every permutation must pass, since any pair of faces can be used.

* For positive exponents a pair with residues $(0,1)$ fails at $j=0$.
  Pairs $(0,0)$ and $(1,2)$ fail at $j=1$ because the two weights
  have the same sign or exactly one is zero. This still leaves the
  mixed triple of residues $(0,2,2)$. Take the first two as the pair.
  The omitted exponent is at least two, so $j=2$ applies, with weights
  $(1,1,0)$ up to sign. The sum cannot vanish. Thus either all residues
  are 1 or all are 2.
* If one exponent is zero and two are positive, pairing zero with
  either positive exponent forces both positives to be 2 modulo 3
  by the same tests. Then $j=2$ with zero first has weights $(1,1,0)$
  and fails. Two zeros and one positive fail at $j=1$ on the zero pair.
* For three residues 2, any omitted exponent at least 3 allows $j=3$
  on the other two. The weights are $(0,-1,-1,0)$ up to overall sign.
  Only $(2,2,2)$ survives.
* For three residues 1, omitting an exponent at least 4 allows $j=2$.
  The weights $(1,0,-1)$ up to sign force the other two exponents to
  agree, say at $t$. An omitted exponent at least 7 also allows $j=5$,
  giving up to sign $2(H_5(t)-H_2(t)H_3(t))$, strictly negative since
  $H_{i+1}(t)/H_i(t)=1+t/(i+1)$ strictly decreases. Thus the only
  remaining options are $(1,1,1),(4,1,1),(4,4,4)$.

## Why the multiplicities are sharp

[The checker](check.py) lists five explicit integer fields $F_m$ as
$XYZ$ times a polynomial. It verifies each source identity by direct
three-shift differentiation and exact carry reduction. It also checks
that the gcd of $m$ and all coefficients of the reduced $F_m$ is one.
By exact harmonic uniqueness in the boundary note, any other solution
with coefficient $c$ satisfies $mF=cF_m$, since the difference is
harmonic with blank faces. Integer coefficients therefore require
$m\mid c$. Conversely, scaling the witness suffices.

Run `python3 brainstorming/source-swarm/cells/check.py` with SymPy.
The exact certificate checks passed, as did a separate finite screening
of 1771 sorted triples with all exponents through 20. The argument above
covers larger exponents. The derivative recurrence is elementary polynomial
algebra. The classification uses this particular carry, integer fields,
source description and face observations. No priority claim.
