# A counterexample to Gibbs's hexagon conjecture for finite families of bodies of constant width

Research manuscript (draft for review), 31 December 2026.

- `main.tex`: self-contained LaTeX manuscript, analytic proof, explicit counterexample and the sharp three-input cardinality result.
- `verify.py`: exact rational/integer phase certificate for the explicit parameters. It uses no third-party packages.

Build the manuscript with two runs of `pdflatex main.tex` or with `tectonic main.tex`. Run the certificate with `python3 -I -B verify.py` (do not disable assertions).

The result refutes the finite-family conjecture stated by Gibbs in arXiv:1401.8217. It does NOT solve Lebesgue's unrestricted universal covering problem or disprove hexagon confinement for that unrestricted problem. Authorship, disclosure and external mathematical review should be finalized before a submission. No historical priority claim or external publication is made here.
