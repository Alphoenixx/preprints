# [Exact and Approximation Algorithms for One-Sided Local Crossing Minimization](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 9, 2026

**Status:** Preprint, not peer reviewed

## Result

An efficient polynomial-time approximation scheme (EPTAS) for one-sided local crossing minimization, and an exact algorithm for a fixed crossing bound.

## Abstract

In one-sided local crossing minimization, the vertices of a bipartite graph lie on two parallel lines. Given the order on one line, choose the other order to minimize the maximum number of crossings on a straight-line edge. Giannopoulos et al. (ISAAC 2026) asked whether the problem admits a polynomial-time approximation scheme. We give an efficient polynomial-time approximation scheme (EPTAS) for arbitrary simple bipartite graphs. For $`0\lt \varepsilon\le1`$ and $`t=1/\varepsilon`$, it achieves approximation ratio $`1+\varepsilon`$ in expected time $`2^{O(t\log^{5/2}(2t))}n^{O(1)}`$ or deterministic time $`2^{O(t\log^3(2t))}n^{O(1)}`$. Here $`n`$ is the number of vertices, and its exponent is independent of $`\varepsilon`$ in both bounds. A dynamic program searches compact prefix estimates for groups of vertices, and linear programs assign small vertices to buckets. We round these assignments while controlling the crossing error at every bucket boundary. For a prescribed crossing bound $`k`$, we also give a deterministic $`2^{O(k)}n^{O(1)}`$-time recognition algorithm. It uses cumulative degree to bound the number of undecided vertices at each cut.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX)

The paper's AI-use declaration states what AI tools contributed.

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:Exact-and-Approximation-Algorithms-for-One-Sided-Local-Crossing-Minimization-December-9-2026,
  title = {{Exact and Approximation Algorithms for One-Sided Local Crossing Minimization}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/Exact-and-Approximation-Algorithms-for-One-Sided-Local-Crossing-Minimization-December-9-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
