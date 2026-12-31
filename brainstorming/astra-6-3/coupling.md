# What if I multiply the same sequence one frame out of step?

The [power experiment](powers.md) suggests keeping the limiting displays of *all* powers. I thought that might be enough. Here is a reason to be more precise about what we want to multiply.

**Deduced here.** There is a sequence $U_j$ of finite products of three matched tenths such that every positive power of $U_j$ has a limiting display. Let $V_j=U_{j+1}$. Every power of $V_j$ obviously has the very same limit as the corresponding power of $U_j$. Nevertheless at $(-6,0,0)$,

| Pairing of finite operands | Eventual digit |
|---|---:|
| $U_j U_j$ | 0 |
| $U_j V_j$ | 2 |

Both joint products converge cell by cell. Neither clock can distinguish the sequences in last digits. Even knowing **every separate power**, the information about which two cutoffs meet is missing. This is a deterministic example. No probability distribution has been chosen.

## How to make the sequence

Take family A of [the square experiment](square.md). It has lengths $n$ with arbitrarily many trailing zeros, $K_1(n)\to4$ in last digits, and $K_2(n)\equiv0\bmod10$ eventually. Here $Q_n=S^3P_n$ and $K_r(n)=[1]Q_n^r$ as before. Take a diagonal subsequence on which every $K_r(n)$ converges in last digits, using finiteness of each residue space. By the lemma there every power of $P_n$ converges cell by cell. Denote the limiting origin counts by $k_r$.

Thin this subsequence once more. After choosing $n_j$ demand that $m=n_{j+1}$ be sufficiently divisible by both 2 and 5 that
$$
 p^{v_p(m)-j+1}>3j n_j,\qquad p=2,5 .
$$
This is possible by trailing zeros. Set $U_j=P_{n_j}$. For each fixed $r$ and $j\ge r$,
$$
 [1] Q_{n_j}^r Q_m^r
 \equiv K_r(n_j) K_r(m)\pmod{10^j}. \tag{15}
$$
Indeed every exponent in the first factor has absolute value at most $3rn_j$ in any coordinate. By [Frobenius lifting](zero.md) each term in $Q_m^r$ lies, modulo $p^j$, on the coarser lattice of spacing $p^{v_p(m)-j+1}$. Only the two origins can meet.

The finite derivative proof in [the square experiment](square.md) applies to $Q_{n_j}^r Q_m^r$ with denominator $S^{6r}$ and congruence modulus $\gcd(n_j,m)$, which has arbitrarily many trailing zeros. The numerator is symmetric, divisible by $S^{6r}$, and its derivatives are divisible by that gcd. These were all the proof used. Thus the limiting count for the paired product is $k_r^2$ at power $r$, whereas the synchronized square gives $k_{2r}$. At $r=1$ the respective counts are $16$ and $0\bmod10$. Dividing by three modulo ten gives the digits 2 and 0 as claimed.

A [direct finite check](blocks.py) expanded both sides of (15) as signed balanced-word counts. For term counts 4 and 125, powers 1 and 2 gave 23 and 5 modulo 25. For 4 and 128 they both gave 4 modulo 8. These test the two prime components separately.

The thinning is important. Moving one term ahead in a general sequence need not create this separation. Here the separation is arranged in advance and makes the effect exact in the limit.

## One object behind the measurements

A classical name emerged once I wrote out the two rules. Let $R=\mathbb Z_2\times\mathbb Z_5$, the ring of compatible last decimal digits. For each prime $p=2,5$,
$$
 k_{pr}\equiv k_r\pmod {p^{1+v_p(r)}}
$$
in its $p$ component. This follows already for each finite Laurent polynomial $Q_n$. Compare $Q_n^p$ with $Q_n(X^p,Y^p,Z^p)$ modulo $p$, raise to $r$, use the binomial lifting argument, and take the constant term. Then pass to the limit.

The sequence $(k_1,k_2,\ldots)$ is therefore the **ghost sequence of a unique big Witt vector over $R$**. Concretely there are unique $a_d\in R$ such that
$$
 k_r=\sum_{d\mid r}d\,a_d^{r/d}.
$$
This is [Dwork's lemma in Hesselholt's notes, Lemma 1](https://math.uchicago.edu/~drinfeld/Seminar-2019/Witt_vectors/Hesselholt%20on%20Witt%20vectors.pdf). The identity map lifts Frobenius modulo each of 2 and 5 on $R$. For other primes the congruence is vacuous. The ring has no integer torsion, giving uniqueness. Here "ghost" is the standard name for the coordinates $k_r$.

The classical operations have two very different physical realizations in this experiment.

- **Reuse precisely the same finite operand $s$ times.** The $r$th count becomes $k_{sr}$, the Witt Frobenius $F_s$ on ghost coordinates (Lemma 4 in the same notes).
- **Multiply two operand families with the separation in (15).** The $r$th count becomes $k_r k'_r$, ordinary Witt multiplication on ghost coordinates. The proof of (15) needs only the separation and works for different limiting sequences as well.

One must retain the total degree along with these coordinates. The product of two degree $-3$ inputs begins at degree $-6$. I am not claiming that MDN addition is Witt addition, that all Witt vectors are attainable, or that there is a single choice of coupling forced by the MDN carry rule.

## A proposed arithmetic for one restricted class

Suppose there are finitely many matched products $P_{n_1},\ldots,P_{n_d}$ in the same three-axis grid, with each length going to zero in last digits. Keep the joint limits
$$
 M_{r_1,\ldots,r_d}=\lim [1]\prod_i Q_{n_i}^{r_i}
$$
for every nonnegative exponent tuple whenever these exist. A common diagonal subsequence always exists. They are joint moments in a purely algebraic sense, with no positivity hypothesis.

For any homogeneous integer polynomial $H$ of degree $h>0$ in the operands, the raw expression $H(P_{n_1},\ldots,P_{n_d})$ has degree $-3h$. Its numerator after multiplying by $S^{3h}$ is $H(Q_{n_1},\ldots,Q_{n_d})$. Its constant term tends to the corresponding linear combination of the $M$'s. The same derivative proof gives its **entire** limiting display. Products of further homogeneous expressions are covered by substitution. Conversely every joint moment is recoverable from the limiting display of its individual monomial. To see it at precision $10^a$, apply [the finite-cone reading](zero.md) with $h'$ at least $\max(3\sum r_i,a-1)$ and read at $(h'-3\sum r_i,0,0)$. The numerator tends locally to its constant term by coarse support at both primes.

Thus in this class the joint data are sufficient and observationally necessary, in the sense that a change in one moment is detectable by some product. There is no minimality claim about the number of parameters needed to encode them.

**The question I would bring back to David.** Fix one sequence of three matched tenths with a limiting display for every power. Align two copies in every possible way by passing to two increasing subsequences. Which values can the digit at $(-6,0,0)$ of their mixed product take? Equality of copies and large separation give two alignments. What is the space between?

**Later in the same excursion.** The parity check gave me a reason to pursue this further. [The pairing construction](messages.md) gives a single sequence realizing the full set of even readings.
