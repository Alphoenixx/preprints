# [The Quantum Hell–Nešetřil Dichotomy](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 24, 2026

**Status:** Preprint, not peer reviewed

## Result

Deciding whether a quantum homomorphism to a fixed graph *H* exists is polynomial if *H* is bipartite and undecidable otherwise.

## Abstract

Hell and Nešetřil proved in 1990 that deciding whether a graph has a homomorphism to a fixed graph $`H`$ is possible in polynomial time if $`H`$ is bipartite, and NP-complete otherwise. We prove the corresponding theorem for quantum homomorphisms, which assign to every vertex of the graph a projective measurement on a common finite-dimensional space. The problem remains polynomial for bipartite $`H`$, but for every other graph $`H`$ it is complete for the class $`\mathsf{RE}`$ of recursively enumerable problems, and hence undecidable. This confirms a conjecture of Kidmose-Frederiksen and Nielsen, and it holds with or without the requirement that measurements at adjacent vertices commute. For non-bipartite $`H`$ we also study the nonlocal game whose two questions are drawn uniformly from all ordered pairs of equal or adjacent vertices. Even for graphs of bounded degree it is undecidable whether this game can be won with certainty or every finite-dimensional strategy loses with probability at least $`\varepsilon`$, where $`\varepsilon\gt 0`$ depends only on $`H`$. The existence of a perfect commuting-operator strategy is $`\mathsf{coRE}`$-complete, that is, its complement is $`\mathsf{RE}`$-complete. Our main tool is a decoding theorem. Every quantum homomorphism on $`\mathbb{C}^d`$ from a power $`H^I`$ to a non-bipartite graph $`H`$ determines a measurement with outcomes in $`I`$ whose operators have total rank at most $`|V(H)|\,d`$, and these measurements are compatible with all maps between the index sets. The proof combines an optimal vector coloring of $`H`$ with the spectrum of a random walk, without using commutativity gadgets.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX)

The paper's AI-use declaration states what AI tools contributed.

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:The-Quantum-Hell-Nesetril-Dichotomy-December-24-2026,
  title = {{The Quantum Hell–Nešetřil Dichotomy}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/The-Quantum-Hell-Nesetril-Dichotomy-December-24-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
