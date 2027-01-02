# 176z — Exponential character weights do not evade the polynomial digit-score obstruction

2027-01-02. Extend [176y](176y-polynomial-digit-chaos.md) to finite
sums of polynomial digit scores multiplied by possibly complex
exponential digit-count weights, with distinct growth scales and
without a lower score margin. The new input is joint mixing of
the phases of digit counts through the multiplication-by-3 carry.
Exact cancellation on whole phase components must be treated
before taking a scaling limit.

## 1. Statement and retained prerequisites

For canonical binary word 1w with t tail digits, put b=#ones(w),
a=t-b, D=a-b. Let a real score have the form
$$
 S_t(w)=\operatorname{Re}\sum_{j=1}^J
       \lambda_{0j}^{a}\lambda_{1j}^{b}Q_{j,t}(w),           \tag{1}
$$
where J is fixed, each complex lambda is nonzero, and each Q
is a fixed polynomial-kernel score of the form (1) of 176y
(with complex polynomial coefficients and fixed finite maximum
order). Assume S is nonzero on every canonical word. If its sign
is invariant under classical Collatz, it is constant, **using**
the fixed-affine fair merger and fixed-target positive lower
density inputs of 176y. Without the density input, we prove
that there is a subsequence of dyadic octaves on which the
fraction of one fixed sign tends to one; in particular both
signs cannot have uniformly positive lower octave proportions.

This includes digit matrix pairs simultaneously block-diagonal
over C with each block of the form
$A_{i,j}=\lambda_{ij}(I+N_{ij})$, where all sufficiently long
mixed products of the two N's in that block vanish. Indeed expand
each product and absorb the initial 1 into its row or column.
The remaining matrix coefficients are linear combinations of
scattered counts of fixed bounded order; 176y proves their
polynomial-kernel representation. This applies irrespective of
distinct moduli, arbitrary complex phases (including irrational
angles), or cancellation between blocks. We do not assert this
form for arbitrary matrix pairs, arbitrary reducible upper
triangular pairs, or general algebraic groups.

Retained: [176j](176j-disagreement-clock-excursions.md), 157
(fixed-affine fair merger of n and 3n implies
$\Pr(f(n)\ne f(3n))\to0$ on uniform dyadic octaves);
176y (bounded martingale block CLT with Gaussian correlation
1/3, ordered Gaussian chaos approximation and no atom at zero);
[176m](176m-directed-dyadic-births.md) (octave density transfer).
The constant-label conclusion retains Mazur's
[predecessors_positive_lower_density](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html).
Every nonempty invariant color contains a positive target prime
to 3 (halve to odd, then take the odd shortcut), hence has
positive lower natural density by that theorem. Doubling
invariance then supplies a fixed positive fraction on every
large octave: retain finitely many latest octaves containing
at least half the lower-density supply below the upper endpoint,
and inject the most populated one by doubling into the last.
No independent Lean rebuild of these prerequisites or new
formal proof is claimed.

## 2. Character mixing in the exact carry chain

Let x_i,y_i in {0,1} be the i-th input and output low bits,
read from least significant upwards, with input fair iid,
output from multiplying by 3 modulo 2^t. Start c_0=0.
The exact edges (c,x,y,d) are
```
0 0 0 0
0 1 1 1
1 0 1 0
1 1 0 2
2 0 0 1
2 1 1 2
```
Each has probability 1/2 given c. The chain is irreducible,
aperiodic, uniform stationary; the bit signs have joint
conditional covariance (-1)^c, whose ergodic mean is 1/3.
Both low-bit streams are marginally iid fair.

Write B_x=sum x_i, B_y=sum y_i. Put g in a fixed finite-dimensional
unit torus, H=closure of its integer powers. For any two characters
chi,psi of H, let chi(g)=exp(i alpha), psi(g)=exp(i beta).
The Fourier-tilted transition matrix M(alpha,beta) is the sum
of the edges from c to d with weight
(1/2)exp(i(alpha x+beta y)). Its infinity operator norm is at
most 1. For any nontrivial character pair its spectral radius
is strictly below 1. To verify, suppose M v = omega v with
|omega|=1. Choose a maximum-modulus coordinate. Equality
in the triangle inequality propagates the maximum along all
edges and irreducibility gives equal positive coordinate
moduli. Equality further requires on each listed edge
$$ e^{i(\alpha x+\beta y)}v_d=\omega v_c.$$
The first loop forces omega=1, the last loop forces
exp(i(alpha+beta))=1. The second edge then gives v_1=v_0.
The third edge forces exp(i beta)=1, hence exp(i alpha)=1.
Both characters are trivial because g generates a dense
subgroup. This proves the strict spectral assertion.

Consider any fixed finite partition into macroscopic blocks of
normalized sums of signs (1-2x,1-2y), and any fixed real
coefficients in their joint characteristic function. To include
the phase pair (g^B_x,g^B_y), multiply each edge weight additionally
by exp(i(u(1-2x)+v(1-2y))/sqrt(t)) for that block. The matrices
are O(t^(-1/2)) perturbations of M, each with infinity norm at
most 1. For a nontrivial character pair take m such that
||M^m||_infty<1 (finite-dimensional spectral radius formula).
For sufficiently large t the corresponding m-th power of
each perturbed block matrix has norm bounded by a single
constant <1. The product of the macroscopic block powers
therefore tends to zero, even when selecting a terminal carry
value via the last column vector. For the trivial pair the
block CLT of 176y applies. The terminal carry is asymptotically
uniform independent of these Gaussian block sums: delete
the final floor(t^(1/4)) carry dates from the sums, which
changes the normalized sums by O(t^(-1/4)); conditional on
the earlier history the final carry mixes uniformly in that
many steps by finite-chain ergodicity.

Thus simultaneously with the Gaussian block limits, the two
phases converge jointly to independent Haar points eta,eta'
of H, independent of the two Gaussian noises and of the
uniform terminal carry C. To see the joint distribution claim,
characters span a uniformly dense algebra on H x H (the
coordinate restrictions separate points, with conjugates);
the preceding mixed characteristic functions identify the
limit for every finite block vector and every terminal state.
Tightness holds by bounded second moments and compactness.
Reversing the block order to most-significant-first merely
relabels the Gaussian increments, exactly as in 176y.
No uniform spectral gap over characters (e.g. near irrational
resonances) is used or asserted.

## 3. Generic length phases and exact cancellation strata

Define
$$
 \mu_j=\tfrac12(\log|\lambda_{0j}|+\log|\lambda_{1j}|),\quad
 \nu_j=\tfrac12(\log|\lambda_{0j}|-\log|\lambda_{1j}|).
$$
Group terms by the equal pair (mu,nu), with group label G.
Their positive moduli are exp(mu_G t+nu_G D). Define
z_j=lambda_0j/|lambda_0j|, and
g_j=(lambda_1j/|lambda_1j|)/z_j. The combined score is
$$ S_t(w)=\sum_G e^{\mu_G t+\nu_G D} Q_{G,t}(w;z^t g^b),\quad
 Q_{G,t}(w;\theta)=\operatorname{Re}\sum_{j\in G}\theta_jQ_{j,t}(w). \tag{2}$$
Let K be the closure of powers of z, K0 its identity component,
and H the closure of powers of g. A closed subgroup of a finite
torus is a compact abelian Lie group: its identity component is
a torus and it has finitely many components (closed subgroup
theorem, or character annihilator lattice and Smith normal
form). The products K0 x H_l with H_l a connected component
of H are connected torus translates. The powers z^t with t
multiples of [K:K0] are dense in K0, since these are precisely
the powers lying in the open subgroup K0 and all powers are
dense. Positive powers in that subgroup approach every point
along increasing times, including when K0 is trivial.

For h in {0,1,2}, all G, all H_l, and all monomial coefficients
of the polynomial kernels of Q_{G,t}, consider those coefficients
as real trigonometric polynomials in (zeta,eta) on K0 x H_l,
via theta=zeta z^h eta. Those identically zero on this product
are exactly zero at all relevant phases, not merely small.
Every other coefficient is nonzero Haar-almost everywhere
on this product: in torus coordinates a nonzero finite Laurent
polynomial has zero set of measure zero, by induction in the
number of variables, Fubini and the finite zero set of a
nonzero one-variable Laurent polynomial. This includes
zero-dimensional connected tori (singletons). By Fubini
and finiteness of the list choose zeta_* in K0 for which, for
Haar-almost every eta in each H_l, every nonidentically zero
coefficient on its product is nonzero. Choose increasing
t multiples of [K:K0] such that z^t -> zeta_*.

For each (G,h,H_l), discard the polynomial monomial coefficients
identically zero on its product; if all are zero call the group
inactive there. Otherwise let d_r be the maximum total degree
of a surviving coefficient in the r-th kernel, skipping
empty r, and kappa=max_r(d_r+r/2). At generic limiting eta
this is exactly the scaling of 176y, with a nonzero homogeneous
leading kernel on the ordered simplex in at least one order.
Every (h,H_l) has at least one active group: otherwise the
strict score would vanish identically at lengths t+h along
the selected subsequence for any word with g^b in H_l.
Such b in [0,t+h] exists for large t because g induces a
generator of the finite component quotient H/H0. This
argument is why phase-component cancellation cannot just be
ignored by taking a formal maximum degree over all terms.

## 4. Joint score limits with the growth hierarchy

Work on the selected length subsequence. For a fixed active
(G,0,H_l), divide its combined polynomial factor by t^kappa.
The finite set of nonzero monomial kernels admits the
joint block-sum approximation of 176y, with bounded continuous
phase coefficients. More explicitly, each monomial's normalized
ordered sign sum has that approximation in marginal L2;
multiplying its error by a bounded coefficient, even one
depending on the very same stream, still gives vanishing L2
error. Finitely many such approximations and Section 2 give
joint convergence to a finite Gaussian chaos
F_{G,0,l}(B,eta) with the actual limiting phase coefficients.
The component index is a continuous finite-valued function
on H. Identical-zero coefficients were removed exactly, so
no larger scale can reappear at nearby length phases. For
almost every eta on H_l the limiting chaos is nonzero:
its top homogeneous kernel at t=1 is a nonzero polynomial
on the ordered simplex by homogeneity, and different Wiener
orders are orthogonal. Conditional on eta, the no-atom proof
of 176y applies (a nonzero highest-order diagonal pairing
gives a polynomial in an independent Gaussian coordinate
with nonzero top coefficient). Thus the limit is nonzero
almost surely. All these conclusions hold jointly over the
finite list of groups.

For the actual output 3n, the high part above the low t bits
equals 3+C_t. According as C_t=0,1,2 the canonical tail has
the extra leading strings 1,00,01, respectively. Put h=length
and e=number of ones of that string. The full output phase
is z^t z^h g^{B_y}g^e; its imbalance is D_y+h-2e.
For fixed carry, eta' g^e is still Haar on H, and jointly
independent of both noises, eta, and C in the limit. (It is
a carry-dependent measure-preserving rotation of an independent
Haar point.) Use the (G,h,H_l) scalings for the component
containing eta' g^e. Boundary changes to the polynomial
kernels are negligible after normalization, uniformly over
the finite added prefixes: translate t and the low-bit indices
by h, which cancels top degree in the difference; terms
using fixed added signs lose at least one free summation
index. The marginal L2 estimates of 176y apply monomial by
monomial with bounded phase coefficient and identically
vanishing coefficients removed before translation. We may
bound errors by the sum of those for the three possible
prefixes and all components, regardless of dependence on
carry. We obtain joint nonzero limiting group chaoses
F_{G,h,l}(B_rho,eta' g^e), with
$B_\rho=\rho B+\sqrt{1-\rho^2}\widetilde B$, rho=1/3,
and independent standard Brownian noises B and Btilde.

Among active groups in each phase component, first retain
those of maximal mu. Among these retain the one with maximal
nu when D/sqrt(t)>0, minimal nu when D/sqrt(t)<0. The
limiting sign of D/sqrt(t) is the sign of the noise's total
increment, which is nonzero almost surely. This selects a
unique growth group because equal pairs were grouped.
After factoring out the winning group's positive exponential
and t^kappa, all other active groups are negligible in
probability. Indeed D/sqrt(t) is tight, away from zero with
arbitrarily high limiting probability at a sufficiently
small cutoff; differences of mu suppress by exp(-ct+O(sqrt(t))),
and ties in mu with distinct nu suppress by exp(-c sqrt(t)).
All polynomial normalized factors are tight at their own
finite powers, and the finitely many fixed extra digits only
multiply exponentials by bounded positive factors. Inactive
groups are exactly zero. The selected chaos has no zero atom;
the portmanteau/continuous mapping argument for signs therefore
gives a joint limiting sign pair
$$ (U(B,\eta),\ V(B_\rho,\eta' g^e,C)),              \tag{3}$$
for measurable U,V taking values in {-1,+1} almost everywhere.
The input and output limiting functions need not agree:
they can have different active groups or scalings according to
the carry and phase components. We intentionally do not identify
them as the same function.

## 5. Noise contraction forces a monochromatic subsequence

Let m=E U, m'=E V. Independence of both Haar phases and of
the terminal carry from the Gaussian pair gives
$E UV=E[\bar U(B)\bar V(B_\rho)]$, where the bars integrate
out the extra independent variables. The bars are bounded
in [-1,1], so their variances are at most 1-m^2 and 1-m'^2.
The Hermite expansion of the Gaussian noise operator contracts
mean-zero L2 functions by at most rho (degree r>=1 receives
factor rho^r). By Cauchy-Schwarz,
$$ E UV\le mm'+\rho\sqrt{(1-m^2)(1-m'^2)}
       \le\sqrt{m^2+\rho^2(1-m^2)}.                  \tag{4}$$
The final inequality is Cauchy-Schwarz on two-dimensional
vectors. If f is invariant, fixed-affine fair merger forces
the actual disagreement probability to tend to zero, so (3)
gives E UV=1. Since rho=1/3, (4) requires |m|=1. Hence
the input sign is asymptotically a single sign along the
chosen subsequence. If both invariant colors are nonempty,
the retained predecessor-density input supplies both with
uniform positive lower fractions on all large octaves,
contradiction. This proves the stated representation
obstruction, not universal convergence. Without the density
input we only claim the monochromatic subsequence, not
natural density one (length phases may vary).

## 6. Controls and limit of the result

Run python3 collatz/checks/character-growth-carry-check.py.
The exact modular carry DP enumerates the counts of both
bit sums modulo m jointly with terminal carry; small cases
are checked against direct enumeration. For m=2,3,5,7 the
total variation from independent uniform residues and carry
is reported at lengths 16,64,256. All arithmetic in this DP
and its discrepancy numerator is integer; decimals are
display only. Finite root-of-unity edge obstructions and
output boundary phases are tested, plus exact toy score
cancellation and distinct growth dominance controls. These
test the new mechanisms, not the theorem for arbitrary phases
or a Collatz orbit. The Fourier argument is for every
character individually, not a finite modulus extrapolation.
No independent formal check, no attempt to turn a finite
DP result into a proof of Collatz, and no existence theorem
for a classifier of the form (1). General noncommuting
matrix growth, including expanding triangular couplings
not reducible to the stated block form, remains open here.
