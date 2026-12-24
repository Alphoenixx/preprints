Supplementary programs for "Quantum perfect matching is undecidable even for cubic graphs".

Python 3 is sufficient. networkx is only used for two optional comparisons with a standard
maximum matching algorithm. All verifications use exact rational arithmetic.

  python k7_vectors.py        Lemma 3.2, and Lemma 3.1 for this example
  python sos_certificate.py   identities in the proof of Lemma 4.4 and in Appendix A
  python graphs.py            Gamma(F) and G^(k): degrees, sizes, perfect matchings (d = 1)
  python cubic_example.py     the cubic graph with 910 vertices of Corollary 1.4

exact.py is a small module for matrices over Q(exp(2 pi i/3)).
cubic910.txt contains the edges of the cubic graph, one per line; vertices are 0,...,909.
