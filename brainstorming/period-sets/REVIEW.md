# Can two different short patterns collapse into one?

**Review of [the Remark 6 proofs](remark6.md), 18 December 2026.** Three fresh AI agents worked from separate briefs without the preceding conversation. Each led one review. A second agent checked each of the three main arguments. I checked the arguments against [the v1 statements](https://arxiv.org/html/2612.19321v1#S3.SS1), ran the new tests and added a separate check of the automatic construction. The reviews found a gap in test coverage. No one found a counterexample to the proofs. This is a same-model review, with no claim of independent human verification or historical priority.

## A test worth doing by hand

Write 1100110 twice, then append 0110. In this 18-letter row take the four windows of length 13 beginning at offsets 0, 1, 4 and 5. A border of length $b$ means the first and last $b$ letters match. At length 13 this is the same test as shifting by $13-b$.

| Start | Window | First and last two | First and last one agree | First and last six agree |
|---:|---|---|---|---|
| 0 | 1100110110011 | 11 | yes | yes |
| 1 | 1001101100110 | 10 | no | yes |
| 4 | 1101100110011 | 11 | yes | no |
| 5 | 1011001100110 | 10 | no | no |

The two-letter choice survives in both halves of the table. The six-letter test splits the halves. That makes four different sets regardless of any other matches. The question for the doubling lemma is whether the same device preserves **every** choice in the short windows, including when the longer copies overlap.

**What the original checks missed.** The hand example does have two choices. But all 48 configurations in [the earlier loop](check.py#L334) use a block of length $U=2$. For $s=1$ every short set is empty, and for $s=2$ there is only one start within the block. The loop exercises the success and failure of the longer comparison. It cannot detect a merger between two distinct short sets. The stronger tests below require multiple choices to survive simultaneously.

## 1. The two-prime counterexample

The [question as printed](https://arxiv.org/html/2612.19321v1#S3.SS1) allows the exponent to depend on the word. Its quantifiers are
$$\forall x\text{ aperiodic}\quad\exists c_x>0\quad\forall M\quad\exists N>M:\ f_x(N)>N^{c_x}.$$
One word with $f_x(N)=O(\log N)$ refutes even this formulation. The two-prime construction uses four symbols, the [bit construction](binary.md) uses two, and the positive recurrence result works over any finite alphabet.

**Attempted objection.** The two matches might occur in completely different windows. Why can their lengths be compared? For each $q=2,3$, define $M_q(b)$ to be the least power of $q$ strictly greater than $b/q^2$. By the single-shift obstruction in [§1](remark6.md), a match of length at least $b$ forces the shift to be divisible by $M_q(b)$ wherever it occurs. At fixed $N$ let $b<c$ be possible border lengths. Both $N-b$ and $N-c$ have this divisibility. The latter can even be zero if we append the sentinel $c=N$. Therefore
$$c-b\ \ge\ M_2(b)M_3(b)>b^2/36.$$
Starting at $b\ge72$, each step more than squares $b/36$. Consequently the number of candidates is at most $\log_2\log_2 N+O(1)$, with coefficient one. Taking subsets yields the claimed logarithmic upper bound. No simultaneous occurrence was used.

**Return distance versus recurrence.** Let $P(N)$ be the number of distinct factors. In the notation of the original proof,
$$P(N)+N-1\ \le R(N)\le 36Q_2Q_3+N-1.$$
The added $N-1$ converts available starting positions into a block length. Even when the two exceptional sites coincide, prescribing their valuations poses no conflict because the two moduli are coprime. This verifies the quadratic recurrence claim. The word has bounded gaps for each fixed length but need not satisfy the linear hypothesis of Corollary 5.

**Independent enumeration.** For a single prime, every letter away from a multiple of $q$ is zero. On the multiples, deleting the common factor $q$ complements the shorter word of parities. Enumerating the possible offsets and recursing therefore gives every factor. Each shorter word can be lifted at the requested offset since an occurrence can be moved arbitrarily far right by a suitable prime power. The two projected words can be combined by the Chinese remainder theorem, and their border sets intersect. The new calculation found 23,944 distinct factors at length 100 and exactly five period sets
$$\varnothing,\ \{96\},\ \{98\},\ \{99\},\ \{96,99\}.$$
The spacing test passed at every length through 200. The largest count in that range was 21 at length 167. The binary review separately checked the low-bit cases, the coverage of the reserved residue classes and the tower bound, plus the alternative deduction from [Beck's theorem as stated by Pegden](https://www.math.cmu.edu/~wes/pdfs/seqgame.pdf#page=2).

## 2. Doubling, including overlap

Use the [original lemma's notation](remark6.md#L54). We can sharpen the statement to
$$U=R(s),\quad V=R(U),\quad L=R(s+V),\qquad s<N\le R(L),\quad f(N)\ge f(r)+f(s)\ge 2f(s)$$
for some $r=s+\Delta$, $U\le\Delta\le V$. Here $x$ is uniformly recurrent and aperiodic.

* Find the length-$L$ prefix again in the length-$R(L)$ block starting one place later. The distance $d$ is at most $R(L)-L+1$. Continue until the first failure at $B,B+d$. A failure exists by aperiodicity. The length-$L$ blocks immediately preceding the failure agree.
* Write $A=x[B-U,B)$. Its copy ends at $B+d$. The block $[B+d,B+d+V)$ contains another $A$, at distance $\Delta$ from the start of that second copy. This gives the stated inclusive bounds on $\Delta$. Set $N=d+r$. Since the word is nonconstant, every positive length has at least two factors, so $L\ge s+V+1$. Hence $N\le R(L)-L+1+s+V\le R(L)$.
* For each $B-U\le t\le B-s$ the length-$N$ window from $t$ starts and ends with the same $s$ letters. Its test at distance $d$ includes the failure because $t\le B-s$ and $t+r\ge B+s>B$. Thus **no** border $r$ occurs. Restrict the border set to lengths below $s$ to recover the original set. This yields at least $f(s)$ different sets, also at both endpoints.
* The second and third copies of $A$ similarly transmit the same short sets at length $r$, proving $f(r)\ge f(s)$. Since $r\le s+V$, every length-$r$ factor occurs within the first length-$L$ match. Copying each across distance $d$ makes length-$N$ windows **with** border $r$. Restriction below $r$ recovers each of the $f(r)$ sets. The common length and the opposite answers at $r$ prove the sum bound.

Overlapping length-$L$ copies require no independence. In fact $d>s+V$. Otherwise every length-$d$ factor occurs in the first length-$L$ block, and that block is $d$-periodic. Every length-$d$ piece there has the same letter counts. Sliding by one anywhere in $x$ must then drop and add equal letters, forcing a global period $d$. This also rules out $d=\Delta$. The proof above does not depend on that extra observation.

If $R(n)\le An$, the sharper length bound gives $N\le A^2(1+A^2)s$. Iteration at the chosen lengths therefore works with every
$$0<c<\frac{\log 2}{\log(A^2(1+A^2))}.$$
This is a small improvement to the constant, without a change in the qualitative conclusion. No monotonicity of $f$ is needed.

### A nontrivial overlapping test

Generate the Fibonacci word from 0 by replacing 0 by 01 and 1 by 0. Use zero-based starts. At $s=5$ there are four different short sets. An exact case has $U=17,V=50,L=198,R(L)=574$, $B=231,d=144,\Delta=21$. The matched blocks overlap by 54 positions. Here $r=26$ and $N=170$.

| Short borders below 5 | Start with border 26 | All borders there | Start without 26 | All borders there |
|---|---:|---|---:|---|
| none | 36 | 5, 13, 26, 81 | 214 | 5, 13, 47, 81 |
| 1, 3 | 37 | 1, 3, 5, 13, 26, 81 | 215 | 1, 3, 5, 13, 47, 81 |
| 2 | 39 | 2, 5, 13, 26, 81 | 217 | 2, 5, 13, 47, 81 |
| 1, 2 | 41 | 1, 2, 5, 26, 81 | 219 | 1, 2, 5, 13, 47, 81 |

These eight witnesses suffice. The exact language has 171 factors and 40 sets at length 170. In particular 81 is a border in every row above. Treating 26 as the *longest* border would have broken the argument. Only membership at 26 matters.

The test derives the complete adjacent-pair languages by checking closure under the substitution. At a scale where every substituted letter has length at least $m$, every length-$m$ factor sits in one such pair image. Within the full pair images the code finds how far a window must extend to include the first occurrence of every required factor. It doubles the trial window length until all starts with that much space succeed. Taking the maximum required length over those starts gives the exact recurrence length, since all trial windows occur and every possible trial window is included.

Across Fibonacci $s=1,\ldots,6$ and Thue–Morse $s=1,\ldots,4$ all 73 tested choices passed. Of these 60 had multiple short sets, 18 had overlapping matched blocks and 15 had both. Both extremes $\Delta=U,V$ occurred.

## 3. Automatic words

The [automatic proof](remark6.md#L81) must handle machines whose internal states and visible letters have different periodic behaviour. The following details make the distinction explicit.

1. Give the leading-zero start a zero loop and output $x_0$. The substitution on states lists their successors in digit order. A common positive power has idempotent support relation and first-letter map. One can take any sufficiently large multiple of the eventual cycle length of the pair of powers. For a smallest image support $D$, every state in $D$ has image support contained in $D$, hence equal to $D$. The first-letter map fixes some $a\in D$. Call the limit of its nested images **the state word** $y$, and the letter-by-letter output **the visible word** $z$. All its factors occur in $x$ by reachability and alignment of images.
2. Every adjacent **state** pair of $y$ occurs in some common iterate of $a$, by finiteness and nesting. One more substitution level puts that iterate in the image of each state in $D$. The aligned block argument gives linear recurrence for $y$ and hence for $z$. If $z$ is aperiodic, use doubling for $z$ and factor inclusion in $x$. Uniform recurrence ensures that an ultimately periodic $z$ would be periodic from the start.
3. If $z$ is periodic, it is the **original** word $x$ that must furnish a failure. Let $M$ be the latest first occurrence of any adjacent state pair in the original state word. For a length-$m$ factor choose the least $k$-power $H\ge m$. Its offset within the image of an enclosing pair is less than $H$. Reusing the earliest copy of that pair places the factor before $(M+1)H\le k(M+1)m$. This applies even to factors seen only once. In particular the required length-$(u+1)$ factor containing a failure places $B=O(u)$. A prefix of $z$ of length $B+1+2u$ then gives $J>B$ with $J=O(u)$ for the later periodic piece.
4. Let $\alpha$ be the expected phase at $B$ and $\beta$ the phase at $J$, modulo the least period $q$ of $z$. In $[B-t,J+2u-t)$ the phases for a length-$t$ comparison are $\alpha-t$ and $\beta+2u-2t$. Take $q\le t\le u$ with $t\equiv\beta+2u-\alpha\pmod q$. This gives a border. For $t<b\le u$, the suffix begins at or after $J$ since $b+t\le2u$. Its first $q$ symbols would determine the phase uniquely, so it cannot match the prefix across the failure. The largest border **up to $u$** equals $t$. There are at least $\lfloor(u-q+1)/q\rfloor$ choices, and $2u+1\le N=J+2u-B=O(u)$. This also covers $q=1$.

The extraction test enumerated all 95 reachable binary transition tables on up to three labelled states with a fixed leading-zero start. It checked the support and first-letter construction, then compared closure of the pair language with its occurrence in every sufficiently high state image.

A separate family has start state $S$ with successors $S,(0,0)$. From $(p,h)$ read digit $e$ and go to $((2p+e)\bmod q,h\mathbin{\mathrm{xor}}e)$. Output 0 at $S$ and the $p$-th symbol of a primitive binary cycle at $(p,h)$. The second component tracks bit parity internally but is hidden. At every power of two the output restarts the cycle. For odd $q>1$ the output is aperiodic. Indeed, any eventual period would be a multiple of $q$ by looking inside long pieces, and comparing across a restart would then require $q$ to divide the length of the preceding piece, a power of two. If the proposed period is a multiple of $q$, it is at least $q$, so the comparison across a sufficiently late restart covers a full cycle.

All 666 choices of primitive cycles of lengths 3, 5, 7 and 9 were tested on 4,096-letter prefixes at every initial phase and four values of $u$. All 22,344 configurations and 76,363 selected windows passed. For cycle 100 and $u=32$ one instance has $B=64,J=321,N=321$ and ten different maxima $4,7,\ldots,31$. The finite test checks the periodic slide. The universal assertion depends on the argument above.

## Reproduction and limits

Run `python3 -B review.py` from this directory. [The script](review.py) uses the standard library, with assertions enabled. It is independent of the original calculation code. The binary tests examine 131,072 positions, every shift through 16,384 at every fitting start, and the designated classes through bit 4,096. These checks target the three Remark 6 arguments and the auxiliary binary example. They do not establish novelty, certify the rest of the notebook or substitute for specialist review.
