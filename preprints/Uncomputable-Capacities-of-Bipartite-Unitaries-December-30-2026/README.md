# [Uncomputable Capacities of Bipartite Unitaries](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 30, 2026

**Status:** Preprint, not peer reviewed

## Result

No algorithm approximates, within one ebit, the largest entanglement gain from one use of a bipartite unitary with arbitrary finite ancillas, even for diagonal unitaries with entries $`\pm1`$. From a Turing machine one builds a gate and an integer $`K`$: if the machine halts, one use implements $`K`$ controlled-$`Z`$ gates exactly, and otherwise the gain and every adaptive communication rate are at most $`K-4`$, even with unlimited prior entanglement.

## Abstract

We study the supremum of the increase in pure-state entanglement under one use of a bipartite unitary with arbitrary finite local ancillas. We prove that no algorithm approximates this gain within one ebit on all diagonal unitaries with eigenvalues in $`\{1,-1\}`$. From a Turing machine we construct a gate and an integer $`K`$. If the machine halts, one use implements $`K`$ controlled-$`Z`$ gates exactly and returns a finite catalyst. Otherwise the gain is at most $`K-4`$ ebits. In the first case one use sends $`K`$ bits each way with zero error. In the second, each adaptive rate is at most $`K-4`$ bits per use, even with unlimited prior entanglement. We also rule out computable bounds on either ancillary dimension and on initial entanglement for one-ebit accuracy.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX, three times)

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:Uncomputable-Capacities-of-Bipartite-Unitaries-December-30-2026,
  title = {{Uncomputable Capacities of Bipartite Unitaries}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/Uncomputable-Capacities-of-Bipartite-Unitaries-December-30-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
