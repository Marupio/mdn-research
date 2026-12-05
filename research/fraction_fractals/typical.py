#!/usr/bin/env python3
"""Digit statistics of one-fraxis displays of long digit streams.

TYPICAL.md proves that the display of almost every stream shows each digit of
the digit set equally often, with neighbouring digits independent. This module
measures that with a column-by-column carry sweep written independently of
fractals.py, and checks with exact integers the identity the proof rests on:
the digit left at a cell equals, modulo the base, the whole part of what the
residuals of its two feeding cells add up to, minus the leading digit of the
cell's own phase.

Cells are addressed by (s, row): the decimal place counted from zero and the
row above the fraxis, which is grid cell (-s-1-row, row) on the X fraxis. Only
integer digits, positions and carries are used. A digit stream read as a
base-b fraction enters only through the integers formed by its prefixes.

Run from any directory: python3 research/fraction_fractals/typical.py
"""

import argparse
from collections import Counter
import json
from math import comb, isqrt, log2
from pathlib import Path
from random import Random
import time

BASE = 10
LOW = -4
HERE = Path(__file__).resolve().parent
OFFSETS = (("same row, next place", (0, 1)), ("same place, next row", (1, 0)),
           ("feeding cell below", (-1, 1)), ("diagonal", (1, 1)))
REPORT_SIDES = (10, 20, 30, 50, 81, 100, 150, 243, 300, 343, 500, 729, 1000, 1200)
SCALING_SIDES = (150, 300, 600, 1200)


def places_needed(side, base=BASE, margin=40):
    """Entry length at which every cell of the side-by-side square has settled.

    A cell's digit can still move only while its cascade coefficient times
    base^(s - places) is comparable to the gap between its phase and a window
    edge. `margin` extra places make that product smaller than base^-margin.
    """
    return side + int(comb(2 * side, side).bit_length() / log2(base)) + 1 + margin


def frequency(s, row, base=BASE):
    """Integer n(s, row) = -(-1)^row C(s+row, row) base^s.

    The residual of cell (s, row) is congruent modulo 1 to n(s, row) times the
    stream read as a base-`base` fraction.
    """
    return (1 if row & 1 else -1) * comb(s + row, row) * base ** s


def display(digits, side, base=BASE, low=LOW):
    """Carried digits grid[row][s], 0 <= s, row < side, of the finite entry `digits`."""
    carry = [0] * side
    grid = [[0] * side for _ in range(side)]
    for place in range(len(digits), 0, -1):
        digit = digits[place - 1]
        new = [0] * side
        coefficient = 1
        below = 0
        for row in range(side):
            if row:
                coefficient = coefficient * (place - 1 + row) // row
            value = (-coefficient if row & 1 else coefficient) * digit + carry[row] + below
            below = carry[row]
            out = (value - low) // base
            new[row] = out
            if place <= side:
                grid[row][place - 1] = value - base * out
        carry = new
    return grid


def leading_digit_identity(digits, side, base=BASE, low=LOW):
    """Check the leading-digit formula at every cell of a finite entry, exactly.

    With share = coefficient * (digits from this place on, read as a fraction)
    and residual = carry - share, the digit left at a cell must be congruent
    modulo the base to floor(sum of the two feeding residuals) minus
    floor(base * fractional part of -share). Also checks the residual bounds.
    Returns the number of cells checked, of formula mismatches and of bound
    violations.
    """
    carry = [0] * side
    residual = [0] * side
    tail, scale = 0, 1
    checked = mismatched = out_of_bounds = 0
    for place in range(len(digits), 0, -1):
        digit = digits[place - 1]
        new_tail = digit * scale + tail
        new_scale = scale * base
        new_carry = [0] * side
        new_residual = [0] * side
        coefficient = 1
        for row in range(side):
            if row:
                coefficient = coefficient * (place - 1 + row) // row
            signed = -coefficient if row & 1 else coefficient
            feed = residual[row] + (residual[row - 1] if row else 0)
            value = signed * digit + carry[row] + (carry[row - 1] if row else 0)
            out = (value - low) // base
            left = value - base * out
            share = signed * new_tail
            new_carry[row] = out
            new_residual[row] = out * new_scale - share
            leading = base * (-share % new_scale) // new_scale
            checked += 1
            mismatched += (left - (feed // scale - leading)) % base != 0
            out_of_bounds += not (-(low + base - 1) * new_scale
                                  <= (base - 2) * new_residual[row]
                                  <= -low * new_scale)
        carry, residual, tail, scale = new_carry, new_residual, new_tail, new_scale
    return checked, mismatched, out_of_bounds


def random_stream(seed, places, symbols=BASE):
    """Reproducible stream of independent digits, uniform on 0..symbols-1."""
    rng = Random(seed)
    return [rng.randrange(symbols) for _ in range(places)]


def sqrt2_minus_one(places):
    """Decimal digits of sqrt(2) - 1."""
    return [int(c) for c in str(isqrt(2 * 10 ** (2 * places)))[1:places + 1]]


def fraction_stream(numerator, denominator, places, base=BASE):
    """Long-division digits of numerator/denominator in [0, 1)."""
    digits, remainder = [], numerator
    for _ in range(places):
        remainder *= base
        digits.append(remainder // denominator)
        remainder %= denominator
    return digits


def digit_counts(grid, side, start=0):
    """Counts of each digit over start <= s, row < side."""
    counts = Counter()
    for row in range(start, side):
        counts.update(grid[row][start:side])
    return counts


def pair_counts(grid, side, offset, start=0):
    """Counts of (digit at (s, row), digit at (s + ds, row + dr)), offset = (dr, ds)."""
    row_step, place_step = offset
    counts = Counter()
    for row in range(start, side):
        other = row + row_step
        if start <= other < side:
            counts.update(zip(grid[row][start:side - place_step],
                              grid[other][start + place_step:side]))
    return counts


def block_counts(grid, side, start=0):
    """Counts of the four digits at (s, row), (s+1, row), (s, row+1), (s+1, row+1)."""
    counts = Counter()
    for row in range(start, side - 1):
        lower, upper = grid[row], grid[row + 1]
        counts.update(zip(lower[start:side - 1], lower[start + 1:side],
                          upper[start:side - 1], upper[start + 1:side]))
    return counts


def chi_square(counts, keys):
    """Pearson statistic of `counts` against equal frequencies on `keys`."""
    expected = sum(counts.values()) / len(keys)
    return sum((counts.get(key, 0) - expected) ** 2 / expected for key in keys)


def occupied_by_side(grid, side):
    """List whose entry N is the number of nonzero digits with s, row < N."""
    shell = [0] * side
    for row in range(side):
        line = grid[row]
        for s in range(side):
            if line[s]:
                shell[max(row, s)] += 1
    totals = [0]
    for count in shell:
        totals.append(totals[-1] + count)
    return totals


def window_statistics(grid, side, start, base, low):
    """Digit frequencies and neighbour chi-squares over start <= s, row < side."""
    digits = list(range(low, low + base))
    pairs = [(a, b) for a in digits for b in digits]
    blocks = [(a, b, c, d) for a, b in pairs for c, d in pairs]
    counts = digit_counts(grid, side, start)
    cells = (side - start) ** 2
    return {"from": start, "cells": cells,
            "occupied_share": round(1 - counts.get(0, 0) / cells, 6),
            "frequencies": {str(d): round(counts.get(d, 0) / cells, 6) for d in digits},
            "digit_chi_square": round(chi_square(counts, digits), 2),
            "pair_chi_square": {label: round(chi_square(pair_counts(grid, side, offset, start),
                                                        pairs), 1)
                                for label, offset in OFFSETS},
            "block_chi_square": round(chi_square(block_counts(grid, side, start), blocks), 0)}


def measure(name, grid, side, base=BASE, low=LOW, covered=True):
    """Summarise the square of one swept stream, with and without the first 40 lines."""
    return {"stream": name, "base": base, "digits": f"{low}..{low + base - 1}",
            "covered_by_the_theorem": covered, "side": side,
            "whole_square": window_statistics(grid, side, 0, base, low),
            "without_first_40": window_statistics(grid, side, 40, base, low)}


def growth(name, grid, side, base=BASE, low=LOW):
    """The same statistics on nested squares of one stream, first 40 lines left out.

    A dependence between digits in the bulk would make the chi-squares grow in
    proportion to the number of cells; an effect of the edges stays bounded.
    """
    rows = []
    for inner in SCALING_SIDES:
        if inner <= side:
            window = window_statistics(grid, inner, 40, base, low)
            rows.append({"side": inner, "cells": window["cells"],
                         "occupied_share": window["occupied_share"],
                         "digit_chi_square": window["digit_chi_square"],
                         "largest_pair_chi_square": max(window["pair_chi_square"].values()),
                         "block_chi_square": window["block_chi_square"]})
    return {"stream": name, "base": base, "digits": f"{low}..{low + base - 1}", "squares": rows}


def occupied_shares(grid, side):
    """Occupied share of the N-by-N square at each reported N up to `side`."""
    totals = occupied_by_side(grid, side)
    return {str(n): round(totals[n] / n ** 2, 6) for n in REPORT_SIDES if n <= side}


def describe(result):
    whole, inner = result["whole_square"], result["without_first_40"]
    worst = max(inner["pair_chi_square"].values())
    return (f"{result['stream']:<34} base {result['base']:>2} digits {result['digits']:>6} "
            f"N={result['side']:<5} occupied {whole['occupied_share']:.4f} "
            f"(inner {inner['occupied_share']:.4f}) digit chi2 {inner['digit_chi_square']:5.1f} "
            f"largest pair chi2 {worst:6.1f} 2x2 block chi2 {inner['block_chi_square']:7.0f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--side", type=int, default=1200, help="side of the square of cells")
    parser.add_argument("--output", type=Path, default=HERE / "typical_results.json")
    args = parser.parse_args()
    started = time.time()
    side = args.side
    places = places_needed(side)

    streams = [(f"random digits, seed {seed}", random_stream(seed, places)) for seed in (1, 2, 3)]
    streams.append(("sqrt(2) - 1", sqrt2_minus_one(places)))
    streams.append(("random digits 0 and 1 only, seed 7", random_stream(7, places, 2)))
    main_cases, scaling, typical = [], [], {}
    for name, digits in streams:
        grid = display(digits, side)
        main_cases.append(measure(name, grid, side))
        scaling.append(growth(name, grid, side))
        typical[name] = occupied_shares(grid, side)

    other_cases = []
    for base, low, covered in ((10, -2, True), (10, -7, True), (7, -3, True), (5, -2, True),
                               (10, -1, False), (10, 0, False)):
        digits = random_stream(11, places_needed(side, base), base)
        grid = display(digits, side, base, low)
        other_cases.append(measure("random digits, seed 11", grid, side, base, low, covered))
        scaling.append(growth("random digits, seed 11", grid, side, base, low))

    fractions = {}
    for numerator, denominator in ((1, 3), (1, 7), (1, 9), (1, 21)):
        grid = display(fraction_stream(numerator, denominator, places), side)
        fractions[f"{numerator}/{denominator}"] = occupied_shares(grid, side)

    for result in main_cases + other_cases:
        print(describe(result))
    for result in scaling:
        print(f"{result['stream']} (base {result['base']}, {result['digits']}): " + "; ".join(
            f"N={row['side']} digit {row['digit_chi_square']:.1f} pair {row['largest_pair_chi_square']:.0f}"
            for row in result["squares"]))
    summary = {"description": "Digit statistics of carried one-fraxis displays; see TYPICAL.md",
               "chi_square_yardstick": "independent uniform digits would give about base - 1 for "
                                       "digits, base^2 - 1 for pairs and base^4 - 1 for 2x2 "
                                       "blocks (9, 99 and 9999 in base ten)",
               "base_ten_digits_minus4_to_5": main_cases,
               "other_bases_and_digit_sets": other_cases,
               "growth_on_nested_squares": scaling,
               "occupied_share_by_side": {"fractions": fractions, "typical": typical}}
    args.output.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"{args.output}  ({time.time() - started:.0f}s)")


if __name__ == "__main__":
    main()
