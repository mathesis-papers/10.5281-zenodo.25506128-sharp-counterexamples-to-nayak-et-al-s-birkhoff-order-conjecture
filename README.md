# Sharp counterexamples to Nayak et al.'s Birkhoff-order conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We refute the conjecture of Nayak et al. (arXiv:2611.10526v1, §5, p. 20) that the convex subhyperlattices of every strong join hyperlattice form a lattice in Birkhoff order. On a three-element chain, hyperjoin closure rules out every common lower bound of the middle singleton and the whole chain. The minimum size rises from three to five when each diagonal hyperjoin is a singleton. If in addition every output is an upper bound of both inputs, we characterize the finite lattices on which every such hyperjoin gives the lattice property.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25506129](https://doi.org/10.5281/zenodo.25506129)
- Concept DOI: [https://doi.org/10.5281/zenodo.25506128](https://doi.org/10.5281/zenodo.25506128)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [nayak-strong-hyperlattice-birkhoff](https://mathesis-omega-research.apps.chrono-ai.fun/papers/nayak-strong-hyperlattice-birkhoff?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp counterexamples to Nayak et al.'s Birkhoff-order conjecture. Mathesis, version 1. https://doi.org/10.5281/zenodo.25506129

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S0/Certificates/Algebra/NayakStrongHyperlatticeRefutation.lean#L395) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S0/Certificates/Algebra/NayakStrongHyperlatticeRefutation.lean#L395) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S0/Certificates/Algebra/NayakStrongHyperlatticeRefutation.lean#L395) | No public receipt |
| Theorem (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S0/Certificates/Algebra/NayakStrongHyperlatticeRefutation.lean#L395) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S0/Certificates/Algebra/NayakStrongHyperlatticeRefutation.lean#L395) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
