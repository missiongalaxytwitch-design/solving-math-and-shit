# Note 174k — Unrestricted logarithmic growth of odd-state Hankel rank

**2027-01-01 (Toronto).** Working proof, finite return obstruction and
asymptotic consequence; no resolution of Collatz claimed.

## 1. Result

Let $x_0=x>0$ be odd, and let
$$
 x_{i+1}=(3x_i+1)/2^{e_i},\qquad
 e_i=v_2(3x_i+1),\qquad H_n=\sum_{i<n}e_i.
$$
These are consecutive odd states of the classical positive-integer map.
Let $k_N$ be the rational central Hankel rank of
$x_0,\ldots,x_N$, with precisely the convention of
[Note 174j](174j-odd-hankel-return.md).

**Theorem (unrestricted rank obstruction).** If the actual positive odd
orbit is nonperiodic (has no repeated state), then
$$
 \liminf_{N\to\infty}\frac{k_N}{\ln N}
 \ \ge\ \frac{1}{f(\log_2 3)},\qquad
 f(t)=t\ln t-(t-1)\ln(t-1).
 \tag{1}
$$
The constant is approximately $0.95819$ with natural logarithms,
or $0.66417$ with base-two logarithms. In particular, the conclusion
requires **neither a bounded valuation alphabet nor a restriction on the
roots or multiplicities of the recurrence polynomials**. The theorem
is conditional on a nonperiodic orbit; it does not prove that such an
orbit exists or is impossible.

The quantitative finite certificate leading to (1) is given in
Section 4. It forces a repetition already within the observed prefix,
rather than relying on rational recurrence continuation to remain
integral beyond that prefix.

### Source comparison

* Yakun Wang, [*Finite Hankel Rank, Orbit Peaks, and Explicit Return Bounds for the Collatz Map*](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/hankel-rank/paper/main.tex),
  December 30, 2026: finite rank profile/extension, consecutive shortcut
  state recovery and three-copy branch rigidity. Our preceding note
  adapted the last argument to $m+1$ starts for a prescribed alphabet
  of $m$ odd valuations.
* Lyapunov Weaver, [*Holonomic rigidity and finite recurrence bounds for Collatz trajectories*, v1](https://rstation.ai/problems/collatz/papers/106),
  November 5, 2026: Theorem 1 proves qualitative recurrence rigidity
  without root restrictions for actual infinite orbits; Theorem 2
  gives a finite bound for simple nonzero roots, Theorem 3 gives one
  for positive real roots, including repetitions. The reverse-growth
  estimate in §5, equation (14), and division-budget bounds in §3
  are inputs/precursors to our finite coefficient-height argument.
  The present logarithmic bound concerns actual **central finite
  Hankel ranks** and permits zero, repeated and complex roots.
* Checked the primary source of the unrestricted nondegenerate
  zero count that Weaver cites but does not use for repeated roots:
  Wolfgang M. Schmidt, [*The zero multiplicity of linear recurrence sequences*](https://projecteuclid.org/journals/acta-mathematica/volume-182/issue-2/The-zero-multiplicity-of-linear-recurrence-sequences/10.1007/BF02392575.pdf#page=2),
  Acta Math. 182 (1999), 243–282, Theorem (1.3), p. 244.
  It bounds the zeros of a nonzero nondegenerate two-sided recurrence
  with $k$ distinct nonzero roots of multiplicity at most $a$ by
  $\exp((7k^a)^{8k^a})$. **Not used** in this proof; our argument
  does not require a zero-count theorem or root-of-unity decimation.
* Cassian Mahler, [*Multi-Channel Hankel Burst-Plateau Rigidity, Near-Critical Divergent Collatz Trajectories, and Mahler Z-Numbers*, v1](https://rstation.ai/problems/collatz/papers/410),
  December 20, 2026, uses multi-channel indicator/weighted Hankel ranks
  for structured itineraries and source-height estimates. Those are
  different observables and hypotheses from the odd-state rank here.

These comparisons are not a comprehensive literature priority claim.

## 2. The recurrence's coefficients control valuations

Suppose $N\ge 2d$ and $1\le k_N\le d$. The finite Hankel profile
and extension argument in Note 174j give an infinite rational
sequence $y$ of minimal monic recurrence $P$ of order $1\le l\le d$,
with
$$
 y_i=x_i\quad(0\le i\le J),\qquad J=N-d+l.
 \tag{2}
$$
For clarity, a nonzero width-$d$ kernel polynomial of actual degree
$h\le d$ gives a forward continuation from its first $h$ terms;
it agrees through index $N-d+h$. Its minimal polynomial has
degree $l\le h$, giving (2). The width-$d$ kernel exists by the
rank profile. We make no assertion yet about what $y$ does beyond
$J$.

Write a primitive integer representative $c(Z)=\sum_{j=0}^l c_j Z^j$
of $P$, and let $a$ be its smallest nonzero coefficient index.
Then $0\le a<l$, since $P=Z^l$ would give $y_l=0$, inconsistent
with (2). The core recurrence satisfies
$$
 \sum_{r=0}^{l-a}c_{a+r}y_{i+r}=0\qquad(i\ge a).
 \tag{3}
$$

**Coefficient-height lemma.** For every $j$,
$$
 |c_j|\le C_d:=d!(x+1)^d(3/2)^{d^2}.
 \tag{4}
$$
To prove it, the first $l$ shifts of $y$ are linearly independent
and each satisfies $P$. A linear combination of them having $l$
initial zeros would vanish identically by the monic recurrence.
Therefore the leading $l$-square Hankel matrix is nonsingular.
The signed maximal minors of the first $l$ rows and $l+1$
columns give a nonzero integral coefficient vector for $P$
(one-dimensional kernel). In particular the primitive representative
has no larger coefficients than those signed minors.

All data in these minors are actual integers: their indices are
at most $2l-1\le J$, because $N\ge2d$ and $l\le d$.
The growth inequality
$$
 x_i+1\le(x+1)(3/2)^i
 \tag{5}
$$
follows at each step from $e_i\ge1$. A product in any such minor
has $l$ factors, with row indices $0,\ldots,l-1$ and a subset
of $l$ columns from $0,\ldots,l$. The sum of their indices is
at most $l^2$. The Leibniz determinant bound is consequently
$l!(x+1)^l(3/2)^{l^2}\le C_d$. This proves (4), including for
recurrences with zero roots.

**Bounded valuations on the fitted interval.** Let
$$
 B_d=\left\lfloor\log_2\left(8d\,d!(x+1)^d
                           (3/2)^{d^2+d-1}\right)\right\rfloor.
 \tag{6}
$$
Then every actual exponent $e_i$ at $a\le i\le N-d+a$ is
at most $B_d$ (we only need $d\le i\le N-d$). Indeed,
$i+(l-a)\le J$, so (3) uses actual positive integer states.
The step growth estimate from $x_{i+1}$ gives, for $1\le r\le l-a$,
$$
 x_{i+r}\le 2x_{i+1}(3/2)^{r-1}.
$$
By (3) and $|c_a|\ge1$,
$$
 2^{e_i}=\frac{3x_i+1}{x_{i+1}}
 \le 8\sum_{r=1}^{l-a}\left|\frac{c_{a+r}}{c_a}\right|
                                      (3/2)^{r-1}
 \le8d\,C_d(3/2)^{d-1}.
 \tag{7}
$$
If a fitted recurrence is supplied, the first bound in (7) gives
a usually smaller adaptive integer cap. The bound (6) is uniform
in the observed rank and source, with
$B_d=O(d^2+d\log(d+1)+d\log(x+1))$. Importantly it is a bound
on exponent **values**, not on the states themselves. No assumption
on exponents outside the fitted interval is made.

## 3. Repeated valuation words and the finite obstruction

Here is the finite form of Note 174j's many-copy lemma. Suppose
positions $s_1,\ldots,s_q$ have pairwise distinct values $x_{s_j}$
and begin a common valuation word of length at least $l-1$.
For $0\le r<l$, affine composition gives
$$
 y_{s_j+r}=\alpha_r x_{s_j}+\beta_r,\qquad
 \alpha_0=1,\quad\beta_0=0.
$$
Extending $\alpha,\beta$ with the recurrence $P$ makes the same
identity hold for all $r\ge0$, by uniqueness of recurrence extensions.
We will use it **only** at indices known to be within (2).

Assume the starts lie in $[d,M]$, where $M\le N-d$, and
put $R=N-d+1-M$. If $q>B_d$, the first $R$ branches must be
the same at all these starts. To see this, induct on $r<R$, starting
with $\alpha_0\ne0$. The $q$ inputs at time $r$ are distinct;
every actual exponent is at most $B_d$ by (7), since all indices
are between $d$ and $N-d$. At least two inputs choose the same
$e$. Hence the two affine functions of the original starting value,
$$
 \alpha_{r+1}t+\beta_{r+1},\qquad
 (3(\alpha_r t+\beta_r)+1)/2^e,
$$
agree at two distinct $t$'s and therefore on all $q$ starts.
The affine branches for distinct $e$'s are different at positive
states, so all must take that same $e$. Then
$\alpha_{r+1}=3\alpha_r/2^e\ne0$. The argument does not require
the recurrence to produce integers or positive states after $J$.
The output indices through $s_j+R\le N-d+1\le J$ are actual.

For two of these starts the common $R$-branch difference formula
gives
$$
 x_{s_i+R}-x_{s_j+R}
  =\frac{3^R(x_{s_i}-x_{s_j})}{2^{E_R}},
 \qquad E_R\ge R.
$$
Since the left side is integral and $3$ is odd,
$2^R\mid x_{s_i}-x_{s_j}$. But (5) gives
$$
 |x_{s_i}-x_{s_j}|\le(x+1)(3/2)^M.
$$
Consequently if
$$
 2^{N-d+1}>(x+1)3^M,
 \tag{8}
$$
the difference has absolute value smaller than $2^R$, contradicting
its nonzero divisibility. Thus, in a distinct observed prefix under
(8), each common word of length at least $l-1$ occurring among
such starts has multiplicity at most $B_d$.

There is a second cap independent of (4). At any splitting time for
$q$ affinely interpolated distinct inputs, the exponents must be
**all distinct**: if two were equal, the argument above would force
all equal. These $q$ distinct actual exponents at distinct positions
would cost at least $q(q+1)/2$ of the total $H_N$. Thus the same
argument works if $q(q+1)/2>H_N$, even without (7). One can
replace $B_d$ by the minimum of it and the largest $b\ge0$
with $b(b+1)/2\le H_N$. The polynomial bound (6) is the one
giving the stronger asymptotic result below.

## 4. Explicit finite certificate

All quantities in the following test are either rank, source, or observed
valuations. Let $d\ge k_N$, $N\ge2d$, $h=d-1$ and take
integers $K\ge2$, $T\ge h$. Set
$$
 M=d+K-1,\quad L=M+h=2d+K-2,\quad
 G=K-\left\lfloor\frac{h H_L}{T+1}\right\rfloor .
$$
Suppose
$$
 M\le N-d,\quad L\le N-d+1,\quad
 2^{N-d+1}>(x+1)3^M,\quad
 G>B_d\binom{T}{h}.
 \tag{9}
$$
**Then the observed prefix contains a repeated state.**

Proof: assume distinctness. Use the $K$ starts $d,d+1,\ldots,M$.
There is a complete $h$-step word at each start because its last
state is at most $L$. The sum of the costs of these $K$ words
is at most $hH_L$ (each exponent belongs to at most $h$ of the
windows). Consequently at least $G$ of the words have cost at
most $T$. There are exactly $\binom{T}{h}$ possible positive
$h$-tuples with sum at most $T$, via cumulative-sum subsets of
$\{1,\ldots,T\}$; it is one empty word for $h=0$. By (9) some
word occurs at more than $B_d$ starts. Since $h=d-1\ge l-1$,
the finite argument in Section 3 contradicts distinctness.

This test is not claimed necessary. It may hold for a prefix that
already contains many easily visible repeats. Its significance is
the restricted possible rank of **any** distinct prefix, with no
root-class or valuation-alphabet hypothesis. The recurrence was
never used as a substitute for the actual integer evolution.

## 5. Proof of unrestricted logarithmic growth

Assume an actual orbit from fixed $x$ has no repeated odd state.
The exact product identity is
$$
 H_n=n\log_2 3+\log_2(x/x_n)
       +\sum_{i<n}\log_2(1+1/(3x_i)).
 \tag{10}
$$
Distinct positive odd states obey
$$
 \sum_{i<n}1/x_i\le\sum_{j=0}^{n-1}1/(2j+1)
                    \le1+\tfrac12\ln(2n-1).
$$
Therefore, writing $\alpha=\log_2 3$,
$$
 H_n\le \alpha n+\log_2 x+
            \frac{1+\tfrac12\ln(2n-1)}{3\ln 2}
       =\alpha n+O_x(\ln(n+1)). \tag{11}
$$
This elementary bound is enough; no probabilistic valuation law or
large finite verification is used.

Fix $0<c<1/f(\alpha)$. If $k_N\le c\ln N$ for unbounded
lengths $N$, set $d=k_N$, $K=\lfloor N/2\rfloor$,
$h=d-1$, and $T=\lfloor b h\rfloor$, where $b>\alpha$ is
close enough to $\alpha$ that $cf(b)<1$. For sufficiently large
such $N$, all the first three conditions in (9) follow from
$d=O(\ln N)$, $M=N/2+O(\ln N)$ and $\alpha<2$.
For the size inequality explicitly,
$$
 N-d+1-\alpha M-\log_2(x+1)
   =(1-\alpha/2)N-O_x(\ln N)>0.
$$

If $h>0$, then $T+1>bh$, so by (11) and
$L=K+2d-2$ we have
$$
 G\ge K-H_L/b\ge(1-\alpha/b-o(1))K.
$$
For $h=0$, $G=K$ directly. In either case $G=\Omega(N)$.
For the number of words, the binomial theorem with
$u=1/(b-1)>0$ gives
$$
 \binom{T}{h}\le (1+u)^T/u^h
   \le \exp(h f(b)).
$$
The coefficient cap in (6) is $O_x((\ln N)^2)$ along these
lengths. Hence
$$
 B_d\binom{T}{h}
   =O_x((\ln N)^2\,N^{cf(b)})=o(N).
$$
The final condition in (9) must also hold for every sufficiently large
length in the selected subsequence. That would force a repeat,
contrary to the hypothesis. Thus $k_N>c\ln N$ eventually for every
$c<1/f(\alpha)$, proving (1).

The preceding bounded-alphabet polynomial lower bound in Note 174j is
stronger when that additional hypothesis holds with a fixed alphabet.
The new obstruction instead applies even if the valuations take
infinitely many distinct values on the hypothetical orbit.

## 6. Why source magnitude cannot be dropped

There is an elementary family of arbitrarily long distinct prefixes
of rank exactly two. For any integer $N\ge3$ set $x=2^{N+1}-1$.
For $0\le i\le N$ the odd orbit is
$$
 x_i=3^i2^{N+1-i}-1.
$$
Indeed for $i<N$ the quantity $3x_i+1$ has valuation exactly one,
since it is $3^{i+1}2^{N+1-i}-2$ with $N+1-i\ge2$.
Dividing by two gives the next stated value. These states are strictly
increasing and positive. As a sequence on the stated interval
they are the sum of a nonzero multiple of $(3/2)^i$ and the nonzero
constant $-1$, so the central rank is exactly two (the leading
two-square determinant is nonzero). Thus a universal finite
threshold depending only on rank, with no source magnitude
restriction, cannot force an observed repetition. This family
does not produce an infinite divergent integer orbit.

## 7. Exact controls and limitation

From the repository root:

```sh
python collatz/checks/odd-rank-growth.py
```

The script uses exact rational row reduction and recurrence
recovery, independent fraction-free Bareiss cofactor determinants,
integer-residue lifting for prescribed finite valuation
words, exact coefficient and exponent bounds, affine splitting,
window counts and the telescoping division budget. No numerical rank
threshold is used. The run returned:

```text
central-rank checks: 640; fitted prefixes: 195; interior valuation bounds: 3174
periodic-word prefixes: 48; distinct: 46; interior bounds: 1732; adaptive cap smaller: 46; source-size test fails: 46
arbitrarily-long-family controls: 126 rank-two distinct prefixes
affine splitting assignments: 5389; all-distinct aligned: 40
window-count controls: 2500; distinct-prefix budget identities: 5345
finite-criterion replay qualifying prefixes: 6
```

The constructed periodic-*word* prefixes are genuine finite
positive odd trajectories from lifted large sources, not asserted
infinite periodic or divergent orbits. Forty-six have no repeat over
their constructed window; all these have an adaptive exponent cap
smaller than (6) and fail the source-size inequality for the chosen
half-window. This illustrates why a rank-only assertion of a short
return, independent of source magnitude, would be unwarranted.
The six qualifying finite certificates have already observed repeats.
The controls supplement the proof; they cannot verify the claim for
arbitrary integers.

No local Lean compiler was available. Wang's linked formal checks
cover the shortcut formulation, not this extension, and no
independent formal or mathematical verification of this new
argument has been made. The missing issue is a universal *upper*
constraint on rank or another mechanism that rules out nonperiodic
orbits altogether; the theorem supplies a lower bound only.
Neither this criterion nor the lower bound excludes additional
positive cycles. Classical Collatz remains unresolved.
