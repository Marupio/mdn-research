# Can symmetric clocks turn in different directions?

Yes. Imagine that every clock looks the same when we exchange X and Y.
We put the direction in the **buttons** instead. Three of the existing
buttons reach every point in the starting compass group. The interior
button is essential to this particular set.

Here is the smallest obstruction. Try to produce the B pattern **0110**
on layer 3 with no earlier change. We have the 110 and 011 buttons,
with independent symmetric time grids. Their time unity bits must both
be empty, or B would already change on layer 2. Each time on layer 1
must have both cells empty or both occupied. So the possibilities
for the new B word are

| 110 time on layer 1 | 011 time on layer 1 | Layer 3 of B |
|:---:|:---:|:---:|
| 00 | 00 | 0000 |
| 11 | 00 | 1010 |
| 00 | 11 | 0101 |
| 11 | 11 | 1111 |

We cannot make 0110. The half-angle we are missing starts with the
cell $XY$. Giving the 0110 button **one ordinary tick** solves it.

## What works at every depth

We can use the following three settings. The choice of which outer
button gets the ordinary count is a convention.

| Button | Time input | Choices at seven point layers |
|---|---|---:|
| 110 | Any symmetric binary grid, first five layers | 512 |
| 011 | Ordinary ticks modulo 32 | 32 |
| 0110 | Any symmetric binary grid, first four layers | 64 |

All $512\times32\times64=1{,}048{,}576$ results differ, and they fill the
whole starting compass group at this resolution. An ordinary count is
symmetric because every carry from unity treats both directions alike.
The three **times** are each invariant under transposition. Exchanging
X and Y still exchanges the two outer **buttons**. No symmetry of a
physical law has been broken.

[Try in the rate experiment](velocity.html). The mixed setting
$(1,-2,3,-1)$ on its first four buttons has the same seven-layer turn
as these three settings on the first three, with all others zero.

| 110 | 011 | 0110 |
|---|---:|---:|
| $1+XY$ | 30 | 1 |

At eight layers the equivalent settings become
$1+XY+X^4Y+XY^4$, 62 and $1+X^3Y+XY^3$. Reducing them to the previous
cutoff reproduces the three shorter inputs. This is a calculation
of turns. A projected sum of phasors can depend on the projection
settings as well as on the turn.

## Why these three, and why no fewer?

Each button has a [half-angle rate](velocity.md). Call them $U,V,W$,
with first layers $X,Y,XY$ respectively. A general half-angle H,
having empty unity, admits one and only one expression

$$
H=U A+V b+W C
$$

where A and C are symmetric time grids and b is an ordinary binary
count at finite depth (a compatible binary integer in the limit).
Here A is a **time multiplier**, separate from the point coordinates.

To see this, suppose all earlier layers are correct and take the
remaining word $h$ on layer $d\ge1$. Work with binary polynomials
since the carries only go to later layers. Put $S=X+Y$. We need

$$h=X a+Y S^{d-1}e+XY c,$$

where $a,c$ are symmetric patterns on layers $d-1,d-2$, and e is
one ordinary bit. At $d=1$ omit c. The three terms specify the new
digits of the two symmetric times and the $2^{d-1}$ bit of the count.

1. Read e from the pure Y bit of h. Remove $YS^{d-1}e$.
2. Everything left has an X factor. Remove that factor to obtain Q.
3. We need $Q=a+Yc$. Add Q to its transpose. This gives
   $Q+Q^\top=Sc$, determining c. The division by S works because
   the sum vanishes on identifying the two variables in the binary
   polynomial. Its quotient is symmetric. Finally $a=Q+Yc$ is symmetric.

This gives existence and uniqueness on that layer. Put the new digits
into their actual times and recompute the next residual **with carries**.
The procedure works on every further layer. The recovered prefixes
cannot be disturbed by any later choice. For an n-layer point we need
$\max(0,n-2)$ layers of A, the same number of ordinary bits and
$\max(0,n-3)$ layers of C.

For the direct check we can use B of the point instead of a half-angle
grid. A remaining half-angle word h on layer d gives changed B word
$Sh$ on layer $d+1$. Remove that known factor first and apply the
three steps above. [The check](interior_buttons.py) uses this version.

Any two fixed principal buttons capable of covering the first layer
would have to supply independent first patterns. To obtain a target
with vanishing first layer their two time unity bits must then both
be zero. Symmetry restricts the next time layer to one bit per button,
so there are at most four results for the eight possible words on
half-angle layer 2. Three buttons are necessary from four visible point
layers onwards. If we allow [arbitrary directional time inputs](velocity.md),
the earlier two-button result applies.

This proof concerns fixed principal buttons, additive half-angle rates
and independent, symmetric time inputs. The usual separate quarter-turn
is still required to leave the starting compass group. External
review is open.

[Back to XY](interior.md) · [Reproduction and scope](interior_checks.md)
