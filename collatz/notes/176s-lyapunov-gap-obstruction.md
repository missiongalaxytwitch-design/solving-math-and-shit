# A top Lyapunov gap obstructs strict sign digit classifiers

2027-01-02. Separate route from the pair-capacity/rank work in 176q–r.
This is a conditional exclusion of a representation class, NOT a proof that
the representation exists, nor a resolution of classical Collatz.

## Statement and dependencies

Let (T(n)=n/2) for even n and (T(n)=(3n+1)/2) for odd n.
Suppose (f:\mathbb N_{>0}\to\{-1,+1\}) satisfies (f(Tn)=f(n)).
Use canonical most-significant-first binary digits, no leading zero.
Assume a finite-dimensional real strict sign representation
$$
 f(n)=\operatorname{sgn}(u A_{[n]}v),\qquad u A_{[n]}v\ne0,
 \quad A_0,A_1\in GL_d(\mathbb R).
$$
Reduce to the reachable row span from (x_*=uA_1), then quotient by
the rows annihilating every continuation column (A_wv). Call the
resulting dimension D. The two induced matrices remain invertible:
every invariant subspace of an invertible finite-dimensional map is
mapped onto itself, both in the restriction and in the quotient.
The readout and all positive-integer scores are preserved. Henceforth
write A_i, v, x_* for this reduced system. It is cyclic and observable.
If D>=2 and f is nonconstant, then the fair independent digit product
on this reduced representation must have equal largest two Lyapunov
exponents:
$$
                 \lambda_1=\lambda_2.
$$

This is a theorem using the following inputs, not an unconditional
self-contained formal proof of the cited inputs.

* Fixed affine fair-bit merger from Notes 157 and 176j: pairs
  (n,3^j n+c), with fixed nonnegative j and fixed integer c, have a
  counted merger almost surely under fair low-bit exposure. Only
  the probability that they merge by a finite exposure tends to one
  is needed here; no separated-scale pair law or component distribution
  theorem is needed. For a fixed exposure the same certificate holds
  on the corresponding residue classes of positive integers for which
  both starts are positive.
* Mazur's fixed-target predecessor positive lower natural density
  input, as retained and linked in 176m (including public formal statement).
  For a nonconstant invariant coloring both colors have positive lower
  density: choose a positive start of each color, and if necessary pass
  forward to a start prime to 3 (strip powers of 2, then take an odd shortcut
  step, then strip powers of 2 again). The entire predecessor basin of that target has its color.
  No independent rebuild of the external formal result was done here.
* Random matrix theory: R. Aoun and Y. Guivarc'h,
  [Random matrix products when the top Lyapunov exponent is simple](https://arxiv.org/abs/1705.09593),
  [PDF](https://arxiv.org/pdf/1705.09593), Proposition/Definition 2.1,
  Theorem 2.2 and Remark 2.3, Theorem 2.4(a),
  Theorem 6.2 and Remark 6.3. Read the cited statements. For simple
  top exponent, the deterministic invariant slow subspace L is proper;
  each fixed nonzero vector outside L has almost-sure growth exponent
  lambda1. The projective product law from such a vector converges
  weakly to the stationary law nu with nu([L])=0. Here the law is
  finitely supported on invertible matrices, so its moment assumptions
  hold. Use transposes to convert row right-products into column
  left-products. Also use the multiplicative ergodic theorem on the
  exterior square: its operator norm has exponent lambda1+lambda2.
  No almost-sure convergence of the forward projective product itself
  is asserted.

## 1. Every fixed suffix is asymptotically color neutral

Let n be uniform on the complete binary octave [2^t,2^(t+1)).
Write w for a binary suffix of length l, r its integer value (leading
zeros in w allowed). Direct parity replay gives
$$
 T^l(2^l n+r)=3^{J_l(r)}n+T^l(r)
$$
where J counts odd shortcut steps and T(0)=0 for this identity.
The l low bits determine this parity path; n is arbitrary. Exact
invariance and the fixed-affine merger input give
$$
 P(f(n)\ne f(2^l n+r))\longrightarrow0.
$$
Indeed for every fixed finite bit budget the octave samples its residues
uniformly once t is large enough, and merged pairs have equal color.
Let the bit budget tend to infinity after t. A union bound gives
simultaneous agreement for any fixed finite set of suffixes.

## 2. Observable continuation cone

Define in the reduced row space
$$
 K=\{x:xA_wv\ge0\text{ for every finite binary word }w\}.
$$
The empty word is included. K is closed convex and invariant under
right multiplication by each A_i. Observability implies
(K\cap(-K)=\{0\}). Put (K_h) for the analogous finite test cone
with words of length at most h. Run a single infinite fair digit
stream starting with 1, with random row
(x_t=x_* A_{b_1}\cdots A_{b_t}), integer n_t and unit row
(X_t=x_t/\|x_t\|). The row is nonzero by strictness.
By Section 1, for every fixed h,
$$
 P(X_t\in K_h\cup(-K_h))\longrightarrow1.
$$
The intersections of these nested closed subsets of the compact unit
sphere are the unit directions in K or -K. They are nonempty:
each finite set of tests passes with positive probability at
sufficient t. Consequently all projective weak limits of [x_t]
are supported on [K]. More explicitly, for each neighborhood of the
closed limiting set, a sufficiently large finite test set is already
inside that neighborhood, by compactness. This step does not put any
uniform positive lower bound on the original scalar scores.

## 3. A Lyapunov gap makes the orientation eventually stable

Suppose lambda1>lambda2. Cyclicity forces x_* outside L, because L
is invariant. The projective convergence input then says that
nu is supported on [K] and gives no mass to [L]. In particular choose
a fixed nonzero k in K outside L. Let
(G_t=A_{b_1}\cdots A_{b_t}), (Y_t=kG_t/\|kG_t\|).
Every Y_t lies in K, since its normalization is positive.

For the same fair random word, the fixed vectors x_* and k have
growth exponent lambda1 almost surely. The exterior-square operator
bound gives
$$
 \|X_t\wedge Y_t\|
 \le \frac{\|x_*\wedge k\|\|\wedge^2 G_t\|}{\|x_*G_t\|\|kG_t\|}\longrightarrow0
$$
almost surely (exponent at most lambda2-lambda1 when the numerator
is nonzero). Choose signs e_t in {+1,-1} such that
(\|X_t-e_tY_t\|\to0) almost surely. These signs stabilize:
for each invertible A the sphere action
(F_A(z)=zA/\|zA\|) is odd and Lipschitz with constant at most
(2\|A\|/s_{\min}(A)), by the triangle inequality and the lower
bound on (\|zA\|) for unit z. Apply this to the next letter and
use the larger of the two finite constants. Then
(\|X_{t+1}-e_tY_{t+1}\|\to0). If e_(t+1) were opposite e_t
infinitely often, the unit vectors would force distance 2 by
the triangle inequality, a contradiction. Thus e_t tends almost
surely to a sign e_inf.

It remains important to handle directions exactly on a readout
hyperplane; mere projective convergence cannot by itself determine
the strict sign there. By observability choose a finite set W of
word columns spanning the dual (add the empty word if necessary).
For unit y in K all evaluations are nonnegative and not all zero.
Compactness gives
$$
 c_0=\min_{\|y\|=1,\,y\in K}\max_{w\in W}yA_wv>0.
$$
For all large t almost surely at least one such continuation readout
on X_t therefore has the sign e_inf, since X_t approaches e_inf Y_t.
The intersection of the finitely many suffix-agreement events from Section 1 has
probability tending to one. On that event the chosen continuation
sign equals f(n_t). Hence (f(n_t)\to e_\infty) in probability
and in L1 (bounded variables). No assumption on the stationary
law's mass of the readout hyperplane is used.

## 4. Rotation and density prohibit this L1 limit

Couple all n_t by choosing y uniform in [1,2) and
(n_t=\lfloor 2^t y\rfloor). This is exactly the one-sided random
digit stream above, apart from binary-expansion null sets.
Pass to z=log2(y) in [0,1); its measure and Lebesgue measure
have bounded density ratios. Thus
(F_t(z)=f(\lfloor2^{t+z}\rfloor)) converges in L1 on the circle.

Let R be rotation by log2(3) modulo 1. For h equal to 1 or 2
chosen so (Rz=z+log_2 3-h), the doubling invariance gives
$$
 F_t(Rz)=f(2^h\lfloor 3\cdot2^{t+z}/2^h\rfloor).
$$
The argument inside f differs from (3\lfloor2^{t+z}\rfloor)
by one of the six fixed integers -3,-2,-1,0,1,2.
The fixed-affine merger input, separately for these shifts and
the bounded density ratio, shows
(\|F_t-F_t\circ R\|_1\to0). The L1 limit is thus R-invariant
because rotation preserves Lebesgue measure. Its nonzero Fourier
coefficients vanish: (3^m\ne2^q) for nonzero integer m and any
integer q, so the rotation is irrational. The limit is constant
almost everywhere; since the functions are signs and converge in
L1, that constant is either +1 or -1.

This contradicts the lower-density input. In detail, if a given
color has lower density delta>0 among positive integers, for all
large t its count below (2^{t+1}) is at least
((delta/2)2^{t+1}). Choose fixed k with (2^{-k}<delta/2).
After discarding all integers below (2^{t+1-k}), the count
remaining is at least ((delta/2-2^{-k})2^{t+1})
(up to immaterial integer endpoints). At least one of the k octaves
ending at t holds at least this count divided by k. Doubling each
of those points by a fixed power of 2 embeds them injectively,
with their colors unchanged, into octave t. Both colors therefore
occupy a fraction bounded below uniformly for large t. The same
holds for logarithmic mantissa measure by the bounded density ratio.
This is incompatible with either constant L1 limit. QED conditional
on the stated inputs.

## Scope and checks

In particular, a strongly irreducible and proximal reduced digit
semigroup is excluded by the usual simple-top-exponent theorem
(the Aoun--Guivarc'h paper discusses the strongly irreducible proximal
case). The argument also covers reducible matrices with simple
leading exponent on the reduced system. It does not assume margins,
nor invoke the two-start arithmetic asymptotic from 166. No claim
that every irreducible system is proximal is needed. Dimension one is
already a sign finite-state system. Singular digit matrices and
equal-leading-exponent systems are not disposed of here.

The tied example A0=diag(2,1), A1=diag(1,2), row u=(1,1),
column v=(2,-3)^T has both exponents (log 2)/2, strict nonzero
scores, and is not Collatz invariant (1,4 differ). Thus equality
alone is a weak necessary condition, not a classifier construction.

Run `python3 collatz/checks/lyapunov-gap-check.py`. Exact integer
and rational checks cover affine parity replay, the six rotation
shifts, strict signs in this tied example, and finite continuation
witnesses for boundary directions of a synthetic positive orthant
with cyclic coordinate permutation. These checks do not establish
the random-matrix theorem, density, synchronization, or asymptotic
claims. No Lean proof or independent verification of this note yet.
The next unresolved question is whether a general tied-top invertible
representation can be excluded by the invariant cone structure
without stronger arithmetic pair-law hypotheses. No complete proof
or counterexample of classical Collatz.
