# How far a pile spreads, and what it costs to combine piles

Start with sixteen chips at one site. Every pair sends one chip right and one up. The numbers of sites reached on successive diagonals are 1, 2, 3, 4, 5, 4, 5, 4, 3, 2. Each site counts even if it passes every chip on. Three questions came out of this experiment.

## Do different pile sizes approach the same profile?

[Seven-page lead draft](../../../output/pdf/chip_firing_convergence.pdf) · [Source](convergence.tex) · [Eightfold experiment](verify_convergence.py)

Count pairs fired at a site. On the next diagonal, a site fires the rounded-down average of its two parents' counts. As a quick test, compare two linear profiles governed by this update. The constant 10 stays 10. On the parity grid another exact profile starts with 10 at sideways position zero and 9 at position two. Their average 9.5 rounds down to 9. This linear profile loses half a unit per step at a fixed position, despite having the same zero spatial curvature as the constant one.

The proposed theorem says that after rescaling, the firing counts approach a unique profile. Its equation allows different rates at integer curvatures. The paper gives implicit limits for width, duration and total work. It also derives a weak limit for the final digits. Six AI reviewers examined parts of the underlying argument. The written synthesis needs independent human review, particularly the discrete comparison on page 4 and the maximum principle on page 5. There is no claimed rate of convergence or exact numerical value of a limiting constant.

Try multiplying the starting pile by eight. For each measurement divide the larger pile's result by the smaller pile's. Width counts the most sites receiving chips on any one diagonal. Duration counts diagonals with arrivals, including the starting site. Work counts all pairs fired.

| Piles in chips | Width ratio | Duration ratio | Work ratio |
|---|---:|---:|---:|
| 8 and 64 | 1.750 | 4.000 | 30.533 |
| 64 and 512 | 1.857 | 3.833 | 28.144 |
| 512 and 4,096 | 1.846 | 3.935 | 30.079 |
| 4,096 and 32,768 | 1.917 | 3.950 | 30.770 |
| 32,768 and 262,144 | 2.000 | 3.993 | 31.802 |
| Predicted limit | 2 | 4 | 32 |

The first duration ratio hits four exactly and the next one drops. The theorem would control the ratios in the limit, with no requirement that they approach it monotonically. The experiment also checks the two signed quadratic updates and the finite heat bounds. Proving uniqueness of the profile requires a separate argument.

## How wide can one pile get?

[Five-page draft](../../../output/pdf/chip_firing_width.pdf) · [Source](width.tex) · [Exact finite checks](verify_width.py)

For 16 chips the widest row has five sites. At sideways distance two, three firings at each of the three central sites would already cost 18 chips. Triangular numbers extend a bound at that distance into the exterior.

An [earlier Lean proof for MathOverflow 375252](https://github.com/lefttosolve2/open-math-agents/blob/e6d9180a18a6be55b0eb73b5670f7eef39376c38/proofs/mo-375252.lean#L130-L244) already gives the triangular barrier and cube-root order. We read the source and did not rebuild that project. This also addresses the missing factor in [Norris's extension report](https://github.com/12fn/chipfire-bottom-triangle/blob/ec1f053c0fac981c510f15aa22283727531ef7c5/extension/REPORT.md#L195-L204).

The proposed refinement places the limiting lower and upper ratios of width to the cube root of mass strictly between 1.086 and 1.484. The draft separates these inequalities from the harder question of convergence. It discusses [Tikhomirov's original question](https://mathoverflow.net/q/375252), including the distinction between a power-law order and an asymptotic ratio of one.

## How much extra work is there when piles meet?

[Eight-page draft](../../../output/pdf/chip_firing_staircase.pdf) · [Source](staircase.tex) · [Exact finite checks](verify_staircase.py)

Two copies of the four-chip pattern can meet in a single occupied cell. Clearing that overlap can require four extra firings. For several starting sites, the forced firings cover a staircase. The main questions are when the lower bound is exact, how to detect equality at first contact, and what happens at larger gaps. The single pass through that region is an instance of the classical burning algorithm. The note gives an equality classification and an exact formula for piles of four or five.

## Status and credit

These are working drafts for mathematical review. A swarm of GPT-6.3 Astra agents and its AI orchestrator did the proof development, checks and drafting in the setting of David Gaden's multidimensional number project. The proofs concern ordinary directed chip-firing with the positive binary two-neighbour carry. The more general private comparison argument in [the frontier study](../../../brainstorming/carry-operators/frontier/size.md) motivated the width bound.

The original investigation concerned [Inagaki, Khovanova and Luo's Conjecture 7.3](https://arxiv.org/html/2601.09125v2#S7). Earlier public arguments by [Saito](https://github.com/retortpasta/inagaki-khovanova-luo-conj-7-3) and [Norris](https://github.com/12fn/chipfire-bottom-triangle) already address it. Norris states the extension to arbitrary masses in Theorem 1.3. We use this as background. No historical priority, human approval or external peer review is claimed.

## Reproduction

Run from this directory. The three tests use Python's standard library and require assertions enabled. Use an empty build directory for the temporary LaTeX outputs.

```sh
python3 -B verify_convergence.py
python3 -B verify_width.py
python3 -B verify_staircase.py
build=$(mktemp -d)
for name in convergence width staircase; do
  pdflatex -halt-on-error -output-directory="$build" "$name.tex"
  pdflatex -halt-on-error -output-directory="$build" "$name.tex"
done
printf 'PDFs in %s\n' "$build"
```

The pile simulations run to extinction with no spatial cutoff. The convergence proof invokes the theorem of sums in Crandall, Ishii and Lions. The two elementary papers include their proofs. The tests check finite examples, including cases where a plausible stronger assertion fails.
