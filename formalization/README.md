# Rational flux identity in Lean

Lean 4.30.0 with its standard library proves min_flux, square_difference and flux_step. The last statement is the three-coordinate polynomial identity in §3 of the paper over arbitrary rationals. Run `lean -DwarningAsError=true Flux.lean` in this directory. [Axiom report](../receipts/lean-axioms.txt)

The analytic proof of weak convergence and the real-valued profile argument appear in the manuscript.
