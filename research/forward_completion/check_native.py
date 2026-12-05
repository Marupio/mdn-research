"""Check the existing 2D iterative division entry point with its complete returned grids."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "research/fuzzy"))
from family import carry_equal, grid_add, grid_scale


def from_cells(entries):
    return {(x, y): v for x, y, v in entries}


def run(probe):
    print("division axis steps quotient_cells remainder_cells reported_measure exact_quotient verified_identity")
    for n, d in ((6,3),(1,10),(1,3)):
        x_grids = {}
        for axis in ("X", "Y"):
            for steps in (1,2,4):
                process = subprocess.run([probe,str(n),str(d),axis,str(steps)], check=True,
                                         capture_output=True,text=True,timeout=20)
                values = json.loads(process.stdout)
                q, r = (from_cells(values[k]) for k in ("quotient","remainder"))
                correct = carry_equal(grid_add(grid_scale(q,d),r),{(0,0):n})
                exact = carry_equal(r,{})
                print(f"{n}/{d} {axis} {steps} {len(q)} {len(r)} {values['metric']} {exact} {correct}")
                if not correct:
                    raise AssertionError("returned quotient and remainder lost a finite carry class")
                if axis == "X":
                    x_grids[steps] = (q, r)
                else:
                    for x_grid, y_grid in zip(x_grids[steps], (q, r)):
                        if {(j,i):v for (i,j),v in x_grid.items()} != y_grid:
                            raise AssertionError("the two direction settings did not return transposed grids")
                if (n,d) == (1,10):
                    boundary = (-steps,steps) if axis == "X" else (steps,-steps)
                    if r != {boundary:(-1)**steps}:
                        raise AssertionError("the directional tenth lost its boundary")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    run(parser.parse_args().probe.resolve())
