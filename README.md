# The Sharp Pólya Radius for Geodesic Caps: Dirichlet and Neumann on the Two-Sphere, Dirichlet on the Three-Sphere

Pólya's inequality for spherical caps: Dirichlet and Neumann on S^2 hold exactly up to the hemisphere; Dirichlet on S^3 holds exactly up to an explicit radius near 83.19 degrees.

Version 1.0.1, 2026-12-23. (DOI: [10.5281/zenodo.25571365](https://doi.org/10.5281/zenodo.25571365))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25571365.svg)](https://doi.org/10.5281/zenodo.25571365)

## Main Result

For a geodesic cap of radius R on the unit sphere, compare the number of Laplace eigenvalues up to a level with the leading Weyl term.

1. On S^2 with Dirichlet conditions, the count stays at or below the Weyl term at every level exactly when R <= pi/2.
2. On S^2 with Neumann conditions, the count stays at or above the Weyl term at every level exactly when R <= pi/2.
3. On S^3 with Dirichlet conditions, the inequality holds exactly when R <= T*, where T* is the root of an explicit equation, about 1.4519803 radians (83.192344 degrees).

Theorem 1 is proved without computation. Theorems 2 and 3 use analytic bounds together with interval-arithmetic certificates on compact parameter ranges. The proofs have not been checked by a human referee or formalized.

## Repository Contents

- `paper.md`, `polya-spherical-caps.pdf`: the research paper.
- `intro/intro.md`, `intro/intro.pdf`: an introduction for a wider audience, with figures in `intro/figures/`.
- `figures/`: the figure of the research paper and the script that draws it.
- `code/`: the certificate programs, their recorded output (`.txt`), and floating-point cross-checks.
- `PROVENANCE.md`: how the work was produced.

## Verification

Requires Python 3 with `mpmath` 1.2.1 and `sympy` 1.12 (the versions used). The programs take no input data. Do not run them with `python -O`.

```bash
python3 code/cert_constants.py
python3 code/cert_s2_neumann.py
python3 code/cert_s3_dirichlet.py
python3 code/symbolic_identities.py
```

Each output on standard output should match the `.txt` file of the same name in `code/`; timings go to standard error.

## License

- Research manuscripts and figures: CC BY 4.0 (`LICENSE-paper.md`).
- Code in `code/` and the figure scripts: MIT (`LICENSE`).
