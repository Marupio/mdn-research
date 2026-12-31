# Audit of *Travelling fronts in multidimensional binary carrying*

## Next revision

Added 19 December 2026. The proposed improvement awaits review.

- [ ] **Review the proposed leading constant before revising Section 8.**
  The paper asks how quickly the lowest plane still receiving counters
  rises. A plane sends one counter upstairs per pair it carries. The
  [new argument, sections A–D](../../brainstorming/carry-operators/frontier/retreat.md)
  predicts that a sufficiently concentrated input of size \(B\) sends
  on the order of \(B^{5/3}\) counters upstairs and that this concentration
  persists. If correct, this gives
  \(h(n)=\log(\log n)/\log(5/3)+O(1)\), a coefficient of about 1.357
  on the paper's \(\log_2(\log n)\) scale. This lies strictly between
  the present bounds of 1 and 2. It would answer both parts of the
  first open question in Section 10.
- [ ] **Decide what to incorporate after independent review.** Check
  seed 12 and the extension to all exponentially growing finite
  nonnegative seeds separately. If only the first survives, retain the
  current general bounds. For any accepted improvement, reconcile the
  abstract, Section 8 (`thm:face`), Section 10, the comparison with
  random branching walks and the reproduction notes. Keep the proof
  self-contained. The earlier review below covers only the older bounds.

[Two-minute example](../../brainstorming/carry-operators/frontier/planes.md) ·
[Focused review prompt](../../brainstorming/review-carry-operators.md) ·
[Current theorem](travelling_carry_fronts.tex#L476)

## Second draft, 5 December 2026

The second draft combines the origin thresholds with the peak-15 classification,
the entropy boundary for positive arrivals, the double-logarithmic face retreat
and the normalized Gaussian bulk. The first draft, including its decimal
appendix and PDF, is available at Git checkpoint `604a497`.

Fable recommended treating the angular boundary and face retreat consecutively
and putting the bulk calculation after both. The manuscript now prints all
four firing grids for the minimal traveller and all ten layers inside the
cube used in the nine-step bootstrap. The initial broad second-draft review
reached its time limit without a verdict. In a separate reading of the full
face-retreat proof, Fable checked both coefficients, the lifetime inversion
and the comparison with a corner pile. He asked for the choice of starting
height to follow the choice of pile size explicitly. The proof now chooses
the diagonal index first and fixes the resulting height for the iteration.
That focused reading took the reach-12 criterion as an input. Section 3
proves it using monotonicity and the quadratic bound on sites per layer.

The exact sparse recurrence reproduced both printed tables of new certificates,
including the complete translated return. Independent checks reproduced both
new study images, the normalized residual bounds at layer 90, and all six slab
lifetimes. The restricted slab recurrence agreed with the full 3D sweep through
layer 32. All seven existing carry tests passed. The revised PDF was compiled
with resolved cross-references and all ten rendered pages were inspected.
The face-retreat coefficient, general capped-seed question and historical
priority remain open.

## First draft at checkpoint `604a497`

**5 December 2026.** Claude Fable 5.2 read the [manuscript](travelling_carry_fronts.tex) independently from its earlier review of the research notes. The first pass covered the entire paper. Fable received the TeX and worked by hand. The local computations and inspection of the rendered figures were separate checks.

## First reading

Fable wrote, “I found no mathematical error in the theorem, the two lemmas, the corollary, or any printed number.” It raised one material objection. The one-third fractal was supported only by a reference to research notes that an outside reader might not have.

Fable reconstructed the four cubic fronts in the orbit table, counted the 27 chips and nine settled ones on each layer, and checked the translation on the entire front. It reproduced the cubic seed-twelve and four-dimensional seed-eight mass sequences, including the strict inequalities 378 > 324 and 400 > 352. It checked the proof that any finite signed stabilization would require at least as many net firings at each site as the nonnegative sweep. Its verdict distinguishes exact finite certificates, which establish the thresholds by induction, from tests on finitely many examples.

## Changes after the first reading

- The appendix now derives the support of the carried one-third display. An integer carry is selected uniquely at every fixed cell as the zero-incoming decimal prefix grows. The surviving cells are exactly the nonzero binomial coefficients modulo three. A second figure shows three scales. The [longer one-fraxis derivation](../fraction_fractals/PROOFS.md) gives the original argument.
- The abstract dates the cubic cycle from layer three. The introduction identifies the returning object as the incoming pattern. The corollary now states the exact finite-display threshold and the upper-digit obstruction even when lower digits are unrestricted. The four-dimensional period leaves 32 ones.
- Fable suggested revisiting finite support in the appendix. Each individual directional tenth has finitely many terms. For the one-third limit both the decimal prefix and the depth of its cascades can be finite. Once the cascade reaches the observed row, increasing its depth has no effect there. The appendix specifies these two cutoffs.
- The growth lemma states its supercritical hypothesis. The proof of the signed obstruction credits the related least action principle. The paper names Kummer’s theorem and cites the published Bond–Levine articles. The two-dimensional paper’s Lemma 2.2 uses the leading-site termination argument for a conservative binary plane started with a power-of-two pile. [Inagaki, Khovanova and Luo](https://arxiv.org/html/2601.09125v2#S2.SS2) · [Bond and Levine I](https://doi.org/10.1137/15M1030984) · [Bond and Levine II](https://doi.org/10.1007/s00029-015-0192-z)

## Reproduction

The seven carry-geometry tests, eight depth-state tests and 22 fraction-fractal tests passed. The carry suite exercised the native two-dimensional comparison. An independent calculation on sorted coordinate tuples reproduced both supercritical thresholds and the return of the full front for all eight travelling seeds across dimensions three and four. For the one-third figure, a direct signed carry sweep on a 75-place prefix with 27 terms per cascade agreed cell by cell with the three plotted windows. The counts were 6, 36 and 216. The proofs in the paper give the assertions for arbitrarily large layers and windows.

[Build and reproduction guide](README.md) · [Carry tests](../carry_geometry/test_carries.py) · [Fractional product tests](../depth_state/) · [Fraxis tests](../fraction_fractals/)

## Final recheck

Fable's verdict on the revision was “the appendix proof closes the thirds issue, and the revision introduces no material problem. There are no outstanding material corrections.”

Fable checked the finite cutoff, the invariant residual interval, the unique integer selected at each cell, the zero-digit criterion and the ternary count. It also rechecked the start of the travelling orbit, the finite-display corollary, the moving boundary identity and the 32 ones deposited in the four-dimensional cycle. It read the figure code. Independently, all 819 plotted cell centres in the rendered PDF were sampled and compared with the finite signed carry sweep. Every cell matched.

The review was an internal mathematical audit. Historical priority and external peer review remain open.
