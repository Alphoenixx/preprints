# [Quantum Perfect Matching Is Undecidable Even for Cubic Graphs](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 24, 2026

**Status:** Preprint, not peer reviewed

## Result

No algorithm decides whether a cubic graph has a quantum perfect matching. Answers a question of Cui, Mančinska, Nezhadi and Roberson.

## Abstract

A quantum perfect matching of a graph assigns to every edge a projection on a common finite-dimensional Hilbert space so that, at each vertex, the projections on the incident edges sum to the identity. Cui, Mančinska, Nezhadi and Roberson introduced this notion and asked whether its existence can be decided for graphs. We show that it cannot. For every fixed $`k\ge3`$, the set of simple $`k`$-regular graphs with a quantum perfect matching is $`\mathsf{RE}`$-complete, whereas for $`k\le2`$ the problem is decidable. The proof is a reduction from quantum $`3`$-coloring. It rests on two rank inequalities for the complete graph $`K_7`$ with one or two disjoint edges cut open, in which equality forces both ends of every cut edge to carry the same projection. The inequality for two edges is proved by an explicit sum of squares with integer coefficients. As consequences, no computable function of the number of vertices bounds the dimension of a quantum perfect matching, the quantum independence number is not computable on line graphs of cubic graphs, and there is a cubic graph with a quantum perfect matching but no perfect matching. The problem remains undecidable for limits of finite-dimensional strategies and for commuting-operator strategies, and the three models lead to three different notions of quantum perfect matching, again for every degree $`k\ge3`$.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX)
- [`supplementary/`](supplementary/): Python programs that check the finite computations exactly, with the edge list of the 910-vertex cubic graph

The paper's AI-use declaration states what AI tools contributed.

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:Quantum-Perfect-Matching-Is-Undecidable-Even-for-Cubic-Graphs-December-24-2026,
  title = {{Quantum Perfect Matching Is Undecidable Even for Cubic Graphs}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/Quantum-Perfect-Matching-Is-Undecidable-Even-for-Cubic-Graphs-December-24-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
