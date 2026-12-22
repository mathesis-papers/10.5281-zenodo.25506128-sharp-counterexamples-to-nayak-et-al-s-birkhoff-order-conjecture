Sharp counterexamples to Nayak et al.'s Birkhoff-order conjecture

Compile note.tex with Tectonic 0.17.0 using "tectonic note.tex" or run
"pdflatex note.tex" twice. The bibliography is in the source.
Run "python3 verify.py" with Python 3 and assertions enabled.

The three-point and five-point examples have 4 and 11 convex
subhyperlattices, respectively. The first pair lacks a common lower
bound. The second has lower bounds but no greatest one. The checker
enumerates symmetric tables for each possible meet order through size
three, then restricts to singleton diagonals for the four-element chain
and square. Lemma 2 excludes all other four-element orders. Comparable
pairs must contain the larger input and exclude the strictly smaller
input. The checker tests both ordered orientations before computing
bounds. The four-element counts are 10 and 4, all giving lattices.

NayakStrongHyperlatticeRefutation.result, linked in the PDF, proves the
universal conjecture false via the five-point example. The three-point
construction, the size bounds and the general results have written proofs.
Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
