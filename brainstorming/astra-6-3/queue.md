# Excursion, 11 December 2026

Question I want the reader to be able to decide by hand or with a short calculation. When a new axis joins a product, can one read the arithmetic of the boundary from a single digit? A fit to a finite prefix would leave that question unanswered.

- Read the origin story, corrections, primer, carry and fraction work. Done. Preserve incoming edits.
- Try an exact return-to-centre count with two vs three axes. Look for the mechanism, then decide whether to scale.
- Pursue the surprise, checking a second case with the same rule. Keep separate the finite grid, its visible cells and any proposed limit.
- Check nearby literature and the repository before attributing anything. Write an illustrated or worked account, proof checks, loose ends and a hand-off here. No commits or other agents.

First trial. Signed return counts in three directions gave 1, 2, 9, −8, 125, −684. The mod-five blocks look like the squares of the term counts perturbed by the mod-five corner of the preceding scale. The corner seems to be a signed Franel number. Pursue this, including why squares enter at all and whether the same derivation works in every dimension.

Breakthrough. For the centre with n=pm+r, the answer modulo p appears to be r^(d−1)+(C_d(r)−r^(d−1))F_d(m). F_d counts signed balanced exchanges with exactly m letters per axis, F_3(m) is the signed Franel number. Consequence in decimal appears aperiodic yet identical to the last digit of n² with density one. Next test how far it reaches beyond the centre, including carries. Also check whether alternating the length rule changes the verdict.

Further deduction to write up. Average the three formal expansions of S^(-t) about the axes. Multiplication by the product of all three endpoints f^n gives the only difficult term. Splitting n=mq+r, q a prime power, the low part S^(q−t) f^r forces the high coefficient of f^m/S into just the three positions −e_j when r is away from q. Symmetry makes all three the signed Franel number divided by three. Error terms mod p^a recurse at lower precision. A density-one periodic reference may follow for every fixed display window even after carries. Prove carefully including single and pair endpoint terms.

Second case changed the question. In 4D the corner weights mod 5 are 1,4,2,3,1. No zero! At n ending in 4 or 9 the centre seems balanced on every arithmetic progression inside the class. The digits 4 and 9 themselves appear forbidden. At 5D the original clock appears again. Axis cycles should prove the reduction by five dimensions. Explore this before chasing more projections.

Stronger payoff. On the total-degree layer −3, a ten-cell stencil evaluates S^3 P_n at (−h,0,h) modulo ten. In its expansion just one pair of endpoints survives for large n, along with the sparse three-way term. The result on a density-one set should be binom(n,h). Choose h = 2^j or 5^j. The same three tenths can reveal every fixed precision of the common length, even though the centre is almost periodic. Check the stencil and exact quantifiers. Also found a two-Franel closed form for the raw centre via a Laguerre moment.

Exact improvement, unexpectedly simple. f = 1 − (X+Y+Z)(1/X+1/Y+1/Z) is unchanged by simultaneous inversion. Read the stencil at (−a,−b,a+b) and at the opposite point. The three-way term cancels exactly. For a,b positive and n>a+b the difference is binom(n,a)binom(n,b) mod ten. Diagonal gives bits, diagonal plus (a,2a) gives base-five digits even at every exceptional cutoff. No density qualification needed. The order of operations matters. Take raw differences of the stencils, then reduce. This is the central discovery.

Direct checks passed. Next question. If all the low decimal digits of two cutoffs agree, must their displays agree near the centre? The exact reader proves necessity. For sufficiency, compare a high block of base-five 4s with a block of 2s placed just beyond the known digits. Look for an additional state for the exceptional limits, and test how much must be kept.

The zero-length fibre is far bigger than two examples. Isolated high base-five digits 1+3 give a unit generator and 2+1+1 give valuation one. Each block can simultaneously be made 0 modulo 2^k by shifting one 1 so 5^j ≡ −3. This should realize every 5-adic endpoint amplitude while n tends to zero in both primes. Use a sparse binary control to force the 2-adic amplitude to zero if possible. Record the exact statement.

The answer to the square test is no. At lengths highly divisible by both 2 and 5, sample the square at (−6,0,0). The reading times three reduces to the constant term of ∏(1−u_i^n)^2. With base-five digits only 0,1,2, take two ones and many odd-count twos, versus four ones and many even-count twos. Both endpoint weights can tend to zero at 2 and 5, but the squared digits appear to be 0 and 4. Write finite checks and the proof. This gives an operational reason to keep the boundaries even after seeing every limit digit.

Squared obstruction written. The small pair 200 vs 400 matched all 325 cells of the bounded patch by exact residue calculation and gave squared readings 4 vs 0. The elementary derivative argument for trailing zeros bypasses the general limit machinery. Before closing, check the next power using the same block method and evaluate whether an unbounded hierarchy is tractable.

Hierarchy proof. For every prime L≥7, choose base-five blocks m with F(Lm) a unit and a particular smaller signed balance count A(im,jm,km) zero modulo five. Normalize one nonzero index to 1. If the first digit is 0 at multiples 1..floor(L/5), the other two digit bins must agree. Their normalized difference must then be 0 or ±1. This leaves no triple of three distinct indices, and the two-equal and all-equal cases have explicit forbidden digits. Repeating separated blocks kills all smaller moments to any precision. A second family varies the Lth by a unit. Elementary proof replaces a tentative compact torus argument. Preserve proof and finite witnesses.

Last turn of the question. All separate powers still miss coupling. Examples in [coupling.md](coupling.md) and [messages.md](messages.md) give 0 vs 2 and then all five even answers. A message can be placed in the overlap pattern. The relevant classical record is the ghost sequence of a big Witt vector.

## Hand-off

The exploration, diagrams, literature pass and finite checks are complete. [Start with the worked examples](README.md). The initial statements above record the path, including guesses superseded by proofs. No required decision is pending. The very large block families are mathematical constructions. No independent review, priority determination or change to the project definitions was attempted. To continue, fix the one-sequence experiment in [messages.md](messages.md) and test whether fixing its first mixed moment still allows the next one to vary. That begins a separate question about simultaneous constraints.
