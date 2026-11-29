# Claims and evidence

| Claim | Scope | Evidence |
|---|---|---|
| Zero-terminal values converge in distribution at binary degree | Proved (internally reviewed) for independent uniform edge signs, perfect information and even depth | [Manuscript](paper/main.pdf), using Theorem 1.1 of Angel–Ray–Spinka for uniform tails |
| All proper fixed CDFs satisfy the scalar recurrence | Proved (internally reviewed), first on the even lattice and then on each real coset | [Flux argument](proof/PROOF.md) |
| Rational stencil flux identity | Partial Lean formalization; unbounded rational input | [Flux.lean](formalization/Flux.lean) |
| Finite-game recursion and one-round law | Computational corroboration through five rounds via independent probability-mass propagation | [Exact replay](verification/referee_replay.py) |
| Limiting parameter and almost-sure convergence | Outside this result | [Scope](STATUS.md) |
