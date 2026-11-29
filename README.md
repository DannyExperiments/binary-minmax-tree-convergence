# Convergence in law for the noisy binary-tree min–max game

[![Repository verification](https://github.com/DannyExperiments/binary-minmax-tree-convergence/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/binary-minmax-tree-convergence/actions/workflows/verify.yml)
[![Exact recursion replay](https://github.com/DannyExperiments/binary-minmax-tree-convergence/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/binary-minmax-tree-convergence/actions/workflows/diagnostics.yml)
[![Partial Lean verification](https://github.com/DannyExperiments/binary-minmax-tree-convergence/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/binary-minmax-tree-convergence/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/binary-minmax-tree-convergence/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/binary-minmax-tree-convergence/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24640982-blue)](https://doi.org/10.5281/zenodo.24640982)

Two players follow a path down a binary tree whose edges carry independent fair signs. They see all the signs. The first player maximizes the sum and the second minimizes it. With zero terminal payoffs and two moves per round, does the distribution of the optimal value settle as the game gets longer?

**Yes.** Its distribution converges on the even integers. The proof also characterizes the fixed distributions of the binary two-level update. The parameter of the limit from zero terminal payoffs remains unspecified. [Paper (PDF)](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Full proof with the spectral argument](proof/PROOF.md) · [Original questions 6.1 and 6.2](https://arxiv.org/pdf/2605.11539v1#page=25)

## Explore the proof in 3D

![Cumulative distribution profiles at successive rounds, laid out along a depth axis.](figures/guide.gif)

The vertical coordinate gives the probability that a value is at or below the indicated threshold. Successive strands correspond to longer games on new tree levels. The floating-point visualization shows the first twelve rounds. At one round the exact probabilities of −2, 0 and 2 are 9/64, 40/64 and 15/64. [Illustrated guide and offline interactive viewer](figures/README.md)

## Why the distribution settles

The published tail theorem of Angel, Ray and Spinka gives convergent subsequences. Applying a minimizing level or a maximizing level minimizes a different block of a lattice energy. Its total decrease bounds the squared changes between successive profiles, forcing every subsequential limit to be fixed.

There are infinitely many fixed profiles. A flux identity shows that they satisfy the scalar recurrence $p_{i+1}=2\sqrt{p_i}-p_i$. To see why the game approaches just one of them, compare an iterate near that curve to two displaced stationary profiles. The update damps a small error at either tail. A small shift of the profile parameter absorbs errors on the finitely many central sites, and the total of the required shifts converges. Once an iterate is sufficiently close to a particular limit profile, every later iterate stays close to it. [Barrier argument](paper/main.pdf) · [Independent mathematical audit](audits/MATHEMATICS.md)

## Verification and provenance

Two exact arithmetic replays check the finite-depth game recursion. Lean checks the rational flux identity for arbitrary input triples. The compactness, descent and stability arguments are analytic. El-Khatib, Macris, Richardson and Urbanke supplied the inverse-response energy structure in earlier work on spatial coupling. The literature review records its relationship to the present lattice and the scope of the public-record search. Internally reviewed, not peer reviewed. [Reproduce the checks](REPRODUCIBILITY.md) · [Claims and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Prior work](audits/PRIORITY.md) · [AI assistance](AI_DISCLOSURE.md)
