# What can a source hide behind three blank faces?

Suppose we can read the field on each face of a finite signed grid and
want to recover the source that produced it. **If the source is affine,
the faces determine both slopes and the parity of the constant.** In a
larger family with permutation symmetry, one new independent signal
survives at each of degrees 2, 8, 14, … after allowing integer rescaling.

One field mark at $(1,1,1)$ means $B=XYZ$. Each face discards it because
all three exponents are positive. To get its source, remove one step
in each of two different directions in all three ways, then subtract
the ways to remove two ordered steps in the same direction. Here there
are no same-direction pairs. The source is $X+Y+Z$, exactly two copies
at the origin by the binary carry. So even perfect face readings can
miss a uniform pair. A single uniform unit is possible (use the field
$XY$), but cannot hide, as proved below.

We compare two fields by subtracting. A **hidden** source is a difference
$Q=-LF$ with all three faces of the difference field $F$ zero. This
asks whether face data can agree with those of *some* zero-source field.
Only attainable sources can actually occur.

## Exact setting and test for any degree

Proposed proofs, unreviewed. As in the [boundary note](../../calculus-swarm/boundary/README.md),
use finite integer stencils in nonnegative positions modulo the carry
$X+Y+Z=2$, with no cutoff or discarded outgoing terms. Each face is the
quotient by its shift. Formal elimination of $Z$ gives the polynomial
ring in $X,Y$ with
$L=\partial_X^2-\partial_X\partial_Y+\partial_Y^2$.
Degree always means total degree after that rewrite. The three shifts
are distinct prime factors, so a blank field has the form $F=B R$.

**Degree bound.** If a nonzero blank field has degree $n$, its source
has degree at least $n-3$. Otherwise its top two homogeneous pieces
would each be harmonic and vanish on the X and Y faces. To see what
that requires, take a formal coefficient $\omega^2+\omega+1=0$ and put
$w=X-\omega Y$, $\bar w=X-\omega^2Y$. Then
$L=3\partial_w\partial_{\bar w}$. In positive degree $m$ the two faces
force a harmonic piece to be a multiple of $w^m-\bar w^m$, and zero
unless $3\mid m$. Hence $3\mid n$ and the preceding piece vanishes.
On the Z face, the top difference becomes
$(-1)^n[(X+2\omega^2)^n-(X+2\omega)^n]$, with nonzero degree $n-1$
coefficient. Lower pieces cannot cancel it. This proves the bound and
excludes any nonzero blank harmonic field.

Consequently for a given source of degree $d$, solve the linear system
with columns $-L(B X^i Y^j)$ for $i+j\le d$. Retain **all** output
coefficients through degree $d+1$. A rational solution is unique if
it exists. The source hides exactly when this solution exists and every
coefficient is integral. This gives a terminating test including all
divisibility conditions.

For affine data $R$ has degree at most one. A nonconstant $R$ would
require a harmonic leading piece of degree four, already excluded.
Hence exactly the even constants hide. Write the source in the basis
$1,X,Y$ to read the claim about slopes.

## Which symmetric patterns remain visible under rescaling?

Put $A=XY+YZ+ZX$. The field $AB$ gives source $12B$ with blank faces.
In contrast $A^2+4B$ gives $12A$, and **no nonzero multiple of A can
hide**. Thus among these two attainable sources the interior pattern
$12B$ can disappear from the observations, while $12A$ always leaves
a signal.

Through degree three the exact symmetric hidden sources are
$2a+12bB$ for integers $a,b$. Indeed the count below gives two
rational hidden directions, spanned by the outputs of $B$ and $AB$.
Their field combination is $B(a+bA)$. After eliminating $Z$, the
coefficient of $X^4Y$ is $b$, then subtracting $bAB$ leaves $aB$.
Thus both coefficients must be integers for an integer field.

More generally, work over rational coefficients for this paragraph and
proof. This asks whether *some* nonzero integer multiple can hide, by
clearing denominators. Every symmetric source is uniquely a hidden
source plus a finite linear combination of

$$ A,\quad A^4,\quad A^7,\quad \ldots,\quad A^{3k+1},\quad \ldots $$

The coefficients in that decomposition are the detectable signals.
These are formal representatives. Any rational source can be produced
by a rational field, since $3\partial_w\partial_{\bar w}$ can be
integrated termwise and the result averaged with its conjugate. Clearing
denominators gives integer examples.

**Count.** A symmetric hidden source forces its unique blank field to
be symmetric by permutation invariance. Symmetric polynomials are
polynomials in $A,B$ since averaging a lift gives a symmetric lift and
the first elementary symmetric function is fixed. Degree uses weights
2 and 3. Indeed the top forms at $Z=-X-Y$ are algebraically independent
(their Jacobian is nonzero). Let $h(d)$ count $2i+3j=d$ for nonnegative
$i,j$, and $H(d)$ count the pairs through $d$.

The degree bound gives $H(d)$ candidate coefficients in $R$. For the
output to have degree at most $d$, the degree $d+3$ piece of $BR$ must
be harmonic. Among its $h(d)$ coefficients the allowed dimension is
one if $6\mid d$, zero otherwise. To verify this, the only possible
top difference above has $m=d+3$ divisible by three. Swapping $X,Y$
multiplies it by $(-1)^{m+1}$. The line is invariant under all
permutations since at top degree the three faces are the three lines
$X,Y,X+Y$ and the operator is invariant. All transpositions are
conjugate, so odd $m$ gives full symmetry. The difference then vanishes
on all three lines, so after division by the top form of $B$ the quotient
is a symmetric top form and lifts to $R$ by elementary symmetry.
One may divide the difference by $\omega-\omega^2$ for rational coefficients.

By injectivity, subtracting the hidden dimension from $H(d)$ leaves
$h(d)-[6\mid d]=\lfloor(d+4)/6\rfloor$, counting pairs by the parity
of $j$. This is exactly the length of the proposed list through $d$.

**Independence.** For a combination ending at $A^{3k+1}$, take
$d=6k+2$. A blank field producing it has no degree $d+3$ piece by
the preceding argument. Its degree $d+2$ piece is a combination of
top forms of $A^i B^j$ with even $2\le j\le 2k$ and $i\ge2$.
The degree $d$ output from each such term by the product rule is

$$3i(i+3j)A^{i-1}B^j-j(j-1)A^{i+2}B^{j-2}$$

using top forms throughout. The largest $j$ present therefore survives
with nonzero coefficient, incompatible with a pure power of $A$.
For $k=0$ there is no candidate term. This proves independence.

## Reproduce

Run `python3 brainstorming/source-swarm/inverse/check.py` with SymPy.
The [checker](check.py) includes `blank_field(q)`, which returns the
integer witness or `None`. It removes ordered steps in three directions before
using the carry. It verified the examples, affine rank and symmetric
quotient ranks and representatives through degree 14. The all-degree
claims rely on the arguments above. Harmonic coordinates and elementary
symmetry are classical. The degree bound, divisibility test and surviving
patterns concern this particular carry and observation. No priority claim.
