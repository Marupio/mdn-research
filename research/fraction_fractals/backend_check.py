#!/usr/bin/env python3
"""Compare the fraction-display formula with grids built by the C++ library.

Run from any directory: python3 research/fraction_fractals/backend_check.py
Only the existing decimal-input probe is compiled; the library is not rebuilt.
Each case enters a decimal prefix of a fraction on one fraxis with unlimited
precision, carries the library's grid into digits -4..5, and compares it with
the Python model cell by cell and with the predicted digits on interior cells.
"""

import argparse
import hashlib
import json
from math import comb
from pathlib import Path
import shlex
import subprocess
import sys

from fractals import canonical, decimal_digits, predicted_digit, x_fraction

REPOSITORY = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PROBE_SOURCE = REPOSITORY / "research/decimal_infinite/backend_probe.cpp"
FRACTIONS = ((1, 3), (2, 3), (1, 7), (3, 7), (1, 11), (1, 13), (1, 6), (4, 9), (1, 27),
             (5, 9), (1, 18), (7, 45), (1, 21), (1, 49))
PLACES = 24
DEPTH = 29
POSITIVE_SIGN = "2"


def compile_probe(args):
    executable = args.work / "backend_probe"
    command = [args.compiler, "-std=c++17", "-O2", "-I", str(REPOSITORY / "library/include"),
               str(PROBE_SOURCE), "-L", str(args.library.parent),
               "-Wl,-rpath," + str(args.library.parent), "-lmdn", "-o", str(executable)]
    with args.build_log.open("a") as log:
        log.write("\nFraction display probe compile: " + shlex.join(command) + "\n")
        completed = subprocess.run(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        log.write(completed.stdout)
        print(completed.stdout, end="")
    if completed.returncode:
        raise RuntimeError("Probe compile failed; see " + str(args.build_log))
    return executable


def library_grid(executable, direction, digits, timeout):
    text = "0." + "".join(str(d) for d in digits)
    command = [str(executable), "10", str(DEPTH), POSITIVE_SIGN, direction, text]
    completed = subprocess.run(command, text=True, capture_output=True, check=True, timeout=timeout)
    return {(x, y): d for x, y, d in json.loads(completed.stdout)["left"] if d}


def transpose(grid):
    return {(y, x): value for (x, y), value in grid.items()}


def interior(place, row):
    return (row <= DEPTH and 1 <= place
            and comb(place + row, row) * 10 ** (place + 3) < 10 ** PLACES)


def check_case(executable, numerator, denominator, direction, timeout):
    digits = decimal_digits(numerator, denominator, PLACES)
    raw = library_grid(executable, direction, digits, timeout)
    display = canonical(raw if direction == "X" else transpose(raw))
    model = canonical(x_fraction(digits, DEPTH + 1))
    predicted = mismatched = 0
    for place in range(1, PLACES):
        for row in range(DEPTH + 1):
            if interior(place, row):
                predicted += 1
                mismatched += (display.get((-place - row, row), 0)
                               != predicted_digit(numerator, denominator, place, row))
    return {"fraction": f"{numerator}/{denominator}", "direction": direction,
            "library_cells": len(raw), "display_cells": len(display),
            "complete_grid_equals_model": display == model,
            "interior_cells_predicted": predicted, "interior_mismatches": mismatched}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library", type=Path, default=REPOSITORY / "build/fraxis/libmdn.so")
    parser.add_argument("--work", type=Path, default=REPOSITORY / "build/research-checks/fraction_fractals")
    parser.add_argument("--build-log", type=Path, default=Path.home() / "output_mdn-fraction-fractals.log")
    parser.add_argument("--compiler", default="c++")
    parser.add_argument("--timeout", type=float, default=120)
    parser.add_argument("--output", type=Path, default=HERE / "backend_results.json")
    args = parser.parse_args()
    args.library = args.library.resolve()
    args.work.mkdir(parents=True, exist_ok=True)
    executable = compile_probe(args)
    cases = [check_case(executable, numerator, denominator, direction, args.timeout)
             for numerator, denominator in FRACTIONS for direction in ("X", "Y")]
    failures = [case for case in cases
                if not case["complete_grid_equals_model"] or case["interior_mismatches"]]
    summary = {"library_sha256": hashlib.sha256(args.library.read_bytes()).hexdigest(),
               "base": 10, "precision": -1, "sign_policy": "Positive",
               "decimal_places": PLACES, "cascade_depth": DEPTH,
               "cases": len(cases),
               "interior_cells_predicted": sum(case["interior_cells_predicted"] for case in cases),
               "failures": len(failures), "results": cases}
    args.output.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"{len(cases)} cases, {summary['interior_cells_predicted']} predicted cells, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
