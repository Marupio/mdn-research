# Does the retreat rate depend on the chosen carry?

[Start with 12](planes.md) · [Binary proof](retreat.md) · [General size argument](size.md) · [Finite checks](stack.txt)

Imagine stacking copies of the checkerboard plane. Every group of eight sends eight counters to the usual squares **plus one directly upstairs**. The extra counter deliberately changes the arithmetic. Will the bottom of this three-dimensional front retreat at a different rate from the familiar binary front?

Here is a proposed answer for fronts whose arrivals become arbitrarily large at individual sites. The checkerboard and the binary plane give **the same leading coefficient**. We can even replace one upstairs direction with several. What controls the coefficient in this class is the number of independent directions inside a sheet.

One detail matters. A step may now skip layers. At a cutoff $n$, process all global layers strictly below $n$ and retain every waiting count at layer $n$ or later. Observe the smallest height among those waiting counts. An empty layer can have a nonempty boundary. For unit steps this agrees with the [previous arrival definition](retreat.md) after the external injections end.

## Statement

Use $r\ge2$ horizontal coordinates and a fixed, full-rank, positive conservative forward rule there as in [the size argument](size.md). A firing spends $b$, sends $b$ within its sheet and also sends $c_i\ge1$ counters one step along each of finitely many additional axes, with at least one such axis. No horizontal shift accompanies these extra steps. Height is the sum of all extra coordinates. Global layer is the sum of all coordinates. Start with finite nonnegative input.

If individual arrival counts are unbounded, the minimum waiting height satisfies
$$
h(n)=\log_\alpha\log n+O(1),\qquad
\alpha=1+\frac{2}{r+1}.
$$
Exponential growth of total arrivals suffices since a layer contains only polynomially many sites. We do not assume that a given small seed explodes. In particular the finite checkerboard examples below do not establish that hypothesis.

For an ordinary unit-axis rule in dimension $d>b\ge2$ take any $b$ axes for the sheet. The observation is then the least sum of the other $d-b$ coordinates. The proposed base is $(b+3)/(b+1)$, giving $5/3$ at radix two and $3/2$ at radix three.

## The argument

**One sheet.** Work in horizontal coordinates. Let $B$ be the total input, $N_0$ its greatest layer and $W_0$ its greatest absolute transverse coordinate over the $r-1$ measurements from the size proof. Let $D,W$ be the corresponding maxima over all arrivals. Let $Q$ count group moves and $R=B^{1/(r+1)}$. For $B>0$,
$$
D\le C(N_0+R^2),\qquad W\le W_0+CR,\qquad Q\le BD/\Lambda,
$$
where $\Lambda$ is the fixed total horizontal layer advance per group.

To verify these inequalities with many injections, replace the point bound in section 3 of the size proof by $\sum_y u(y)G(x-y)/b$ for the input counts $u$. On layers beyond $N_0+R^2$ the contribution per counter is $O(R^{-(r-1)})$, giving $q=O(R^2)$ in the initial band of the depth barrier. Use the same two linear forms as there, bounded on the whole band by $O(N_0+R^2)$. This works because the horizontal grid is nonnegative and full rank. For the transverse barrier start at $W_0+R$ instead of $R$. The source is again absent beyond the band. Finally $\Lambda Q$ is the output layer sum minus the input layer sum, at most $BD$.

Call an input concentrated if $N_0\le\epsilon R^2$ and $W_0\le R$ for a small fixed $\epsilon>0$. The number of counters that fit on any settled layer is at most $C_1R^{r-1}$, by the width estimate and digit cap. Thus at least half the counters must land beyond a fixed positive multiple of $R^2$ for large $B$. Choose $\epsilon$ sufficiently small compared with that multiple. Subtracting the input layer sum gives $Q=\Theta(BR^2)=\Theta(B^\alpha)$ and $D=\Theta(R^2)$. Constants are independent of the input pattern satisfying this condition.

**One upstairs direction.** When a fixed positive integer $c$ goes upstairs per firing, each next sheet receives $B'=cQ$ after all external injections end. For sufficiently large concentrated input, $R'/R$ becomes arbitrarily large as $R$ grows, while the next starting depth and width are at most $D,W$. Hence the concentration condition passes to each successive sheet. For a sufficiently large isolated pile the bounded-error recurrence $\log B'=\alpha\log B+O(1)$ gives $\log B_k=\lambda\alpha^k+O(1)$ with $\lambda>0$ by the geometric-series argument in [section C](retreat.md#c-from-plane-budgets-to-the-front). The last global arrival $T_k$ anywhere in the slab of heights through $k$ satisfies $\log T_k=\Theta(\alpha^k)$.

For an upper bound with any finite input set $S_k=\max(2,B_k^{2/(r+1)},N_{0,k},W_{0,k}^2)$, taking zeros on empty sheets. Beyond external injections, $D_k+W_k^2=O(S_k)$ and $B_{k+1}\le C S_k^{(r+3)/2}$. Hence $S_{k+1}\le C' S_k^\alpha$. This gives $\log(2+T_k)=O(\alpha^k)$ including the height offset. No concentration assumption is needed in this direction.

**Several upstairs directions.** For the upper bound merge all sites at the same horizontal location and height, initially adding their inputs. Make one upstairs direction with $c=\sum_i c_i$. At every location the sum of the individual quotients is at most the quotient of the sum. Induction on global layer shows the merged recurrence dominates the total true arrivals at each projected cell. It need not give equality. For the lower bound start at any sufficiently large actual arrival and keep only one upstairs counter in one direction per firing. By monotonicity the actual process dominates this translated isolated-pile comparison in arrivals and quotients. Its finite height and layer offsets affect only constants. This supplies the matching lower bound.

Finally, after the external inputs are past, a waiting count at height at most $k$ exists exactly when $T_k\ge n$. Any such count will be processed in the slab. Conversely a future arrival in that slab requires some waiting ancestor there because height cannot decrease. Inverting the double-exponential estimate gives the displayed result.

## What was tested

[Seven tests](stack.py) compare a direct multidimensional sweep to complete horizontal sweeps, including the outgoing boundary. They include a three-direction conservative sheet, the checkerboard and a binary rule skipping every other horizontal layer. With two upstairs directions at seed 12 and height cap two, treating their heights as interchangeable overestimates the last arrival, giving 101 instead of 47. The test checks the inequality at every projected position. These finite examples check the comparison mechanism. They do not test an asymptotic constant by curve fitting.
