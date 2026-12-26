# [An Efficient Quantum Fourier Transform over Finite General Linear Groups](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 25, 2026 (version 2: December 26, 2026)

**Status:** Preprint, not peer reviewed

## Result

Quantum circuits of size polynomial in *n*, log *q* and log(1/ε) implement the quantum Fourier transform over GL<sub>*n*</sub>(𝔽<sub>*q*</sub>). Before, circuits of polynomial size were known only for *n* ≤ 2; for larger *n* the best bound was *q*<sup>*O*(*n*)</sup>.

## Abstract

For every prime power $`q`$ and $`n\ge1`$, we construct a quantum Fourier transform over $`\mathrm{GL}_n(\mathbb{F}_q)`$ with operator norm error at most $`\varepsilon`$ and circuit size polynomial in $`n`$, $`\log q`$ and $`\log(1/\varepsilon)`$. Given presentations of $`\mathbb{F}_{q^d}`$ and generators of $`\mathbb{F}_{q^d}^\times`$ for $`d\le n`$, a deterministic classical algorithm constructs the circuit in polynomial time. A different output encoding dispenses with the generators. We extract Whittaker matrix coefficients from generic characters by abelian Fourier transforms. Splitting Whittaker vectors then reduces the problem to Fourier transforms of type A Hecke algebras. We give polynomial-size circuits for these transforms at rational $`Q>1`$ and for the transition between normalized Hall–Littlewood functions and normalized power sums at rational $`0\le t\le1/2`$.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX, three times)

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:An-Efficient-Quantum-Fourier-Transform-over-Finite-General-Linear-Groups-December-25-2026,
  title = {{An Efficient Quantum Fourier Transform over Finite General Linear Groups}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/An-Efficient-Quantum-Fourier-Transform-over-Finite-General-Linear-Groups-December-25-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
