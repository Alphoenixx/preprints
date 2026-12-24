# [The Approximability of the Art Gallery Problem](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 22, 2026

**Status:** Preprint, not peer reviewed

## Result

Guarding a simple polygon has no constant-factor polynomial-time approximation unless P = NP. The same holds for hitting lines by points.

## Abstract

How well can one approximate the minimum number $`\mathrm{OPT}`$ of guards needed to see a simple polygon with rational vertices? Guards may stand anywhere in the polygon, including its boundary. We prove that a deterministic polynomial-time constant-factor approximation exists if and only if $`\mathsf{P}=\mathsf{NP}`$. The hardness holds even for a rectangle with triangular pockets along one side. The main step is to prove hardness of approximation within every fixed factor for hitting lines by points in the plane.

For a rational polygonal domain with $`h`$ holes and fractional optimum $`k`$, we give a deterministic polynomial-time algorithm using $`O(k\log(2+h+k))`$ guards. For simple polygons the approximation factor is $`O(\log(1+\mathrm{OPT}))`$. We construct simple polygons on $`n`$ vertices with integrality gap $`\Omega(\log n/\log\log n)`$.

The algorithm uses a grid of polynomial description length on which $`(2+o(1))\mathrm{OPT}`$ guards suffice. If arbitrary denominators are allowed, $`2\mathrm{OPT}-1`$ rational guards suffice for every rational polygonal domain. This bound is attained for every value of $`\mathrm{OPT}`$, even in simple polygons with integer vertices.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX)

The paper's AI-use declaration states what AI tools contributed.

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:The-Approximability-of-the-Art-Gallery-Problem-December-22-2026,
  title = {{The Approximability of the Art Gallery Problem}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/The-Approximability-of-the-Art-Gallery-Problem-December-22-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
