# How frequently must the blocks come back?

Take the word 01201. Shift it by three places. The two letters still facing each other at the ends are 01 and 01. So 3 is a period and 2 is a **border length**. A border means a nonempty proper prefix that is also a suffix. At any fixed length $N$, replacing each shift $p$ by $N-p$ converts a period set to a border set. We count distinct sets, including the empty one if it occurs. Write $f(N)$ for that count across **all** contiguous length-$N$ factors of one infinite word.

The question in [Remark 6](https://arxiv.org/html/2612.19321v1#S3.SS1) asks for some positive power beaten infinitely often by every aperiodic word. Here aperiodic means **not ultimately periodic**. The answer as written is **no**. The answer under the linear recurrence hypothesis of the immediately preceding Corollary 5 is **yes**. It is also yes for every aperiodic automatic word.

These are proofs in this notebook, awaiting independent review. The underlying shortcuts and related literature are separated in [sources](sources.md). Positions start at 1 unless stated otherwise. The proofs work with any finite alphabet.

## 1. A counterexample you can calculate by hand

Above each positive integer write two lights. The first is the parity of the number of times you can divide the integer by 2 exactly, the second does the same for 3. The ordered pair is **one letter** of a four-letter word.

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| letter | 00 | 10 | 01 | 00 | 00 | 11 | 00 | 10 | 00 | 10 | 00 | 01 |

Try shift 6. At positions 4 and 10 the first lights disagree. At 12 and 18 they also disagree. In fact **every** starting position congruent to 4 modulo 8 exposes this shift. It has exactly two factors of 2, and adding 6 leaves just one. Once a comparison is long enough to contain such a site, it must fail.

Write $\nu_q(i)$ for the exponent of prime $q$ in $i$, so the word is
$$x_i=(\nu_2(i)\bmod 2,\nu_3(i)\bmod 2).$$
For a proposed shift $p>0$, put $a=\nu_q(p)$. Every interval of $q^{a+2}$ positions contains an $i\equiv q^{a+1}\pmod{q^{a+2}}$. Then $\nu_q(i)=a+1$ and $\nu_q(i+p)=a$. Thus a length-$b$ match requires
$$b<q^{\nu_q(p)+2}\quad(q=2,3). \tag{1}$$
This rules out every eventual period. Every finite block repeats along an arithmetic progression, since its finitely many valuations are preserved by a common multiple of the corresponding $q^{\nu_q(i)+1}$. Hence the word is uniformly recurrent, meaning that for each length there is a finite bound on gaps between successive occurrences of any of its blocks.

**The decisive step is to compare possible borders of different windows.** For this fixed $N$, list in increasing order *all* lengths that occur as a border of *some* length-$N$ factor, then append $N$. For any two entries $b<c$, (1) forces $N-b$ and $N-c$ both to be multiples of the same powers of 2 and 3, respectively greater than $b/4$ and $b/9$. This also holds for zero when $c=N$. Subtracting gives
$$c-b>b^2/36. \tag{2}$$
For example, two possible border lengths both at least 36 must have difference divisible by at least $16\cdot9=144$. The windows witnessing them need never occur together.

Once $b\ge72$, each subsequent entry divided by 36 is larger than the square of the preceding normalized entry. There are at most $\log_2\log_2 N+O(1)$ possible border lengths. Every border set is a subset of this **one common list**. Consequently
$$\boxed{f(N)=O(\log N).}$$
This beats no positive power infinitely often. Taking a single light would lose the squaring in (2).

Even the ordinary factor complexity and the recurrence function here are $\Theta(N^2)$. By (1) the first $\lfloor N^2/36\rfloor$ starts give different length-$N$ factors. For the upper bound, take $Q_q$ the least power of $q$ strictly above $N$. In a length-$N$ factor, the starting residue modulo $Q_q$ fixes that light except at at most one site divisible by $Q_q$. For that site choose a residue of the start modulo $q^2 Q_q$ forcing valuation exactly $\log_q Q_q$ or one greater according to the desired parity. This works by choosing the quotient at the site congruent to 1 or $q$ modulo $q^2$. Combine the two start prescriptions by the Chinese remainder theorem. The desired factor recurs in every interval of $36Q_2Q_3$ starts. This also proves the stated upper bounds.

With $d\ge2$ distinct prime lights the same proof gives $\Theta(N^d)$ ordinary complexity and recurrence and $f(N)=O((\log N)^{\log_d 2})$. Uniform recurrence alone allows even slower growth. See [a binary construction](binary.md).

## 2. A doubling lemma when returns are controlled

Suppose every length-$R(s)$ block contains every length-$s$ factor, with $R(s)$ the least such length. The function is nondecreasing and $R(s)\ge s$. A word is **linearly recurrent** here if $R(s)\le As$ for a fixed $A$.

A useful observation from the proof of Rampersad–Shallit Theorem 4 is that when a window starts and ends with the same length-$s$ word $V$, its border lengths strictly below $s$ are exactly the border lengths of $V$. This remains true for overlapping copies. We will make two families of windows that each transmit all $f(s)$ choices. A longer comparison always succeeds in one family and always fails in the other.

Here is the entire mechanism in 18 letters. Write **1100110** twice and append **0110**. In each of the four 13-letter windows below, shift 11 compares either 11 with 11 or 10 with 10. Shift 12 tells the two cases apart. Shift 7 tests whether the window stayed within the repeated part.

| start offset from 0 | window | all successful shifts |
|---:|---|---|
| 0 | 1100110110011 | 7, 11, 12 |
| 1 | 1001101100110 | 7, 11 |
| 4 | 1101100110011 | 11, 12 |
| 5 | 1011001100110 | 11 |

The two choices at length 2 have become four choices at length 13. The last two windows reach the mismatch between the first symbol of the second copy and the first symbol of the appended tail. The repeated 110 at the end of each part ensures that both short choices survive.

**Lemma.** For a uniformly recurrent aperiodic word and any $s\ge1$, put
$$U=R(s),\quad V=R(U),\quad L=R(s+V).$$
There exists $s<N\le R(L)+V+s$ with $f(N)\ge2 f(s)$.

**Proof.** Use half-open intervals. Find a length-$L$ match at distance $d$ with $0<d\le R(L)$, for instance by taking the prefix and finding it again in the length-$R(L)$ block starting one position later. Continue comparing until the first mismatch. It must exist by aperiodicity. Calling its left position $B$, we have
$$x[B-L,B)=x[B+d-L,B+d),\qquad x[B]\ne x[B+d].$$
Take the last $U$ symbols before the second mismatch position $B+d$. Find another copy in $x[B+d,B+d+V)$. Write $\Delta$ for the distance between the two starts. Then $U\le\Delta\le V$.

~~~text
                               first mismatch ↓
 first matched block      [ .......... A ]    x
 second matched block     [ .......... A ]    y .... [ A ] ...
                                       |<---- Δ ----->|     (start to start)
                                        x and y differ
~~~

Set $r=\Delta+s$ and $N=d+r$. Consider the starts $t$ of length-$s$ pieces wholly inside the first $A$, at $B-U\le t\le B-s$. These pieces realize every length-$s$ factor.

* **Without border $r$.** The length-$N$ window starting at $t$ ends with the same $s$ symbols, at $t+d+\Delta$. It has no border $r$ because the test at distance $d$ compares $B$ with $B+d$ ($t\le B<t+r$). The borders shorter than $s$ distinguish at least $f(s)$ sets.
* **With border $r$.** First, $f(r)\ge f(s)$ since the second and third copies of $A$, at distance $\Delta$, yield length-$r$ windows starting and ending with each of the same $s$-pieces. Now $r\le s+V$ so $L\ge R(r)$. Every length-$r$ factor occurs inside the first matched length-$L$ block. Its copy at distance $d$ makes a length-$N$ window with border $r$ and transmits all its shorter borders. This gives at least $f(r)$ sets, disjoint from the preceding family.

Both families have **the same** length $d+\Delta+s$. This proves the lemma. No inequality assuming monotonicity of $f$ was used. ∎

**Corollary.** If $R(s)\le As$, take $C=(1+A^2)^2$. The lemma gives $N\le Cs$. Iterating from 1 gives lengths $N_j\le C^j$ with $f(N_j)\ge2^j\ge N_j^{\log_C 2}$. Any smaller positive exponent gives the strict inequality of Remark 6. The running maximum through $X$ is at least a constant times $X^{\log_C 2}$, since successive selected lengths grow by a factor at most $C$. No lower bound at every length follows from this reasoning.

More generally $R(s)=O(s^\alpha)$, $\alpha>1$, gives $N\le C' s^{\alpha^4}$. Iteration yields a running maximum $\gg(\log X)^{\log 2/(4\log\alpha)}$ by taking logarithms of the selected lengths. Together with the prime lights this brackets growth for examples of polynomial recurrence.

## 3. All aperiodic automatic words

Here a $k$-automatic word is read by a finite-state machine on the base-$k$ digits of the position, most significant first. For this section use positions from 0 and allow leading zeros by making a new start state if necessary. We include details so that the result needs no effectiveness assumptions about extracting a minimal subsystem.

Replace a state by its $k$ successors in digit order. Iterating this substitution $\mu$ from the starting state and then reading the outputs produces the word, because digit strings of a given length occur in numerical order. Restrict to reachable states.

**A linearly recurrent word inside the language.** Take a positive power $\sigma=\mu^h$ so that the map taking a state to the set of letters in its image is idempotent under composition of relations, and the first-letter map is idempotent too. Such an $h$ exists because the pair of powers is eventually periodic in a finite semigroup. Take an image support $D$ of minimum size. Each letter of $D$ has image support contained in $D$ by idempotence and therefore equal to $D$. Some $a\in D$ begins its own image by first-letter idempotence. The limit of the nested prefixes $\sigma^j(a)$ exists, and every one of these blocks occurs in the original state word by reachability. Call its output word $z$.

Write $K=k^h$. Each adjacent pair in this limit occurs in some $\sigma^j(a)$. Finitely many pairs suffice, so every $\sigma^m(b)$ for $b\in D$ contains all of them for one fixed $m$. If $K^t$ is the least such power at least $s$, a length-$s$ block lies in the image under $\sigma^t$ of an adjacent pair. Every interval of length $2K^{m+t}$ contains a full aligned $\sigma^{m+t}$ block, so contains every length-$s$ factor. This passes to outputs. If $z$ is aperiodic, the preceding lemma applies and $f_x(N)\ge f_z(N)$. A uniformly recurrent ultimately periodic word is purely periodic, since every prefix occurs inside the periodic tail.

**If $z$ is periodic**, let $q$ be its least period. We show a linear lower bound along a subsequence in $x$. Every length-$m$ factor of $x$ occurs starting before $Cm$ for some fixed $C$. Indeed each adjacent state pair first occurs at a bounded position, and one applies a power of $\mu$ of block length between $m$ and $km$ to a pair enclosing the desired factor.

For each large $u$, a length-$u$ piece of $z$ followed by an incorrect next symbol occurs in $x$. Start with any copy of a length-$u$ piece, follow the periodic continuation until it fails, and take the last $u$ correct letters. A failure must occur. Use the preceding first-occurrence bound on this length-$(u+1)$ factor to put the failure at $B=O(u)$. Now take a prefix of $z$ of length $B+1+2u$ at its first occurrence in $x$. Its last $2u$ letters form a periodic block starting at $J>B$, with $J=O(u)$.

Use windows $[B-t,J+2u-t)$, for $q\le t\le u$. Their common length is $N=J+2u-B=O(u)$. Restrict $t$ to the one class modulo $q$ aligning the periodic phases at $B-t$ and $J+2u-2t$ (their phase difference varies by one per step). Then $t$ is a border. No length between $t+1$ and $u$ is a border, since the suffix lies in the periodic block while the prefix contains the failure after at least $q$ correct letters. A length-$q$ piece fixes the phase by minimality of $q$. Hence $f_x(N)\gg u\gg N$ along unbounded lengths.

This last slide is the device in Rampersad–Shallit Theorem 9. The quantitative addition is a bound on where to find both pieces. In either case every aperiodic automatic word satisfies the power conclusion, including words that are not recurrent. For automatic words with density-zero errors against a periodic word, [the sparse result](sparse.md) is stronger.
