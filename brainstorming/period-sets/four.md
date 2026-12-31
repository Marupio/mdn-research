# Four axes and a Fibonacci count

At 250 term counts per window the four-axis centre word gives exactly
$$\varnothing,\quad\{200\},\quad\{240\},\quad\{200,240\}.$$
The only possible matching ends have lengths 50 and 10. Both can occur together. At length 1250 we can also have a match of length 250. Any two of the three can occur together. All three together are impossible.

**Theorem proved here, pending review.** For four decimal axes, at $N=10\cdot5^k$, $k\ge0$, all possible periods are
$$N-10\cdot5^v,\qquad 0\le v<k.$$
A subset of these periods occurs precisely when the selected exponents in increasing order have no consecutive pair except possibly the **first two selected**. With Fibonacci numbers $F_0=0,F_1=1$,
$$\boxed{f_4(10\cdot5^k)=F_{k+3}-1.}$$
The order on this subsequence is $N^{\log_5((1+\sqrt5)/2)}$. In particular the all-length linear lower bound for three axes fails for four. This is a subsequence theorem, with no assertion that it gives an upper envelope.

## Turn a window into a row of weights

From [the centre rule](centres.md), the letter at term count $n$ has parity $n$. Its residue modulo 5 is $n^3$ except at $n=5m+4$, where it is $4+3W(m)$ with
$$W(5u+a)=W(u)w_a,\quad W(0)=1,\quad w=(1,4,2,3,1)\pmod 5.$$
Every weight is nonzero. A shift must be even. If it is not divisible by 5, comparison at two ordinary positions fails, since cubing permutes the five residues. In any five comparisons at most two involve an exceptional position. At our even lengths the only shorter overlaps to examine are 2 and 4. At 4 the same count suffices. At 2, since $N\equiv0\bmod5$, the two prefix residues and two suffix residues are four distinct residues, so only one can be exceptional. Hence every period is a multiple of 10.

The window contains $Q=2\cdot5^k$ consecutive exceptional slots starting at some weight index $s\ge0$. Every such $s$ is realized, for example by starting at $5s+4$. A shift $5h$ with positive even $h<Q$ works exactly when
$$ W(s+i)=W(s+h+i),\qquad 0\le i<Q-h. \tag{1}$$
The ordinary positions match automatically.

## Which overlaps survive?

Write $v=\nu_5(h)<k$, $h=5^v H$. Matching weights at this shift cancels the common low $v$ digits, since they contribute the same nonzero multiplier. Thus every coarse index $\lfloor(s+i)/5^v\rfloor$ touched by (1) must match at shift $H$.

To bound a run of such matches, inspect ratios $E(u)=W(u+1)/W(u)$ in arithmetic modulo 5. They read
$$E(5u+a)=(4,3,4,2,E(u))_a,$$
including the carry at digit 4. Two consecutive equalities of weights at distance $H$ require equality of the corresponding ratios. Here is the complete list of low starting digits where the two ratios could agree, leaving the last entry of the ratio row unrestricted.

| $H\bmod5$ | possible digits for a ratio match | maximum consecutive ratio matches, wrapping allowed |
|---|---|---:|
| 1 | 3,4 | 2 |
| 2 | 0,2,4 | 2 |
| 3 | 1,2,4 | 2 |
| 4 | 0,4 | 2 |

For row 2 the wrapping run is 4,0. Therefore at most **three** consecutive coarse weights match. The number $(Q-h)/5^v$ is positive and even and is a lower bound on the number touched. It must be 2. The corresponding digit overlap is $10\cdot 5^v$, as claimed, and $H=2\cdot5^{k-v}-2\equiv3\bmod5$.

Write $s=(5u+a)5^v+z$ with $0\le z<5^v$, and put $D=2\cdot5^{k-v-1}$. The coarse comparison starts at $5u+a$ and shifts by $5D-2$. It touches two weights if $z=0$, three otherwise. The third row of the table shows that $a\in\{1,2,4\}$ is necessary, with only $a=1$ possible when $z>0$.

If $a=1$, comparing the first two weights requires
$$W(u+D-1)=4W(u),\qquad W(u+D)=2W(u). \tag{2}$$
The third equality then follows since $4\cdot2=3\bmod5$. In particular $E(u+D-1)=3$. If $v+1$ were selected too, it would have a nonzero lower part and so its digit would be 1. But then $u\equiv1\bmod5$, $5\mid D$, and $E(u+D-1)=4$. This rules out a following selection. Thus any adjacent selected pair starts at a digit 2 or 4 with all lower digits zero. It can occur only at the very bottom of the selected list.

## Realizing every allowed set

Build $s<5^k$ by choosing its $k$ base-five digits, least significant indexed by 0.

* Write 1 at each selected position, except that if the first two selected positions are adjacent, write 2 at the first of that pair.
* Put 2 immediately **above** each selected 1 if the position exists. These positions are unselected.
* Put zeros below the first selection. Fill every other unused position with 3. For the empty set one can take all digits 3, or $s=0$.

No unselected digit can work. The extra 2's have a nonzero lower part. For each selected position, $u<5^{k-v-1}$, so $W(u+D)=2W(u)$ by prepending a 2. At a selected 1, either $v=k-1$ and $E(u+D-1)=E(1)=3$, or the digit above it is 2, giving the same ratio. This proves (2). At a selected 2 the lower part is zero and only two weights are compared. Their equalities are $2W(u)=W(u+D)$ and $3W(u)=4W(u+D)$, both true. This proves sufficiency.

Finally, subsets without any adjacent pair number $F_{k+2}$ by splitting on the last position. If the initial pair starts at $i$, $0\le i\le k-2$, the subset above it must skip $i+2$ and is otherwise free of adjacency. This contributes $F_{k-i-1}$ (including the end case). Summing adds $F_{k+1}-1$. ∎

The exact calculations in [check.py](check.py) enumerate actual factors for $k=0,1,2$ at digit level and through $k=4$ at weight level, including **all** even shifts in (1). The code also tests the construction directly. A Fibonacci count for Thue–Morse along powers of two in [Rampersad–Shallit Theorem 11](https://arxiv.org/html/2612.19321v1#S4) is a useful comparison. The word, scale and formula here differ.
