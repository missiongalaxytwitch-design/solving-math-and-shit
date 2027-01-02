# 177 — Triangular switching products and a Brownian path-maximum obstruction

2027-01-02. Continue [176s](176s-lyapunov-gap-obstruction.md) and
[176z](176z-character-weighted-digit-chaos.md) by treating a
different source of tied Lyapunov exponents: nonnegative upper
triangular blocks in which paths can switch between distinct
diagonal characters. These are not generally direct sums of
scalar-normalized unitriangular blocks. The result is a strict
sign representation obstruction under explicit hypotheses, not
a construction of a classifier.

## 1. Statement

Consider real digit matrices simultaneously conjugate to a
common block diagonal form. In each block the two matrices
A_0,A_1 are upper triangular, nonnegative, with positive
diagonals. Require that, for each pair of adjacent coordinates
k,k+1, at least one of A_0[k,k+1], A_1[k,k+1] be positive.
Other upper entries are arbitrary nonnegative numbers; no
lower bound on a readout score is assumed.

The canonical leading 1 is absorbed into the row x=u A_1 and
the score on the t-digit tail w is S(w)=x A_w v. In each
block with nonzero row and column restrictions let p be the
first nonzero index of x and q the last nonzero index of v.
If p>q or either restriction vanishes the block contributes
zero identically; discard it. For each remaining active block,
write the two logarithmic diagonal values as
$$
 \log A_0[k,k]=\mu_k+\nu_k,\qquad
 \log A_1[k,k]=\mu_k-\nu_k,
$$
and let mu*=max of mu_k on [p,q]. Assume:

1. mu_p=mu_q=mu*. Intermediate coordinates can have arbitrarily
   smaller mu. Among the indices of [p,q] with mu=mu*, the
   two endpoint slopes nu_p and nu_q each occur only once,
   except that when p=q there is just the singleton.
   Interior slopes need not be ordered or distinct.
2. Among the active blocks of maximal mu*, the ordered pairs
   (nu_p,nu_q) are pairwise distinct. They need not be
   disjoint as sets; it suffices that one endpoint differs.

If S is nonzero on all canonical words and its sign f is
Collatz-invariant, then one color has natural density one.
With the fixed-target predecessor lower-density theorem, f
is constant. In the single active block case no merger
comparison is needed for the density-one claim: the sign is
asymptotically the sign of x_p v_q.

Retain the fixed-affine fair merger of n and 3n from 157,
[176j](176j-disagreement-clock-excursions.md); it makes
Pr(f(n) != f(3n)) -> 0 on uniform dyadic octaves. Retain
[176y](176y-polynomial-digit-chaos.md) for the martingale block
CLT with carry covariance rho=1/3, and Gaussian noise
contraction. Also use the standard marginal iid Donsker
theorem, and Brownian reflection principle (e.g.
[Lawler, Chapter 2, Proposition 2.7.2](https://www.math.uchicago.edu/~lawler/finbook.pdf),
reviewed). For the constancy conclusion retain Mazur's
[predecessors_positive_lower_density](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html),
exact proposition reread. The new arguments are the switching
product limit, strict endpoint dominance and a tie exclusion
for different Brownian path functionals. We give the details
rather than assume a general random matrix fluctuation theorem.

## 2. Exact path expansion and triangular switch asymptotics

For a word w of length t and signs epsilon_i=1-2 w_i, let
B_t be the polygonal path with B_t(0)=0 and values
B_t(l/t)=t^(-1/2) sum_(i<=l) epsilon_i. Let G_t=A_w.
For a fixed coordinate interval [i,j], expand G_t[i,j] as a
sum of path weights over nondecreasing index paths starting
at i and ending at j, with a diagonal edge or increasing edge
at each letter. Every path has <=j-i switches, the number
of paths is O_d((t+1)^(d-1)), and all path weights are
nonnegative. For a diagonal stay on k during an interval,
its log weight is the sum of mu_k+nu_k epsilon for those
letters. Every nonzero switching edge has bounded log
weight, since there are finitely many fixed nonzero entries.

Define the relaxed switching functional
$$
 R_t(b)=\max_{0=s_{i-1}\le s_i\le\dots\le s_j=1}
 \sum_{k=i}^j\big[t\mu_k(s_k-s_{k-1})
   +\sqrt t\nu_k(b(s_k)-b(s_{k-1}))\big].            \tag{1}
$$
Zero-length stays allowed. The index interval in R_t is
understood. For polygonal b=B_t the supremum can be achieved
at grid points: on each cell of the ordered simplex with
coordinates confined to individual interpolation intervals,
the objective is linear and its vertices have grid
coordinates (if several coordinates share an interval, they
form an ordered simplex whose vertices use its endpoints).
Equivalently round each coordinate in a common interpolation
cell to its two boundaries with a common random threshold,
preserving order and expected objective.

An actual nonzero path gives a relaxed path with discrepancy
at most a fixed constant in log weight (assign each switching
date to the adjacent prior coordinate; skipped intermediate
coordinates receive zero duration). The polynomial number of
paths gives log G_t[i,j] <= R_t(B_t)+O_d(log(t+1)).
For the reverse bound it suffices to realize a relaxed
maximizing assignment using adjacent switches close to its
chosen grid cut positions. Here is a uniform construction.
Let m=j-i. For m>0 pick L=ceil(3 log_2(t+1)); for large t,
mL<t. Call a word good if each of its length-L contiguous
windows contains both bits. On a fair iid word
Pr(not good)<=2t 2^(-L)=O(t^-2). If desired switch positions
are p_1<=...<=p_m in [0,t], choose disjoint windows with starts
$$ r_l=\lfloor p_l(t-mL)/t\rfloor+(l-1)L,$$
using dates r_l+1,...,r_l+L. They are inside the word,
ordered and disjoint; each is within O_d(L) dates of p_l.
Within each select a letter permitting the relevant adjacent
edge. Stay at the assigned diagonal coordinate between
chosen switches. Moving finitely many cuts by O_d(L)
changes the objective by O_d(L) (the per-letter diagonal
logs are bounded), and replacing the m diagonal edges by
the positive switch edges costs only O_d(1). Thus this
particular positive path has log weight >= R_t(B_t)-O_d(L).
For m=0 the identity is exact. Uniformly over all good words
and the finitely many entries,
$$
          \log G_t[i,j]=R_t(B_t)+O(\log(t+1)).       \tag{2}
$$
In the case every adjacent edge is positive for both digits,
one may instead take L=1 and no good-word restriction.
The upper bound on path count is still needed. Constants may
depend on matrices, dimension, but not word length.

For [i,j], put M=max mu_k there, and retain the slope list
a=(nu_k: i<=k<=j, mu_k=M), in original order. For a list
a of length r>=1 define
$$
 F_a(b)=\max_{0=s_0\le s_1\le\dots\le s_r=1}
            \sum_{k=1}^r a_k(b(s_k)-b(s_{k-1})).     \tag{3}
$$
It is a continuous, indeed Lipschitz, functional in uniform
norm, with optimal partitions by compactness. As t -> infinity,
$$
 (R_t(b)-Mt)/\sqrt t \longrightarrow F_a(b)          \tag{4}
$$
uniformly over compact sets of continuous b. To prove this,
the normalized maximand is the slope sum minus
sqrt(t) sum_k (M-mu_k)(s_k-s_{k-1}). A lower bound is
F_a(b), obtained by zero durations at smaller means. Along
any sequence b_t -> b uniformly, upper-maximizing partitions
have a convergent subsequence. The slope sums stay bounded
and the objective is bounded below, so each lower-mean
duration tends to zero. The limit partition gives slope sum
at most F_a(b) and the subtracted penalty was nonnegative.
The lower bound converges to F_a(b). This sequential
argument also proves uniformity on compact sets by
contradiction. No claim is made about the second-order
prefactors of skipped coordinates.

Combining (2)-(4), if B_t is tight in C[0,1] then jointly for
all these entries
$$
 \frac{\log G_t[i,j]-Mt}{\sqrt t}-F_a(B_t)
                   \longrightarrow 0\quad\text{in probability}. \tag{5}
$$
Define the left side arbitrarily on bad words, which have
vanishing probability. Formula (5) explicitly accommodates
intermediate lower-mean coordinates, including switches
through them at zero limiting duration.

## 3. Endpoint dominance and non-atomic differences

A standard Brownian path B almost surely takes both positive
and negative values arbitrarily close to 0. Indeed the
reflection principle gives zero probability that its running
maximum on any fixed positive interval is <=0, and the
same holds for -B. Take countably many intervals with
length tending to zero. By time reversal the increments
B(1)-B(1-s) also take both signs arbitrarily near s=0.
Work on this single full-measure event.

If a list begins with a slope a_1 distinct from every
later slope, then F_a(B)>F_{(a_2,...,a_r)}(B) for r>=2.
Take an optimal partition for the shorter list; its first
positive-duration interval has some slope c != a_1. For
a sufficiently small positive time s in that interval,
choose B(s) such that (a_1-c)B(s)>0. Insert the first
slope on [0,s], leave skipped intermediate intervals zero,
and otherwise preserve the former partition. The objective
strictly increases. Similarly, if a_r occurs nowhere
earlier, the optimum strictly improves upon adding it at
the end, by using an increment B(1)-B(1-s) of the correct
sign. In particular, every optimal partition then puts
positive time on each of these unique endpoints. Also a
list with both endpoints unique strictly dominates any
nonempty contiguous sublist omitting at least one endpoint:
one inserts that missing endpoint using the same argument
and leaves any other omitted slopes at zero duration.
A singleton has slope constant over the whole unit interval.

We need more than strict dominance of nested lists:
two nonnested lists of equal maximal mean may compete.
**Lemma.** If each of two lists has unique endpoints in
the above sense (singletons allowed), and their ordered
endpoint pairs differ, then
$$                   \Pr(F_a(B)=F_c(B))=0.          \tag{6}$$
Proof: For each rational interval I=[l,r] of positive length,
put h_I(s)=length([0,s] intersect I)/sqrt(|I|).
Decompose the Brownian path as R+Z h_I with
Z=(B(r)-B(l))/sqrt(|I|), an independent standard normal
coordinate relative to the Gaussian residual R. For fixed
R the two functions of z, F_a(R+z h_I) and F_c(R+z h_I),
are convex Lipschitz, being suprema of affine functions with
bounded slopes. They are differentiable Lebesgue-almost
everywhere. On their equality set the difference of the
derivatives is zero almost everywhere: at any differentiable
point with nonzero difference derivative, a zero is isolated
among zeros in its vicinity, and isolated points form a
countable subset of the real line. Hence conditioning on
R and using the continuous density of Z, almost surely
at any tie both derivatives exist and are equal.

For a maximizing partition at B, let a(s) denote the resulting
piecewise constant active slope on (0,1). The derivative
of F_a along h_I, whenever it exists, must equal
$|I|^{-1/2}\int_I a(s)\,ds$ for **every** maximizing partition:
each such partition gives an affine minorant touching the
supremum, whose slope lies between its two one-sided
derivatives. The same statement holds for c. Intersect over
the countable rational intervals. On the tie event, outside
a null set, choose any maximizing partitions of the two
lists. Their active-slope functions have equal integrals on
every rational interval and hence are equal almost everywhere
(the indefinite integrals are continuous, or use uniqueness
of interval integrals). But by the preceding strict endpoint
argument each begins and ends with a positive-duration
interval at its specified endpoint slope. Distinct ordered
endpoint pairs make equality impossible on one of these
intervals. This proves (6). The proof does not assume unique
maximizing partitions, independent Brownian paths for
different lists, or a density for each path functional.

## 4. Dominant signed entry of each block

For an active block take the full span [p,q]. Its entry
G_t[p,q] has exponent M=mu* and limiting functional
F_a with a the maximal-mean slope list of the span.
Every other entry with nonzero readout coefficient x_i v_j
is a subinterval [i,j] contained in [p,q]. If its maximal
mean is smaller than M it loses by order t in log magnitude.
If its mean equals M its retained list is a contiguous
sublist of a. A proper subinterval omits p or q, each
of which has maximal mean by hypothesis, so the retained
list omits at least one endpoint. The Brownian strict
endpoint result gives a strictly smaller limiting
functional almost surely. By (5) and joint weak convergence
of B_t to B, each competing entry divided by G_t[p,q]
tends to zero in probability (for any delta>0, bound the
probability that the limiting log-scale gap is below a small
positive cutoff, and then suppress exponentially in sqrt(t)).
Zero or forbidden entries contribute nothing. Consequently
$$ x G_t v / G_t[p,q] \longrightarrow x_p v_q\ne0
                                       \text{ in probability}.  \tag{7}$$
This holds simultaneously for the finite list of blocks and
all readout rows from any fixed finite set with the same
first nonzero indices. If p=q, there are no smaller competing
intervals.

Across blocks retain maximal M; the others lose by order t.
Distinct endpoint pairs give almost surely different values
of the limiting F_a(B) by (6). Each maximal-mean block has
a fixed sign sigma=sign(x_p v_q) and a magnitude with the
log-scale of G_t[p,q] by (7) (its limiting nonzero multiplier
affects logs by O_P(1)). It follows that the input sign
converges in distribution to U(B), the sign of the block
with the largest F_a(B) among maximal-mean blocks. This
limit holds jointly with other coupled paths. No assertion
for the event of exact finite ties is needed; the gap
argument bounds its limiting probability by zero.

## 5. Use multiplication by 3, not independent digits

For n uniform in [2^t,2^(t+1)), denote the polygonal paths
of signs of its t low bits and those of 3n read
most-significant-first by B_t and C_t. Both streams are
marginally fair iid (odd multiplier permutes residues).
Their marginal functional limit laws are tight by Donsker.
Joint tightness follows by taking products of compact sets,
and the block-sum martingale CLT of 176y identifies every
finite-dimensional joint limit with (B,B_rho), where
B_rho=rho B+sqrt(1-rho^2) Btilde, rho=1/3, and Btilde is
an independent standard Brownian motion. Thus the joint
continuous-path limit follows from tightness and the
finite-dimensional identification; no claim of independence
of the two digit streams or of their maxima. The good-word
property of Section 2 holds for both with probability
tending to one by a union bound.

The canonical expansion of 3n has its leading 1 followed
by one of 1,00,01 (depending on the terminal carry 0,1,2
as in 176z), followed by the t lower digits. Absorb this
extra prefix into the row x of each block. Under right
multiplication by any such triangular matrix the first
nonzero index p of a nonzero row remains unchanged and its
coefficient is multiplied by a positive diagonal, even
when other coordinates cancel. Inactive blocks stay inactive;
q does not change. Thus the hypotheses, chosen winning
functional and block sign sigma do not change with the prefix.
There are only three rows to consider for each block; take
the finite union of the probability error estimates from
(7) even though the prefix depends on the lower bits.
Joint convergence now gives the actual sign pair
$$                    (U(B),U(B_\rho)).             \tag{8}$$
This step avoids treating the output as if its canonical
length were t+1.

Let m=E U(B). As in 176y, Hermite noise expansion for the
correlated Brownian noises bounds
E U(B) U(B_rho) <= m^2+rho(1-m^2). Hence (8) gives limiting
disagreement at least (1-rho)(1-m^2)/2. The fixed-affine
fair merger forces zero disagreement in the limit for
Collatz-invariant f. Therefore m^2=1 and one fixed sign
has proportion tending to one on all dyadic octaves, and
hence natural density one by geometric summation (including
a final partial octave bounded by its containing full octave).
In a single active block this same conclusion follows
already from (7) and needs no merger.

Finally a nonempty opposite color contains a positive target
prime to 3: strip powers of 2, then apply the odd shortcut.
All ordinary Collatz predecessors of that target have the
same color. Mazur's cited fixed-target theorem gives that
color positive lower natural density, a contradiction.
Thus the sign must be constant on positive integers with
the stated representation and retained inputs.

## 6. Reproduction and limitations

Run python3 collatz/checks/triangular-switching-check.py. Literal
positive integer matrix products and max-plus path DPs are
compared, using powers-of-two entries for exact weights;
relaxed partition DP checks and path-count bounds are exact.
Test optional edges present only on one allowed letter,
lower-mean intermediate coordinates, and the closed form
for a nondecreasing slope list with a common mean (all cuts
can be taken at the same running minimum). Two competing
blocks with endpoint pairs (-3,3),(-2,4) have distinct
limit functionals whose difference is -B(1), and opposite
chosen readout signs; a noninvariant toy is checked on
finite octaves. These controls do not prove any Brownian
limit or the actual classifier hypothesis.

The result excludes a family of switching upper triangular
matrices not covered by a single polynomial digit score.
It does not cover signed off-diagonal cancellations, arbitrary
triangular flags with endpoints of smaller means, repeated
maximal-mean endpoint slopes, or competing blocks with the
same endpoint pair. Such ties can be exact: the functional
of a monotone increasing slope list depends only on its first
and last slopes, so merely distinct interior slopes do not
ensure (6). No assumption of a uniform gap or a lower bound
on strict scores. No independent mathematical or Lean check
of this note or cold rebuild of the imported density or
fair-merger results. No universal Collatz proof or counterexample.
