# A uniform product gap using every distinct visited site

1 January 2027 · Explicit integer certificate, occupation law and moment test · [Checks](../checks/distinct-score.py) · [Log](../LOG.md)

The reciprocal product over **distinct** odd sites visited by a positive orbit behaves differently from the product with repetitions used in [Notes 116](116-components.md) and [139](139-reciprocal-law.md). It remains positive even on a cycle. We obtain a uniform gap separating visits to 1 from failures of either kind, conditional only on the published finite verification for the gap itself. The corresponding limiting moments can be written using individual basin densities rather than a marked renewal law. We do not establish the moment upper bound needed to settle Collatz.

## 1. A deterministic gap

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Write $\mathcal O(x)=\{T^i x:i\ge0\}$ for the set of distinct visited positive sites. Define

$$
 R(x)=\prod_{\substack{v\in\mathcal O(x)\\v\ {\rm odd}}}\frac{3v}{3v+1},
 \qquad R_Y(x)=\prod_{\substack{v\in\mathcal O(x)\\v\ {\rm odd},\ v\le Y}}\frac{3v}{3v+1}.                    \tag{1}
$$

An eventually periodic orbit's distinct visited set is its preperiod followed by a single lap, whereas an escaping orbit's sites are all distinct. Both can therefore be treated with the same packing argument.

**Gap.** Assuming the [published verification below $2^{71}$](https://doi.org/10.1007/s11227-025-07337-0) (Barina, 2025; see also the [verification project](https://pcbarina.fit.vutbr.cz/)), every positive start satisfies exactly one alternative.

* If it reaches 1, $R(x)\le3/4$.
* If it fails to reach 1, $R(x)>4/5$.

The first assertion follows from the factor at 1, included once. Every site of a failing path is above $2^{71}$, since that power of two itself reaches 1. For the second assertion we give an explicit bound on the sum of logarithmic losses over distinct odd sites exceeding that height. No assumption about the rate at which an individual orbit escapes is needed, and nontrivial cycles are included. The published finite verification is an input; we have not repeated it here.

## 2. The sharpened packing calculation

In a finite list of consecutive distinct positive sites, let $n_m$ count all sites through $2^m$, and $o_m$ count the odd ones. For $m\ge1$ and $1\le r\le m$, define

$$
 j_{m,r}=\min\{j\ge0:3^j>2^{m-r}\},\quad
 A_{m,r}=\sum_{j\ge j_{m,r}}\binom mj,\quad
 B_{m,r}=\sum_{j\ge j_{m,r}}\binom{m-1}{j-1},
$$

with the sums ending at $m$. The parity-word bijection modulo $2^m$ and the comparison with $v-2^m\le0$ give $T^m v\le 3^{J_m(v)}$ for $1\le v\le2^m$. In fact the difference after following the same parity word from $v-2^m$ is $3^{J_m(v)}$, and the other site is nonpositive. Discard at most the last $m$ sites of the distinct list; every other site with image at most $2^{m-r}$ has a distinct such image within the list. All the remaining sites have at least $j_{m,r}$ odd bits in their word, including a first odd bit when we count only odd sites. Thus

$$
 n_m\le n_{m-r}+m+A_{m,r},\qquad o_m\le n_{m-r}+m+B_{m,r}.          \tag{2}
$$

This works even if the large sites are interspersed with small ones. Compared with [Note 107 §2](107-density.md), use the independently bounded odd count and minimize over a few values of $r$. Explicit integer upper arrays suffice:

$$
 N_0=O_0=1,\qquad
 N_m=\min\left(2^m,\min_{1\le r\le\min(3,m)}(N_{m-r}+m+A_{m,r})\right),
$$
$$
 O_m=\min\left(2^{m-1},\min_{1\le r\le\min(3,m)}(N_{m-r}+m+B_{m,r})\right).
$$

The upper bounds apply to the entire distinct visited set by passage through finite prefixes. For $M\ge0$, a summation by parts avoids counting a site in every dyadic bin at the largest reciprocal:

$$
 \begin{aligned}
 \sum_{\substack{v\in\mathcal O(x)\\v\ {\rm odd},\ v>2^M}}\ln(1+1/(3v))
 &\le \frac13\int_{2^M}^\infty
    \frac{\#\{v\in\mathcal O(x):v\ {\rm odd},2^M<v\le t\}}{t^2}\,dt\\
 &\le \sum_{m>M}\frac{O_m}{3\cdot2^m}.
 \end{aligned}                                                       \tag{3}
$$

Here each reciprocal is exactly its integral from that site's height to infinity; on $(2^{m-1},2^m]$ the count in the integrand is at most $O_m$, and the integral of $t^{-2}$ is $2^{-m}$. This factor of two improvement over using $2^{1-m}$ for every site is important numerically.

For a simple analytic tail, put $\rho=39/40$ and $q=2\rho=39/20$. Since $3^5<2^8$, the threshold $j_{m,1}$ is greater than $5(m-1)/8$. The weighted binomial bound yields

$$
 A_{m,1}\le 3^m2^{-5(m-1)/8}<2q^m.
$$

The last inequality follows from $(3/2)^8<32\rho^8$. Also $m\le q^m$ for $m\ge1$ by induction (start with 1 and 2). Using $r=1$ in (2) gives

$$
 N_m\le1+3\sum_{i=1}^m q^i<8q^m.
$$

Hence for any integer $L\ge M$ the series in (3) is bounded by the finite rational sum through $L$ plus $(8/3)\rho^{L+1}/(1-\rho)$. With $M=71,L=512$ the exact checker certifies that the sum is less than $107/500$:

| Part | Approximate value (display only) |
| --- | ---: |
| Integer recurrence, levels 72–512 | 0.213023746069 |
| Analytic remaining upper bound | 0.000244003793 |
| Total upper bound | 0.213267749862 |

Taylor's elementary inequality $\ln(1+u)>u-u^2/2$ for $u>0$ gives $\ln(5/4)>7/32>107/500$. Thus any orbit remaining above $2^{71}$ has $-\ln R(x)<\ln(5/4)$, as required. This argument includes an entire lap of any hypothetical extra cycle. It also shows for every $M$ that the product truncation error is uniformly bounded by

$$
 0\le R_{2^M}(x)-R(x)\le
 \sum_{m>M}\frac{O_m}{3\cdot2^m}
 \le \frac{8\rho^{M+1}}{3(1-\rho)}.                               \tag{4}
$$

The finite bound and all-start gap use no density estimate. The last, coarser bound works uniformly for all $M$ and tends to zero, so (1) is well defined even without knowing whether an orbit is periodic.

## 3. A finite-target law and its limiting moments

For this and the following sections use existence of the individual natural basin densities $d_v=d(B(v))$, where $B(v)=\{x>0:v\in\mathcal O(x)\}$, from Valbuena's [basin-density manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/tao-basin-densities.tex). The current manuscript states the densities and uniform unit floor and reports formal proof bundles. We checked its statements and formal scope, not a local Lean replay. Use the invariant-set density law of [Note 108](108-slopes.md) and [Note 116](116-components.md) for the density of entire components and their countable unions.

For a finite target set $S$ of odd sites through $Y$, contract mutually reachable targets to single classes (these may include several sites of a cycle). For every class $C$, let $B_C$ be the common basin and $d_C$ its density. Follow the orbit from the class to the next different class of $S$, if there is one. The finite directed graph on classes is acyclic with outdegree at most one. A class with cycle sites has no downstream class. For each $C$, the classes $D$ whose next class is $C$ have disjoint basins. The density of starts whose **first** target class is $C$ therefore equals

$$
                  \alpha_C=d_C-\sum_{D\to C}d_D.                  \tag{5}
$$

The no-hit mass is $1-\sum_{C\ \mathrm{terminal}}d_C$, since distinct terminal basins are disjoint. Once a start reaches a first target class, the set of all targets it ever visits is determined by that class and the downstream graph. Thus every truncated product $R_Y$ has a natural limiting finite atomic law, with at most $|S|+1$ atoms, whose masses are computed by (5). There is no need to reason about all $2^{|S|}$ possible membership masks. This formula uses the actual reachability graph, which is not claimed to be uniformly decidable on arbitrary finite target sets.

Using (4), the averages of any Lipschitz function $f$ of these scores differ from the corresponding truncated averages by at most the Lipschitz constant times the tail bound, uniformly in the sampling cutoff. By uniform approximation on $[0,1]$ the same limiting probability law exists for all continuous functions. Equivalently the distributions converge weakly. We do not assert convergence at an atom's boundary from weak convergence alone. In particular for positive integers $k$,

$$
 L_k=\lim_{X\to\infty}\frac1X\sum_{x\le X}R(x)^k
$$

exists, and the error between $L_k$ and the finite-target $k$th moment is at most $k$ times (4). This is a uniform truncation rate, not a convergence rate for the individual basin densities.

Write $p=d(B(1))$ and $b=1-p$. From the gap,

$$
 (4/5)^k b\le L_k\le (3/4)^k(1-b)+b.
$$

In particular $\max(0,(L_k-(3/4)^k)/(1-(3/4)^k))\le b\le(5/4)^kL_k$. Every nonempty failing component contains a unit after an odd step, and its basin has positive density by the unit floor. Thus $b=0$ is equivalent to the full conjecture. We obtain the following equivalent moment test:

$$
 \boxed{\text{Every positive orbit reaches 1}\quad\Longleftrightarrow\quad
             L_k\le(3/4)^k\text{ for every positive integer }k.}    \tag{6}
$$

In fact, if $b>0$, $(4/3)^k L_k\ge b(16/15)^k\to\infty$. This includes possible extra cycles and does not presume their absence. The missing step is a useful upper bound on the moments, not the existence of those limits. The test is not currently an algorithm for proving or disproving Collatz, because finite-target graph and density inputs are not computed with certified errors by this note.

## 4. Occupation and the quadratic bound for both kinds of failure

Define $w_v=1/(3v+1)$ and $\ell_v=\ln(1+1/(3v))$. Since each distinct visited site contributes just once, (3) supplies a uniform tail for the additive losses. Taking density limits first at a finite cutoff, then using that tail, proves

$$
 \lim_{X\to\infty}\frac1X\sum_{x\le X}-\ln R(x)
            =\sum_{v\ {\rm odd}}d_v\ell_v.                      \tag{7}
$$

The same identity holds on any completely invariant set $E$, with sums restricted to starts and sites in $E$ and normalization still by $X$. The error from sites above $2^M$ in the restricted infinite sum is bounded by $d(E)$ times (3). The corresponding identity with $w_v$ in place of $\ell_v$ is obtained in the same way by using the sum of those weights over the visited set. Unlike the raw unweighted occupation trace, these weighted sums have an explicit uniform tail; this does not estimate the missing unweighted trace coefficient in Valbuena's work.

For a single component $E$, improve (7) by the disjoint-spare argument of [Note 168a](168a-branch-budget.md). At each distinct odd departure $y$ the other predecessor of $Ty$ is $a=3y+1$, a unit. The basins of the spares off the full orbit are mutually disjoint, and lie in $E$. On a purely escaping orbit all spares are off the orbit. On an eventually periodic orbit, among the odd departures in its preperiod and one lap, at most one spare can be on the full orbit. Indeed the only target with two distinct actual predecessors in this list can be the entry site to the cycle, when the preperiod is nonempty. Its two predecessors have opposite parity, and exactly one of them can be counted as an odd departure. All other targets have only one actual predecessor in the list, including for a start already on a cycle. This accounts for the closing edge of the lap as well as the entry edge.

With the same unit density lower constant $c>0$ of Note 168a, the off-orbit spares have reciprocal sum at most $d(E)/c$, by disjointness. If the on-orbit even spare occurs, it is a unit with $B(a)\subseteq E$, so $1/a\le d(E)/c$. Consequently for any $x\in E$,

$$
 \sum_{v\in\mathcal O(x),\ v\ {\rm odd}}w_v\le 2d(E)/c.
$$

The factor 2 can be replaced by 1 for an escaping orbit or a start on a cycle. Since $1-R(x)\le\sum w_v$ and $\ell_v\le4w_v/3$, this gives two bounds on the actual failure set $F$ (escaping or entering any additional cycle):

$$
 \begin{aligned}
 0\le b-\lim_{X\to\infty}\frac1X\sum_{x\le X,\ x\in F}R(x)
       &\le 2c^{-1}\sum_{E\subseteq F}d(E)^2\le 2b^2/c,\\
 \sum_{v\in F,\ v\ {\rm odd}}d_v\ell_v
       &\le (8/(3c))\sum_{E\subseteq F}d(E)^2\le 8b^2/(3c).
 \end{aligned}                                                       \tag{8}
$$

The limits on any invariant union use the same finite-target law or the uniformly convergent weighted sums. For the first line, component-restricted limits exist by (5) with no-hit mass $d(E)-\sum d_C$ and uniform approximation; the countable sum is justified by the countable invariant density law of Note 116 and the bound $0\le R\le1$. This extends the small-failure comparison to cycles, which have zero remainder in the earlier infinite product but a positive distinct-visit product. It retains the density inputs and provides no upper bound forcing $b=0$.

## 5. Reproduction

Run `python collatz/checks/distinct-score.py --cutoff 262144`. The recurrence certificate uses exact integers and fractions, computes each binomial tail independently from Pascal rows and the binomial coefficient formula, and enumerates all relevant parity words through length 12 as a further check. It verifies the analytic constants and the rational inequality below $107/500$. The printed decimals are not used to decide any claim.

Ten complete trajectories, including $27$, $77031$ and $2^{127}-1$, exercise the packing arrays and check that the distinct-site product equals the product stopped at 1 times $3/4$. The finite-target test independently computes visited masks and a first-hit graph, checks (5) for every target, compares exact rational product histograms and additive reciprocal costs, and directly replays a sample of starts.

| Starts | Odd target ceiling | Occupied first-hit atoms | Distinct finite products |
| ---: | ---: | ---: | ---: |
| 262144 | 255 | 128 | 123 |
| 262144 | 1023 | 512 | 487 |

All assertions passed. The large published verification is separate from these limited controls, and no formal Lean build was performed. The gap, law and occupation identities do not prove that any counterexample exists or that none does. The next target is an inequality on the limiting moments or raw occupation trace that actually forces the failure mass to vanish.
