# [Hardness of Approximate Counting and Sampling in the Quantum Lovász Local Lemma Regime](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 26, 2026

**Status:** Preprint, not peer reviewed

## Result

For general projectors, no condition of the form *p f*(Δ) ≤ *c* makes the ground-state degeneracy easy to approximate unless P = NP, even with a constant spectral gap. For commuting projectors, the classical condition 4e*p*(Δ+1)² ≤ 1 gives a deterministic FPTAS. For conditions of this form, this answers a question of Mann and Waite in the negative.

## Abstract

Let $`\Pi_1,\dots,\Pi_m`$ be projectors on $`n`$ qubits, each acting on a bounded number of qubits, with largest relative rank $`p`$ and dependency degree $`\Delta`$. For classical constraint satisfaction problems the number of solutions can be approximated efficiently when $`4ep(\Delta+1)^2\le 1`$. We prove that the same condition admits a deterministic fully polynomial-time approximation scheme for the dimension $`D`$ of the common kernel of pairwise commuting projectors of bounded locality. For general projectors, however, approximating $`D`$ remains $`\mathsf{NP}`$-hard under every condition of the form $`p\,f(\Delta)\le c`$, where $`f`$ is an arbitrary positive function and $`c>0`$. We construct two families of instances with $`p(\Delta+1)^2`$ arbitrarily small, one of rank-one projectors with bounded $`\Delta`$ and one with $`\Delta\le 3`$ and arbitrarily small relative rank. On both families it is $`\mathsf{NP}`$-hard to approximate $`D`$ within a factor $`2^{\delta n}`$ for some $`\delta>0`$, even when every partial sum of the projectors has a spectral gap bounded below by a positive constant. The same constant uniform gap holds for our hardness results on the ground-state entropy density and on sampling from the maximally mixed ground state; such sampling is impossible in polynomial time unless $`\mathsf{NP}=\mathsf{RP}`$, or unless $`\mathsf{NP}\subseteq\mathsf{BQP}`$ for quantum samplers. On the two families, under an inverse-polynomial uniform gap, deciding whether $`D\ge\theta`$ or $`D\le\theta/4`$ is complete for promise-$`\mathsf{SBP}`$. The constructions represent the hard-core model on graphs of unbounded degree by chains or trees of non-commuting projectors with bounded dependency degree.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX, three times)

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:Hardness-of-Approximate-Counting-and-Sampling-in-the-Quantum-Lovasz-Local-Lemma-Regime-December-26-2026,
  title = {{Hardness of Approximate Counting and Sampling in the Quantum Lovász Local Lemma Regime}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/Hardness-of-Approximate-Counting-and-Sampling-in-the-Quantum-Lovasz-Local-Lemma-Regime-December-26-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
