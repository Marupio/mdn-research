# How much can a vanishing fraction of changes do?

Compare 0000000 with 0001000, then slide one place to 0010000. The middle window matches itself at shifts 4, 5, 6. The last one matches at 5, 6. In an overlap of length three the latter prefix has reached the 1 while the suffix is still all zeros. The length of the shorter clean end can be read from the matches.

Now start with any periodic reference word $y$ of period $q$, and change letters at infinitely many positions of natural density zero, obtaining $x$. Equivalently the number of changes in the first $m$ positions is $o(m)$. We sample all length-$N$ windows of $x$, count distinct sets of successful shifts in $[1,N-1]$, and call this count $f(N)$. Put $F(X)=\max_{1\le N\le X} f(N)$. Every word here has a finite alphabet.

**Results proved here, awaiting review.**

1. $\sum_{j\ge1}2^{-j}\max_{2^{j-1}<N\le2^j} f(N)=\infty$. In particular for each $\epsilon>0$ one has $f(N)>N/(\log N)^{1+\epsilon}$ infinitely often. The logarithmic exponent 1 is sharp. There is a word with $f(N)=\Theta(N/\log N)$ at **all** large lengths, and even one of order $N/(\log N\log\log N)$.
2. There is no universal divergent lower bound that works at every sufficiently large length, even for recurrent binary examples with linear ordinary factor complexity.
3. If the error positions are automatic, $f(N)=\Omega(N)$ for **every** sufficiently large $N$. If the whole word is automatic too, $f(N)=\Theta(N)$. The three-axis MDN centre is an instance.

A finite set of errors would make the word ultimately periodic. Infinitely many errors of density zero preclude this, since an ultimately periodic error indicator cannot have both properties.

## 1. Packing the clean intervals

A clean run is a maximal consecutive interval of agreement. Runs are finite, have unbounded length, and for each fixed threshold there are infinitely many reaching it. Otherwise eventually even the tail would have errors at positive lower density.

Take two such runs of length at least $h$, the first ending just before $B$ and the second starting at $J>B$. Set $D=J-B$, $N=D+h$. In half-open notation use
$$[B-t,J+h-t),\quad 1\le t\le h/2,\quad t\equiv N\pmod q.$$
The first and last $t$ letters match because $q\mid N-t$. For $t<k\le h/2$ with $k\equiv N\bmod q$ the length-$k$ comparison fails at $B$. Its partner lies inside the second clean run at the same phase. Thus we can recover $t$ by taking the largest matching length up to $h/2$ in the indicated class. Other shifts cannot spoil this. This is a quantitative application of the slide in [Rampersad–Shallit, Theorem 9](https://arxiv.org/html/2612.19321v1#S3.SS2).

For $h=2^k$ let $D_k$ be the smallest such separation and $S_k=2^k+D_k$. We have $f(S_k)\ge \lfloor 2^{k-1}/q\rfloor$. The issue is to control the scale $S_k$.

**Packing claim.** $\sum_k 2^k/S_k=\infty$. The point is that a long clean run needs room before the next one of comparable length. We account for that room one scale at a time.

Stop a prefix just before the first run of length at least $2^m$. Its length $P$ tends to infinity with $m$ since every fixed run is finite. Let $E$ count errors in this prefix. For $k\le m$ let $A_k$ count all sites of that prefix except those in clean runs of length at least $2^k$. Thus $A_0=E$ and $A_m=P$.

For each run in this prefix with length in $[2^k,2^{k+1})$, look from its end up to the start of the next run of length at least $2^k$. We can always do this for $k<m$, since the first excluded run qualifies. Each intervening stretch has at least $D_k$ sites, all counted in $A_k$. The stretches are disjoint for this fixed $k$. Thus at most $A_k/D_k$ such runs are added at the next scale, giving
$$ A_{k+1}\le (1+2^{k+1}/D_k)A_k. \tag{*}$$
If $\sum_k 2^k/S_k$ converged, then $D_k\ge S_k/2$ eventually and $\sum_k 2^k/D_k$ would converge as well. Iterating (*) would give $P\le C E$ with a constant independent of $m$. This contradicts $E=o(P)$.

Group $k$ by $2^{j-1}<S_k\le2^j$. In each nonempty group the sum of $2^k$ is at most twice its largest term, itself at most a constant times $q\max_{2^{j-1}<N\le2^j} f(N)$ by the slide, ignoring finitely many small $k$. This proves the asserted divergence. If $f(N)\le N/(\log N)^{1+\epsilon}$ eventually, the dyadic series would converge. More generally the argument excludes every eventually increasing majorant $g$ with $\sum_j g(2^j)/2^j<\infty$.

**Power saving in the number of errors forces linear peaks.** Suppose the error count through $P$ is $O(P^{1-\delta})$ for some $\delta>0$. If $D_k/2^k\to\infty$, all but finitely many multipliers in (*) are at most $2^{\delta/2}$. Stop iterating at $\min(m,1+\lfloor\log_2 P\rfloor)$, by which time all sites are included. This gives $P\le O(E P^{\delta/2})$, impossible. Thus $D_k=O(2^k)$ along an unbounded subsequence and the slide gives $f(N)\gg N$ there. The proof only needs the error bound along the chosen prefixes.

## 2. An example attaining the logarithmic scale

Take markers $c_i=(\nu_2(i)\bmod2,\nu_3(i)\bmod2)$ from [the two lights](remark6.md), with all four symbols distinct from a blank 0. Write
$$c_1\,0^{g_1}\,c_2\,0^{g_2}\,c_3\,0^{g_3}\cdots,\qquad g_i=2^{\nu_2(i)}.$$
Thus the blank counts start $1,2,1,4,1,2,1,8$. Colours matter for the upper bound. We make no such assertion here for identical markers.

Among $m$ consecutive indices there are at least $\lfloor m/2^{a+1}\rfloor$ of valuation exactly $a$. Hence their gaps sum to $\Omega(m\log m)$, giving at most $M=O(N/\log N)$ markers in **any** length-$N$ window (count the internal gaps). The reference word is all blanks, and the marker density is zero.

**Lower bound at every length.** Choose $K=2^k$ the largest power with $(k+2)K\le N/2$, so $K\asymp N/\log N$. Take a gap longer than $N$ at an index $i$ divisible by a power of two larger than $N$. Just after it, from marker $i+1$ through marker $i+K$, the length is $K+kK/2$ since the first $K-1$ intervening gaps have lengths $2^{\nu_2(j)}$, $1\le j<K$. The next gap has length $K$. End the window at each of the $K$ blanks in that gap. Its first $K$ symbols are blank. The largest border of length at most $K$ equals the number of trailing blanks, giving $K$ sets.

**Upper bound.** All-blank windows give one set. For windows containing a marker, borders made only of blanks form an initial interval of lengths. Its maximum is at most $M$, since the two flanking gaps of a window with $t$ markers have indices differing by $t$, and the smaller gap is at most $2^{\nu_2(t)}\le t$. At the beginning of the word the available left blank length is zero.

Here is why borders containing a marker add very few more sets. Suppose a border of length $b$ contains $t\ge1$ markers. Its two copies align marker $i$ with marker $i+m$ for some $m>0$ and match $t$ consecutive colours. Set $v=\nu_2(m)$. By (1) of [the two lights](remark6.md),
$$t<4\cdot2^v,\qquad t<6\sqrt m.$$
Each of the at most $t+1$ blank portions of the border, even a partial one at an end, is bounded by the smaller of the corresponding gaps, which is at most $2^v$. More precisely at gap index $j$ it is at most $2^{\min(\nu_2(j),v)}$. Summing this bound by counting multiples of $2^a$ among at most $t+1$ indices gives
$$b\le t+(t+1)+\sum_{a=1}^v2^{a-1}((t+1)/2^a+1)
=O((v+1)2^v).\tag{3}$$
A missing initial gap contributes zero.

The shift $N-b$ equals $m$ plus a sum of $m$ consecutive gaps. For $a<v$ exactly $m/2^{a+1}$ have valuation $a$, contributing $m/2$ per level. All higher gaps are divisible by $2^v$. Thus $N-b$ is divisible by $2^{\max(0,v-1)}$. By (3) only $O(v+1)$ values of $b$ are possible for this $v$, and only $O(\log^2 N)$ across **all** windows.

In any one window take the longest border containing a marker. A longer all-blank border is impossible. All other borders are exactly the proper borders of that longest border. Its blank borders have length at most $t$. A proper border containing a marker aligns markers at index distance $m'<t$, hence by (3) has length $O(t\log(t+1))$. Since $t<6\sqrt m\le6\sqrt N$, the second largest border, if present, has length at most $H=C\sqrt N\log(2N)$ for a fixed $C$. There are at most $H$ choices for it. Once fixed, all still shorter borders are the proper borders of a word of this second length. To avoid multiplying $H$ by another large count, split into two cases.

* A blank second border determines all shorter ones. There are at most $H$ choices.
* A second border containing a marker belongs to the same $O(\log^2 N)$ list derived above. Its remaining border sets number at most $F(\lfloor H\rfloor)$.

Consequently for large $N$,
$$f(N)\le C_1 N/\log N+C_2\log^2 N\,(1+H+\log^2 N\,F(\lfloor H\rfloor)).$$
Strong induction gives $f(N)=O(N/\log N)$. Indeed with induction constant $A$, use even the weaker $F(\lfloor H\rfloor)\le A H$ (adjust small lengths), and the second term is $o(A N/\log N)$ uniformly for $A\ge1$. Choose a large fixed starting threshold, then $A$ to cover small lengths and $2C_1$. This proves the matching order.

**One logarithm further.** Replace $2^a$ at valuation $a$ by
$$w_a=2^{a-\lfloor\log_2(a+1)\rfloor}.$$
These are nondecreasing powers of two of order $2^a/(a+1)$. The same counting gives $M=O(N/\log\log N)$ via the harmonic sum. The smaller flanking gap is at most $w_{\lfloor\log_2 M\rfloor}=O(N/(\log N\log\log N))$. For the lower bound use the largest $K=2^k$ with
$$K+\sum_{a<k} K w_a/2^{a+1}+w_k\le N/2.$$
The left side is $\Theta(K\log(k+2))$ with bounded successive ratios. Thus $K\asymp N/\log\log N$ and the final gap gives $w_k\asymp N/(\log N\log\log N)$ sets. For mixed borders (3) still holds by domination. The level-$a$ contribution below $v$ is now $m/2^{1+\lfloor\log_2(a+1)\rfloor}$, so $N-b$ is divisible by $2^{\max(0,v-1-\lfloor\log_2(v+1)\rfloor)}$. This still leaves only $O(\log^3 N)$ candidates. The same induction with the new blank bound works since every fixed power of $\log N$ times $H$ is negligible on this scale.

## 3. No uniform rate at all lengths

Let $g(N)\to\infty$ be any proposed lower bound. Begin with $W_0=1$. At stage $j$ choose $G_j\ge 2^{j+1}|W_j|$ and, after the first stage, $G_j>N_{j-1}$. Put $P_j=|W_j|+G_j$. Choose $N_j>2P_j$ large enough for $g(N_j)>6P_j+2$. Form $W_{j+1}$ from sufficiently many copies of $W_j$ separated by $0^{G_j}$, ending in $W_j$, so $|W_{j+1}|>N_j$. Take the nested prefix limit.

For every fixed $j$ the limit is copies of $W_j$ separated by gaps at least $G_j$. Thus its upper density of ones is at most $|W_j|/P_j$, tending to zero. Every prefix occurs infinitely often. At length $N_j$ a window lies inside a $P_j$-periodic piece or in zeros, or straddles one junction between them. Both pieces on either side of such a junction have available length at least $N_j$. Inside pieces there are at most $P_j+1$ words. At a junction, if one side contributes fewer than $P_j$ letters there are at most $4P_j$ possibilities across the two orientations and two short sides, since the periodic phase at the boundary is fixed. Otherwise every border is shorter than $P_j$ and all such borders are blank. To see this orient the zero side first, reversing if necessary. A border containing a 1 would repeat the long initial run before the first 1 at a later start, impossible since subsequent zero runs in the periodic part are shorter than $P_j$. The blank borders form an initial interval. This gives at most $P_j$ further sets. Hence $f(N_j)<g(N_j)$.

Ordinary factor complexity is linear here. For $|W_j|\le N<|W_{j+1}|$, windows straddling a boundary between a $W_{j+1}$ and a gap give at most $2N$ words, since $G_{j+1}>|W_{j+1}|$. A window inside a gap is blank. Inside $W_{j+1}$, if $N\le G_j$ then at most one $W_j$ is met, so $N+|W_j|$ offsets suffice plus the blank word. If $N>G_j$ then use $P_j\le2N$ phases. Varying the position of the first 1 after an arbitrarily long gap gives the linear lower bound.

## 4. Automatic errors give a gap at every scale

Suppose the error indicator is $k$-automatic. Use digits most significant first, allowing leading zeros. From each reachable state there is a path to a state whose every continuation outputs clean. Otherwise from some state **every** continuation prefix can be extended by at most a fixed number $d$ of digits to an error (finitely many states). If $w$ reaches that state, each of the $k^m$ extensions of $w$ by $m$ digits then gives a bad representation of length between $|w|+m$ and $|w|+m+d$. At some one length at least $k^m/(d+1)$ are distinct, contradicting density zero along powers of $k$. Thus a common length $D$ of paths to permanently clean states works by padding.

Every interval of length $L$ large enough contains an aligned base-$k$ block of length $k^r$ with $2k^r\le L<2k^{r+1}$. The path just proved gives inside it a clean subblock of length $k^{r-D}>L/(2k^{D+1})$.

Fix large $N$. Find $N$ clean letters followed immediately by an error at $B$. Inside $[B+1,B+\lfloor N/2\rfloor)$ find a clean subblock of length $\gg N$. Extend it left as far as possible without crossing the error at $B$, obtaining $[J,J+h)$ immediately preceded by an error. End windows after $t=1,\ldots,h$ letters of this block. Their first $h$ letters are clean provided $h\le N/2$ and $J+h\le B+N/2$. Among border lengths $b\le h$ with $b\equiv N\bmod q$, all $b\le t$ work. Every longer tested suffix contains the error at $J-1$ and fails. Taking $t\equiv N\bmod q$ distinguishes $\gg N$ sets. This works for each large $N$.

If $x$ itself is automatic, the error indicator against a periodic word is automatic by tracking the residue in parallel. The matching $O(N)$ follows since at the least block size $k^r\ge N$ every window is a slice of two successive state images. There are at most $k^r$ offsets and a fixed number of state pairs. This last upper bound is classical.
