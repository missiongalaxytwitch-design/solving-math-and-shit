# Relative head transport and a fixed ternary bias of high minima

1 January 2027 · Working deductions · [Exact controls](../checks/minimum-head-flux.py) · [Log](../LOG.md)

The signed comparison of [Note 174d](174d-minimum-adjacency.md) admits a two-sided estimate by the actual-minimum tail. More importantly, after cutting each orbit at a fixed tilted head, the signed source is uniformly approximable **relative to the mass of any high-minimum tail** by a function of finitely many ternary digits of the head. This yields a necessary, fixed-modulus bias of high-minimum heads if such minima are unbounded. It is not a proof of equidistribution or of convergence.

## 1. Inputs and a transport estimate including nonunit heads

Write $T(2v)=v$, $T(2v+1)=3v+2$, $m(x)=\min_{i\ge0}T^ix$, $\mu(y)=d\{x:m(x)=y\}$ and $F(Y)=\sum_{y\ge Y}\mu(y)$. Set $b=1/64$, $d=1/16$. Let $H_b$ be the heads of the earliest minimum of $2^{bi}T^ix$ and $Y_b(x)$ be that head for start $x$. A unit means prime to three. All heads are odd. Use the strict actual-height estimates of [Note 108 (4), (5), (6)](108-slopes.md), in particular $\mu_b(w)=d\{x:Y_b(x)=w\}\asymp_b1/w$ for unit heads, and the uniform floor (1) of [Note 174a](174a-minimum-resolvent.md): for each unit $z$, the set of arrivals $A_d(z)$ with strict prefix heights $T^{t-i}x>2^{di}z$ at positive reverse dates has lower natural density at least $c_d/z$. We retain these as working analytic inputs, along with the digit-event estimate of [Note 106 (4)](106-layer.md) for each ternary residue and the signed identity of Notes [174c](174c-minimum-clock.md)–174d. No additional high-path exponent is used.

For context, [Long's 27 December manuscript, Theorem 4.1](https://hexagonmath.org/2612.09277v1) studies antichains stopped at the actual minimum, including finite correction paths from smaller roots, a density bound on antichain weights and a logarithmically growing lower bound in the presence of escape. We use a different bounded-overlap argument at tilted heads, including heads divisible by three. The [Plasma landing-law manuscript](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex) is the source behind the strict-arrival inputs. These comparisons are not a priority claim or a formal replay of either work.

For every $w\in H_b$ put $z_w=Tw$, a unit, so $z_w\le2w$ and the $z_w$ are distinct. Head membership gives
$$
                    w\le2^{b(i+1)}T^i z_w \quad(i\ge0).       \tag{1}
$$
Suppose a single start has strict $d$-arrivals at $z_v$ and $z_w$ at dates $s<t$. At the earlier date we have, by strictness of the arrival at $t$,
$$
  2^{d(t-s)}z_w<z_v\le2v\le2^{1+b(t-s+1)}z_w.
$$
Consequently $(d-b)(t-s)<1+b$, or $3(t-s)<65$. A start has at most one strict arrival at any particular site; the dates for all of the indicated strict arrivals span at most 21 steps. There are therefore at most 22 of these arrivals per start, regardless of the number of heads or which minimum labels they have.

Every start in $A_d(z_w)$ has actual minimum $m(z_w)$, since its prefix is strictly above $z_w$. Sum its lower density over any finite family of heads with $m(z_w)\in A$, use the overlap bound and then take the supremum over finite families. Since $z_w\le2w$, for any set $A$ of positive labels,
$$
 \boxed{\displaystyle
       \sum_{w\in H_b:m(Tw)\in A}\frac1w\le C\mu(A).}        \tag{2}
$$
Here and below $C$ is independent of $A$ and $Y$. The argument works at roots and other heads, including nonunit heads; it does not replace their zero limiting head masses by fictitious positive ones.

Define $H(A)=\sum_{w\in H_b:m(w)\in A}1/w$, and $H(Y)=H([Y,\infty))$. For $A$ contained in unit labels, a head with $m(w)\in A$ either has $m(Tw)=m(w)$ and is counted by (2), or is itself a unit root $w=m(w)$ and can be charged to $\mu_b(w)\gg1/w$. For a threshold set, $m(Tw)\ge m(w)$ gives the upper bound directly from (2). The pushforward of the head law gives the lower bound in both cases. Hence
$$
 \boxed{\mu(A)\asymp H(A)\quad(A\text{ unit labels or a threshold}),\qquad
             F(Y)\asymp H(Y).}                               \tag{3}
$$
This supplements the relative empirical domination in Note 174d, now including the reciprocal weight of nonunit heads, not their limiting probabilities. An arbitrary set of nonunit minimum labels cannot satisfy (3).

## 2. The root flux is bounded by the tail itself

Let $\mathcal R=\{u:m(u)=u\}$ and $r(u)=m(Tu)\ge u$. These roots belong to $H_b$. Write the two finite reciprocal measures
$$
 \rho(A)=\sum_{u\in\mathcal R\cap A}1/u,\qquad
 \rho_r(A)=\sum_{u\in\mathcal R:r(u)\in A}1/u.
$$
Equation (2) gives $\rho_r(A)\le C\mu(A)$ for every set of labels. In particular the incoming weight of all roots whose successor label is a given $y$ is at most $C\mu(y)$. For an arbitrary threshold,
$$
 \boxed{\rho([Y,\infty))+\Psi(Y)=\rho_r([Y,\infty))\le C F(Y),}
 \qquad
 \Psi(Y)=\sum_{u<Y\le r(u),\ u\in\mathcal R}1/u.             \tag{4}
$$
There is no need to restrict to the roots on one chosen escaping ray. One consequence is that even the total reciprocal tail of **nonunit roots**, which carry zero minimum-label density individually, is controlled by the actual-minimum tail after shipping their weights to their unit successors.

Use $K=\frac12\ln(4/3)$, $D=K\mu+\rho_r-\rho$, and $\nu=D+E$ from Notes 174c–174d, with $|E(y)|\le C\mu(y)/y$. Thus $D([Y,\infty))=KF(Y)+\Psi(Y)$ exactly, and the signed adjacent-odd comparison $S(Y)=\nu([Y,\infty))$ differs from this by $O(F(Y)/Y)$. Equation (4) gives the two-sided bounds at all sufficiently large $Y$:
$$
 \boxed{\displaystyle
  (K/2)F(Y)\le S(Y)\le \sum_{y\ge Y}|\nu(y)|\le C F(Y),
  \qquad K F(Y)\le D([Y,\infty))\le\sum_{y\ge Y}|D(y)|\le C F(Y).}   \tag{5}
$$
The signed source cannot grow at a larger order than the tail mass itself. For all unit labels $|D(y)|+|\nu(y)|\ll\mu(y)$, using the unit-root floor for the outgoing atom. The full tail statement (5) does not require the unit restriction. By the nonnegative layer-cake sum, for any nonnegative nondecreasing finite-valued weight $g$ on the integers, finiteness of $\sum_y g(y)\mu(y)$, $\sum_y g(y)|D(y)|$, and $\sum_y g(y)|\nu(y)|$ are equivalent. This includes the capped-mean test but does not bound the first mean. The threshold flux that grows at least logarithmically on escape is thus always bounded by a constant times the corresponding truncated mean (sum (4) over integer thresholds).

## 3. Uniform relative localization in strict arrival time

We now localize the residue correction by the head of the start, not by the first actual-minimum date. Let $B_t(w)$ be the strict $b$-arrivals to a positive target $w$ at exact shortcut date $t$ (include $w$ itself at zero). For a head $w$, their union is exactly the fibre of $Y_b$; all these starts have minimum $m(w)$. Put
$$
 \alpha_L(w)=\sum_{0\le t\le L}\sum_{x\in B_t(w)}
          \left(\frac{3\mathbf1_{x\equiv2\pmod3}}{2x-1}-\frac1{2x}\right).
$$
For every $N>0$ the following convergence is uniform in **all** positive integer targets, not just heads:
$$
 \alpha_\infty(w)=\lim_{L\to\infty}\alpha_L(w),\qquad
 |\alpha_\infty(w)-\alpha_L(w)|\ll_N (1+L)^{-N}/w.            \tag{6}
$$
Also $|\alpha_L(w)|\ll1/w$ uniformly in $L,w$.

Here are details for the time and height clipping needed in (6). At a given date $t$, split by odd count $j$ and write $R=2^t/3^j$. On strict arrivals $R>2^{bt}$ and the affine estimate of Note 108 (5) gives $x\asymp_b Rw$ in an interval of length $O_b(R)$. For $\chi_c(x)=3\mathbf1_{x\equiv c}-1$, on this cell intersected with any clipped input interval $I$,
$$
        \left|\sum_{x\in B_t(w)\cap I:J_t(x)=j}\chi_c(x)\right|
                      \ll_N R(1+t)^{-N}.                     \tag{7}
$$
This is the residue-only part of Note 108 (6); to see that it holds for every clipping and residue, retain the cell's enclosing interval and the input test $x>2^{bt}w$, then remove the first $n-1$ positive forward-height tests with $n=\lfloor bt/4\rfloor$. The remaining event is determined by $(T^n x,J_n(x))$ inside the clipped interval, so Note 106 (4) bounds its discrepancy by $O_N(R(1+n)^{-N}+2^n)$. The possible added starts have a failed test at some $i<n$ followed by a passing test at $2n$. Their sites through $2n$ are at least $2^{bt-2n}w$, so their multiplicative correction is below 2 for large $t$, uniformly in $w$. With $\theta=\log_2 3$, they must satisfy $\theta(J_{2n}-J_i)>(1-b)(2n-i)-1$. Since $(1-b)/\theta>1/2$, a binomial upper tail on complete parity blocks of length $2^{2n}$ and a union over $i$ cost exponentially little; a remainder costs $O(2^{2n})$ and $R\ge2^{4n}$. Bounded dates cost $O_b(R)$. This proves (7) with the same mechanism for all $c$, without a bound on the subsequent first actual-minimum clock.

Summation by parts with $1/x$ costs $O(1/(Rw))$ times the right side of (7) since $x\asymp Rw$ and arbitrary clipping is allowed. The affine correction $3\mathbf1_{x\equiv2}/(2x(2x-1))$ costs $O_b(1/(Rw^2))$ in the cell. There are at most $t+1$ cells and $R>2^{bt}$, so their combined signed source at date $t$, even with an arbitrary height clipping, is $O_N((1+t)^{-N}/w)$ for each $N$. This proves (6) and the uniform bound by summing in $t$, including date zero separately. The nonunit case also follows directly from its sole dyadic branch.

Because clipping has the same bound, and $\sum_{H_b}1/w<\infty$ by (2) with all labels, dominated convergence justifies grouping the original ordered signed series by heads and times:
$$
                D(A)=\sum_{w\in H_b:m(w)\in A}\alpha_\infty(w).
$$
For unit-label sets or threshold sets (6) and (3) now give the **relative** estimate
$$
 \boxed{\displaystyle
  \left|D(A)-\sum_{w\in H_b:m(w)\in A}\alpha_L(w)\right|
                         \ll_N (1+L)^{-N}\mu(A).}             \tag{8}
$$
The same bound holds for the sum of absolute errors by individual label within $A$, by the triangle inequality on the fibres. This is not the absolute shell error of Note 174c divided by a possibly tiny tail density: (8) explicitly controls such a tail relative to itself. It does **not** bound the cost of determining which heads have a given actual minimum.

## 4. A zero-mean continuous ternary coefficient

At a fixed depth $L\ge1$, enumerate finite coefficient-strict inverse words, with ratios $W_i=2^i/3^{j_i}$ and $W_i>2^{bi}$ at each positive reverse date. For a target $w$, require integrality of every inverse (even $x\mapsto2x$, odd $x\mapsto(2x-1)/3$ at residue 2); at this step allow signed integer representatives of a ternary residue. A word at depth $t$ gives $x_t=W_t w-B_t$ with fixed $0\le B_t\le2^L$. A failed coefficient inequality cannot pass the actual-height test on a positive target. There is no tie $W_i=2^{bi}$ at positive $i$, by unique factorization. Hence all the retained coefficient words agree with the actual strict words for sufficiently large $w$ (threshold depending only on $L$), whenever integral.

Define the rational periodic function
$$
 a_L(w)=\frac12\sum_{\substack{0\le t\le L,\ \text{legal coeff.-strict}\ \text{words to depth }t}}
                   \frac{3\mathbf1_{x_t\equiv2\pmod3}-1}{W_t}.       \tag{9}
$$
It depends only on $w\bmod 3^{J+1}$ with $J=\max\{j:2^{63L}>3^{64j}\}$ (valid for every $t\le L$). Each fixed word is legal on one class modulo $3^{j_t}$; lifting that class by $3^{j_t}$ changes $x_t$ by $2^t$, making its residue modulo three uniform. Consequently $a_L$ has **exact zero mean** on its full period, not merely a small mean as $L$ grows. The class $w\equiv0\pmod3$ has $a_L(w)=-(1-2^{-L-1})$.

At fixed $L$ and large $w$, the affine formula, $W_t\ge1$, and the finite number of words give
$$
                       w\alpha_L(w)=a_L(w)+O_L(1/w).           \tag{10}
$$
For $w\ge2^{L+1}$ after the coefficient/actual stabilization threshold, one usable error constant is $2^{L+1}(2^{L+1}+4)$: $x_t\ge w/2$, $B_t\le2^L$, and $w$ times the reciprocal affine correction is at most $4/w$ per word. This constant is not needed for the asymptotic statement.

Apply (6) to the difference of two finite sums and lift every residue of their common period to arbitrarily large positive targets in (10). We obtain $\|a_M-a_L\|_\infty\ll_N (1+L)^{-N}$ for $M\ge L$, and a uniform bound on $\|a_L\|_\infty$. Thus on the ternary integers the local functions have a **continuous uniform limit** $a_\infty$, of Haar mean zero, with the same rapid approximation and $a_\infty=-1$ on nonunits. Equations (6) and (10) imply
$$
                   w\alpha_\infty(w)=a_\infty(w)+o(1)
                       \quad(w\to\infty),                      \tag{11}
$$
where the error is uniform on $w\ge Y$ as $Y\to\infty$. First choose $L$ for a prescribed uniform error, then take $Y$ large at this fixed $L$. No effective single choice of $L$ for the following application is claimed.

## 5. A necessary fixed-modulus obstruction

Whenever $H(Y)>0$, let $\lambda_Y$ be the distribution of ternary digits of the heads $w\in H_b$ with $m(w)\ge Y$, sampled with weights $(1/w)/H(Y)$. Since $w\ge m(w)$, (11) and (3) give
$$
        \int a_\infty\,d\lambda_Y
          =\frac{D([Y,\infty))}{H(Y)}+o(1)
          =\frac{KF(Y)+\Psi(Y)}{H(Y)}+o(1)\ge c_0>0            \tag{12}
$$
for all sufficiently large $Y$ with nonempty tail. Here the last uniform constant follows from $H(Y)\ll F(Y)$, without a lower assumption on the tail size. Choose a single fixed $L$ so that $\|a_\infty-a_L\|_\infty<c_0/2$. Then the $a_L$-expectation of every such head distribution is at least $c_0/2$, whereas its expectation under uniform ternary digits is exactly zero. For the fixed modulus $M=3^{J(L)+1}$ and a positive constant $c_1$ independent of $Y$,
$$
 \boxed{\displaystyle
          \operatorname{TV}(\lambda_Y\bmod M,\ \mathrm{Unif}(\mathbb Z/M\mathbb Z))
                        \ge c_1.}                            \tag{13}
$$
Indeed the discrepancy of an expectation is at most $2\|a_L\|_\infty$ times total variation. Also a fixed positive fraction of the reciprocal head weight must be on residue classes with $a_L>0$.

If actual minima are unbounded, these high-head laws exist at arbitrarily high (indeed all) thresholds by Note 174d's empirical domination. They cannot approach Haar measure even on the one fixed finite modulus in (13). Thus **equidistribution of the ternary digits of high-minimum tilted heads**, along an unbounded sequence with nonempty tails, would suffice to bound all minima and reduce the conjecture to finitely many cycles, by Note 174a. The existing digit-event estimates mix ordinary input intervals with an *absolute* error; that does not give the requisite relative equidistribution on a sparse set of heads selected by their future actual minima. No proof of such equidistribution or of an eventual tail being empty is obtained. Even bounded minima would not yet exclude an additional cycle.

## 6. Controls and limitations

Run `python collatz/checks/minimum-head-flux.py`. The code decides the fixed $b=1/64$ head test exactly for each odd seed through 16,384 by checking the finite horizon (later tilted sites necessarily exceed the starting tilted score). It independently checks strict $d=1/16$ arrivals to the selected successors and every overlapping pair. It repeats this finite check for positive additives 5 and 7, excluding $w<c$ for additive $c$ so that $Tw\le2w$ remains true. The modified maps are algebra controls, not applications of the density assumptions.

| Additive | Heads in test | Strict visits | Overlap pairs | Max multiplicity | Max date span |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 14,851 | 0 | 1 | 0 |
| 5 | 13 | 8,319 | 469 | 2 | 4 |
| 7 | 1 | 2,132 | 0 | 1 | 0 |

All exact overlap inequalities passed, including the 469 nontrivial pairs. The coefficient test is exhaustive on each displayed period, evaluates (9) by integer arithmetic at every residue, and checks the zero mean. Separately it lifts selected residues above $2^{80}$ and checks the actual-height inequalities with integer powers, then compares the two sums by rational arithmetic using the bound in (10).

| Depth $L$ | Period | Negative / positive classes | Minimum | Maximum | Residue vertices | Lifted vertices |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 27 | 14 / 13 | -31/32 | 59/32 | 195 | 195 |
| 8 | 243 | 124 / 119 | -511/512 | 697/256 | 6,390 | 6,390 |
| 12 | 6,561 | 3,339 / 3,222 | -8191/8192 | 7511/2048 | 566,469 | 2,044 |

There are no zero classes at these three depths. All 573,054 residue vertices and 8,629 lifted vertices passed. The positive coefficients show why zero mean on a full period is not a sign bound on an unknown selected set of heads. The checks neither identify a depth sufficient for (13) nor verify the infinite analytic inputs; no Lean executable was available, no independent full proof or counterexample is claimed, and the decisive missing estimate is identified in §5.
