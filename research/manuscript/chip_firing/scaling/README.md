# A scaling limit for directed integer chip-firing

Each pair of chips sends one east and one north. Start with eight at the origin. The third receiving row is (2, 4, 2), so its firing counts are (1, 2, 1). The next row receives (1, 3, 3, 1). Rounding leaves one chip at each of those four sites. Does that rounding still matter when the pile becomes very large?

This is a draft for independent mathematical review, dated 21 December 2026. Theorem 1 on page 2 gives a proposed answer. Pages 4 and 5 contain the core comparison steps. Page 7 gives quantitative bounds and page 8 compares six finite piles. The draft describes AI contributions on page 9. Neither a priority claim nor outside validation is implied.

## Build and reproduce

The distributed PDF contains two plain-text attachments, `directed-chip-firing.tex` and `reproduce.txt`. The latter is a Python 3 script. In the project source directory it is named `reproduce.py`. For a local build from the project, copy that file to `reproduce.txt` beside the TeX source in a fresh directory. Both files already have their final names in the source archive.

With Python 3.9 or later and a TeX Live installation including pdfLaTeX, Latin Modern, microtype, TikZ, hyperref and embedfile, run from that directory

```sh
python3 -B reproduce.txt > measurements.txt
pdflatex -halt-on-error directed-chip-firing.tex
pdflatex -halt-on-error directed-chip-firing.tex
```

The plot coordinates and table are directly in the TeX file. Building the paper requires no Python run or network access. Keep the TeX filename unchanged so the PDF can include its own source. To retrieve the files without a PDF viewer, run `pdfdetach -saveall directed-chip-firing.pdf` in a fresh directory with a copy of the PDF.

## Reading the numerical output

The first table prints the input scale H, mass M, maximum receiving width L, number of receiving rows N and total firings Q. The next three columns are normalized by H, H squared and H to the fifth. The final column compares each row at scaled time 1/4 with the largest simulation at exactly coincident grid points. For the reference itself this difference is zero, shown as a dash in the paper.

The second table lists sample positions and scaled firing counts. A dash means that the coordinate is absent from that grid. Zero means that a site is on the grid and does not fire. The figure shows the nonnegative half through scaled displacement 1.5 at H equal to 8, 32 and 256. No interpolation enters the error column. The script uses integer arithmetic for the pile and checks conservation and the time moment. It cannot establish the continuum theorem.
