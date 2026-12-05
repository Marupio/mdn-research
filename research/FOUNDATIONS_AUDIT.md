# Independent audit of the higher-dimensional MDN studies

Claude Fable 5.2 completed an interim critique and then read the six proof studies, their prototypes and tests, the foundation survey and the native division patch. The final full audit had read-only access. Fable checked selected arguments and calculations by hand. Execution counts below come from running the software independently of that reading.

| Study | What Fable checked in the full audit |
|---|---|
| Intrinsic axes | The lift of an arbitrary ring isomorphism to a signed monomial change of basis and the use of the unique heavy coefficient to recover the radix. |
| Dimension arithmetic | The product-dimension argument with an eliminated direction, the Laurent pole obstruction and the edge cases involving one direction or a zero operand. |
| Common arithmetic | The claim about crossing reciprocal steps in every finite placement, and why the scalars invariant under address relabelling reduce to the integers. |
| Carry geometry | Recomputed the entire three-axis binary eight through layer six and checked the figure cell by cell. Also checked parts of the seed-7 and seed-12 orbits, four-axis examples, the capacities 324 and 352 and the five-axis sequence ending at 10. |
| Face arithmetic | Sufficiency of pairwise compatibility, the radix congruence at the two-axis corner and the sharp threshold for thicker faces. |
| Forward completion | The exact count of finite digit windows, the first layers of one third with their retained boundary, and the decimal idempotent construction. |

Fable found no counterexample to these six main mathematical results. It distinguished the exact finite verification from the infinite assertions supplied by the proofs. Neither audit establishes historical novelty or substitutes for specialist peer review.

## Issues raised and disposition

1. **Native direction selection.** Fable noticed that the Y selector read a column-index key as a row. The source confirmed it. A one-line correction to the candidate set restored directional behaviour. The backend regression checks the first reciprocal step. The separate native division study compares all nine X/Y pairs and found their quotient and remainder grids exactly transposed. The division study now gives both the original and corrected values. The row-based diagnostic can still differ drastically between transposes.
2. **Native stopping and evidence.** The exact case returned 2 after repair. For automatic $1/3$ the observed stopping points were also compared with explicit iteration counts. Automatic $1/10$ on X exceeded five seconds; on Y it returned within the cutoff. The final verification log includes the measure column. The identity $DQ+R=N$ verifies finite arithmetic and cleanup; it gives no standalone measure of quotient quality.
3. **Signed binary digits.** Fable suggested strengthening the nontermination obstruction. The carry study now proves it even for targets with arbitrary negative digits and a fixed upper bound of $b-1$. The new finite certificate $8=P+8XYZ$, where $P$ has 27 ones, was checked by explicit signed carries with no residual.
4. **Dimension and status.** The recovery proof qualifies the unit-rank argument in dimension one. The survey labels theorem, construction, observed native behaviour and open questions. The dimension study identifies a two-direction step independently of the radix.

The final run includes 34 tests across the six studies and 13 native backend regressions. The two-dimensional probes also compared 30 complete split-boundary grids, 24 whole-number cases and 18 fixed-direction division calls. Several of these checks are included in the test counts. Higher-dimensional results use exact Python prototypes and mathematical proofs. [Foundation survey](FOUNDATIONS.md)

## Final recheck

Fable rechecked the six requested corrections, including the signed-digit induction, the finite 27-one certificate, the amended direction selector, the evidence for the stopping rule and the revised measurement table. Its final verdict was that the foundations passed the audit with no material mathematical or reporting correction outstanding. The regression suite ran locally; Fable read the evidence and independently checked the mathematics. The 24 whole-number comparisons are the four bases and six inputs in the passing carry-geometry backend test. The automatic wrapper's original timeout was observed directly before the source change.
