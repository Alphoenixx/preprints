# [Arbitrarily Delayed Zero-Error Transmission and Superactivation of Quantum Channels](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 27, 2026 (version 2: December 27, 2026)

**Status:** Preprint, not peer reviewed

Version 1 was titled *Zero-Error Transmission at Prescribed Block Lengths*.

## Result

For every $`D\geq 68`$ and $`n\geq 1`$, a channel of input dimension $`D`$ with rational Kraus matrices sends no bit without error in $`n`$ uses, yet its quantum zero-error capacity is at least $`\log_2((D-65)/2)`$, within $`1+o(1)`$ qubits per use of the maximum. This proves a conjecture of Shirokov. Under a restriction on the auxiliary inputs, it is undecidable in fixed dimensions whether a perfect bit can ever be sent.

## Abstract

How many uses of a quantum channel are needed before it can transmit a single classical bit without error? We show that this number can be arbitrarily large even when the input and output dimensions and the number of Kraus operators are bounded independently of the delay. For every $`D\geq68`$ and $`n\geq1`$ we construct a channel of input dimension $`D`$ with real rational Kraus matrices that transmits no classical bit perfectly in $`n`$ uses but has quantum zero-error capacity at least $`\log_2((D-65)/2)`$. As $`D\to\infty`$ this is within $`1+o(1)`$ qubits per use of the maximum $`\log_2D`$, uniformly in $`n`$. This proves a conjecture of Shirokov. We also obtain an exact transition from no classical bit to a high-dimensional quantum code at any prescribed block length, with input dimension growing linearly in that length for a fixed rate.

For several channels we characterize all pairs of sets of multiplicity vectors at which perfect classical and quantum transmission are possible. Every nested pair of upward closed sets excluding the origin occurs. If the sets are given by monotone circuits on explicitly listed threshold variables, there are channels with algebraic Kraus matrices whose size is polynomial in the number of channels, the circuit size and $`2^r`$, where $`r`$ is the rate parameter. For superactivation, a single helper channel with qutrit output suffices when no channel is useful alone.

Finally, we study the computability of the first successful block length. For exact rational Kraus matrices we prove undecidability under an input restriction. The signal is in a tensor product with a fixed auxiliary state, which is a mixture of products of states on single registers and pairs and is the same for all messages. The result holds in fixed dimensions, with a gap approaching the maximal quantum rate.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX, three times)

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:Arbitrarily-Delayed-Zero-Error-Transmission-and-Superactivation-of-Quantum-Channels-December-27-2026,
  title = {{Arbitrarily Delayed Zero-Error Transmission and Superactivation of Quantum Channels}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/Arbitrarily-Delayed-Zero-Error-Transmission-and-Superactivation-of-Quantum-Channels-December-27-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
