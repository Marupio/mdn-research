# Does a split create a new solution of $t^2=t$?

Fable chose the equation in a fresh consultation before the first test. In his words, “First choice: p(t) = t² − t, radix 10.” It has exactly two finite forward roots, 0 and 1, both before and after the split. Completing the decimal grid gives four roots already in one direction. Splitting that completed direction still gives the same four.

## Twelve as a control

Digits are signed integers. In the old grid one forward step is $X=10$. In the new grid $U+V=10$. The embedding sends $X$ to $U+V$ and fixes unity, so it sends $X^2$ to three cells with digits $1,2,1$. Multiplication counts ordered pairs of cells whose positions add to the destination.

Ordinary arithmetic gives $12^2-12=132$. Carry the input once to write $12=2+U+V$, square it and subtract the same input. Alternatively, evaluate at the origin first and carry 132 forward. Here are all the cells.

| Cell | Squaring $2+U+V$ | Subtracting $2+U+V$ from the square | Carrying 132 forward |
|---|---:|---:|---:|
| Unity | $2^2=4$ | $4-2=2$ | 132 leaves 2 and sends 13 to each child |
| $U$ | $2(1)+1(2)=4$ | $4-1=3$ | 13 leaves 3 and sends 1 to each child |
| $V$ | $2(1)+1(2)=4$ | $4-1=3$ | 13 leaves 3 and sends 1 to each child |
| $U^2$ | $1$ | 1 | 1 from $U$ |
| $UV$ | $1(1)+1(1)=2$ | 2 | 1 from $U$ and 1 from $V$ |
| $V^2$ | $1$ | 1 | 1 from $V$ |

The result is the embedded old display $2+3X+X^2$. Fable then proposed three ways a finite computation might mistake a candidate for a zero. We ran them in his order. Eliminating $V=10-U$ gives a unique polynomial for the whole residual.

| Input | Whole residual after the indicated carries | After eliminating $V$ |
|---|---|---|
| $U$ | $U^2-U$ | $U^2-U$ |
| $6+7U+7V=76$ | $57U^2+114UV+57V^2$ | $5700$ |
| $6+7U-3V$ | $57U^2-37UV+6V^2$ | $100U^2-490U+600$ |

For the first candidate, scalar readings $U=0$ and $U=1$ both return zero. For the last two candidates every digit below layer two clears. The boundary distinguishes them. In the signed example, the raw residual has origin 30, first-layer digits $77,-33$, and second-layer digits $49,-42,9$. Carrying the origin adds 3 to both first-layer digits, making $80,-30$. The $U$ cell sends 8 to each child and the $V$ cell sends $-3$. The mixed cell therefore finishes at $-42+8-3=-37$. Ordinary substitution gives $t=10U-24$, whose residual is the same quadratic in the table.

Fable’s decimal control settles after finitely many carries. The original twelve experiment uses three **binary** directions. Applying the same polynomial to its settled digits plus boundary gave 132 at depths 1–4. After three layers the three settled sites alone gave a residual with coefficient 4 at $U^4$ after eliminating the third shift. At every depth the complete sweep equals twelve by the carry relation. The settled digits thus define twelve in the forward completion, since the boundary eventually leaves every fixed window. In the equal-axis real reading each step weighs $2/3$. The positive limiting weight of the boundary leaves the settled digits alone with real sum about $8.48372486062$. [Real tail bound](../manuscript/travelling_carry_fronts.tex#L579) · [Forward windows](../forward_completion/README.md)

## Which conclusion extends to other equations?

Fix the radix $b≥2$ and split one old shift $X=U+V$. On finite forward grids, eliminate $X$ on the old side and $V$ on the new side. The unchanged shifts generate a polynomial ring $A$ over the integers and the new ring is $A[U]$. Every old root still solves its equation under this inclusion. If a candidate has degree $m>0$ in $U$ with top coefficient $c$, and the old polynomial has degree $n>0$ with leading coefficient $a_n$, its residual has coefficient $a_nc^n$ in degree $mn$. This is nonzero in the domain $A$. Nonzero constant polynomials have no roots. This proves the result for every nonzero polynomial in **one unknown** with old coefficients and for any finite succession of splits.

For the completed decimal control, write a one-axis number as a pair in $\mathbb Z_2\times\mathbb Z_5$. The two-axis numbers are pairs of formal series in $U$ over the same rings, with each old pair embedded as a constant. Each component is a domain, so $t(t-1)=0$ gives $t=0$ or 1 in each component. The four choices are all old. The two-axis window checks give precisely the residues $0,1,5,6$ at depth one, $0,1,25,76$ at depth two, and $0,1,376,625$ at depth three.

There is a genuine extra root if the equation allows a completed coefficient that annihilates an entire component. For $E=(1,0)$, fix the polynomial $f(t)=Et$ on both sides. Its old roots are the pairs $(0,c)$ with $c\in\mathbb Z_5$. Its new root $(1-E)U=(0,U)$ has coefficient 1 on the new step in the second component, and its entire product with $E$ is $(0,0)$. Every finer root specializes at $U=0$ to an old root, so the split can enlarge an existing solution set but cannot supply its first member. For any nonzero ordinary integer polynomial every prime component sees a nonzero equation, which forces every series solution to be constant in the new variable. [Proof and finite certificates](README.md#where-a-new-root-does-appear)

## What Fable challenged

After receiving the results, Fable checked the signed candidate by substituting $V=10-U$, the decimal residues by hand, and both proofs. He took the raw cell calculations and the depth-90 real bound from the run. On the positive example he wrote, “E does not exist on the finite grid, so this is a statement about completed coefficients, not an exception to the original question.” We agree. The finite theorem uses the highest occupied row. Its completed counterpart uses the constant term and the domain property in each prime component, since an infinite series can have no highest row. The precise condition is that the **polynomial** remains nonzero in each component. Different coefficients can witness this in different components.

Astra proposed classifying the finite solutions of the two-unknown Pell equation $P^2-(Y^2-1)Q^2=1$ after splitting a different axis. Fable pointed out that any dependence on $U$ would force $Y^2-1$ to be a square in the fraction field of the old grid by comparing leading coefficients. Its simple zeros at $Y=1,-1$ rule this out. He would test the completed version first. With $D=Y^2-1$, he proposed $P=(1+DU^2)/(1-DU^2)$ and $Q=2U/(1-DU^2)$. The denominator has constant term 1 in $U$. This gives a specific series solution through $(1,0)$ to check by windows. To keep $Y$ an independent old axis, the proposed experiment would start with two axes and split the other one. The runs reported here concern the one-unknown equation.

## Reproduce the calculation

Run `python3 research/polynomial_roots/check_idempotent.py` from the repository root. The checker needs Python and SymPy. The earlier [square-root study](README.md) includes the reproducible depth-90 real bound and the completed-decimal controls.
