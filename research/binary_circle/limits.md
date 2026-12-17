# The same points go to opposite ends of a diameter

Start at $(-3/5,4/5)$. Go next to $(-15/17,8/17)$, then $(-63/65,16/65)$. Every point is exactly on the circle. Viewed as ordinary real coordinates they head left to $(-1,0)$. Viewed as forward binary MDNs they approach $(1,0)$.

Here is the entire sequence, for $n\ge1$.

$$
p_n=\left(\frac{1-4^n}{1+4^n},\frac{2^{n+1}}{1+4^n}\right)=z(2^n).
$$

The ordinary squared distance to $(-1,0)$ is $4/(1+4^n)$. But the denominator is odd, so it is invertible in the [forward binary arithmetic](../forward_completion/README.md). The difference from $(1,0)$ is
$$
\left(\frac{-2^{2n+1}}{1+4^n},\frac{2^{n+1}}{1+4^n}\right).
$$
The respective first occupied layers are exactly $2n+1$ and $n+1$. Indeed each factor of 2 moves the first change out one layer, and dividing by a unit leaves the layer unchanged. Thus the same fractions agree with $(1,0)$ on ever larger windows. A reader need only square and carry, or divide modulo powers of two, to see it.

This particular disagreement is already possible in **one** binary direction. It is a classical consequence of the two notions of convergence. The part I wanted to understand was what happens to the extra directions.

## A more severe test

Start with the [rotation with no half](README.md#the-experiment-i-like-best), whose parameter is $XY$. Write two families of exact points
$$
p_n=z(XY+2^n),\qquad q_n=z\left(\frac{XY}{1+2^n}\right).
$$
Both converge to $z(XY)$ in the binary grid. Their parameter differences from $XY$ are respectively $2^n$ and $-2^nXY/(1+2^n)$. The [rotation formulas](rotations.md) preserve convergence. More precisely, subtracting the B coordinates for parameters $s,t$ gives
$$
B(s)-B(t)=\frac{2(s-t)(1-st)}{(1+s^2)(1+t^2)} .
$$
Every factor other than $2(s-t)$ is a unit. Subtracting the A coordinates gives the same expression with $1-st$ replaced by $-(s+t)$, gaining at least one further layer. The two families first differ from the target on layers $n+1$ and $n+3$ respectively. For $n\ge1$ both families still lack a half because their parameters reduce to the same nonzero $XY$ modulo 2.

Use the signed one-direction instrument at an integer setting $a$. For these **finite fractions** retain the signed integer numerator and denominator of the reading, and then take their usual real quotient. Its two parameters are
$$
4a(1-a)+2^n,\qquad \frac{4a(1-a)}{1+2^n}.
$$
For every fixed setting the first tends to positive infinity, the second to zero. Thus **every** such real observation of the first sequence goes to $(-1,0)$, and **every** one of the second goes to $(1,0)$. The full binary limit agrees between the sequences. This is pointwise in $a$, with no uniformity claimed. The fractions have odd origin denominators after clearing, so their readings at all integer settings have nonzero odd denominators.

This separates two operations. We can read a finite fraction and then take a real limit. Taking the MDN limit first loses the information needed to do this unambiguously. Indeed the whole completed ring has [no unital real-valued arithmetic map](README.md#what-i-would-keep-from-the-conjecture).

## How independent are the two limits?

**Proposition.** Fix any two-direction binary circle point $Z$. For each integer setting $a$, prescribe any point $L_a$ on the ordinary real unit circle, allowing the targets to differ arbitrarily. There is one sequence of circle points represented by finite grid fractions with odd-origin denominators such that

* the digit windows converge to $Z$,
* at every fixed integer setting $a$, the ordinary real readings converge to $L_a$.

The order of the quantifiers matters. We select representatives at each stage, and allow different sequences for different targets. We do not assign all those values to a single completed grid.

**Proof.** Write $Z=i^e z(t)$ as in the [parameter theorem](rotations.md#which-circle). For $n\ge1$ choose a finite truncation $t_n$ with the first $n$ layers of $t$. Take the finite list $-n\le a\le n$. For each setting choose a real parameter whose rotated circle point is within $1/(2n)$ of $L_a$. The missing parameter at the opposite compass point is approached by taking a sufficiently large finite real parameter.

For this paragraph alone, write $t_n[a]$ for the ordinary signed integer output of the instrument on the finite truncation. Interpolate a real polynomial $H$ whose values at the distinct inputs $2a$ are the desired parameters less $t_n[a]$. Replace each coefficient of $H$ by a sufficiently close rational of the form $2^n m/q$ with $m$ an integer and $q$ positive odd. Such numbers are dense in the reals by taking $q$ large. There are only finitely many settings, and evaluation and the real circle formula are continuous. We may therefore keep every resulting real circle error below $1/n$.

Use that modified polynomial on the **formal X step** as a correction to $t_n$. Every coefficient is divisible by $2^n$ in binary forward arithmetic, so no earlier layer changes. The parameter still has zero origin, and the rotation formula uses only invertible denominators. Its real readings implement the interpolated corrections because the X output at setting $a$ is $2a$ in one direction. Each fixed setting belongs to every sufficiently late finite list. This proves both convergences.

This argument uses the elementary freedom behind [weak approximation](https://math.mit.edu/classes/18.782/2013fa/LectureNotes11.pdf#page=3) and ordinary polynomial interpolation. It gives no size bound for efficient representatives. The [exact checks](checks.txt) exercise the two explicit sequences and their window agreement, not arbitrary real interpolation.

[Back to the exploration](README.md)
