# Can the choice of pairing carry a message?

I thought I was finishing the notebook when I asked the question at the end of [the coupling experiment](coupling.md). The answer for this class is surprisingly complete.

**Deduced here, unreviewed.** There is **one** increasing sequence of term counts. Make three matched tenths at each count and call their finite product $U_j$. Each separate power $U_j^r$ has a limiting digit display. Now take two increasing subsequences of this one sequence. No observer of the individual limiting displays, even of all their separate powers, can distinguish the inputs by those observations.

By choosing which terms to pair, the limiting digit of their mixed product at $(-6,0,0)$ can be **any of 0, 2, 4, 6 and 8** in residue notation. These are all the possibilities at trailing-zero lengths. More strongly, one can transmit **any infinite base-five stream** by the pairing. The individual limit of every power is unchanged throughout.

The term counts here are extremely large. The proof is about information in a limit. The requisite digits in an actual small grid need not look like the limit.

## Two small ingredients

Let $Q_n=\prod_i(1-u_i^n)=S^3P_n$ as before, and $A(a,b,c)$ be the signed balanced-word count. For **different** positive lengths $n,m$, write $s=n+m$. The mixed origin count is
$$
 J(n,m)=[1]Q_n Q_m
 =10+\sum_{x,y,z\in\{n,m,s\}}\epsilon_x\epsilon_y\epsilon_z A(x,y,z),
 \qquad \epsilon_n=\epsilon_m=-1,\quad \epsilon_s=1. \tag{16}
$$
The 10 is the empty term plus three choices of axis pair times three choices of equal positive length. Formula (16) follows by multiplying $(1-u^n)(1-u^m)$ separately on each axis.

**Parity.** All triple counts with two equal positive lengths and the third positive are even. Swap the equal axes. A fixed word on the third axis would need each of its letters to be unchanged under the swap, which is impossible. Terms with three distinct lengths occur six times. Thus $J(n,m)$ is even. For equal lengths use $[1]Q_n^2\equiv[1]Q_n\bmod2$ and $[1]Q_n=4-F(n)$, also even. The [derivative lemma](square.md), with modulus $\gcd(n,m)$ as in [the coupling argument](coupling.md), gives the digit $J(n,m)/3\bmod10$ eventually for lengths tending to zero in last digits. This proves the exclusion of odd digits in this setting.

**Selection by two isolated digits.** Imagine placing a 2 on the $n$ side alone at a high base-five position, and a 2 on the $m$ side alone at a different high position. The three available lengths $n,m,s$ have local values $(2,0,2)$ and $(0,2,2)$ at these positions. Among any three chosen labels, the count at the first position vanishes modulo five unless **exactly two** entries are 2 or all three are zero. One 2 cannot balance, and three twos have weight $F(2)=10$. Apply the same condition at the second position. All three zeros at one position would force three twos at the other. So the only survivors are permutations of $(n,m,s)$.

Repeat these isolated positions at least $a$ times on each side, with sufficient space between positions. By the gap rule in [the power proof](powers.md), the unwanted terms vanish modulo $5^a$. For mixed lengths the same rule follows by expanding one position at a time. A position containing digits $(b,c)$ contributes a Laurent polynomial with lengths chosen from $(b,c,b+c)$ raised to $5^B$, where $B$ is its position. Its support modulo $5^a$ is on the lattice of multiples of $5^{B-a+1}$. Place it farther out than the entire previously used exponent range at that precision. This forces multiplication of constant terms. For a fixed finite set of powers, use the maximum of the required gaps.

The surviving six terms have positive signs and the same count $A(n,m,n+m)=\binom{n+m}n$, since the long word must supply all letters to the other two axes. Thus
$$
 J(n,m)\equiv10+6\binom{n+m}n\pmod{5^a}. \tag{17}
$$

## The simplest signal

Keep the same numbers of base-five 1s, 2s and 3s in both operands. Leave all digits isolated across the two operands except for $c$ coincidences of a 1 with a 1. The binomial in (17) has a factor of 2 for each such coincidence modulo five and 1 elsewhere. Overlap a pair of 3s instead and the factor is $\binom63=20$, zero modulo five. Combined with parity, the readings are

| Coincidences | No overlap | One 1-pair | Two 1-pairs | Three 1-pairs | One 3-pair |
|---|---:|---:|---:|---:|---:|
| Digit at $(-6,0,0)$ | 2 | 4 | 8 | 6 | 0 |

A remaining duty is to ensure trailing zeros and agreement of **all** the separate powers. The construction below does this and allows much higher precision at the same time.

## The complete signal

At precision $5^a$ the contribution of a coincidence at a sufficiently high position is the limiting binomial weight
$$
 \beta=\lim_{B\to\infty}\binom{2\cdot5^B}{5^B},\qquad
 \gamma=\lim_{B\to\infty}\binom{6\cdot5^B}{3\cdot5^B}
$$
for a 1-pair and a 3-pair respectively. These are five-adic limits. They exist by the elementary constant-term lifting argument of [the zero-length experiment](zero.md), applied to the balanced counts $A(1,1,2)$ and $A(3,3,6)$ and their dilations. A single unpaired digit contributes exactly 1. We have $\beta\equiv2$ and $\gamma\equiv20\bmod25$, using $\binom{10}5$ and $\binom{30}{15}$. Thus $\beta$ generates the units at every precision since its fourth power is 1 modulo five but not modulo 25. The valuation of $\gamma$ is exactly one.

Every chosen $z\bmod5^a$ can consequently be realized as $\beta^c\gamma^d$ with $0\le c<4\cdot5^{a-1}$ and $0\le d\le a$. Take $d$ equal to the valuation, capped at $a$, and choose $c$ for the remaining unit. We arrange this many overlaps, pairing only identical digits. By (17) the result will have $J(n,m)\equiv10+6z\bmod5^a$.

## Make one sequence serve every message

At stage $a$ prepare a pair for **each** residue $z\bmod5^a$. Each length in every pair has exactly $N=4\cdot5^a$ copies of each of the base-five digits 1, 2 and 3, at positions at least $a$. The unused positions are zero. Choose the overlaps as above. There are plenty of unpaired positions of each type.

1. **Separate powers at five.** For each positive triple $1\le i,j,k\le a$ and either length $n$, the count $A(in,jn,kn)$ is the product of the limiting single-digit weights for 1, 2 and 3, each raised to $N$, modulo $5^a$. The positions are taken sufficiently far out and widely spaced for these finitely many tests as well as for (17). By Euler's theorem each unit raised to $N$ is 1 at this precision. Each nonunit gives 0. Thus for a fixed triple the answer is eventually the same 0 or 1 for **every** length, independently of its partner and the stage. Equation (13) in [the power proof](powers.md) settles all separate origin counts at five.

2. **Separate and paired counts at two.** Prescribe the same binary residue for both lengths modulo $2^M$. Use $a$ separated copies of $2^b-1$ with $2^{b-1}> \max(a,2)$, starting high enough for $2^a$ to divide the residue and with a sufficiently long high gap before position $M$. The binary argument of [the power proof](powers.md) kills all positive triples through power $a$. It also kills every positive triple in (16) modulo $2^a$. Indeed at each binary block the three labels have respective multipliers $1,1,2$, so bit $b-1$ of each positive local length is 1. The triple $(1,1,1)$ has even weight. The unspecified high parts may differ, but the gap keeps them separate. Hence $J(n,m)\equiv10\bmod2^a$.

3. **Impose both binary residues.** Reserve a solitary 1 in each length. Place all other base-five positions, including shared ones, at huge separated multiples of the order of five modulo $2^M$. The sum of the nonreserved digits in each operand is $6N-1\equiv-1\bmod4$. Each missing 1 therefore needs a multiplier congruent to 1 modulo four. The powers of five exhaust these possibilities, so place the two reserved digits independently at sufficiently high distinct positions satisfying their congruences. This introduces no new overlap. Make every new pair larger than all lengths already used. Order the two members of each pair by size, which does not affect the product.

List the resulting lengths stage by stage. Each stage is finite. They tend to infinity ordinarily and to zero in last digits. By the derivative lemma, every power has a common limiting display across this **one** list. For any prescribed five-adic $z$, select the pair for its residue at every stage. This gives two increasing subsequences. Their mixed product has limiting origin count
$$
 J\longrightarrow (10,\ 10+6z)\quad\text{in }\mathbb Z_2\times\mathbb Z_5.
$$

The mixed derivative lemma gives its entire limiting raw display as this count times $E(1/S^6)$, followed by the digit sweep. A finite cone recovers each fixed precision of the count by [the origin reading](zero.md) with 6 replacing 3. The affine map $z\mapsto10+6z$ is invertible at five. Thus every message is distinguishable, even though each input individually looks the same to every power test.

## Finite checks

[The integer experiment](blocks.py) checked all 27 triples of labels at the two selection positions. Exactly the six permutations survived. It computed the binomial weights from finite positions for moduli 5, 25 and 125 and found every residue in each case.

Separately, for the base pairs $(2,10),(27,35),(152,160),(777,785),(77,85)$, a direct balanced-word evaluation of (16) gives origin count residues $6,2,4,8,0$ modulo ten. The pairs illustrate the five overlaps in table order. This checks the origin counts. Those small lengths do not all have the trailing zeros required to turn division by three into a digit reading at the chosen cell. The full limiting construction is a proof, not a numerical run.

## A boundary to the result

If one holds the two *individual power limits* fixed, how freely can one prescribe **several** mixed moments at once? This example controls one. For instance, after fixing $[1]Q_n Q_m$, what can $[1]Q_n^2 Q_m$ still do? Those are different questions from choosing a convention for which pairings MDN arithmetic should allow. The proof supplies a reason to make that choice explicit.
