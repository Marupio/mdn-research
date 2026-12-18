# mdn-research

**[Read the illustrated introduction](output/pdf/writing_one_third.pdf)** · [Companion notes](output/pdf/writing_one_third_notes.pdf) · [All eight drafts, contributions and checks](research/manuscript/README.md)

On graph paper, add one to nine. What happens when a carry can go both right and up? *The Rest of the Number* begins with a theory binder and ends with the pattern hidden in a calculation of one third.

For the question in [Rampersad and Shallit, Remark 6](https://arxiv.org/html/2612.19321v1#S3.SS1), see [Period-set complexity and return times](output/pdf/period_set_complexity.pdf). The [finite products paper](output/pdf/periods_of_products.pdf) explains how the arithmetic led to the question. A [separate paper](output/pdf/sparse_period_sets.pdf) studies sparse changes to periodic words.

These are AI-assisted discussion drafts awaiting independent review.

A research project into **Multi-Dimensional Numbers**, developed by David Gaden
around 2000 and first explored with a C++ numerical application in that era.
The current implementation began in 2025. A whole spreadsheet-like grid is
one number; its cells are digits. In base ten, a carry removes ten units from
one cell and adds one to each of its right and upper neighbours.

Includes three main components:
* **library:** a C++ numerical library for experiments.
* **gui:** a _QT-based_ graphical user interface for experimenting with **MDNs**.
* **"sandbox"** an application library with various test apps, part of the dev process.

---

## Documentation

- [What happens when you carry eight?](output/pdf/carrying_eight_engineers_guide.pdf) — an illustrated guide that follows the numbers through a three-direction binary carry
- [Travelling fronts in multidimensional binary carrying](output/pdf/travelling_carry_fronts.pdf) — the paper proves which starting integers settle, repeat after a shift, or grow exponentially
- [Foundations of higher-dimensional MDN arithmetic](research/FOUNDATIONS.md) — recovering the axes, registering dimensions, reconstructing numbers from their faces, finite and infinite digit displays, and division with certified layers
- [Manuscripts and reproduction instructions](research/manuscript/README.md) — editable sources, proofs, and commands for reproducing the numerical checks
- [Boundary-sensitive products and periodic carry patterns](output/pdf/mdn_carry_dynamics.pdf) — the earlier two-dimensional manuscript on fractional products
- [Overview](gui/help/overview.md) — *What are Multi-Dimensional Numbers?*
- [Installation Guide](gui/help/install.md) - *How to install the application*
- [User’s Guide](gui/help/guide.md) — *How to use the application*
- [Boundary-retaining fuzzy families](research/fuzzy/README.md) — finite definitions, product patterns, exact multiplication, proofs, and corrected-backend checks
- [Infinite MDNs with retained boundaries](research/fuzzy/BOUNDARY.md) — plain-language carry explanation, exact refinement recipes, and additive mixing
- [Infinite decimals and marching digits](research/decimal_infinite/README.md) — infinite input streams, ten mixed-product display phases, retained boundaries, proofs, and backend checks
- [Multiplying fuzzy phases](research/phase_products/README.md) — quadrant review, exact 10/100/500 display periods, complete boundary formulas, and backend checks
- [General products of X and Y tenths](research/general_products/README.md) — a proved algorithm for every matched mixture, growing phase cycles, retained boundaries, and backend checks
- [Vectors, circles, and a first manuscript](research/vector_circle/README.md) — direction-preserving encodings, exact dot and area tests, boundary-sensitive circle identities, and a draft for specialist review
- [Fractions display fractals](research/fraction_fractals/README.md) — an exact digit formula for repeating decimals on one fraxis, the Sierpinski pattern of 1/3, growing row periods, proofs, and backend checks
- [How much of a fraxis display is occupied?](research/fraction_fractals/SUPPORT.md) — a denominator-based counting law for all repeating decimals and an occupied-density bound for almost every decimal stream
- [A typical stream shows every digit one time in ten](research/fraction_fractals/TYPICAL.md) — in expanding squares of almost every one-fraxis decimal display, each digit pattern occurs with the frequency of independent uniform digits, and the occupied share tends to nine tenths
- [What the fuzzy number hides, and what it shows](research/depth_state/README.md) — uniform digits and one-digit snapping for `0.1X × 0.1Y`, forbidden digits in longer products, the far-end identity, and why no boundary information can be discarded
- [Symmetric numbers, transposition and primes](research/symmetric_structure/README.md) — every finite 2DN as two symmetric components, transposition as conjugation, unique factorisation, and the primes attached to each split of ten
- [Closest prior work](research/manuscript/NOVELTY.md) — first-pass reading list for the fraction and stream results, with what each appears to add; not a literature review
- [Research taste](research/TASTE.md) — the standing judgement the project works by: grid first, boundaries kept, claims labelled, results checked by attack
- [Pitfalls](pitfalls/README.md) — superseded work that judged MDNs by ordinary (1DN) magnitudes, including the positivity and infinite-expansion studies
- [Historical summary](STATE_OF_THE_ART.md) and [subsequent corrections](research/phase_products/REVIEW.md) — an earlier snapshot, not the current statement of every claim

---

## Release notes

### Corrected source after 1.1.2

The source now corrects the fractional cascades for `0.01` and deeper places
on both fraxes, and preserves incoming increments during sign-cleanup carries.
Deeper-place coefficients use exact binomial arithmetic; finite cascade
endpoints remain part of the result. Existing 1.1.2 and older download packages
predate these corrections. Use a source build for the research results here.

The [backend regression guide](tests/README.md) builds and checks the numerical
library without Qt. It compares complete finite carry classes, including
deep decimal inputs, both axes, sign conventions, and boundary terms.

Iterative division, transposition and manual/global carry controls are already
implemented. The research update corrects the automatic stopping loop and the
Y-fraxis column selector. General convergence, alternating updates, and the
row-based stopping measure remain open. See the [division experiments](research/forward_completion/README.md).

### MDN 1.1.2

**Highlights**

* **Guide fixes & documentation updates** — clarified command-line help and improved installation guides.
* **Help resources restructured** — compressed resources disabled for easier patching and inspection.
* **Project loading bug fixed** — global configuration now correctly restored when re-loading saved projects.
* **Improved Linux build script** — streamlined CMake/Ninja workflow and checksum instructions.

**Core / Stability**

* Fixed **project load bug** where global configuration wasn’t restored correctly after opening a saved file, e.g. loading a project with base = 16, would not change the base to 16.
  (Commit: *Sync, corrected config lost on load project*.)

**User Interface & Help**

* Corrected **Guide** command-line documentation:

  * Properly quoted arguments like `--log-file "path"` and `--input "path"`.
  * Adjusted log-level syntax to show actual usage (`--log-level Debug4`).
* Updated **Help resources (QRC)** to disable compression for easier text editing and faster loading.
* Expanded **Install Guide** to include the new v1.1.2 builds and clarified previous release entries.
* Minor fixes to `overview.md` examples and number formatting.

**Build & Packaging**

* Incremented version to **1.1.2**.
* Reworked `linuxBuild.sh`:

  * Cleaned up structure (create and enter `build` directory explicitly).
  * Added comments and `sha256sum` usage hints.
  * Removed obsolete debug build lines.

* Updated `CMakeLists.txt` version field for consistency with new release.
* Verified `.deb` packaging includes desktop integration and icons.

### Version 1.1.1

* Fixed display for higher base digits - now uses alphanumeric characters 0-9, a-v
* Fixed linux build to disable logging, increasing performance


### MDN 1.1.1

**Highlights**

* **Logging disabled by default** — cleaner runs unless you explicitly enable it.
* **Alphanumeric digits for higher bases** — uses `a, b, c…` instead of multi-digit numerals (e.g. `a` for 10).

**Packaging & Platform**

* **Windows (portable, zip)**
* **Linux (Ubuntu/Debian, amd-64)**

### MDN 1.1.0

**Core / Numerics**

* Higher-base digit display now uses **alphanumeric symbols**; improves readability and matches common conventions.
  *Commit: “Fixed higher base alphanumeric display”*

**UX / Behavior**

* **Logging is off by default**; you can still enable it via config/CLI.
* Keyboard tweaks: `[+]` / `[-]` now target the line edit as expected.
* Sign convention indicator added to the status bar; clickable with an **F5** shortcut.

**Operations**

* Added user-facing control: *division iterations*
    * User chooses exponent *n*, where: nIters = 10ⁿ
    * *n* can be any integer [0 .. 7]
* Added user-facing control: *division direction*
    * Can be: **X**, **Y**, or **X←→Y**, latter is alternating
    * **CAUTION** alternating algorithm, **X←→Y** appears to be buggy.

**Carry over buttons**

* Fixed carryover buttons
* Changed behaviour of [-] and [+] buttons - now they start cell editing, was shortcut to fraxis setting.

**Sign Convention**

* Added sign convention to status bar
* Clicking sign convention button on status bar cycles its setting
* Added [F5] shortcut key for sign convention cycling

**Packaging & Platform**

* Added Linux .deb packaging (tested okay)
* Fixed Windows packaging

### Version 1.0.1

* Fixed Windows release packaging script to include vcredistributable.


**Packaging & Platform**

* **Linux .deb** packaging finalized (icons, desktop integration, headers under `/usr/include/mdn`).
* Windows portable bundle refined; Qt trimming options cleaned up.
* Misc readme/docs updates and icon set (16–512 px).

### Known issues

* If `mdn_gui` fails to start on Linux, ensure Qt6 runtime packages are present (they’re pulled automatically via `.deb` dependencies).
* On Windows, first launch may trigger a Defender/SmartScreen prompt due to the app being **unsigned**.

---

## License

See [LICENSE](license.md).
