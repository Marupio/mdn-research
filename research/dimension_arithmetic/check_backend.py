"""Compare the split-backstep boundary with the existing native 2D backend."""

import argparse
import json
from pathlib import Path
import subprocess

import sympy as sp

from dimensions import carry_form


def check(executable):
    """Return the number of complete grid classes matching the boundary formula."""
    x, y = sp.symbols("X Y")
    count = 0
    for direction, pivot, other in (("X", x, y), ("Y", y, x)):
        for depth in (0, 1, 2, 4, 7):
            for sign in (1, 2, 3):
                command = [str(executable), "10", str(depth), "-1", str(sign), direction,
                           "times-base", "0.1", "1", "0", "0"]
                result = subprocess.run(command, check=True, capture_output=True, text=True, timeout=15)
                actual = sum(value * x**i * y**j for i, j, value in json.loads(result.stdout))
                expected = 1 - (-other / pivot)**(depth + 1)
                if carry_form(actual - expected, (x, y)) != 0:
                    raise AssertionError((direction, depth, sign, actual, expected))
                count += 1
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    args = parser.parse_args()
    print(f"{check(args.probe.resolve())} complete two-dimensional backend grids match the boundary formula")
