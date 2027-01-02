# Note 174m — Holonomic rigidity at irregular, sublogarithmic mean sampling gaps

**2027-01-01 (Toronto).** Working proof using two published
recurrence/height theorems; these inputs and the extension have
not been formally replayed. No proof of the Collatz conjecture is claimed.

## 1. Statement and sources

Let $x_0=x>0$ be odd, let
$$
 x_{i+1}=(3x_i+1)/2^{e_i},\qquad
 e_i=v_2(3x_i+1),\qquad H_n=\sum_{i<n}e_i.
$$
For arbitrary increasing observation times in odd-accelerated time
$0=t_0<t_1<\cdots$, write $y_n=x_{t_n}$.
We call a sequence P-recursive if it satisfies a nonzero
linear recurrence with polynomial coefficients over $\mathbb Q$
for every sufficiently large index.

**Theorem A (rational reduction).** Suppose
$$
                   t_N=o(N\ln N). \tag{1}
$$
If the sampled sequence $y$ is P-recursive, then its state
generating function $Y(z)=\sum_{n\ge0} y_n z^n$ is rational.

**Theorem B (sparsity of rationally recurrent observations).**
Suppose the underlying positive odd orbit has no repeated state
and its sampled generating function is rational. Take the nonzero
characteristic roots of an eventual constant-coefficient recurrence
for $y$ and adjoin the number $1$. Let $L\ge1$ be a common
multiple of the orders of all root-of-unity quotients of these
numbers. Then
$$
 \liminf_{N\to\infty}\frac{t_N}{N\ln N}
                       \ge \frac{1}{L\ln 3}. \tag{2}
$$
No bound on the sample gap sizes or their distribution is imposed
in B.

**Consequence.** Any actual odd-state sample sequence satisfying
(1) that is P-recursive implies the underlying orbit is eventually
periodic. In particular this holds for positive lower sampling
density, and even for density-zero sampling schedules such as
$t_N$ of order $N\sqrt{\ln(N+2)}$. There is no restriction
on individual division valuations, nonzero characteristic root
phases, multiplicities, or the choice of observation times.

This extends the constant-recurrence positive-density restrictions
of [Note 174l](174l-sampled-rank-obstruction.md). It is a
rigidity theorem, not an assertion that every orbit admits such a
sample or that its eventual cycle must be the trivial one.

### Primary sources and what is imported

1. Lyapunov Weaver, [*Holonomic rigidity and finite recurrence bounds for Collatz trajectories*, v1](https://rstation.ai/problems/collatz/papers/106),
   November 5, 2026, Theorem 1 and §5: P-recursive ordinary-time
   or fixed odd-stride states imply eventual periodicity. We use
   the leading-degree residual and affine branch-polynomial
   reduction from that proof. Here observation gaps are arbitrary,
   and neither the fixed-stride pointwise division bound nor
   Weaver's polylogarithmic exceptional-set propagation applies.
2. Jason P. Bell, Khoa D. Nguyen, and Umberto Zannier,
   [*D-finiteness, rationality, and height II: Lower bounds over a set of positive density*, arXiv:2205.02145v3](https://arxiv.org/pdf/2205.02145v3),
   Advances in Mathematics 414 (2023), 108859, DOI
   [10.1016/j.aim.2023.108859](https://doi.org/10.1016/j.aim.2023.108859).
   Checked Theorem 1.1(a),(b) in the primary text, including its
   distinction between positive **upper** density and lower
   density. This theorem is imported, not reproved.
3. Wolfgang M. Schmidt, [*The zero multiplicity of linear recurrence sequences*](https://projecteuclid.org/journals/acta-mathematica/volume-182/issue-2/The-zero-multiplicity-of-linear-recurrence-sequences/10.1007/BF02392575.pdf#page=2),
   Acta Math. 182 (1999), 243–282, p. 244 Theorem (1.3).
   Checked the indexed primary theorem statement. It gives a
   bound depending only on order (or number of distinct roots
   and maximal multiplicity) on the number of integer zeros of a
   nonzero, nondegenerate, two-sided recurrence with nonzero
   characteristic roots. It includes repeated roots. The actual
   bound is enormous and is not needed numerically here.
   This is the uniform zero-count input Weaver distinguished
   from the simple-root theorem. We do not merely use qualitative
   Skolem–Mahler–Lech: uniformity in the **word** is essential
   for (2).

No claim of comprehensive literature priority is made.

## 2. Marked valuation words and the exceptional-index bound

Suppose an actual sampled sequence satisfies
$$
 \sum_{j=0}^d P_j(n)y_{n+j}=0\qquad(n\ge n_0), \tag{3}
$$
where $P_j\in\mathbb Z[t]$ (clear denominators),
not all zero, and $d\ge1$. Put
$D=\max_j\deg P_j$ and $c_j=[t^D]P_j(t)$. The **integer**
residual sequence is
$$
                      R_n=\sum_{j=0}^d c_j y_{n+j}.
$$
It is important not to conclude that $R_n=0$ just by removing the
lower-degree coefficients of (3).

Write $W_n=(w_n,\ldots,w_{n+d-1})$ for the ordered tuple of
the next $d$ sample gap words in the sense of Note 174l. These
are $d$ nonempty positive valuation words, with their observation
boundaries retained. Let
$$
 E_n=H_{t_{n+d}}-H_{t_n}
$$
be the total exponent cost of the tuple. Stepwise
$2^{e_i}x_{i+1}=3x_i+1\le4x_i$ gives
$$
 H_m\le2m+\log_2 x,\qquad
 \sum_{n=0}^N E_n\le dH_{t_{N+d}}. \tag{4}
$$
The second inequality counts every sample-gap cost at most $d$
times. Under (1) this is $o(N\ln N)$. No distinctness is
required for this part.

For a fixed $d$-tuple $W$ of total cost $E$, affine
composition gives the sampled-prefix maps
$$
 y_{n+j}=a_{W,j}y_n+b_{W,j}\quad(0\le j\le d)
$$
when that tuple occurs. Both rational coefficients have
denominators dividing $2^E$. Each prefix with $r$ odd steps
has $0<a_{W,j}\le(3/2)^r$ and
$0\le b_{W,j}\le(3/2)^r-1$; this follows at once by
composition, since each formal branch satisfies
$F_e(v)+1\le(3/2)(v+1)$ on $v\ge0$.
As $r\le E$ the bounds hold with $E$ as well.

Define the word-dependent rational polynomials
$$
 A_W(t)=\sum_j P_j(t)a_{W,j},\qquad
 B_W(t)=\sum_j P_j(t)b_{W,j}.
$$
At an actual occurrence with $n\ge n_0$, (3) says
$$
                   A_W(n)y_n+B_W(n)=0. \tag{5}
$$
There are three cases.

* If $A_W(n)\ne0$, then
  $|A_W(n)|\ge2^{-E_n}$, since each denominator divides
  $2^{E_n}$, and
  $|B_W(n)|\le C(n+1)^D(3/2)^{E_n}$.
  Thus $y_n\le C(n+1)^D3^{E_n}$, and the affine maps give
  $$
    |R_n|\le C'(n+2)^D(9/2)^{E_n}. \tag{6}
  $$
  Constants here depend on (3), not on $W$ or $n$.
* If $A_W,B_W$ both vanish identically as polynomials, their
  coefficients of degree $D$ vanish too. Thus $R_n=0$ at every
  actual occurrence of this word tuple.
* If $A_W(n)=0$ but the two polynomials are not both identities,
  (5) forces a common root of $A_W,B_W$. Each **fixed** such
  $W$ can cause at most $D$ exceptional indices, since at
  least one polynomial is nonzero and has degree at most $D$.

We need to bound the last case over **changing** words, together
with large-cost occurrences. Choose once and for all
$0<\epsilon<1$, and classify as high cost those indices with
$E_n>\epsilon\log_2(n+2)$. For $0\le n\le N$, the indices
$n\le\sqrt N$ contribute at most $O(\sqrt N)$. For the
others (4) bounds the number of high-cost indices by
$$
 \frac{2dH_{t_{N+d}}}{\epsilon\log_2 N}=o(N).
$$
For the remaining indices the tuple cost is at most
$T=\lfloor\epsilon\log_2(N+2)\rfloor$.
The number of distinct $d$-tuples of nonempty positive valuation
words of exact total cost $s$ is
$2^{s-d}\binom{s-1}{d-1}$: choose the $d$ positive block
costs and compose each cost into its exponents. Thus the number
with cost at most $T$ is
$$
 \sum_{s=d}^T2^{s-d}\binom{s-1}{d-1}
    =O_d(2^T(T+1)^{d-1})
    =O_d((N+2)^\epsilon(\ln(N+2))^{d-1})=o(N).
$$
Multiplying by $D$ bounds the nonidentity common-root exceptions
in the low-cost part. Consequently there is an exceptional set
$\mathcal E$ of **zero upper density** such that
$$
            \ln\max(1,|R_n|)=O(\ln(n+2))\qquad(n\notin\mathcal E).
 \tag{7}
$$
This follows from (6) and the two cases that require no exception.
Finite initial indices can be added to $\mathcal E$. Unlike
a fixed-stride proof, we have not presumed pointwise logarithmic
bounds on every valuation or every sample gap.

## 3. From the residual to rationality (A)

The coefficient sequence of $Y(z)$ satisfies (3), hence
$Y$ is a D-finite power series over $\mathbb Q$. For example
multiply (3) by $z^{n+d}$, sum, and express each $P_j(n)$
using the Euler differential operator shifted by $j$; the
finitely many initial terms give a polynomial inhomogeneity
which can be annihilated by further differentiation. The
operator is nonzero, since its distinct shift powers acting on
a monomial give distinct resulting degrees. The usual
finite-dimensional derivative-span description of D-finite
series gives closure under addition and multiplication by
rational functions.

Let $\mathcal R(z)=\sum R_n z^n$. By the identity
$$
 z^d\mathcal R(z)=
 \left(\sum_{j=0}^d c_j z^{d-j}\right)Y(z)
 -\sum_{j=0}^d c_j z^{d-j}
                      \left(\sum_{i=0}^{j-1}y_i z^i\right),
 \tag{8}
$$
$\mathcal R$ is D-finite as well.
In the other direction, if $\mathcal R$ is rational, (8)
implies $Y$ rational because the leading-coefficient vector
$(c_0,\ldots,c_d)\ne0$.

Apply the published height theorem of Bell–Nguyen–Zannier,
Theorem 1.1, to the **integer** coefficients $R_n$.
If $\mathcal R$ is a polynomial there is nothing to prove.
Otherwise, the following cases cover its convergence radius
$\rho$:

1. $\rho=0$ or $\infty$: BNZ (a) implies that logarithmic
   coefficient heights are at least a fixed positive multiple
   of $n\ln n$ on a set of positive upper density.
   But $y_{n+j}+1\le (x+1)(3/2)^{t_{n+j}}$ for $j\le d$,
   so (1) gives $\ln\max(1,|R_n|)=o(n\ln n)$ **at every**
   sufficiently large $n$. This is a contradiction.
2. $0<\rho<\infty$: BNZ (b) gives either coefficient heights
   bounded below by a positive linear function on a set of
   positive upper density, or denominators growing at least
   linearly on such a set, or rationality with all finite poles
   roots of unity. For integers the denominator is 1, and (7)
   rules out the first alternative. Only rationality remains.

Thus $\mathcal R$ is rational and (8) proves A. The argument
allows growth of the mean sample gap toward infinity sufficiently
slowly. The use of BNZ (a) for a potentially zero radius is needed:
(1) does not ensure an exponential bound in the sample index.

## 4. Rational sample rigidity at the logarithmic scale (B)

Assume now a nonperiodic underlying orbit, and suppose $Y$
is rational. Its coefficients satisfy an eventual
constant-coefficient recurrence. Drop a finite prefix (including
any zero-root transient), so the sample tail has an
exponential-polynomial representation with distinct nonzero
characteristic roots $\gamma$, with polynomial multiplicities.
Let $s$ denote the order of this recurrence. Adjoin the number
$1$ to the root list. Choose $L$ divisible by the orders of
all root-of-unity quotients in the resulting finite list.

For a fixed nonempty valuation word $w$, of length $b(w)$,
cost $D(w)$, and affine integer intercept $C(w)$ in the
formula $F_w(v)=(3^{b(w)}v+C(w))/2^{D(w)}$, consider
$$
 Z_w(n)=2^{D(w)}y_{n+1}-3^{b(w)}y_n-C(w). \tag{9}
$$
For each residue class $r\bmod L$, substitute $n=r+Lj$
in the exponential-polynomial expression for (9).
Roots having root-of-unity quotients coalesce; distinct remaining
roots have quotients that are not roots of unity. Indeed, if
$(\gamma_1/\gamma_2)^L$ is a root of unity then the original
quotient is a root of unity, and the choice of $L$ makes its
$L$-th power equal to 1. The result is either zero identically
or a nonzero nondegenerate exponential-polynomial sequence of
order at most $s+1$, counting multiplicities, with all roots
nonzero. It extends to two-sided integer indices $j$, as
required by Schmidt's theorem.

By Schmidt's uniform bound there is a finite integer $Z\ge1$,
depending only on $s+1$, bounding the number of zeros of
every such **nonzero** sequence on each residue class.
In particular this bound does not depend on the coefficients
$2^{D(w)},3^{b(w)},C(w)$, or the length or cost of $w$.

We first show that at least one class has **no** identity word,
meaning no nonempty $w$ for which (9) is identically zero on
that class. Suppose instead every class had one. For each class
choose such a word. At each sufficiently late observation in
that class, evaluation of the formal word on the actual
positive odd input $y_n$ ends in the actual positive odd
sample $y_{n+1}$. The word must consist of the actual
valuations: at the first disagreement, over-division would give
a reduced dyadic fraction with odd numerator, and under-division
would give an even integer. In the latter case the next formal
branch gives a reduced dyadic fraction with odd numerator if
there is a next branch; otherwise the output is even. From a
noninteger reduced dyadic fraction $a/2^h$, $h\ge1$, a
formal branch yields $(3a+2^h)/2^{h+e}$ with odd numerator,
never returning to an integer. This contradicts the odd integer
output in every wrong-valuation case.

The chosen word therefore gives an actual visit to $y_{n+1}$
at time $t_n+b(w)$. If that time is different from $t_{n+1}$,
there is a repeated state, excluded by the underlying hypothesis.
Consequently the sample branch words are actually periodic
in sample index, with period $L$, on the tail. Concatenate their
$L$ successive words to get total odd length $p\ge1$ and
cost $D_*\ge p$. Its repeated affine map multiplies differences
by $3^p/2^{D_*}$ each period. The difference between two
successive period-endpoint states would remain integral through
arbitrarily many periods, forcing it divisible by arbitrarily
large powers of 2, and therefore zero. Again this contradicts
nonperiodicity.

So fix a residue class without any identity word. Among the
$N$ observed transitions after the finite prefix, there are
$q=N/L+O(1)$ positions in this class. Each actual branch word
has (9) zero at its occurrence. Because that word is not an
identity in this class, it occurs at most $Z$ times by the
uniform zero theorem. The total cost of these words must be
large. Sort their costs $d_1\le\cdots\le d_q$. There are
$2^D-1$ possible nonempty words of cost at most $D$; hence
$$
 j\le Z(2^{d_j}-1),\qquad
 d_j\ge\log_2(1+j/Z)\ge\log_2(j/Z).
$$
Summing and using $\ln(q!)\ge q\ln q-q$ yields
$$
 H_{t_N}\ \ge\ \sum_{j=1}^q d_j
 \ \ge\ q\log_2 q-q\log_2 Z-O(q)
 \ =\ (N/L)\log_2 N-O(N). \tag{10}
$$
No uniform bound on the actual alphabet was assumed. The
uniform zero bound for *all* words in a nonidentity class is
the step that ordinary finite-zero information cannot replace.

Finally distinct underlying odd states give the budget from
Note 174k,
$$
 H_m\le (\log_2 3)m+\log_2 x+
          \frac{1+\frac12\ln(2m-1)}{3\ln2}
       =(\log_2 3+o(1))m .
$$
Combining this with (10), and converting to natural logarithms,
gives (2), proving B. In particular bounded mean gaps are
impossible for rationally recurrent samples of a nonperiodic
orbit (also following from Note 174l).

Under (1), Theorem A produces a rational sample generating
function. If the underlying orbit were nonperiodic, Theorem B
would contradict (1). A repeat in a deterministic positive
integer Collatz orbit implies eventual periodicity. This proves
the stated consequence. The argument does not exclude the
possibility of other positive cycles.

## 5. Scope, exact controls, and the remaining gap

The appropriate formulation of (1) is **global** little-oh.
If only $\liminf t_N/N<\infty$ is known, Note 174l proves
unbounded constant-coefficient Hankel rank for nonperiodic
orbits, but the present P-recursive reduction need not apply.
The high-cost exceptional indices might then have only zero
*lower* density, whereas BNZ 1.1(b)(i) guarantees large heights
on a set of positive *upper* density. The two sets need not
intersect; one cannot substitute lower-density information in
that argument. BNZ Remark 3.10 strengthens certain
denominator conclusions, not this height inference. Likewise
the present result does not cover arbitrary P-recursive
observations with $t_N$ of order $N\ln N$ or larger.
For rational sample sequences the separate logarithmic lower
bound (2) applies without a schedule growth assumption.

Exact diagnostics use the prior scripts for observation words
and rational affine evaluation, plus SymPy for independent
symbolic decimation of a recurrence with complex, repeated and
root-of-unity-related roots. Run:

```sh
python collatz/checks/holonomic-sampling.py
```

The replay returned:

```text
residual case controls: {'nonzero': 320, 'identity': 320, 'root': 320, 'constant-tail': 1197}
marked-composition counts: 38; schedule-budget windows: 8073
formal word endpoint controls: 21760; odd integral outputs: 223
torsion-decimation identities checked: 420; periodic sample transitions: 48
uniform-zero-cap cost arithmetic: 3315
```

The local polynomial-relation controls use actual finite orbit
windows, constructing polynomial coefficients that agree at
the given index; they deliberately do **not** assert these local
relations hold over an infinite trajectory. The constant-tail
relations are genuine after a finite observed visit to 1.
The decimation controls use synthetic rational recurrences,
not hypothetical failing Collatz orbits. The multiplicity-cost
checks verify the arithmetic after a uniform zero cap, not the
deep zero-count theorem itself. Neither imported theorem is
claimed to be established by finite computations.

No local Lean kernel replay or independent mathematical review
has been performed. The proof shows that a nonperiodic orbit
could not have a P-recursive sample on any sublogarithmic
mean-gap schedule. It does not show that an arbitrary orbit
must have such a representation. Establishing a universal
convergence mechanism or a verified counterexample, and
excluding nontrivial cycles, are still open. Collatz unresolved.
