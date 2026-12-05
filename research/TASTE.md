# Research taste for the MDN project

Standing judgement about what to work on and how to say it, written down so
that it survives a change of session or of model.

These working principles reflect the corrections of 11 October and
13 November 2026, the [pitfalls notes](../pitfalls/README.md), the
[manuscript guide](manuscript/README.md) and the 17 November research
discussions.

1. **The grid is the number.** State results with digits, cell positions and
   carries. Never give X or Y a numeric value, and never judge a grid by a
   magnitude. An ordinary number may appear only as a named reading of one
   row or one stream of digits. Size and limits are positional, cell by cell.
   *Why:* substituting values imports structure MDNs do not have. It made
   bounded patterns look divergent, and it is the mistake recorded in
   pitfalls.

2. **Keep the boundary.** The objects are finite entries, with their cutoffs
   and far ends. An infinite display is a limit of them taken cell by cell,
   and what the limit depends on or discards is said out loud. *Example:* the
   zero incoming carry of a finite entry is what selects +5 along 0.555….

3. **Prefer what is particular to MDNs.** For every result, say which part is
   classical and which part is about carrying in two directions. A known
   theorem in new clothes is a tool, not a finding. *Example:* the Pascal
   counts behind a fraction's fractal are classical; that signed carrying
   moves a digit only a bounded distance is ours.

4. **Test David's hunches exactly.** Treat each as a hypothesis worth a
   precise statement. Report where it is right, where it stops and why,
   without flattering it and without waving it away. *Example:* "no preferred
   digit" is exactly right for `0.1X × 0.1Y`, fails for longer products, and
   holds again for typical single-fraxis streams.

5. **Say what is being counted.** "Random", "typical" and "independent" need
   their sampling stated: cells of one display, rows up one place, places
   along one row, or streams drawn at random. These give different answers.
   *Example:* pattern counts inside one typical display behave like
   independent digits, yet two fixed cells are not independent over random
   streams.

6. **Label every claim.** Proved; proved here and not yet reviewed; checked
   by finite computation; observed; open. Wording never upgrades a label. A
   measurement on one named number is not a theorem about it.

7. **Check by attack, with independent code.** Reproduce a result with code
   that shares nothing with the code that produced it, in exact integers, and
   compare with the C++ library where it applies. Two models agreeing is weak
   evidence. One failing to break the other's proof is stronger.

8. **Name the closest prior work.** No novelty is claimed without it. The
   running list is [NOVELTY.md](manuscript/NOVELTY.md).

9. **Plain statement first.** Lead with the finding in a sentence David can
   repeat to someone else, then one picture, then the proof, then the
   commands that reproduce it. Exact counts beat adjectives.

10. **Add, link, and commit.** Do not silently rewrite another author's
    proof. Add a note beside it and link the two. Commit before and after a
    round of work so that every change can be seen.
