# [A Deterministic PTAS for Node-Weighted Steiner Tree in Planar Graphs](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 21, 2026

**Status:** Preprint, not peer reviewed

## Result

A polynomial-time approximation scheme for planar Steiner tree with arbitrary vertex weights.

## Abstract

We give a deterministic polynomial-time approximation scheme for node-weighted Steiner tree in planar graphs with arbitrary nonnegative vertex weights. To our knowledge, this is the first PTAS for the unrestricted planar problem. For rational weights the running time is $`n^{O(1/\varepsilon)}`$ times a polynomial in the input bit length.

For rational weights, including zero by perturbation, we construct $`O(n\log n)`$ graphs of treewidth $`O((\log n)/\varepsilon)`$ before the terminals are specified. For every terminal set $`R`$, the least of the corresponding Steiner optima lies between the original optimum and $`1+\varepsilon`$ times that optimum. Each vertex is represented by a connected subgraph of average cost at most $`1+\varepsilon`$ times its weight. Free edges join representations of adjacent vertices. For real weights in the comparison model, the algorithm first uses $`R`$ to reduce to integer weights. We also give deterministic PTASes for node-weighted prize-collecting Steiner tree, quota Steiner tree and $`k`$-MST, where $`k`$ counts vertices of the original graph.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX)

The paper's AI-use declaration states what AI tools contributed.

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:A-Deterministic-PTAS-for-Node-Weighted-Steiner-Tree-in-Planar-Graphs-December-21-2026,
  title = {{A Deterministic PTAS for Node-Weighted Steiner Tree in Planar Graphs}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/A-Deterministic-PTAS-for-Node-Weighted-Steiner-Tree-in-Planar-Graphs-December-21-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
