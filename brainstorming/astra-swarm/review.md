# What makes the width bounce back?

Put 16 counters at one cell. Every pair sends one right and one up. Read one diagonal at a time and count sites receiving anything, even if they immediately pass it on. The widths are

    1  2  3  4  5  4  5  4  3  2

Both rows of five shrink to four. What tells us whether the four will grow back to five?

| Five arrivals | Pairs sent | Next four arrivals | Following width |
|---|---|---|---|
| 1 4 6 4 1 | 0 2 3 2 0 | 2 5 5 2 | 5 |
| 1 3 4 3 1 | 0 1 2 1 0 | 1 3 3 1 | 3 |

In the first row of four each endpoint can send a pair, restoring the width. In the second each endpoint has just one counter, and the two central sites feed only three children.

**What rules out a delayed recovery?** Look one layer *before* each five. The counts of pairs sent were 1,3,3,1 and 1,2,2,1. Read from the centre out to a final zero. The drops were (2,1) and (1,1). Each drop sends its smaller half outward and its larger half inward. With (2,1) the outer one moves in and meets an outward one, so the edge can grow again. With (1,1) everything moves in. The [difference proof](README.md#the-edge-has-only-two-choices) shows why those two possibilities suffice at any width. If there is any drop of two or more, the drop just inside a receding edge is at least two.

For any single integer pile of at least two counters with zero external inflow, a shrinkage therefore either reverses immediately or continues until the end. The last descent starts at the greatest width. That would imply [Conjecture 7.3 of Inagaki, Khovanova and Luo](https://arxiv.org/html/2601.09125v2#S7), whose starting piles are powers of two. The [second proof](countdown.md) uses a moving boundary and a linear comparison profile. Both remain proposed arguments pending specialist review. Priority is unassessed.

## A finite check of the induction itself

Run `python3 -B certificate.py` here with assertions enabled. [The checker](certificate.py) tests the shape argument for arbitrary finite row lengths. It takes the update equation from the proof as input. It does not derive that equation or establish termination.

* Read the positive drops from the centre outward. The allowed shapes consist of any number of ones, then any number of larger entries, then at most one final one. Beyond that the row is zero. The starting row is a single drop.
* For consecutive drops a,b the new drop between them is floor(a/2)+ceil(b/2). An odd starting layer has a reflected zero just before the first drop. Both parities use a zero after the final drop.
* It suffices to distinguish outputs 0, 1 and at least 2. Any input of 4 or greater already contributes at least 2 on either side, so trying inputs 1,2,3,4 covers every positive integer for this test. The next induction step applies to the actual integer row afresh. Iterating numerically with capped values could change the answer.
* Keep the stage of the old and new shapes, the last input and the last positive output. These determine all possible future transitions and the result of ending the row here. Visit each distinct state once. Test that every output is admissible, that only the last emission can vanish, and that if it vanishes the result is all ones or empty, or else ends in a drop of at least two.

The even case closes with 11 states and 40 transitions, the odd case with 7 and 24. A separate reconstruction of the full sending rows checked 39,214 examples against the local update. The finite-state check is evidence for the induction, with the mathematical reasoning above explaining why it covers unbounded magnitudes and lengths.

## Where the assumptions matter

**A spread-out start can break the rule.** Put 2,4,8,4,2 counters on five consecutive sites on one diagonal. The first firing counts are 1,2,4,2,1, strictly decreasing from the centre outward. Their drops (2,1,1) violate the shape restriction. The arrival widths are 5,6,5,4,5,4,3,2. The descent from six reverses too late, and the final descent starts at five.

**The contact square gives a lower bound.** For identical piles of 16 at (0,3) and (3,0), subtract what the two piles do separately from what they do together. Each of (5,6) and (6,5) sends two extra counters to (6,6). The [corrected proof](README.md#back-to-the-two-piles) needs at least one from each. [The regression test](contact.py) checks those counts directly.
