# A binary word with even fewer possible borders

The two lights in [the short proof](remark6.md) force successive candidates for matching ends to grow at least quadratically. Can we make them grow almost exponentially? Here is an explicit binary example. The idea is to reserve a regular set of positions for displaying each binary digit of the position itself.

For example, at positions $1,5,9,13,\ldots$ display bit 2 (the fours bit, with bit 0 the units bit). This gives $0,1,0,1,\ldots$. A shift divisible by 4 but not 8 always flips that bit at these positions. It cannot give a match four letters long anywhere. It suffices to arrange a comparable test for every shift.

## The rule

Use positive positions $i$. Write $b_j(i)=\lfloor i/2^j\rfloor\bmod2$.

* At $i\equiv1,3,2\bmod4$ display bits $2,3,4$, respectively.
* On multiples of 4 write $i=2^{k+2}(2u+1)$ uniquely. Display bit
  $$j=2^k+4+(u\bmod 2^k).$$

These last groups cover bits $5,6,\ldots$ consecutively, once each as a designated residue class. Each position repeats its output on a progression with a power-of-two step, by preserving its class and its displayed bit. Taking a common step for any finite block proves uniform recurrence.

## Proof of the bound

Let $a=\nu_2(p)$ for shift $p>0$. If $a\ge5$, the class displaying bit $a$ has modulus $2^{2k+3}$, with $2k+3\le2^k+4\le a$. Thus adding $p$ preserves the class and flips its displayed bit. Any agreement has length below $2^{2k+3}\le8a^2$. For $a=2,3,4$ use the designated class modulo 4. For $a=0$ compare the classes 1 and 2 modulo 4, in whichever order the shift permits. For $a=1$ compare 1 and 3. In these last cases on stepping by 4 the two binary sequences have different least periods (2 and 8, or 2 and 4). They cannot agree throughout eight consecutive samples. Thus for any match of length $b$,
$$b<32(a+1)^2.$$
This also excludes ultimate periodicity.

For a fixed window length $N$, list all possible border lengths across all windows, appending $N$. For entries $b<c$, both $N-b$ and $N-c$ are divisible by a common power of two exceeding $2^{\sqrt{b/32}-1}$, interpreting zero as divisible by all powers. Hence
$$c-b>2^{\sqrt{b/32}-1}.$$
In particular for large $b$, $c\ge2^{b^{1/3}}$. To count iterations without losing a constant factor, take $T_0=2$ and $T_{r+1}=2^{T_r}$. Once $b\ge T_r^6$ for a sufficiently large fixed $r$, the next entry is at least $2^{T_r^2}\ge T_{r+1}^6$. So at most $\log_2^* N+O(1)$ entries occur, where the iterated logarithm counts applications needed to reach 1 or less. Consequently
$$ f(N)=O(2^{\log_2^* N}). $$
This is unbounded by [Rampersad–Shallit Theorem 1](https://arxiv.org/html/2612.19321v1#S3), or by the doubling lemma, and below every fixed positive power of $\log N$ eventually. It is an upper bound, with no claim of sharpness.

The ordinary factor complexity has zero exponential growth rate. Fix $K$. Outside multiples of $2^{K+2}$ the rule is periodic with some finite period $P_K$ divisible by $2^{K+2}$, since only finitely many classes are used. Thus at most $P_K 2^{1+N/2^{K+2}}$ factors occur. Take logarithms, divide by $N$, send $N$ and then $K$ to infinity. Conversely the match bound forces superpolynomially many distinct factors by considering the first $\lfloor 2^{\sqrt{N/32}-1}\rfloor$ starts.

## A separate short argument from known repetition avoidance

Beck's theorem, in the form recorded by [Pegden, Theorem 1.2](https://www.math.cmu.edu/~wes/pdfs/seqgame.pdf#page=2), already gives a binary word in which matching blocks of length $b$ above a threshold have start distance at least $\lambda^b$, for some $\lambda>1$. Thus all borders at length $N$ are of length $O(\log N)$. Counting arbitrary subsets of those lengths would be too crude. Instead, the longest border of length $b$ determines all smaller borders via the border set of its own prefix word. So
$$f(N)\le 1+\sum_{b\le C\log N}f(b)\le 1+C\log N\,F(C\log N),$$
where $F(X)=\max_{m\le X} f(m)$ and we use the estimate for sufficiently large $N$. First induction gives $f(N)=O(N)$ since $\log^2 N=o(N)$. Substitute twice to get $O(\log^2 N)$ and then $O(\log N(\log\log N)^2)$. This is another negative answer to Remark 6. Unlike the explicit word above, these exponentially separated repeats force positive exponential factor growth. The two arguments are independent.
