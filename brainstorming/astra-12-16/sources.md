# What I borrowed and what I would check next

This was a first comparison with the literature, on 16 December 2026.
These are the ingredients that seemed closest. I have no priority finding.

## Starting points in this project

* The [overview](../../gui/help/overview.md) and [research principles](../../research/TASTE.md)
  fix the carry, distinguish a digit from the number and keep the finite ends.
* The [higher-place endpoint identity](../../research/fuzzy/BOUNDARY_PROOFS.md#3-the-apps-higher-fractional-places)
  is the triangular change of coefficients in the cross-product argument.
  The [formal completion](../../research/decimal_infinite/FORMAL_PROOFS.md)
  explains why the formal coordinates preserve the carry class.
* [Face arithmetic](../../research/face_arithmetic/README.md) explains
  why a suitably anchored outside line can be read independently of the
  rest. The general theorem allows an arbitrary interior ambiguity. For
  the product of two directional words the outside lines alone constrain
  both words down to a short list.
* [Depth state](../../research/depth_state/README.md) studies cutoff
  information in mixed products. The [earlier notebook](../astra-6-3/README.md)
  finds information in the pairing of limiting families. Here the
  cutoffs are finite and known. The unknowns are the input digits.
* [Forward completion](../../research/forward_completion/README.md)
  identifies the finite windows and their cardinalities. The snapshot is
  another representation of these windows, with a way to sample them on a
  later layer. Its additivity and the convolution identity are direct
  consequences of the carry. The [existing code](../../research/forward_completion/windows.py)
  supplied an independent multiplication and sweep.

## External comparisons

* **Two unknown factors.** Yanjun Li, Kiryung Lee and Yoram Bresler,
  [Identifiability in Blind Deconvolution with Subspace or Sparsity Constraints](https://arxiv.org/abs/1505.03399),
  study when a convolution identifies two inputs under structural
  restrictions. I checked the abstract for scope. Their model uses
  circular convolution. Here the inputs are the bounded decimal cascade
  templates and the observation is a complete finite carry class.
* **Inverse diffusion.** Siddartha Reddy and Sundeep Prabhakar Chepuri,
  [Sampling and Reconstruction of Diffusive Fields on Graphs](https://arxiv.org/abs/1907.00892),
  study temporal samples at a subset of vertices for an initial field or
  a time-independent external source. I checked the abstract. Our exact
  source recovery uses a different restriction, a bounded digit at each
  space-time site, with one final time in an explicit split process.
  The readout may use selected bits of exact integers. I found no basis
  to transfer it to general physical inverse heat problems.
* **Which sites may be omitted.** Brad Osgood, Aditya Siripuram and
  William Wu, [Discrete Sampling and Interpolation](https://arxiv.org/pdf/1204.0992#page=7),
  Theorem 4 and the determinant ratio around equation (13), give the same
  arithmetic of residue counts for universal Fourier sampling on prime
  powers. I used that comparison to separate the established determinant
  test from the snapshot problem. Here the omitted sites enter through
  divisibility by a power of $1+z$. The interval test in the notebook
  specializes the residue condition to that particular moving strip.
* **Errors.** Guy Castagnoli, James L. Massey, Philipp A. Schoeller and
  Niklaus von Seemann, [On Repeated-Root Cyclic Codes](https://www.isiweb.ee.ethz.ch/papers/arch/gcasta-mass-inspec-1991-1.pdf),
  treat parity checks and distance for the general code family. The binary
  subspace in the distance argument is precisely such a code since
  $z^N-1=(1+z)^N$ for $N$ a power of two in characteristic two.
  The recursive distance proof here is included for convenience.
* **One reading.** Stefan Steinerberger,
  [Some Remarks on the Erdős Distinct Subset Sums Problem](https://arxiv.org/abs/2208.12182),
  gives the general distinct-sums problem and bounds involving the largest
  weight. The present reading prescribes an entire triangular array of
  weights. The arithmetic step in the time obstruction is to remove their
  common binomial scale before counting possible values.
* **Sharing a bit.** Josh Benaloh and Jerry Leichter,
  [Generalized Secret Sharing and Monotone Functions](https://www.cs.umd.edu/~gasarch/TOPICS/secretsharing/monotone.pdf),
  give a general treatment of who can reconstruct a secret. Sharing one
  parity across residue classes is elementary. The specific question here
  is how much more the very same sites can learn when their measurements
  gain precision. The comparison is mathematical and supplies no security
  assessment of a deployed system.

I would give a reviewer the [one-site time bound](single.md), the
[four-bit parity calculation](parity.md) and the [four-pair bound](edges.md)
first. Each has a short statement and an independent finite test. Other
places to look for overlap include integer-valued sampling, binomial
filters in finite rings and inference under quantized observations.

[Back to the walk](README.md)
