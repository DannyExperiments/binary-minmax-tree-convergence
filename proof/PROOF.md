# Q3295: the binary-tree noisy min–max game converges in law

## Source and statement

Omer Angel, Gourab Ray and Yinon Spinka, *A noisy min-max game on trees*,
[arXiv:2605.11539v1](https://arxiv.org/abs/2605.11539), §6,
[Problem 6.1, p. 25](https://arxiv.org/pdf/2605.11539v1#page=25):
“Show that \(V_n\) converges in distribution when \(d=2\).”

On the full rooted binary tree the edges carry independent uniform signs.
Two players alternate for 2n moves, the first maximizing and the second
minimizing the signed path sum, with both knowing the signs. The terminal
payoffs are zero. The value V_n converges in distribution as n tends to
infinity. The limit is a member of the paper's one-parameter family.
This does not assert almost-sure convergence.

## 1. Recursion and an energy that decreases at each half-step

Write x_i = P(V_n <= 2i) and let y_i be the CDF at threshold 2i−1
after an additional minimizing level. Define

    (Kx)_i = (x_{i-1} + x_i)/2,
    (K^T y)_i = (y_i + y_{i+1})/2,
    M(s) = 1−(1−s)^2,
    y = M(Kx),    T x = (K^T y)^2,

with functions and squares coordinatewise. These are the min and max of
two independent shifted values, respectively. Thus x^0_i = 1_{i>=0}
and x^{n+1}=T x^n. We use the uniform summable tail bounds of the source's
Theorem 1.1: for some summable bounds the left tails x^n_i and right tails
1−x^n_i are bounded by them uniformly in n. This also holds for y^n by
the one-step formula, shifting the bounds by at most one and multiplying
by at most two. In particular the x^n are relatively compact in sup norm:
extract a coordinatewise convergent subsequence and then use the uniform
tails. The limit still has the endpoints of a CDF.

Set H(s)=2s^(3/2)/3 and B(s)=s+2((1−s)^(3/2)−1)/3 on [0,1].
Consider the energy

    E(x,y) = sum_i [H(x_i)+B(y_i)−y_i (x_{i-1}+x_i)/2].

The summand vanishes on each constant tail (0,0) and (1,1) and is
uniformly Lipschitz on its cube. The uniform summable bounds therefore
give absolute convergence and a uniform lower bound along all half-steps.
With x fixed, the unique minimizer in every y_i is M((Kx)_i), by
B'(s)=1−sqrt(1−s). With y fixed, regrouping the two interaction terms
containing x_i gives minimizer ((K^T y)_i)^2, by H'(s)=sqrt(s).
Regrouping energy *differences* is legitimate by absolute summability.
Both scalar objectives are 1/2-strongly convex on [0,1] since their
second derivatives on (0,1) are at least 1/2, with the inequalities
extending to the endpoints by continuity. Each block update decreases
energy by at least one quarter of the sum of squared coordinate
changes. Starting with (x^0,y^0), and updating x then y, gives
sum_n ||x^{n+1}−x^n||_infinity^2 < infinity. Thus every subsequential
limit is a fixed point of T, which is a continuous finite-stencil
polynomial map in sup norm.

## 2. A flux identity for all fixed CDFs

For a CDF profile x define

    J_i(x)=((x_{i-1}+x_i)/2)^2−x_{i-1}.
    y_i=x_i−J_i(x),     (Tx)_i=y_i+J_{i+1}(y).

Put c_i=(x_i+x_{i+1}+y_i+y_{i+1})/4.
Subtracting the squares in J_{i+1}(y)−J_{i+1}(x) gives

    (Tx)_i−x_i = (1−c_i) J_{i+1}(x) − c_i J_i(x).             (1)

For a fixed CDF, all its entries lie strictly between 0 and 1:
if x_i=0 then y_i=y_{i+1}=0, implying x_{i-1}=x_{i+1}=0;
if x_i=1 then y_i=y_{i+1}=1, implying both neighbors are 1.
Either event would force a constant profile, contrary to distinct tail
limits. Therefore 0<c_i<1, and c_i tends to 1 on the right. In a fixed
profile any nonzero J_i propagates right with ratio c_i/(1−c_i)
eventually at least two. The J_i are bounded. This contradiction means
every J_i is zero, so y=x and

    x_{i+1}=h(x_i),    h(s)=2 sqrt(s)−s.

Conversely this relation implies J=0 and hence Tx=x. The fixed CDFs
are exactly p(alpha) with p_i=h^i(alpha), 0<alpha<1, using
g(s)=h^(-1)(s)=(1−sqrt(1−s))^2 for negative powers. This is the
source's Theorem 1.4(i) family, now shown exhaustive on the even
lattice. The same flux identity on each coset s+2Z shows that any
real-valued fixed CDF satisfies F(t+2)=h(F(t)), in the sense of
the known solutions of §6, Problem 6.2; this is not counted separately.

## 3. Convergence to one point of the fixed curve

Fix a subsequential limit p=p(alpha_*). Work on the real Banach affine
space p+c_0(Z); T is a continuously differentiable polynomial there.
The curve alpha -> p(alpha) is C^1 there and has a strictly positive
tangent v_i=d p_i/d alpha. Here and below strict positivity means each
coordinate is positive. To verify C^1 in sup norm, take alpha in a
compact interval within (0,1). Monotonicity in alpha gives uniform
approach to the two tail endpoints. In the right tail h' tends to zero
and in the left tail g' tends to zero. The products of derivatives
defining v_i thus have uniform geometric bounds in both tails on
this interval, using the finitely many central derivatives as a
bounded prefactor. Approximation by truncating to finitely many
varying coordinates proves continuous differentiability in sup norm.
The same bounds give v in l^1, and differentiating T p(alpha)=p(alpha)
gives L v=v for L=DT(p).

At p we have y=p, so

    L=D_a K^T D_b K,      a_i=2 sqrt(p_i),  b_i=2 sqrt(1−p_i).

The three entries in row i at columns i−1,i,i+1 are strictly positive.
Their sum tends to zero at both tails: on the left a_i tends to zero,
and on the right b_i and b_{i+1} tend to zero. Truncating the output
rows gives finite-rank approximations in norm, so L is compact.
Set ell_i=v_i/a_i. This positive sequence is summable on the right
since a_i tends to two. On the left,

    v_i/a_i = v_{i+1}/(2 sqrt(1−p_{i+1})),

by differentiating p_i=g(p_{i+1}), so it is summable there too.
Consequently ell defines a bounded, strictly positive functional.
Symmetry of K^T D_b K gives ell L=ell: writing C=K^T D_b K, the left
matrix product is v^T C=(C v)^T and C v=D_a^(-1)v.

For completeness the spectral gap follows directly. Complexify c_0.
For any eigenvalue lambda with |lambda|>=1 and a nonzero eigenvector u,
the triangle inequality gives L|u|>=|lambda||u|. Pairing with ell
forces |lambda|=1 and equality in every row. Now L|u|=|u|, so positivity
on neighboring columns propagates any zero of |u| to every index;
thus all coordinates are nonzero. Equality in the triangle inequality
in each row, together with positivity of the diagonal and the adjacent
entries, forces a common phase for all u_i. Hence lambda=1.
For the eigenspace at 1, subtract a multiple of v from any eigenvector
to make its zeroth coordinate vanish. The same absolute-value
argument forces the resulting vector to vanish identically. In
particular the closed invariant space X=ker ell has no eigenvalue on
or outside the unit circle. By compactness and the standard compact
operator spectrum theorem, the spectral radius of L restricted to X
is strictly less than one.

Here are explicit coordinates to use this gap without assuming
isolation of the fixed point. Normalize ell(v)=1. Near p, use
t=ell(x−p), taking P(t) to be the unique nearby point on the fixed
curve with ell(P(t)−p)=t. Its existence and C^1 regularity follow from
the one-dimensional inverse function theorem. Set w=x−P(t) in X.
These are local C^1 coordinates. In these coordinates T sends (t,0)
to (t,0), and the derivative of its w-component in w at (0,0) is
L|_X. Choose q strictly between its spectral radius and one, and on
X take the equivalent norm

    ||w||_* = sup_{k>=0} q^(−k) ||(L|_X)^k w||_infinity.

Finiteness and equivalence follow from the spectral radius formula;
this norm gives operator norm at most q. Continuous differentiability
then gives a fixed small coordinate box in which
||w_new||_* <= q' ||w||_* and |t_new−t| <= C ||w||_*, with q'<1.
These follow by integrating the derivatives along the segment from
(t,0) to (t,w). Enter the box sufficiently near (0,0) so that the
total possible t-motion C||w||_* /(1−q') is less than the distance
to the t-boundary. Induction keeps the sequence in the box, w decays
geometrically and t is Cauchy. Such an entry occurs because p is a
subsequential limit. This proves convergence in sup norm of the
full orbit to a single fixed CDF. On the even lattice this implies
the desired convergence in distribution.

