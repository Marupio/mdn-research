# A quarter-turn must sometimes move digits far

Can a rule that gives negation in two steps act near each input cell, even
if we let it choose different signed digits at every position and recarry
its answer for free? **No.** For any integer radius R ≥ 0, among the axis
cells from the origin through position 10R there is one whose output cannot
fit in its radius-R square. This bound need not be optimal.

Try the [candidate turn](../native.cpp) on the single cell Y² at (0,2).
It gives X² + XY². A radius-one square would permit only cells with at
least one Y factor. Could carrying put the answer there? Rewrite each X
as 2 − Y, keeping every term. You get 4 − 4Y + 3Y² − Y³. The constant 4
rules out *every* such representation, since all permitted cells would
give constant zero. Here 4 is a signed coefficient before normalization.

## Proof, unreviewed

Inputs are finite integer grids in the nonnegative quadrant, equal modulo
all translates of X + Y = 2. Polynomial division by the monic relation in
Y gives a unique formal X row, and likewise for the Y row. These are exact
changes of representation. Neither axis is assigned a scalar. There is no
cutoff on the output or on carries. The bound 10R only selects test inputs.

Let J be additive on these classes, with J² = −Id. Assume both axis tests
fit for every n through N = 10R. Then J(Xⁿ) is divisible by X to power
max(0,n−R) and has X-row degree at most n+2R. The corresponding Y facts
hold for J(Yⁿ). Both follow by inspecting the square before rewriting.

For a polynomial f let Dᵢf be the coefficient of hⁱ in f(X+h). Thus
DᵢXⁿ = binom(n,i) Xⁿ⁻ⁱ for i ≤ n, and zero otherwise. Additivity gives
integer linearity. On rows of degree at most N write

$$
J(f) = \sum_{i=0}^N p_i D_i f.
$$

This is always possible. Choose p₀ = J(1), then choose pₙ to correct the
answer on Xⁿ, since DₙXⁿ = 1 and Dₙ kills all previous inputs. In detail,

$$
p_n = J(X^n) - \sum_{i<n} \binom{n}{i} X^{n-i} p_i.
$$

Induction gives degree at most n+2R and divisibility by X to power
max(0,n−R) for pₙ. Apply the same expansion to Yⁿ. Each term now has the
factor (−1)ⁱ Yⁿ⁻ⁱ instead of Xⁿ⁻ⁱ, so the identical induction gives
divisibility of pₙ by Y to power max(0,n−R). The distinct linear factors
X and 2−X share no polynomial factor. For n > 4R their required product
has degree 2(n−R) > n+2R. Hence pₙ vanishes.

Use the surviving sum as an operator S on *all* rows. Its order, the
largest index d with nonzero p_d, is at most 4R. It agrees with J through
degree 10R, and increases degree by at most 2R. Thus S² + Id vanishes
through degree 8R. By the product rule its order is at most 2d ≤ 8R, so
the same triangular construction forces every coefficient to vanish.
But if d > 0, the coefficient of $D_{2d}$ in S² is $\binom{2d}{d}p_d^2$, nonzero.
For d = 0 we would need an integer polynomial squaring to −1. Both are
impossible, and the zero operator already fails on 1.

The divided derivatives and product rule are classical. The grid-specific
step is that the same coefficients must retain *both* axis factors because
the carry links the two rows. The argument works unchanged for X + Y = b
with any nonzero integer b, within this integer-grid model.

## Exact finite check

For R = 1 the proof predicts at most 3, 4, 3, 2, 1 new free coefficients
at degrees 0 through 4, then zero. Run `python3 check.py` here with SymPy.
Direct matrix ranks over the rationals, imposing the two axis divisibility
and degree conditions without the square equation or derivatives, gave
cumulative dimensions 3, 7, 10, 12, 13, then 13 through degree 10. This
checks the linear step and the Y² example. The general impossibility rests
on the proof above.
