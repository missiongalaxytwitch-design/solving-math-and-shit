# Fixed-degree polynomial digit scores: carry covariance and Gaussian chaos

2027-01-02. A different argument extends [176x](176x-degree-three-scattered-signs.md)
from linear counts through length three to arbitrary fixed finite
degree, including polynomial functions of any finite collection of
scattered word counts. No separated-scale component pair-law
asymptotic is required. The representation restriction remains;
we do not construct a classifier.

## 1. Statement and dependencies

Let n have canonical binary word 1w with t tail digits. Write
epsilon_i=+1 for 0 and -1 for 1, in most-significant-first order
in w. Consider any fixed score family of the form
\[
 S_t(\epsilon)=\sum_{r=0}^k\ \sum_{1\le i_1<\cdots<i_r\le t}
 P_r(t,i_1,\ldots,i_r)\epsilon_{i_1}\cdots\epsilon_{i_r}.   \tag{1}
\]
Here k is fixed, every P_r is a fixed real polynomial in its
indicated variables, and r=0 is a polynomial in t alone. No
uniform nonzero margin is assumed. Suppose the score is strictly
nonzero on every canonical word and its sign f is invariant
under classical Collatz.

**Theorem.** One of the two colors of f has natural density one.
With the positive-lower-density predecessor theorem, f is constant.

In particular (1) includes:

* A linear combination of scattered counts N_p of arbitrary fixed
  maximum pattern length, with real coefficients.
* Any fixed polynomial in finitely many scattered word counts,
  since products of two scattered counts can be linearized by
  grouping pairs of embeddings by their ordered union. For each
  pair of patterns, use every compatible overlapping placement in
  a union word of length at most the sum of their lengths; summing
  its count with multiplicity gives the product. Iteration gives
  a finite linear combination. The initial canonical 1 can be
  absorbed using \(N_p(1w)=N_p(w)+1_{p\text{ begins }1}N_{p[1:]}(w)\)
  for nonempty p.
* Matrix signs with digit matrices \(A_i=\lambda_i(I+N_i)\)
  for nonzero real lambda_i and all sufficiently long mixed
  products of N_i zero. Expansion of the product gives scattered
  counts. Negative lambda_0 would alternate the sign along
  trailing zero powers despite the polynomial score having an
  eventual nonzero sign on each prefix; negative lambda_1 would
  similarly alternate along appended (01)^m on odd prefixes.
  Hence both must be positive if the label is invariant. In
  particular, a pair simultaneously conjugate to real upper unitriangular
  matrices, in any fixed dimension, is excluded for nonconstant
  invariant labels. No assertion that arbitrary nilpotent groups
  in arbitrary representations are in this class.

Inputs used in addition to elementary algebra:

1. Fixed-affine fair counted merger, [157](157-mixtures.md) and
   [176j §1](176j-disagreement-clock-excursions.md), reread here.
   The forms n and 3n absorb together almost surely when exposing
   fair low bits in the same variable. For any fixed finite bit
   cutoff the corresponding exact congruence certificates hold
   for actual positive integers. Thus on uniform n in
   [2^t,2^(t+1)), the probability f(n) differs from f(3n)
   tends to zero. This needs only the fixed-pair absorption result,
   not an asymptotic for actual distinct component labels.
2. Standard bounded-increment martingale CLT, e.g. Hall and Heyde,
   [Martingale Limit Theory and Its Application](https://www.stat.yale.edu/~mjk56/MartingaleLimitTheoryAndItsApplication.pdf),
   Chapter 3, the conditional-variance/Lindeberg CLT (reviewed
   relevant statements), and finite-state Markov ergodic theorem.
   We verify the covariance and boundedness hypotheses below.
3. Elementary Gaussian Hermite orthogonal expansion and its noise
   operator, also reviewed in
   [Boolean function analysis, section 17.3](https://cs.mcgill.ca/~hatami/Boolean_function_analysis.pdf).
   Details of the needed maximal-correlation and no-atom arguments
   are given below.
4. The density-one to constant step retains Mazur's
   [predecessors_positive_lower_density](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html),
   rechecked exact published proposition this increment. Each
   positive target prime to 3 has ordinary predecessors of
   positive lower natural density. A nonempty invariant color
   contains such a target by halving to odd and then taking the
   odd shortcut; all its ordinary predecessors share its color.
   We do not independently rebuild Lean or its import closure.
   The density-one result uses items 1--3 only.

## 2. Polynomial kernels from scattered counts

To see directly that scattered counts satisfy (1), write the
indicator for a digit p_j as (1+s_j epsilon_i)/2 with
s_j=+1 for p_j=0, -1 for p_j=1. Expand over the positions in
the pattern where epsilon is selected. If r positions are
selected, the coefficient of epsilon_(i_1)...epsilon_(i_r)
is a linear combination of
\[
 2^{-|p|}\Big(\prod_{\rm selected}s_j\Big)
                    \prod_{v=0}^r {g_v\choose a_v},
\]
where g=(i_1-1,i_2-i_1-1,...,t-i_r) are the gaps in the
input word, and a_v counts unselected pattern positions
in the corresponding gaps. Each binomial is a polynomial
in its gap (and gives zero when there are too few positions).
This yields fixed polynomials P_r, including cancellations.
The initial 1 and products of counts were handled in Section 1.

Conversely no particular scattered-pattern origin of P_r is
needed in what follows, just the polynomial hypothesis (1).

## 3. The canonical scaling and its limit

Discard identically zero P_r. Let d_r be the total polynomial
degree of each remaining P_r, and put
\[
                          \lambda=\max_r(d_r+r/2).
\]
There is at least one remaining coefficient because the score
is strict; this definition accounts for cancellations of high
degree terms rather than just using an upper degree bound.

For fixed r, write K_r(x_1,...,x_r) for the degree-d_r
homogeneous part of P_r evaluated at (1,x_1,...,x_r).
It is a nonzero polynomial on the open ordered simplex
0<x_1<...<x_r<1. Indeed if it were identically zero there,
homogeneity and the polynomial identity principle would make
that homogeneous part zero everywhere. Uniformly on the
closed simplex,
\[
 t^{-d_r}P_r(t,i_1,\ldots,i_r)
               =K_r(i_1/t,\ldots,i_r/t)+O(t^{-1}).
\]
For r=0, K_0 is a nonzero constant.

For marginally independent fair signs, products over different
index subsets are orthogonal in L2, with squared norm one.
The squared norm of the r-th term in (1) is O(t^(2d_r+r)).
Consequently after dividing by t^lambda all terms with
d_r+r/2<lambda vanish in L2, and the surviving ones can have
their coefficients replaced by the K_r kernels with L2
error tending to zero.

We shall prove that for the particular pair of fair digit
streams below, the normalized surviving kernels converge
jointly in law to ordered multiple Gaussian integrals:
\[
     F(B)=\sum_{r:\ d_r+r/2=\lambda} I_r(K_r;B),       \tag{2}
\]
where \(I_0(K_0;B)=K_0\) and for r>=1 I_r is the iterated
Wiener integral over the strictly ordered simplex against
one standard Brownian noise. Input and output are evaluated
with the very same functional (2). Orthogonality of chaos
orders and the nonzero K_r imply that F is not the zero
random variable, even if several r contribute.

## 4. Multiplication by an odd integer: exact carry covariance

For any fixed odd multiplier q>=3, take n uniform in the
octave [2^t,2^(t+1)), so its t low bits are independent fair
bits. Let x_i and y_i denote those bits of n and qn, read
from least significant upwards, modulo 2^t. The output is
also uniform modulo 2^t, since q is odd. Both streams are
therefore marginally iid fair bits, though coupled.

With carry c_0=0, the arithmetic recurrence is
\[
 y_i=(q x_i+c_{i-1})\bmod2,\qquad
 c_i=\lfloor(q x_i+c_{i-1})/2\rfloor.
\]
The carry states are 0,...,q-1, and if epsilon=1-2x,
eta=1-2y then conditionally on the past,
\[
 \mathbb E(\epsilon_i,\eta_i)=0,\quad
 \mathbb E(\epsilon_i^2)=\mathbb E(\eta_i^2)=1,\quad
 \mathbb E(\epsilon_i\eta_i)=(-1)^{c_{i-1}}.
\]
In these displays expectations are conditional on the preceding
low bits. Each possible next carry d has exactly two incoming
labeled edges: q x+c is either 2d or 2d+1 and the pair (x,c)
representing each is unique. Thus the finite Markov chain
has uniform stationary distribution. Repeated zero bits drive
any state to 0. From 0, sufficiently many bits reach every
state (after i bits the carry is floor(q r/2^i), with r their
integer value). The chain is irreducible and has a self-loop
at zero, hence its time averages converge to uniform.
Its limiting conditional covariance is
\[
                \Sigma=\begin{pmatrix}1&1/q\\1/q&1\end{pmatrix},
\]
since among 0,...,q-1 there is one more even than odd carry.

For every fixed partition of [0,1] into finite intervals,
joint normalized sums of epsilon,eta on their corresponding
blocks converge to independent block pairs of Gaussian
increments with covariance equal to block length times Sigma.
Indeed by Cramer--Wold any linear combination of the block
sums is a triangular array of bounded martingale increments
of size O(t^(-1/2)); the conditional Lindeberg criterion holds
and the conditional variance sum tends to the stated deterministic
variance by the carry occupation law on each macroscopic block.
The martingale CLT gives the claimed joint Gaussian limit,
including independence of disjoint blocks by zero covariance.
No assertion of independence of the input and output bits is
made. Reversing the order of the blocks for most-significant-first
kernels merely reverses deterministic block labels, giving the
same correlated Gaussian increment law in that order.

## 5. Ordered chaos convergence using only block sums

Fix a surviving r and approximate its continuous polynomial
kernel on the simplex by a function constant on rectangular
products of cells of a fine fixed uniform partition, vanishing
when two coordinates lie in the same cell. The excluded region
has Lebesgue volume O_r(mesh width); boundedness and uniform
continuity of K_r imply the L2 error tends to zero as the
partition is refined. The associated discrete normalized sums
have the same L2 error bound in the limit: orthogonality over
index subsets gives exactly the weighted Riemann sum of squared
kernel errors times t^(-r). This argument applies separately to
both fair marginal streams, hence yields joint approximation
in probability without assuming cross-stream independence.

For distinct cells, the ordered monomial sum with a constant
kernel factors into a product of normalized block sums, one
from each cell. The preceding block CLT and continuous mapping
give the joint Gaussian-polynomial limit for every fixed
partition, simultaneously for all surviving r. Refinement in L2
constructs the multiple integrals I_r and the same approximation
error on the Gaussian side, by orthogonality of products of
independent Gaussian increments. Equivalently one symmetrizes
K_r on the cube when using the usual Wiener chaos formalism.
The resulting nonzero symmetric kernel has positive squared
norm (no cancellation on different ordered sectors).
Standard convergence by successive approximation then yields
\[
 t^{-\lambda}(S_t(\epsilon),S_t(\eta))
       \ \Longrightarrow\ (F(B),F(\rho B+\sqrt{1-\rho^2}B')),
       \qquad \rho=1/q,                                   \tag{3}
\]
with independent standard Brownian noises B,B'. Thus all
orders use the same coupling; no general theorem about iterated
martingale integrals was assumed.

There is a small canonical-length issue: S_t(eta) artificial
prepends a leading 1 to the lower t output bits. The actual
canonical expansion of qn, after its initial 1, has a tail of
length t+h where h ranges over a fixed finite set of nonnegative
integers depending only on q. It consists of h extra bits
followed by those lower t fair output bits. Adding any fixed
number of arbitrary extra bits at the front changes the
normalized score by o(1) in L2 under uniform lower bits.
To check this explicitly, for subsets using no extra bit the
difference in coefficients is
\(P_r(t+h,i_1+h,\ldots,i_r+h)-P_r(t,i_1,\ldots,i_r)\);
the top homogeneous parts cancel (degree <=d_r-1, or zero).
For a subset using some extra bits, fix their signs. The
remaining monomial has r'<r lower-bit factors; its coefficient
is polynomial of degree <=d_r, since substituting the fixed
extra indices and shifting the other indices does not increase
degree. Its L2 scale is O(t^(d_r+r'/2)), smaller than
t^lambda by at least t^1/2. There are only finitely many
extra-bit patterns and subsets for fixed q,k, so the maximum
of the L2 errors also tends to zero. This handles the actual
random choice of extra leading bits/length even when correlated
with the lower bits, by bounding by that finite maximum.
Hence (3) holds for the actual scores of n and qn.

## 6. No atom at zero and the Gaussian disagreement bound

For completeness F as a finite sum of Gaussian chaoses is
nonzero at almost every noise sample, not merely nonzero in L2.
If it is constant, it is a nonzero constant. Otherwise take the
highest nonzero order r. Its symmetric r-linear kernel is
nonzero. By polarization there exists a deterministic unit
L2 direction e such that its pairing with \(e^{\otimes r}\)
is nonzero: vanishing of all diagonal values would force the
symmetric multilinear form zero. Expand the Gaussian noise in
an orthonormal basis with first direction e, whose first
standard normal coordinate Z is independent of the complement.
By the Hermite expansion of a finite chaos (or by first
approximating with finite-dimensional kernels), F is a
polynomial of degree at most r in Z with square-integrable
coefficients measurable in the complementary noise. Its top
coefficient is the nonzero deterministic diagonal pairing,
up to a nonzero normalization. Condition on the complement:
the nonzero polynomial has only finitely many roots and Z
is continuous. Thus P(F=0)=0. This argument is independent of
a uniform score margin and works with cancellations within
any lower chaos order.

Consequently convergence in law in (3) passes to the joint
signs: the discontinuity lines where one argument is zero
have limiting probability zero. Put \(g(B)=\operatorname{sgn}F(B)\)
and \(\mu=\mathbb E g(B)\). For the correlated Gaussian pair,
Hermite expansion (first in finite-dimensional projections,
then L2 approximation) gives
\[
 \mathbb E[g(B)g(\rho B+\sqrt{1-\rho^2}B')]
       \le \mu^2+\rho(1-\mu^2).
\]
Indeed on each Hermite degree r>=1 the noise operator multiplies
by rho^r, which is <=rho, and the sum of squared nonconstant
coefficients is Var(g)=1-mu². This is the usual Gaussian
maximal-correlation bound and uses rho>0, not independence.
Thus the limiting probability of opposite signs of the
two actual scores is at least
\[
                         (1-1/q)(1-\mu^2)/2.                \tag{4}
\]
If f is Collatz invariant, take q=3. By the fixed-affine
fair absorption input in Section 1, the actual disagreement on
uniform dyadic octaves tends to zero. Equation (4) forces
mu²=1. Therefore one sign has limiting probability one on
dyadic octaves, always the same sign since (2) is a single
limit independent of t. Summing geometric octave sizes gives
natural density one (a final partial octave contributes no
more exceptions than the full octave containing it).
The retained fixed-target lower-density input then excludes
a nonempty opposite color, proving full constancy under
the representation assumptions.

## 7. Reproducibility and limitations

Run python3 collatz/checks/polynomial-digit-kernel-check.py
(SymPy for symbolic kernels). 88 carry-transition cells and
17472 exact word-product pairs for odd multipliers 3,5,9,27
verify modular bijection, carry, conditional sign parity and
finite covariance values. 126 exact random scattered-score
expansions through pattern length 5, including explicit
degree cancellations, and 54 symbolic boundary-degree
reductions pass. A nonlinear product of two scattered counts
is linearized by overlapping embeddings and checked on 1023
canonical words. Two noninvariant example score signs give
positive finite disagreements on octaves of exponents
8,12,16; these are illustrations, not estimates of the limiting
lower bound for arbitrary scores. A carry-conditioned integer cross-moment
DP for constant kernels of orders 1,2,3 verifies marginal second moments
against exact binomial values at small lengths and computes normalized
matched-order correlations through length 1024; at that length these are
0.333767361, 0.112555608, 0.038348133, approaching the predicted
1/3, 1/9, 1/27. This is a reproducible small check of the particular
carry-chaos coupling, not a proof of its general limit.

Read 157/176j/176m/176v/176x, reviewed the stated probability
inputs and the current Mazur proposition. This is an
arbitrary fixed degree result with proof of the specific
joint Gaussian limit, not a finite verification argument.
No independent replication or Lean check of the result,
of the fair merger argument or density import closure.
No uniform claim for degree increasing with length or
arbitrary length-dependent coefficients, non-polynomial
digit matrices, or general representations of nilpotent
groups. It excludes a wide classifier class but provides
no existence proof of a correct reach-1 classifier and no
resolution of classical Collatz.
