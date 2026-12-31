# A pile of threes settles into Pascal's triangle

**Question.** Can MDN carrying take a known fact about Pascal's triangle and return a statement about chip-firing? For the decimal-style rule, yes. For the conservative binary rule this argument fails, but [an altered pattern survives](binary.md).

**Status, 30 December 2026.** Proof drafted and checked by AI. No human review. Two web searches found no earlier statement, which is weak evidence of novelty.

## By hand

Start with 333333 chips in one cell. Any cell with ten or more fires: ten leave, one arrives to the right, one arrives above. The rest disappear. When nothing can fire, the first five rows are

~~~text
row 0          3
row 1         3 3
row 2        3 6 3
row 3       3 9 9 3
row 4      3 2 8 2 3
~~~

Now take Pascal's triangle modulo 3, writing 3 in place of 0.

~~~text
row 2        1 2 1
row 3       1 3 3 1
row 4      1 1 3 1 1
~~~

The chips left in a cell are **(ten times its own entry, minus its two parents' entries) / 3**. The middle of row 4 gives (30 − 3 − 3)/3 = 8. Its left neighbour gives (10 − 1 − 3)/3 = 2.

Wherever a cell and both parents are multiples of three, the answer is 8. Almost every entry of Pascal's triangle is a multiple of three. So almost every cell among the rows covered here ends with eight chips.

![Settled piles](pile.png)

Each coloured point is one cell. Rows run downwards from the starting cell. The red line is where the prediction stops.

## Statement

A cell with at least $b$ chips loses $b$ and sends one to each of its two forward neighbours. Let $b\ge3$, let $q$ divide no power of $b$, and start with $M=\lfloor b^n/q\rfloor$ chips. Among the $n(n+1)/2$ cells in rows $0,\ldots,n-1$, the proportion finishing with exactly $b-2$ chips tends to 1 as $n\to\infty$. If $q=p$ is prime there are $O(n^{\log_p(p(p+1)/2)})$ exceptions.

## Proof

Let $F_i(x)$ be the firings at position $x$ of row $i$ and define

$$\rho_i(x)=b^{n-1-i}\tbinom ix-qF_i(x).$$

Let $r_i(x)=\rho_{i-1}(x)+\rho_{i-1}(x-1)$, with $r_0=b^n\bmod q$ and $\rho=0$ outside the triangle. Pascal's rule says the arrivals at the cell are $(b^{n-i}\binom ix-r_i(x))/q$. If $s$ chips remain then arrivals equal $bF_i(x)+s$, so

$$b\rho_i(x)=r_i(x)+qs,\qquad 0\le s\le b-1.\tag{1}$$

**The entry is determined.** By (1), $\rho_i(x)$ lies in an interval of length less than $q$ starting at $r_i(x)/b$. Its residue modulo $q$ is that of $b^{n-1-i}\binom ix$. Hence the residues determine every $\rho$ and every $s$.

**The entry stays small.** If all entries in a row are below $q(b-1)/(b-2)$, then (1) gives the same strict bound on the next row. It holds initially since $r_0<q$. As $b\ge3$ the bound is at most $2q$.

**The entry is positive.** Both edge entries are nonzero modulo $q$, since $q$ divides no power of $b$. By (1), a cell with a positive parent is positive.

**Conclusion.** An entry divisible by $q$ is therefore exactly $q$. If a cell and both parents have binomials divisible by $q$, then $s=(bq-2q)/q=b-2$. Every exception is a nondivisible entry, a child of one, or on the edge. For fixed $q$ almost all binomials are divisible by $q$ (a classical fact, usually credited to Singmaster; citation to be checked). For prime $p$ the first $p^k$ rows contain $(p(p+1)/2)^k$ nondivisible entries. Every nondivisible entry has at most two children, which gives the stated count. ∎

## Computed

`check.py` fires piles using only the rule and compares every cell of the first $n$ rows with the residues. All 1,540 combinations of $3\le b\le13$, $2\le q\le29$ and $n\in\{1,2,5,17,30\}$ agree. For $b=10$, $q=3$ the share of eights is 0.270, 0.478, 0.641 and 0.728 for 27, 81, 243 and 486 threes. Convergence is slow. In one random 243-digit pile each digit has a share between 0.098 and 0.104.

## Limits

- The statement covers rows $0,\ldots,n-1$. The pile runs on for about 40 per cent more rows in decimal, and no pattern is claimed there.
- For $b=2$ the bound $q(b-1)/(b-2)$ is lost and entries may grow with the row. That is the chip-conserving rule studied by [Inagaki, Khovanova and Luo](https://arxiv.org/abs/2601.09125).
- The first $n$ rows are a finite, nonnegative-digit version of the share and residual argument in [the fraction proofs](../fraction_fractals/PROOFS.md). The method is not new to this project.
- Nothing has been carried in the other direction, from chip-firing to Pascal's triangle.
