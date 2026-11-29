# Independent mathematical review of Q3295

**Verdict.** Pass for convergence in distribution in the binary, uniform-sign, perfect-information game with zero leaves after 2n moves. Confidence high. The fixed-point characterization also supplies the necessity direction for the source's real-law Question 6.2. The proof establishes neither almost-sure convergence nor the value of the limiting parameter. I give a shorter proof of its final step below. This is an internal referee report.

## Diagram and source

    even CDF x_i = P(V_n ≤ 2i)
        ↓ average shifted CDF at indices i−1, i
        ↓ minimum of two independent branches: s ↦ 2s−s²
    odd CDF y_i at 2i−1
        ↓ average shifted CDF at indices i, i+1
        ↓ maximum of two independent branches: s ↦ s²
    even CDF (Tx)_i at 2i

Angel, Ray and Spinka, [primary paper, Problems 6.1 and 6.2](https://arxiv.org/pdf/2605.11539v1#page=25), ask the binary convergence question and then whether the displayed solutions exhaust all fixed points. Theorem 1.1 supplies uniform doubly exponential tails. On any real coset t+2ℤ the intermediate thresholds lie on t−1+2ℤ, so the full update on that coset is exactly the displayed recursion. A proper real CDF supplies its two tail limits separately on each coset. Compatibility of the different cosets, monotonicity and right continuity remain part of being a CDF. The source already gave sufficiency of its scalar recurrence.

## Checks of the supplied argument

1. For an independent sign, conditioning gives exactly the two indicated means. Subtree independence gives the minimum/maximum formulas. I independently propagated exact probability masses by enumerating ordered pairs after each one-level convolution. Five rounds agree with every CDF value in and beyond the support. The one-round probabilities at −2, 0, 2 are 9/64, 40/64, 15/64. The original exact replay also passed its three-round enumeration and its 3,000 algebra checks. These finite checks corroborate only the recursion. See [referee_replay.py](../verification/referee_replay.py).
2. The energy terms vanish at the extreme constant triples and are uniformly Lipschitz on the unit cube. Uniform summability of the coordinate tails bounds its absolute sum at all staggered iterates. For fixed y, regroup the **differences** of the interactions, whose absolute convergence follows from the same tails. H′(s)=√s and B′(s)=1−√(1−s) recover the exact alternate minimizers. Each scalar potential has strong convexity constant 1/2 up to the endpoints, giving energy drop at least a quarter of the squared ℓ² increment in the updated block. Summation therefore forces consecutive sup-norm increments to vanish. Compactness follows from diagonal extraction plus uniform tails. Continuity of T makes each subsequential limit a fixed CDF.
3. Put J_i=((x_{i−1}+x_i)/2)²−x_{i−1}. Then y_i=x_i−J_i and (Tx)_i=y_i+J_{i+1}(y). Subtraction of squares gives (Tx)_i−x_i=(1−c_i)J_{i+1}−c_i J_i, where c_i=(x_i+x_{i+1}+y_i+y_{i+1})/4. Fixedness propagates a saturated coordinate, 0 or 1, in both directions, contradicting the opposite tail. Thus 0<c_i<1. Since c_i→1 at +∞, any nonzero flux would grow in magnitude by at least a factor of two per sufficiently late step. The flux is bounded, so J vanishes. Consequently fixed profiles are exactly p_i(t)=hⁱ(t), where h(s)=2√s−s, 0<t<1. The converse follows by substitution. This argument also applies to every real CDF coset as above.
4. I checked the proposed transverse contraction independently. At p, DT=D_a Kᵀ D_b K for a_i=2√p_i and b_i=2√(1−p_i), both positive. Its tridiagonal row sums a_i(b_i+b_{i+1})/2 vanish at both ends, giving operator-norm finite-row approximations on c₀. The curve tangent v_i>0 decays at least geometrically because h′→0 at 1 and (h⁻¹)′→0 at 0. These bounds are uniform on compact interior parameter intervals, legitimizing differentiation in the sup norm. The left-tail identity v_i/a_i=v_{i+1}/(2√(1−p_{i+1})) puts the strictly positive left eigenvector ℓ_i=v_i/a_i in ℓ¹. Its eigenvector equation follows by symmetry of KᵀD_b K. For any eigenvector with |λ|≥1, pairing L|u|≥|λ||u| with ℓ gives equality coordinatewise. Nonzero entries propagate, and rowwise triangle equality aligns all phases, diagonal included. For λ=1 subtract the tangent matching the zeroth coordinate and propagate the resulting zero. This excludes every eigenvalue of modulus at least one from the restriction to ker ℓ. Compactness puts its spectral radius strictly below one. The equivalent norm, C¹ local coordinates and geometric bound on accumulated drift all follow as written. An infinite-dimensional compact box is unnecessary. Continuity of the derivative at the center suffices for a small open box.

## Alternative final step by moving upper and lower barriers

This independently proves convergence from the preceding energy and flux steps, without a spectral theorem. It also identifies the limit as any given cluster point.

Fix a cluster profile p(t₀). On a closed interval I contained in (0,1) with t₀ in its interior, the profiles p(t) approach their tail endpoints uniformly in t, by monotonicity in t and comparison to the endpoints of I. Consequently t↦p(t) is continuous in the sup norm. In a finite set of central coordinates each p_i is smooth with derivative strictly positive, since h and h⁻¹ have positive derivative at each interior argument.

The full update at coordinate i is a common nondecreasing polynomial stencil in the three entries i−1,i,i+1 on the unit cube. Its Jacobian row sum at p(t) is a_i(b_i+b_{i+1})/2 from the direct calculation above. It tends uniformly to zero at both tails as t ranges over I. Choose R so the row sum there is at most 1/4 for |i|>R. Uniform continuity of the stencil's gradient on the compact three-dimensional cube gives ε₀>0 such that any unit-cube triple within ε₀ in sup norm of such a tail triple still has row sum at most q=1/2. Everywhere on the cube the update has row sum at most 4 since both scalar half-step derivatives are at most 2 and each mean has row sum one.

Let m=min{p_i′(t): |i|≤R, t∈I}>0 and D=4/m. Define U(t,e)_i=min(1,p_i(t)+e) and B(t,e)_i=max(0,p_i(t)−e). For 0≤e≤ε₀ and t±De∈I, the following comparisons hold coordinatewise:

    T U(t,e) ≤ U(t+De,qe),     T B(t,e) ≥ B(t−De,qe).

Indeed in each tail the segment between the two inputs stays in the cube, inside the ε₀ ball around the triple from p(t). The coordinate change is at most qe. In the center it is at most 4e, which the shift t↦t±De absorbs by the derivative lower bound. Monotonicity of p in t and the fact that outputs stay within [0,1] justify the clipping.

Suppose an orbit enters a sup-norm e-ball about p(t₀). Choose e sufficiently small so that e≤ε₀ and D e/(1−q) stays below the distance from t₀ to either endpoint of I. By monotonicity of T, after j more rounds the orbit is bounded above and below by U(t₀+s_j,qʲe) and B(t₀−s_j,qʲe), with s_j=D e(1−qʲ)/(1−q). Every future distance to p(t₀) is thus at most e plus the larger of the sup-norm changes of p between t₀ and t₀±D e/(1−q). This tends to zero with e. The orbit enters such arbitrarily small balls along its convergent subsequence. The entire orbit therefore converges to p(t₀). The zero-leaf laws live on the even lattice, so this proves convergence in distribution.

