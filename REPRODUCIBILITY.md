# Reproduce the checks

From the repository root, using Python 3 with its standard library, run

    python3 -IB verification/check.py
    python3 -IB verification/referee_replay.py

The first program compares rational fluxes on 3,000 triples and exhaustively propagates weighted tree configurations through three rounds. The second enumerates ordered pairs of shifted masses at each level and compares all cumulative probabilities with the CDF recurrence through five rounds. [Recorded output](receipts/exact-replay.txt)

From formalization/ with the pinned Lean toolchain run

    lean -DwarningAsError=true Flux.lean

The file prints the axiom dependencies of the rational three-site identity. To rebuild the paper, run the [manuscript instructions](paper/BUILD.md). The figure generator uses Pillow and a user-supplied font. [Figure instructions](figures/README.md)
