# [Constant Approximate Degree and Unbounded Quantum Query Complexity](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 28, 2026

**Status:** Preprint, not peer reviewed

## Result

For partial Boolean functions, bounded-error quantum query complexity is not bounded by any function of approximate degree. There are $`n`$-bit functions of approximate degree at most six and bounded exact degree at most twelve that need $`\Omega(n^{1/9})`$ queries. For every fixed $`\delta>0`$, $`\Omega(n^{1/3-\delta})`$ queries are needed at bounded exact degree $`O_\delta(1)`$.

## Abstract

For partial Boolean functions, bounded-error quantum query complexity cannot be bounded by any function of approximate degree, even when the polynomial must take values in $`[0,1]`$ on the entire Boolean cube. We construct $`n`$-bit functions of approximate degree at most six and bounded exact degree at most twelve that require $`\Omega(n^{1/9})`$ queries. A second construction gives $`\Omega(n^{1/6}/(\log n)^{1/12})`$ queries with approximate degree at most six for any prescribed constant error in $`(0,1/3]`$ and bounded exact degree at most eighteen. For every fixed $`\delta>0`$, we also obtain $`\Omega(n^{1/3-\delta})`$ queries at bounded exact degree $`O_\delta(1)`$.

The qualitative separation follows by applying Fourier sampling to the large-alphabet construction of Ambainis and Belovs. For the quantitative bounds we place translated affine constraints on lines over finite fields. A rank estimate controls the number of satisfied constraints on every assignment. A comparison of Fourier expansions under uniform and planted distributions gives the query lower bound.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX, three times)

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:Constant-Approximate-Degree-and-Unbounded-Quantum-Query-Complexity-December-28-2026,
  title = {{Constant Approximate Degree and Unbounded Quantum Query Complexity}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/Constant-Approximate-Degree-and-Unbounded-Quantum-Query-Complexity-December-28-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
