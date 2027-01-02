# 177a — Complete Brownian turning-list tie classification and sparse triangular sign obstruction

2027-01-02. Extend [177](177-triangular-switching-growth.md),
which distinguished path maxima by different unique endpoint
slopes. We now prove an exact classification for all finite
real slope lists: collapse equal consecutive values and monotone
runs; different resulting turning lists give Brownian maxima
that are unequal almost surely. This allows a larger sparse,
signed triangular matrix class, with precise restrictions on
cancellations of tied leading chains. No classifier is constructed.

## 1. The path functional and deterministic reduction

For a nonempty finite real list a=(a_1,...,a_r) and continuous
b with b(0)=0 define
$$
 F_a(b)=\max_{0=s_0\le s_1\le\cdots\le s_r=1}
             \sum_{k=1}^r a_k(b(s_k)-b(s_{k-1})).
$$
The maximum exists by compactness; F_a is Lipschitz in uniform
norm. Call red(a) the list obtained by first removing consecutive
duplicates, then keeping the endpoints and the strict interior
turning points (changes in the direction of comparison) of the
remaining list. A constant list reduces to a singleton.
This is an unambiguous description, not a choice of deletion
order.

**Deterministic identity.** F_a(b)=F_red(a)(b) for every b.
Consequently identical reduced lists tie on every path.
Duplicate adjacent slopes can be merged since their increments
telescope and their common cut is arbitrary. If a_k is strictly
between its neighbors, expand the objective in terms of the
cut values. The coefficients of b(s_{k-1}) and b(s_k) are
a_{k-1}-a_k and a_k-a_{k+1}, of the same sign. Conditional on
the other cuts, each term is bounded by its coefficient times
the same maximum (positive sign) or minimum (negative sign)
of b on the allowed surrounding interval. Both bounds can
be attained simultaneously by setting the two cuts equal
to that extremal point. Thus deleting a_k does not change
the optimum. Eliminating each monotone run gives the claimed
turning list. Also F_c<=F_a whenever c is a nonempty
subsequence of a, by assigning omitted slopes zero-duration
intervals.

**Theorem.** For any two fixed lists a,c,
$$
 \Pr[F_a(B)=F_c(B)]=
 \begin{cases}1&\operatorname{red}(a)=\operatorname{red}(c),\\
               0&\text{otherwise},\end{cases}       \tag{1}
$$
where B is standard Brownian motion on [0,1]. In particular
for a finite collection, almost surely different reduced
lists have different maximizing values. The exceptional null
set for (1) may depend on the lists. The deterministic identity
and full-support Brownian path law alone would not suffice
to show absence of ties on positive-measure sets.

## 2. A path property at every local extremum

Standard Brownian reflection and time reversal give both
signs arbitrarily close to time 0, and both signs of
B(1)-B(1-s) as s decreases to 0. Brownian motion is nowhere
monotone on intervals almost surely: on any fixed rational
interval the probability of monotonicity in either direction
is bounded by 2*2^(-N) using N equal independent increments;
then take countably many rational intervals.

We need a stronger property: at every interior local minimum
tau, for every epsilon>0 and every sufficiently small neighborhood
of tau, there exist tau<u<v in that neighborhood with
$$
       0<B(v)-B(\tau)<\epsilon(B(u)-B(\tau)).        \tag{2}
$$
At a local maximum the same assertion holds for -B. The
following proof uses two standard Brownian decomposition
results. See [Aïdékon, Berestycki, Brunet and Shi,
Branching Brownian motion seen from its tip, PTRF 2013,
Facts 7.1 and 7.2](https://www.stats.ox.ac.uk/~berestyc/Articles/BBMfromtip.pdf)
for Denisov's maximum-time meander decomposition and Imhof's
absolute-continuity relation, statements reviewed. See also
[Imhof's original 1984 paper](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/density-factorizations-for-brownian-motion-meander-and-the-threedimensional-bessel-process-and-applications/F9310E6BCC0BFABB3DC295C35E3F29DD).
No new claim about the decomposition itself is made.

First let R(s)=||W(s)|| with W a standard 3-dimensional Brownian
motion starting from zero (BES(3)). For fixed epsilon>0 and
delta>0 let E_delta be the event that some 0<u<v<delta satisfy
0<R(v)<epsilon R(u). These events are measurable using rational
times and continuity with strict inequalities. By Brownian
scaling their probability is independent of delta, and positive
because even at two fixed distinct positive times W has a
nondegenerate joint Gaussian distribution (choose the first
radius in a positive annulus and the second much smaller).
The events decrease as delta decreases; the intersection
over delta=1/k has the same positive probability and belongs
to the germ sigma field of W. Blumenthal's zero-one law makes
that probability one. For clarity the germ law follows
because for any germ event, future increments from each
positive time s are independent of it; letting s decrease
to zero, finite-dimensional continuity makes the entire
Brownian path independent of the event, hence the event is
independent of itself. Taking countably many positive rational
epsilon gives all positive epsilon. Thus (2) relative to
level zero holds arbitrarily near the start of R, with
arbitrarily small relative drawdown. By Imhof's relation
the unit Brownian meander law is absolutely continuous
with respect to this Bessel law on C[0,1], with density
sqrt(pi/2)/R(1). The same almost-sure path property holds
for the meander.

On each fixed rational subinterval of [0,1], its Brownian
minimum and maximum are unique almost surely. An elementary
way to see uniqueness: two distinct maximizing times would
lie in rational closed subintervals with a positive gap and
equal maxima; conditional on the left history through the gap
start and increments after the gap end, the second maximum
contains an independent nondegenerate Gaussian displacement
through the gap, so equality has probability zero. Union over
rational pairs, and use -B for minima. Endpoint attainment
has probability zero by reflection and time reversal. By
Denisov's decomposition, the post-minimum gap path (after time
and height Brownian normalization) on such an interval is a
Brownian meander (apply the maximum decomposition to -B).
Hence the meander drawdown property implies (2) at the
minimum of each such interval; likewise at the maximum for
-B. The countable rational intervals suffice for every
interior local extremum of the Brownian sample since it is
an extremum on some rational interval strictly enclosing it.
In particular each local extremum is strict on some such
interval. This gives one full-measure path event simultaneously
for all local extrema, rather than assuming an arbitrary
random maximizing time is a stopping time.

## 3. Every alternating slope is used

Let a be reduced, with adjacent unequal slopes and alternating
strict comparisons, or a singleton. On the path event of
Section 2, **every** maximizing partition for F_a has all
r intervals of strictly positive duration. For a singleton
this is immediate, so assume r>=2.

If an optimal partition starts with zero-duration coordinates,
let j>1 be its first positive-duration slope. The preceding
a_{j-1} differs from a_j. Insert that slope on [0,s] for
s strictly inside the first positive interval, leaving the
other skipped durations zero. The improvement is
(a_{j-1}-a_j)B(s), which can be strictly positive by immediate
both-sign oscillation. Thus the first interval is positive.
Time reversal proves the last is positive as well.

Now suppose consecutive positive-duration intervals have
indices i<j with j>=i+2. At their common time tau all skipped
intermediate slopes have duration zero. Write alpha=a_i,
gamma=a_j, and observe that these two positive intervals
provide open room on both sides of tau for modifying cuts.

* If alpha=gamma, choose beta=a_{i+1} distinct from alpha.
  Insert beta for a short subinterval [u,v] strictly inside
  the right positive-duration interval, postponing the
  skipped transitions as needed. The objective change is
  (beta-alpha)(B(v)-B(u)), strictly positive for some u<v
  since Brownian is nowhere monotone. Contradiction.
* If alpha<gamma, simultaneously moving all collapsed cuts
  near tau changes the objective by
  (alpha-gamma)(B(s)-B(tau)), so tau is a local minimum.
  If a skipped beta<alpha, insert beta from a time just
  before tau to tau: the gain is
  (alpha-beta)(B(s)-B(tau))>0.
  If a skipped beta>gamma, insert beta from tau to a time
  just after it: the gain is
  (beta-gamma)(B(s)-B(tau))>0.
  Strict local minimality guarantees these choices.
  Otherwise all skipped slopes lie in [alpha,gamma].
  Since the original comparisons alternate and at least
  two consecutive switches were collapsed, the portion
  a_i,...,a_j cannot be strictly increasing. There must
  be a descending pair beta>delta in index order (take
  adjacent entries where it descends), both interior.
  Jump from alpha to beta at tau, beta to delta at u>tau,
  and delta to gamma at v>u; let the other skipped slopes
  have zero duration. The improvement over the collapsed
  jump is exactly
  $$
    (\beta-\delta)(B(u)-B(\tau))
       -(\gamma-\delta)(B(v)-B(\tau)).
  $$
  Here gamma-delta>0. By (2), choose u,v sufficiently near
  tau inside the right positive interval with ratio
  (B(v)-B(tau))/(B(u)-B(tau)) smaller than
  (beta-delta)/(gamma-delta), making the gain strictly
  positive. Contradiction.
* If alpha>gamma, replace both B and all slopes by their
  negatives, which preserves the objective and reduces
  this case to the preceding one.

These exhaust all possible collapsed groups. The
argument is pathwise on the stated probability-one
event; it does not require knowledge of unique optimal
partitions or adaptation of their cut times.

## 4. Tie theorem

Reduce both lists using Section 1. The proof of the
non-atomic difference in 177 used endpoint intervals; the
stronger positivity statement of Section 3 now distinguishes
all different reduced lists. Details: for every rational
interval I of positive length, define the deterministic
Cameron-Martin path h_I(s)=length([0,s] intersect I)/sqrt(|I|).
Write B=R+Z h_I with Z the normalized Brownian increment
on I, independent standard Gaussian relative to the residual.
For fixed R, each path functional of R+z h_I is convex and
Lipschitz in z (supremum over affine functions of z with
bounded slopes). At Lebesgue-almost all z both derivatives
exist. On the equality set the derivative of the difference
is zero almost everywhere: a differentiable zero with
nonzero derivative is isolated among zeros; isolated points
are countable. The conditional Gaussian density transfers
this to an almost-sure statement on ties of the two path
functionals. For any maximizing partition of a, its active
slope step function a(s) gives the affine minorant slope
$|I|^{-1/2}\int_I a(s)ds$. At differentiability this slope
must be exactly the derivative. The same applies to c.
Intersect these probability-one statements over rational I.
At a tie the two active slope step functions of any chosen
optimal partitions must have equal integrals on all rational
intervals, so agree almost everywhere. By Section 3 both are
step functions with each slope occupying positive duration
and consecutive slopes distinct. Equality almost everywhere
therefore implies identical ordered lists. This proves (1).

For example (0,2) and (0,3,1,2) have the same endpoints,
but the latter has a genuine reversal, so they are unequal
almost surely (indeed strictly ordered, since the former is
a subsequence). On the other hand (0,1,2) and (0,1.5,2)
have exactly the same functional by monotone reduction.
Distinguishing merely by different interior values would
have been false.

## 5. A broader triangular representation theorem

Let a pair of real digit matrices be simultaneously conjugate
to upper triangular matrices A_0,A_1 with positive diagonals.
For each off-diagonal index pair require that its nonzero
entries across the two letters all have the same sign, but
allow either sign, either entry zero, or both zero. No
adjacent-edge connectivity or sign-coherent diagonal conjugacy
assumed. Invertibility follows from positive diagonals.
As before absorb the canonical leading 1 into x=u A_1.
Given a row y and fixed column v, expand
$$                         S_y(w)=y A_w v.$$
An increasing chain pi=(i_0<...<i_m), m>=0, is admissible if
each successive off-diagonal edge is permitted (nonzero) by
at least one digit. Its contribution is
$$
     c_{y,\pi} P_\pi(w),\qquad
 c_{y,\pi}= y_{i_0}v_{i_m}\prod_{l=1}^m \sigma_{i_{l-1},i_l},
$$
where sigma is the common nonzero sign of the edge, and
P_pi is the sum of absolute values of all path weights
using precisely those m increasing edges and staying on the
chain's diagonals otherwise. For singleton m=0 the product
of signs is 1. This is an exact finite chain decomposition
for every word: each monotone path lies in exactly one
chain, and within a chain sign cannot depend on the
chosen switch dates. Omit zero coefficients. This formulation
allows missing off-diagonal links, mixed signs across different
edges, and arbitrary endpoint growth means.

Write log A_0[k,k]=mu_k+nu_k, log A_1[k,k]=mu_k-nu_k.
For each admissible chain use M_pi=max mu along the chain,
and its top-mean slope list a_pi=(nu_k along pi with mu=M_pi).
On a fair length-t tail, with normalized piecewise linear
imbalance B_t, the argument of 177 applies chain by chain:
$$
 \frac{\log P_\pi(w)-M_\pi t}{\sqrt t}
             -F_{a_\pi}(B_t)\longrightarrow0
             \quad\text{in probability}.            \tag{3}
$$
To check applicability, the relaxed functional uses only
the chain's coordinates in their given order. Actual switch
dates give its upper bound with O(1) discrepancy in log
weight; at most (t+1)^m candidate date sequences give an
O(log t) error for their log-sum. For the reverse bound,
round optimal cuts to the grid and choose distinct switch
dates in disjoint O(log t) windows containing both letters
as in 177. Only the specified chain edges need be permitted
on some letter. Absolute values of their nonzero weights
are fixed positive numbers; moving cuts by O(log t) dates
changes log weight by O(log t). The fair word property holds
with probability 1-O(t^-2), and makes every chain sum
positive for sufficiently large t. Lower-mean durations then
vanish in the normalized functional by the compactness
argument of 177, retaining a_pi. There are finitely many
chains, so (3) holds jointly. No use of off-diagonal
positivity beyond the absolute chain weights.

Here is a finite, explicit hypothesis on the coalescing
growth classes. For a row y, keep nonzero coefficient chains
with maximal M_pi among all its nonzero coefficient chains.
Group them by identical reduced top-mean list red(a_pi).
Make a directed graph on these groups: draw an edge from
group G to distinct group H if the reduced list of G is
a subsequence of *some unreduced top-mean list* in H.
Then F_G<=F_H deterministically, and by (1), F_G<F_H
almost surely. The graph is acyclic (a finite directed cycle
would force strict impossible inequalities on a full-measure
event). A sink here means no outgoing edge; every discarded
non-sink group has a path to a sink which dominates it
strictly at the Brownian scale. Require that in each sink
group all its nonzero coefficients c_{y,pi} have the
same sign. There is no requirement of sign agreement in
non-sink groups or smaller-M chains. If all groups are sinks,
this is precisely coherence of signs within each leading
growth class. The graph is only a sufficient domination
test; further strict dominance could exist.

Assume this finite hypothesis separately for the four rows
$$                y=x,\quad xA_1,\quad xA_0A_0,
                                     \quad xA_0A_1.   \tag{4}$$
The row lists can differ; even their maximal means or signs
need not be identified with each other. Assume S_x(w)
strictly nonzero for every canonical tail w. Each row in (4)
has some nonzero coefficient chain because otherwise
strictness would fail on every continuation of its prefix.

For a sink group its absolute contribution is a sum of positive
terms with fixed positive multipliers, and its sign is the
common sign of the coefficients. By (3) its normalized log
magnitude has limit functional F_G(B). Smaller means lose on
the linear t scale. Every non-sink group has absolute
contribution bounded above by the sum of its absolute chain
terms and hence loses on sqrt(t) scale to a sink, regardless
of cancellation within it. Distinct sink groups have unequal
Brownian limits almost surely by (1); the winning sink's
sign therefore gives the limiting score sign. More explicitly,
on events where the leading functional gaps are bounded below
by a positive delta, the finite set of competing group
ratios tend to zero in probability; the limiting probability
of any such gap less than delta tends to zero as delta decreases
to zero. This covers arbitrary tiny strict scores without
claiming a uniform margin. Write U_y(B) for this limiting
winning-sink sign. The limit holds jointly for the four rows
and for coupled fair marginal streams.

## 6. From these growth limits to a Collatz obstruction

Retain the fixed-affine fair merger of n and 3n from 157,
[176j](176j-disagreement-clock-excursions.md), the carry block
CLT from [176y](176y-polynomial-digit-chaos.md), the joint
terminal carry independence of [176z](176z-character-weighted-digit-chaos.md),
and ordinary marginal iid Donsker as in 177. For uniform n
on the t-low-bit octave, its t low bits and those of 3n,
read most-significant-first, have normalized paths
converging jointly to B,B_rho with rho=1/3. The terminal
carry C in {0,1,2} is uniform independent of these noises.
Indeed terminal mixing after deleting the last floor(t^(1/4))
carry dates is the argument of 176z; deletion changes
normalized finite block sums by at most O(t^-1/4).
Marginal path tightness with the joint block limit proves
the joint continuous-path assertion, including C.

The actual 3n canonical leading part after its leading 1
is 1,00,01 according as C_t=0,1,2 (176z).
Therefore (4) handles exactly the three possible extra
prefixes, without a uniform hypothesis on arbitrary additional
prefixes. The actual sign pair converges to
(U_x(B), V_C(B_rho)) with V_C the corresponding U_y.
Gaussian Hermite contraction and independence of C give,
with m=E U_x and m'=E V_C,
$$
 E[U_x(B)V_C(B_\rho)]\le mm'+\rho\sqrt{(1-m^2)(1-m'^2)}
                  \le\sqrt{m^2+\rho^2(1-m^2)}.
$$
This follows by averaging V over C first (its variance is
at most 1-m'^2), then applying the degree>=1 noise norm
bound to the two mean-zero functions. For an invariant
strict sign, the fixed-affine merger makes limiting
disagreement zero, so |m|=1. Thus one fixed color has
proportion tending to one on every sufficiently large
dyadic octave, hence natural density one, including partial
octaves by geometric summation. Retain Mazur's
[predecessors_positive_lower_density](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html)
(exact published statement reread): a nonempty other color
contains a positive target not divisible by 3 after halving
to odd and an odd shortcut, and all its ordinary predecessors
have its color; positive lower density contradicts density
zero. Therefore under the stated finite representation
hypothesis, f is constant.

## 7. Reproduction, scope, and remaining cases

Run python3 collatz/checks/turning-list-check.py. Controls
compare integer partition optimization before and after
turning-list reduction, various exact subsequence domination
inequalities, and signatures of distinct reduced lists
on finite integer paths. Literal signed triangular matrix
products are compared to the exact chain decomposition,
including sparse and negative switches. A same-endpoint,
genuine-reversal example tests the finite group analysis for
all four prefix rows. The discrete tests are checks of the
algebra, not proof of the continuous Brownian statement.

Read 176y-z and 177; verify relevant Denisov/Imhof statement
and retained density proposition, no independent rebuild or
Lean check. The new theorem classifies ties of the leading
path-max functional, **not** the actual prefactors in a tied
growth class. Mixed signs in a potentially winning group,
letter-dependent edge signs, diagonal phases/zeros, and
arbitrary nontriangular pairs remain unresolved. Exact
cancellations could reveal a different lower scale; no
claim that such cases obey the stated hypothesis. A classifier
for reach-one is not provided and classical Collatz remains open.
