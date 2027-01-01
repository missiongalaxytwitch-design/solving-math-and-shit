# Upper bounds from paths which have only begun to meet

1 January 2027 · Finite graphs for three limiting quantities · [Checks](../checks/sinks.js) · [Log](../LOG.md)

Follow every start through $X$ for $N$ shortcut steps and keep **all the edges together**. If a path from one start enters a portion already inspected from a different start, the two unknown outcomes must agree. We use this fact to compute three upper bounds. They converge to the corresponding quantities whenever **both $X$ and $N$ tend to infinity, with no required relative rate**. For example $N$ may grow much more slowly than the bit length of $X$.

The finite bounds include an explicit tail allowance. It is much too large at the scales of the experiments. We have no proof that the three limits vanish.

## 1. What to put on the graph

Write $T(2v)=v$, $T(2v+1)=3v+2$, $K=\ln(4/3)/2$, and
$$
 b(x)=\begin{cases}1&x\ {\rm even},\\3x/(3x+1)&x\ {\rm odd},\end{cases}
 \quad F_n(x)=\prod_{i<n} b(T^i x),\qquad F(x)=\lim_n F_n(x).
$$
Thus $F=1/P_\infty$ in [Note 116](116-components.md). Write $1-p$ for the density of starts that miss 1, $e$ for the density of escape to infinity and $\Lambda$ for the logarithmic mean of $F$. All exist by that note, and $2^{-48}e\le\Lambda\le e$. No escape would still leave other cycles to exclude.

Set
$$
 h(x)=\frac{3\mathbf1_{x\equiv2\bmod3}}{2x-1}-\frac1{2x},
 \qquad d(x)=\frac{3\mathbf1_{x\equiv2\bmod3}-1}{2x}.
$$
For $X\ge2$, $N\ge1$ take the directed graph of all the first $N$ edges from each $1\le x\le X$. Include the final vertices. Each connected component, ignoring directions, has one directed cycle or one vertex with no observed outgoing edge, called its sink. Give each vertex a label $0\le f\le1$ and maximize the following linear objectives. The labels in the three problems are chosen separately.

| Maximum | Sum over $1\le x\le X$ | Constraint on observed edges | Labels on observed cycles | Limit |
|---|---|---|---|---|
| $H(X,N)$ | $\sum h(x)f(x)$ | $f(x)=f(Tx)$ | 0 on $1,2$ and free on other cycles | $K(1-p)$ |
| $E(X,N)$ | $\sum h(x)f(x)$ | $f(x)=f(Tx)$ | 0 on every cycle | $Ke$ |
| $D(X,N)$ | $\sum d(x)f(x)$ | $f(x)=b(x)f(Tx)$ | 0 on every cycle | $K\Lambda$ |

Cycle labels must also satisfy the edge constraints. To compute a maximum, send each coefficient along the edges, multiplying by $b$ at each departure for $D$ only. Add joined coefficients before continuing. At each free sink or free cycle take the positive part of the total. A choice of 1 for positive totals and 0 otherwise realizes the maximum. For fixed $X$, all three maxima are nonincreasing in $N$.

For an integer $m\ge1$ and any integer $r\ge3$ let
$$
 \epsilon_m(r)=\sum_{n\ge m}
  \left(3\cdot2^{64r^2}n^{-r}+10(n+1)2^{-n/16}+6\cdot2^{-n}\right).
$$
This is an effective bound, using an integral for the polynomial tail and geometric sums for the rest. For **any** $N\ge1$ and $X\ge4^m$,
$$
 \boxed{\quad K(1-p)\le H(X,N)+\epsilon_m(r),\quad
 Ke\le E(X,N)+\epsilon_m(r),\quad
 K\Lambda\le D(X,N)+\epsilon_m(r).\quad}                               \tag{1}
$$
Taking running minima after adding the error gives decreasing upper bounds as both parameters grow. This also allows minimization over different $r$. The limits in the table are for the maxima alone.

## 2. Cancellation on an octave

Here is the one input on ternary digits, obtained in [Note 106 §4](106-layer.md) with constants in [Note 114, appendix](114-precision.md). On any block of $2^n$ consecutive starts, the sum of $3\mathbf1_{x\equiv2\bmod3}-1$ times a test in $[0,1]$ determined by $(T^n x,J_n(x))$ has absolute value at most $2^n c_n$, with
$$
 c_n=3\cdot2^{64r^2}n^{-r}+10(n+1)2^{-n/16}.
$$
Here $J_n$ is the odd count. Pass from events to bounded tests by integrating their upper level sets. The constant is trivial at small $n$. The use of the one digit follows [Note 111](111-transfer.md). See also [Plasma L16132](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/_proof.md) for a different test using words between successive ladder dates.

On any subinterval of $2^j\le x<2^{j+1}$ suppose the graph supplies at least $n$ steps from each start there, with $1\le n\le j/2$. For either objective and any feasible labeling the absolute contribution is at most
$$
                       c_n/2+3\cdot2^{-n}.                           \tag{2}
$$
Indeed the unweighted recursion gives $f(x)=f(T^n x)$. For the discounted recursion the difference is at most
$$
 1-F_n(x)\le\sum_{i<n}1/(3T^i x)\le(2^n-1)/(3x).
$$
Use $d(x)$ instead of $h(x)$ at cost at most $3/(2x^2)$ per start. For the remaining test $f(T^n x)$ extend the labeling arbitrarily outside the graph. Every partial interval has discrepancy at most $2^j c_n+2^{n+1}$ by using complete blocks and one remainder. Partial summation against $1/(2x)$ gives $c_n/2+2^{n-j}$. The two replacement costs are bounded by $2^{n-j}/3+(3/2)2^{-j}$ in total. This proves (2).

For a label defined by the corresponding recursion everywhere, set $n=\lfloor j/2\rfloor$ and sum from $j=2m$ onward. This bounds every tail beyond $X\ge4^m$ by $\epsilon_m(r)$, including finite pieces. It is uniform in the labels.

## 3. Identifying the infinite sum

Let $A$ be any completely invariant set, meaning $x\in A$ if and only if $Tx\in A$. The signed sums, ordered by increasing $x$, satisfy
$$
 \sum_{x\in A} h(x)=K\,{\rm dens}(A),\qquad
 \sum_{x\in A}d(x)F(x)=K\Lambda(A).                                  \tag{3}
$$
Here $\Lambda(A)$ is the logarithmic mean of $\mathbf1_A F$ as in Note 116. We already know convergence from (2). To identify the limits use $f=\mathbf1_A$ in the first case and $f=\mathbf1_A F$ in the second. In both cases the partial sum through $R$ is exactly
$$
       \sum_{\substack{R<u\le2R\\u\ {\rm even}}}\frac{f(u)}u
       -\sum_{\substack{(2R-1)/3<u\le R\\u\ {\rm odd}}}\frac{f(u)}u .
$$
This follows by summing over predecessors. At an odd predecessor $u=(2x-1)/3$ the discounted factor $b(u)/u$ equals $3/(2x)$.

Average in $\ln R$ from zero to $\ln X$. Each complete even interval contributes length $\ln2$. Each complete odd interval contributes $\ln(3/2)+O(1/u)$. The two bounded-ratio end regions and the summed $O(1/u^2)$ errors cost $O(1)$ before division by $\ln X$. Since $f(2v)=f(v)$, the even part has half the logarithmic mean, as does the odd part. The resulting coefficient is $(\ln2-\ln(3/2))/2=K$. This proves (3). Substitution of the true failure label, escape label and $F$, respectively, now gives (1).

## 4. How little depth suffices?

For a fixed finite source cutoff $Y$, let $N$ grow. The starts fall into their true components, where true membership means meeting at possibly different dates. All required meetings among the finite list are eventually observed. A start in an eventual cycle eventually reveals it. For escaping starts in a common component their shared sink advances arbitrarily far along a common orbit. In that case $F$ at the sink tends to 1 because the infinite product on an escape is positive. Thus the finite transport factor to the sink from each such $x$ tends to $F(x)$.

Consequently the limiting optimum for fixed $Y$ is a sum of positive parts over true components meeting the list, with the appropriate cycles excluded. Selecting exactly the positive components forms an invariant set $A$. By (3) and the tail bound, for $Y=4^m$ this limiting optimum is at most the limit in the table plus $\epsilon_m(r)$. For $D$ only escaping components can contribute.

It remains to control the high sources when $X$ grows with $N$. A graph built from $X$ starts supplies **extra** steps from the smaller starts because all intermediate sites through $X$ have their own $N$ edges. Write $R=\lfloor\log_2 X\rfloor$. In octave $j\le R$ use
$$
        n_j=\min\{\lfloor j/2\rfloor,\ N+\max(0,R-j-1)\}.
$$
Indeed $T^k x\le2^k x$, so after $\max(0,R-j-1)$ steps one is still within the source range when this number is positive. All these edges and the next $N$ are present. Each value of $n_j$ is taken at most four times since the first expression takes each value at most twice and the second does too. For $j\ge2m$ and $N\ge m$ all these depths are at least $m$. Summing (2) over the sources $Y<x\le X$ therefore costs at most $2\epsilon_m(r)$ uniformly, including for the optimizing labels.

On the smaller starts the labeling is feasible for the graph from $Y$ alone. Thus, for any of the maxima $G$,
$$
            G(X,N)\le G(4^m,N)+2\epsilon_m(r)
                 \qquad(X\ge4^m,\ N\ge m).                           \tag{4}
$$
Take the upper limit as both parameters tend to infinity and then let $m$ grow. Combine with (1) to prove the limits. No convergence rate for fixed $Y$ as a function of $N$ has been assumed or obtained.

## 5. Numerical checks

Run [sinks.js](../checks/sinks.js). It uses a queue to remove vertices with no remaining predecessors, adding their transported coefficients to the next site. Each initial division or discounted edge introduces less than $10^{-24}$ absolute error. The moves cannot increase the sum of absolute errors and taking positive parts is 1-Lipschitz. The script checks rounding and monotonicity with these allowances. On the small graphs it compares against 101 exhaustive choices of the independent binary sink labels in total.

| $X$ | $N$ | Vertices | Sinks | $H=E$ in this sample | $D$ |
|---:|---:|---:|---:|---:|---:|
| 4,096 | 1 | 4,779 | 683 | 0.118605082 | 0.115831547 |
| 4,096 | 16 | 6,256 | 22 | 0.002260947 | 0.002257250 |
| 65,536 | 1 | 76,459 | 10,923 | 0.069498346 | 0.069483942 |
| 65,536 | 8 | 95,414 | 1,107 | 0.008310210 | 0.008308170 |
| 65,536 | 32 | 102,835 | 96 | 0.001038932 | 0.001038702 |

The script verifies that the only observed cycle in these graphs is $1,2$, so $H$ and $E$ coincide here. The numbers are raw optima, rounded to nine decimal places. They omit the tail allowance in (1) and are **not** certified percentages.

**Open step.** Proving $H(X,N)\to0$ along even one sequence with both parameters growing would suffice. The convergence argument only identifies this limit. It gives no reason yet why every free component with substantial positive weight must disappear.
