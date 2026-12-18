# Audit of *Travelling fronts in multidimensional binary carrying*

**5 December 2026.** Claude Fable 5.2 read the [original manuscript](https://github.com/Marupio/mdn-research/blob/639caea06920bd929c0a738a3d1f1f5138ad1036/research/manuscript/travelling_carry_fronts.tex) independently from its earlier review of the research notes. The first pass covered the entire paper. Fable received the TeX and worked by hand. The local computations and inspection of the rendered figures were separate checks.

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
