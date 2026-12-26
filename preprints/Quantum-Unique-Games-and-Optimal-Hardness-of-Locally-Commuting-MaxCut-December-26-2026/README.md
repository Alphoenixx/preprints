# [Quantum Unique Games and Optimal Hardness of Locally Commuting MaxCut](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 26, 2026

**Status:** Preprint, not peer reviewed

## Result

Both quantum Unique Games Conjectures of Mousavi and Spirig hold in their computable-reduction form, and the gap problems are RE-complete. As a consequence, approximating locally commuting MaxCut within any ratio above α<sub>GW</sub> is undecidable.

## Abstract

Mousavi and Spirig proposed two quantum versions of the Unique Games Conjecture. In both, a labeling assigns projective measurements to the vertices of a bipartite graph and the measurements on every edge must commute; in the weak-quantum version, the measurements at two right vertices with a common neighbour must commute as well. We prove that for all $`\varepsilon,\delta>0`$ with $`\varepsilon+\delta<1`$ and every sufficiently large $`\ell`$, the halting problem reduces, by a computable many-one reduction, to distinguishing unique games over $`\mathbb{F}_2^\ell`$, with translations as constraints, whose weak-quantum value is at least $`1-\varepsilon`$ from those whose quantum value is at most $`\delta`$. As the weak-quantum value never exceeds the quantum value, these instances establish the computable-reduction versions of both conjectures; the gap problems are also recursively enumerable, hence RE-complete in this sense. Consequently, for every $`r>\alpha_{\mathrm{GW}}`$ no algorithm approximates the locally commuting MaxCut value of weighted graphs within ratio $`r`$, and for $`0<d\le1/25`$ no algorithm distinguishes $`2`$-Lin instances of quantum value at least $`1-2d`$ from those of quantum value at most $`1-2\sqrt d/\pi+d`$. When $`\mathrm{MIP}^*=\mathrm{RE}`$ is replaced by the Mermin–Peres magic square, the same construction gives an explicit sequence of graphs whose classical and locally commuting values have ratio tending to $`\alpha_{\mathrm{GW}}`$; no finite graph attains this ratio. The proof adapts the latent-noise proof of the Unique Games Conjecture; its decoder measures central projections on half of a maximally entangled state and samples operator-valued Fourier coefficients.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX, three times)

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:Quantum-Unique-Games-and-Optimal-Hardness-of-Locally-Commuting-MaxCut-December-26-2026,
  title = {{Quantum Unique Games and Optimal Hardness of Locally Commuting MaxCut}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/Quantum-Unique-Games-and-Optimal-Hardness-of-Locally-Commuting-MaxCut-December-26-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
