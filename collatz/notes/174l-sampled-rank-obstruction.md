# Note 174l — Rank obstructions survive irregular odd-state sampling

**2027-01-01 (Toronto).** Working proofs. The problem is still
classical Collatz on every positive integer, not a conjecture about
a specially selected observation schedule.

## 1. Results and relation to earlier work

Write
$$
 x_{i+1}=A(x_i)=(3x_i+1)/2^{e_i},\quad
 e_i=v_2(3x_i+1),\quad H_n=\sum_{i<n}e_i,
 \qquad x_0=x>0\text{ odd}.
$$
Choose any strictly increasing integer times
$0=t_0<t_1<t_2<\cdots$ in **odd-accelerated time**, and put
$y_i=x_{t_i}$. The schedule can be chosen using the actual orbit.
Write $k_N$ for the central rational Hankel rank of the $N+1$
samples $y_0,\ldots,y_N$. Put
$$
 \alpha=\log_2 3,\qquad f(u)=u\ln u-(u-1)\ln(u-1).
$$

**A. Bounded gaps.** Suppose all sample gaps belong to a finite
nonempty set $\mathcal B\subset\mathbb Z_{>0}$, and put
$\lambda=\limsup_{N\to\infty}t_N/N$. Define
$$
 F_{\mathcal B}(z)=\sum_{b\in\mathcal B}(z/(1-z))^b,\quad
 \Gamma_{\mathcal B}(u)=
     \inf_{0<z<1}[\ln F_{\mathcal B}(z)-u\ln z].
$$
If the underlying orbit has no repeat, then
$$
 \liminf_{N\to\infty}\frac{k_N}{\ln N}
        \ge\frac1{\Gamma_{\mathcal B}(\alpha\lambda)}.
 \tag{1}
$$
For fixed stride $\ell$, i.e. $\mathcal B=\{\ell\}$, this is
$1/(\ell f(\alpha))$. For $\ell=1$ it recovers
[Note 174k](174k-odd-rank-growth.md).

**B. Positive lower sampling density.** Allow arbitrarily large
individual gaps, but assume $\lambda=\limsup t_N/N<\infty$.
For a nonperiodic orbit,
$$
 \liminf_{N\to\infty}\frac{k_N}{\ln\ln N}
 \ge\frac1{ f(\alpha\lambda)+(\alpha\lambda-1)\ln2}.
 \tag{2}
$$
Thus even uneven observations with bounded average gaps cannot
have bounded rank.

**C. Positive upper sampling density only.** If
$\liminf t_N/N<\infty$ and the underlying orbit has no repeat,
then $k_N\to\infty$. More precisely, for each fixed $d$ and
finite $\lambda'$, only finitely many $N$ satisfy simultaneously
$k_N\le d$ and $t_N\le\lambda'N$. Neither a bound on the
gaps nor a lower sampling density is needed for this qualitative
conclusion. Consequently no rational constant-coefficient
recurrence, even eventual, can generate a positive-upper-density
sample sequence of a nonperiodic orbit.

These are restrictions on a hypothetical counterexample, not
proofs that the necessary large ranks are unattainable.

### Sources checked

* Yakun Wang, [*Finite Hankel Rank, Orbit Peaks, and Explicit Return Bounds for the Collatz Map*](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/hankel-rank/paper/main.tex),
  December 30, 2026, theorem on sampled states and its distinct-state
  corollary: for a positive integer $x$, sample schedule in
  **shortcut time** with each gap at least $b$ steps and at most
  $b$ odd inputs, the maximum state through the last observation
  is bounded by $(x+1)^3 2^{20br}$ where $r$ is sample rank.
  In particular fixed odd stride $\ell$ already yields a
  logarithmic lower bound $1/(19\ell\ln 2)$ in natural-log units
  from his sample-height bound. Statement (1) strengthens that
  constant for fixed stride, and applies to variable odd strides
  with bounded maximum without requiring the shortcut clock's
  lower bound. Statements (2) and C use no uniform bound on the
  gap sizes. We use the finite Hankel extension and the affine
  many-copy idea from Wang and Notes 174j–k.
* Lyapunov Weaver, [*Holonomic rigidity and finite recurrence bounds for Collatz trajectories*, v1](https://rstation.ai/problems/collatz/papers/106),
  November 5, 2026, Theorem 1: infinite P-recursive ordinary or
  fixed-odd-stride state sequences imply eventual periodicity.
  The finite bounds there impose root conditions. Our new
  conclusions concern finite Hankel ranks, including irregular
  schedules; C uses an elementary counting argument rather than
  Skolem–Mahler–Lech. It makes no irregular P-recursive claim.
* Checked the December 28 primary manuscript, Yakun Wang,
  [*Algebraic Independence at the Last Crossings of Collatz Trajectories*, v1](https://hexagonmath.org/pdf/2612.10223v1),
  abstract and initial definitions: its finite window last-height-crossing
  observations and limiting algebraic-independence tests are not
  the same as positive-density sampled-state Hankel ranks. The
  abstract reports Lean verification with the rational Subspace
  Theorem and Newton–Puiseux as explicit inputs where needed.
  We neither use those inputs nor claim to have replayed them.

## 2. The branch alphabet and finite rank extension

The $i$-th sample transition executes the nonempty positive
valuation word
$$
 w_i=(e_{t_i},\ldots,e_{t_{i+1}-1}),\qquad
 b_i=|w_i|=t_{i+1}-t_i,\qquad D_i=\sum_{e\in w_i} e.
$$
The corresponding formal affine map on positive rational inputs is
$$
 F_{w_i}(v)=(3^{b_i}v+C_i)/2^{D_i}.
$$
Here $C_i$ is a positive integer determined by the word, and
$D_i\ge b_i\ge1$. For example composition of single-step
maps $(3v+1)/2^e$ proves the affine formula directly.
The total sample branch costs sum to $H_{t_N}$.
No parity or integrality claim about a word evaluated at arbitrary
formal inputs is needed.

Suppose $1\le k_N\le d$, $N\ge2d$. From the Hankel extension
argument in Notes 174j–k, the sample word has a rational recurrence
continuation $Y$ of minimal monic degree $1\le l\le d$, agreeing
with the integer samples through
$$
 J=N-d+l.
 \tag{3}
$$
In what follows all recurrence identities at observed positions
are used only within this agreement interval. In particular the
continuation need not be a Collatz orbit after $J$.

## 3. A finite many-copy lemma for variable words

Let $h=d-1$. Suppose $q\ge2$ distinct sample starts
$s_1,\ldots,s_q\le M$ have distinct initial values $y_{s_j}$
and begin with the same ordered tuple of $h$ sample branch
words. Assume $M+h\le N-d+1$, $M\le N-d$, and put
$R=N-d+1-M$.

Common initial words give
$$
 Y_{s_j+r}=\eta_r y_{s_j}+\theta_r\quad(0\le r<l),
 \qquad \eta_0=1,\quad\theta_0=0.
$$
Extend $\eta,\theta$ by the same monic order-$l$ recurrence
as $Y$, so this identity holds at all indices. Only the part
$0\le r\le R$ is needed.

Suppose that for every $0\le r<R$, the actual words
$w_{s_j+r}$ cannot be all distinct. Then the $q$ observed
sample tails have a common sequence of formal affine maps over
these $R$ transitions. Induct on $r$: $\eta_r\ne0$ makes
the inputs distinct. Two actual transition words are identical,
say $w$. Thus the two affine functions of the original start
value $v$,
$$
 \eta_{r+1}v+\theta_{r+1},\qquad F_w(\eta_r v+\theta_r),
$$
coincide at two distinct values and therefore everywhere.
Consequently the common **formal** map gives the observed output
at every selected start, and
$\eta_{r+1}=3^{|w|}\eta_r/2^{D(w)}\ne0$. We do **not** need
to assert that the other observed words (or their lengths) equal
$w$. This distinction is useful for irregular schedules.

For every pair of these starting values the difference after
$R$ sampled transitions is
$$
 y_{s_i+R}-y_{s_j+R}
   =3^p\,2^{-D}(y_{s_i}-y_{s_j}),\qquad D\ge p\ge R,
$$
where $p,D$ sum the lengths and costs of the common formal
words. Both sides are genuine difference identities because
$s_j+R\le N-d+1\le J$. Integrality implies
$2^R\mid y_{s_i}-y_{s_j}$. In particular distinct starting
values are impossible if
$$
 2^R>(x+1)(3/2)^{t_M},
 \tag{4}
$$
by $x_n+1\le(x+1)(3/2)^n$. Alternatively, it suffices that
any one fixed pair has nonzero difference with $2$-adic
valuation less than $R$; this version will prove C.

### Two ways to guarantee a duplicate at every step

**Integrated cost cap (no gap bound).** There are exactly
$2^{D-1}$ nonempty positive valuation words of total cost $D$,
by compositions of $D$. Thus the minimum total cost $S(q)$
of $q$ distinct words is
$$
 S(q)=\sum_{j=1}^q\lceil\log_2(j+1)\rceil
       \ge q(\log_2 q-2). \tag{5}
$$
The inequality follows from the integral lower bound for
$\ln(q!)$, and is deliberately loose. At any aligned time $r$,
the sample indices $s_j+r$ are distinct; their actual block
intervals are disjoint. If all $q$ words were distinct their
total cost would be at least $S(q)$, but their actual total
is at most $H_{t_N}$. Hence whenever
$S(q)>H_{t_N}$, all-distinct splitting is impossible.

**Coefficient cap for bounded gaps.** Let
$b=\max\mathcal B$. As in Note 174k, let
$P=\sum_{j=0}^l c_j Z^j$ be a primitive integral representative
of the recurrence, and $a=\min\{j:c_j\ne0\}<l$.
The leading $l$-square Hankel matrix of the continuation is
nonsingular: a combination of its first $l$ shifts vanishing
on $l$ initial entries vanishes everywhere by the recurrence.
The signed maximal minors of its first $l$ rows and $l+1$
columns therefore give the coefficient vector up to scalar.
The sample growth inequality
$y_i+1\le(x+1)(3/2)^{bi}$ bounds those minors by
$$
 C_{d,b}=d!(x+1)^d(3/2)^{bd^2}.
$$
The indices of the minors are at most $2l-1\le J$.
The recurrence core
$\sum_{r=0}^{l-a}c_{a+r}Y_{i+r}=0$ holds for $i\ge a$.
For $a\le i\le N-d+a$, it uses actual samples, and
$$
 y_{i+r}\le2 y_{i+1}(3/2)^{b(r-1)}\quad(r\ge1),
 \qquad y_i/y_{i+1}\le 2d C_{d,b}(3/2)^{b(d-1)}.
$$
In each odd transition $2^e\le 4x_{\mathrm{in}}/x_{\mathrm{out}}$.
Multiplying through one sample gap gives
$$
 2^{D_i}\le 4^{b_i} y_i/y_{i+1}
      \le 2d\,4^b\, C_{d,b}(3/2)^{b(d-1)}.
$$
Thus on the interval $d\le i\le N-d$ the word costs are at most
$$
 B_{d,b}=
 \left\lfloor\log_2\left(2d\,4^b\,d!(x+1)^d
                        (3/2)^{b(d^2+d-1)}\right)\right\rfloor.
 \tag{6}
$$
The number of possible nonempty words of length at most $b$
and cost at most $B_{d,b}$ is
$$
 Q_{d,b}=\sum_{j=1}^b \binom{B_{d,b}}j
           =O_{b,x}(d^{2b})
 \tag{7}
$$
(with $\binom Bj=0$ if $j>B$); the count is the subset
encoding of positive compositions. In particular, for starts
$s_j\ge d$, if $q>Q_{d,b}$ a duplicate is forced at every
aligned time. All coefficients and word costs used here are from
finite observed data, not a presumed continuation of the actual orbit.

Equations (3)–(7) give two explicit finite repeat certificates:
under the common-prefix hypothesis and (4), if either
$S(q)>H_{t_N}$, or bounded gaps with $s_j\ge d$ and
$q>Q_{d,b}$, the observed samples cannot all be distinct.

## 4. Counting inexpensive observed block tuples

Take $K$ sample starts $d,d+1,\ldots,M=d+K-1$, put
$L=M+h$, and assume $M\le N-d$, $L\le N-d+1$.
For any integer cost threshold $T\ge h$, at least
$$
 G=K-\left\lfloor hH_{t_L}/(T+1)\right\rfloor
 \tag{8}
$$
starts have an $h$-tuple of consecutive sample branch words
with total cost at most $T$. Indeed every block cost appears
in at most $h$ of these windows. For $h=0$ there is just the
empty tuple and $G=K$.

For finite allowed gap lengths $\mathcal B$, the cost
generating function of one word is $F_{\mathcal B}(z)$:
a positive exponent contributes $z+z^2+\cdots=z/(1-z)$.
Thus the number $W$ of allowed ordered $h$-tuples with
cost at most $T$ satisfies
$$
 W\le z^{-T}F_{\mathcal B}(z)^h\qquad(0<z<1).
 \tag{9}
$$
With no allowed-length bound, the corresponding function is
$$
 F_\infty(z)=\frac{z}{1-2z}\qquad(0<z<1/2).
 \tag{10}
$$
Here the bound is also exact-count accessible:
for $h\ge1$, $W=\sum_{D=h}^T2^{D-h}\binom{D-1}{h-1}$.
The count for $h=0$ is 1 in either case.

If $G>0$, at least $\lceil G/W\rceil$ of the starts share
one $h$-tuple. This supplies a finite, wholly observed
version of the certificates in Section 3. In (9), any rounded-up
bound for $W$ is sufficient; the exact count can also be used.

## 5. Proofs of the asymptotic bounds A and B

For any distinct underlying odd prefix we have the exact
division budget from Note 174k:
$$
 H_n\le\alpha n+\log_2 x+
       \frac{1+\frac12\ln(2n-1)}{3\ln2}
       \quad(n\ge1). \tag{11}
$$
It follows by multiplying
$2^{e_i}x_{i+1}=3x_i(1+1/(3x_i))$ and bounding the
reciprocal sum of distinct positive odd states. No random
parity or independence hypothesis enters the proof.

Assume $\lambda=\limsup t_N/N<\infty$ and a nonperiodic
underlying orbit. Fix
$$
 0<\kappa<1/(1+(\alpha-1)\lambda).
$$
For possible low ranks $d=k_N=o(N)$, use
$K=\lfloor\kappa N\rfloor$, $M=d+K-1$, $L=M+d-1$.
The length requirements in Section 4 hold eventually, and
$R=N-d+1-M=(1-\kappa+o(1))N$.
Because $t_M\le(\lambda+o(1))M$, the difference
$R-\log_2(x+1)-(\alpha-1)t_M$ tends to positive infinity;
thus (4) holds. Also by (11)
$H_{t_L}\le(\alpha\lambda+o(1))K$.

For $\mu>\alpha\lambda$, take
$T=\lfloor\mu h\rfloor$. Equation (8) gives
$G\ge(1-\alpha\lambda/\mu-o(1))K=\Omega(N)$ for $h>0$,
and $G=K$ for $h=0$. For any admissible $z$, (9) or
(10) bounds $W$ by $\exp(h\gamma)$ where
$$
 \gamma=\ln F(z)-\mu\ln z.
 \tag{12}
$$

**A.** If $d\le c\ln N$ on unbounded lengths for some
$0<c<1/\Gamma_{\mathcal B}(\alpha\lambda)$, choose $z$
and then $\mu>\alpha\lambda$ sufficiently close so that
$c\gamma<1$. Then $W\le N^{c\gamma}$, whereas $G=\Omega(N)$.
The count of common starts is $\Omega(N^{1-c\gamma})$,
larger than $Q_{d,b}=O_{b,x}((\ln N)^{2b})$.
The bounded-gap certificate contradicts distinctness, proving (1).
For $\mathcal B=\{\ell\}$, putting $\lambda=\ell$, direct
minimization of
$\ell[-(\alpha-1)\ln z-\ln(1-z)]$, with
$z=(\alpha-1)/\alpha$, gives $\ell f(\alpha)$.

**B.** The function (10) gives, for $u>1$,
$$
 \inf_{0<z<1/2}[\ln F_\infty(z)-u\ln z]
   = f(u)+(u-1)\ln2
$$
by minimizing at $z=(u-1)/(2u)$. Suppose
$d\le c\ln\ln N$ on unbounded lengths, with $c$ less than
the right side of (2). Choose $z,\mu$ as before with
$c\gamma<1$. The number of common starts is now at least
$\Omega(N/(\ln N)^{c\gamma})$; by (5) their minimum
all-distinct cost is $\Omega(N(\ln N)^{1-c\gamma})$,
which exceeds $H_{t_N}=O(N)$. The integrated-cost certificate
contradicts distinctness. This proves (2), using **no** coefficient
height or bound on individual gaps in this case.

## 6. Proof for positive upper sampling density (C)

Suppose on unbounded horizons $N$ we have $k_N\le d$ for
a fixed $d$ and $t_N\le\lambda' N$. Then $h=d-1$ is fixed,
and $H_{t_N}\le2t_N+\log_2 x=O(N)$ even without the sharp
distinct-state estimate. Use $K=\lfloor N/2\rfloor$ and
$M=d+K-1$. Choose a fixed positive integer $T\ge h$
large enough that (8) gives $G\ge K/2$ for all sufficiently
large selected horizons (if $h=0$, $G=K$). There are only
finitely many possible $h$-tuples of cost at most $T$,
even with unbounded gaps. Therefore **one fixed tuple** occurs
at $\Omega(N)$ starts among $d,\ldots,M$ on an infinite
subsequence of the selected horizons.

Take its first two occurrence indices in the infinite sample
schedule after index $d-1$; they are fixed, finite indices,
and are included in the group of all such occurrences up to
$M$ for every sufficiently large horizon in that subsequence.
Under the nonperiodic hypothesis their initial values have a
fixed nonzero integer difference. For those horizons the
integrated cost cap holds since $S(q)=\Omega(N\ln N)>H_{t_N}$.
The common-formal-map induction forces their difference to be
divisible by $2^R$, with $R=N/2-O(d)\to\infty$.
This contradicts nonzero integer difference, regardless of
where the first few observations physically occurred. In
particular we do not need the uniform size inequality (4).

This proves the precise finiteness statement C. The central
Hankel ranks are nondecreasing with prefix length (both
dimensions of the central matrices are nondecreasing, and each
earlier matrix is a leading submatrix). For positive upper
sampling density there are infinitely many horizons with
$t_N\le\lambda'N$ for some finite $\lambda'$. Hence the
ranks tend to infinity, as claimed. Any eventual rational
recurrence would bound these ranks by the dimension of the
recurrence plus the finite initial transient, a contradiction.

## 7. Exact controls and limitations

Run from the repository root:

```sh
python collatz/checks/sampled-rank-obstruction.py
```

The script reuses the previous note's exact rational row reduction
and independent Bareiss determinant routine, checks finite fixed
and variable-stride observations and lifted long valuation-one
prefixes, enumerates distinct positive-word costs, verifies the
cost generating-function and prefix-window counts, and checks the
formal affine duplicate argument (different block lengths allowed).
The completed run returned:

```text
sample-rank checks: 256; qualifying fits: 190; distinct lifted fits: 6; interior block bounds: 4184; common-tail outputs: 2166
distinct-word budget checks: 1023; bounded alphabet counts: 50
generating-function controls: 660; window-count controls: 500
formal variable-word assignments: 4096; aligned duplicate controls: 12
finite-repeat controls: 3 bounded-gap and 2 total-cost certificates
```

The replay uses actual finite trajectories and synthetic affine
assignment/count tests. The lifted prefixes with no repeat are
not claimed to diverge. The finite-repeat examples already have
repeated states. All unbounded inferences rest on the arguments,
not on extrapolating any of those checks.

Sharper rate bounds may be possible under further distributional
control of sample gaps; the proof of C is qualitative, and the
proof of B does not give a logarithmic rate for general irregular
gaps. No local Lean replay or independent mathematical review of
these extensions has been performed. Neither the unrestricted
Hankel rank obstruction nor any of these sampled versions gives
a universal upper bound on the actual ranks; they also do not
exclude nontrivial cycles. Collatz remains unresolved.
