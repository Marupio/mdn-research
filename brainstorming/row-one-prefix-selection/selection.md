# A stable cell on an infinite path of two-lift phases

For every input in the closed interval

    J = [13587/32000, 3397/8000] = [0.42459375, 0.424625],

place 2, row 1 has digit **5 for every prefix length K ≥ 3**. It has digit −4 at K = 2. The interval contains an irrational input whose row-1 phase belongs to [3/8,1/2] at *every* place. The finite sweep therefore settles this cell even where the [fixed-place path certificate](../typical-fraxis-density/fixed-place.md) fails at every depth.

## Carry selection

Use zero-based s, ordinary digits d₁,d₂,… and the floor prefix of length K. Write T_s for its decimal tail starting at digit s+1 and c_s,h_s for its row-zero and row-one outgoing carries. At s=K both are zero. At earlier places,

    c_s = floor((d_(s+1) + c_(s+1) + 4)/10)
    v_s = −(s+1)d_(s+1) + h_(s+1) + c_(s+1)
    h_s = floor((v_s+4)/10),     g_s = v_s − 10h_s.

For a finite prefix, −5/8 ≤ h_s+(s+1)T_s ≤ 1/2 by the [finite residual bound](../../research/fraction_fractals/PROOFS.md). Thus two possible lifts at s mean two possible consecutive integers for h_s. Once c_s is known, the next shallower floor can send both integers to the same carry.

For K ≥ 5 the prefix lies between 0.42459 and 0.424625, so 0.59 ≤ T₃ ≤ 0.625. The first digit of this tail is 6, or it begins with 59. A 6 always carries in row zero, and 59 carries because the 9 sends one into the 5. Hence c₃=1. The residual inequality confines h₃ to {−3,−2}, including at the endpoints. At s=2 the ordinary digit is 4. The numerator with offset is −12+h₃+1+4, either −10 or −9. Both floors give h₂=−1. Also c₂=0. At s=1 we get v₁=−2·2−1=−5, h₁=−1 and g₁=5 at (−3,1). The selected residual there is 2T₁−1. The only shorter prefixes in J's prefix tree at K=2,3,4 are 42, 424, 4245 and 4246. Their direct sweeps give −4,5,5,5 respectively.

## The nested family meets this interval

Put q_s=(s+1)10^s. On J the integer parts of q_s α for s=0,1,2,3 are 0,8,127,1698. Their fractional parts range over J, [787/1600,197/400], [121/320,31/80] and [3/8,1/2] respectively. Each lies in W=[3/8,1/2]. J is the full last interval. Given any full level-s interval, the child starts have spacing 1/q_(s+1). The distance to the next start plus one child width is at most 9/(8q_(s+1)), less than the parent width 1/(8q_s). Successive full children have a common point. A rational with denominator Q has q_s α integral whenever Q divides s+1, so every such survivor is irrational. This proof needs only one survivor and makes no count of them.

## An exact test for the remaining inputs

With the prefix length restored in the notation, define

    B_K(s) = Σ_(t=s)^(K−1) [−(t+1)d_(t+1) + c_(t+1,K) + 4] / 10^(t−s+1).

Then h_(s,K)=floor(B_K(s)). This follows by backward induction since floor((n+floor(x))/10)=floor((n+x)/10) for integer n, including negative n. The same identity gives c_(t,K)=floor(T_t+(4/9)(1−10^(t−K))). For irrational α each full decimal tail is irrational and misses the threshold 5/9. Thus every fixed row-zero carry stabilizes. The terms defining B_K(s) are bounded by (9(t+1)+5)/10^(t−s+1), a summable sequence. Consequently B_K(s) has a real limit B(s) given by the infinite sum with the settled row-zero carries.

At the target, c_(2,K) is eventually fixed and g_(1,K) is the representative in {−4,…,5} of −2d₂+c_(2,K)+floor(B_K(2)) modulo 10. If B(2) is nonintegral, the target settles. If B(2)=n is integral, the target fails to settle exactly when B_K(2)<n and B_K(2)≥n each occur infinitely often. Equality belongs to the latter case. This criterion uses the finite feeders even at long runs of 5s, where replacing each by its eventual value before taking the floor could select the wrong digit. It gives no example of infinite nonsettling by itself.

The [integer and rational checks](check.py) test every prefix intersecting J through length eight, the phase enclosures and the floor identity at s=2. From the repository root run `python3 brainstorming/row-one-prefix-selection/check.py`.
