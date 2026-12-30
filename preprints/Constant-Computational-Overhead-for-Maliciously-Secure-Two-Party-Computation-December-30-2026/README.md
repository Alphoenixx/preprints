# [Constant Computational Overhead for Maliciously Secure Two-Party Computation](paper.pdf)

**Author:** named in the [PDF](paper.pdf)

**Date:** December 30, 2026

**Status:** Preprint, not peer reviewed

## Result

Assuming quantum security of decisional LWE and of sparse LPN for a fixed public matrix family, two parties can evaluate any Boolean circuit of size $`N`$ with malicious security using $`O(N)+\mathrm{poly}(\lambda)`$ bit operations in total, counting preprocessing, communication and randomness. Security is stand-alone with abort in the plain model against a quantum adversary. A conditional answer to the question of Ishai, Kushilevitz, Ostrovsky and Sahai (STOC 2008).

## Abstract

Can two parties evaluate an arbitrary Boolean circuit with malicious security at constant computational overhead? We give a conditional affirmative answer to this question of Ishai, Kushilevitz, Ostrovsky and Sahai (STOC 2008). For a circuit of size $`N`$, our classical protocol uses $`O(N)+\mathrm{poly}(\lambda)`$ bit operations in total, where $`\lambda`$ is the security parameter. The cost includes preprocessing, communication and randomness. The protocol achieves stand-alone security with abort in the plain model against a quantum polynomial-time adversary that statically corrupts either party. We assume quantum security of decisional learning with errors and of sparse learning parity with noise for a fixed public matrix family. A deterministic polynomial-time algorithm for generating these matrices is part of the assumption. We check the gate messages on the actual transcript before releasing the output masks. The check reduces to a quadratic polynomial in a short secret vector and a sublinear number of private reads. Depth and fan-out are unrestricted.

## Files

- [`paper.pdf`](paper.pdf): the paper
- [`paper.tex`](paper.tex): LaTeX source (compile with pdfLaTeX, three times)

## Citation

Add the author's name from the PDF.

```bibtex
@misc{Preprint:Constant-Computational-Overhead-for-Maliciously-Secure-Two-Party-Computation-December-30-2026,
  title = {{Constant Computational Overhead for Maliciously Secure Two-Party Computation}},
  howpublished = {Preprint,
                  \href{https://github.com/Alphoenixx/preprints/blob/main/preprints/Constant-Computational-Overhead-for-Maliciously-Secure-Two-Party-Computation-December-30-2026/paper.pdf}{GitHub}},
  year = {2026}
}
```
