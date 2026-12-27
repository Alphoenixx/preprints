# [Communication-Optimal MIP\* = RE](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 27, 2026

**Status:** Preprint, not peer reviewed

## Result

Every recursively enumerable language has a one-round proof with two entangled provers, independent uniform questions from fixed finite sets, logarithmic-length answers and a constant gap. This resolves the question of Natarajan and Zhang on the optimal communication, and a counting argument shows that logarithmic answers are necessary.

## Abstract

Every recursively enumerable language has a one-round proof in which a classical verifier sends two entangled provers independent uniform questions from fixed finite sets and receives logarithmically many bits from each. This resolves the question of Natarajan and Zhang on the optimal communication for a constant gap. Given a machine and input of combined length $`n`$, we construct the complete game table in polynomial time. If the machine halts, a finite-dimensional strategy wins with certainty. Otherwise the entangled value is at most $`1/e`$. The construction uses a test for two Pauli bases with a constant number of questions. A spectral gap for an elementary matrix group makes the error bound independent of the number of qubits. We then reduce the answers twice. An interpolating curve replaces many circuit lookups by one evaluation, and an asymmetric repetition argument lets the verifier repeat the short tests while requesting the full evaluation only once. The Pauli test also yields free games with polynomial-dimensional perfect strategies in which success probability at least $`1/2`$ requires Schmidt rank greater than $`n`$. A counting argument establishes a matching lower bound on the order of communication.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX, three times)

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:Communication-Optimal-MIP-Star-Equals-RE-December-27-2026,
  title = {{Communication-Optimal MIP* = RE}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/Communication-Optimal-MIP-Star-Equals-RE-December-27-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
