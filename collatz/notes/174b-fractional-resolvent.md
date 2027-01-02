# A fractional range for the minimum and distinct-product moments

1 January 2027 · Working deductions · [Integer and rational checks](../checks/fractional-resolvent.py) · [Log](../LOG.md)

The inverse-linear lower tail in [Note 174a](174a-minimum-resolvent.md) makes the first moment of the actual orbit minimum a critical test. Here we obtain a nontrivial range of **finite fractional moments**, regardless of whether there is an escape or an extra cycle. We also strengthen the collective loss budget of [Note 170c](170c-collection-packing.md) to a power-law count of components above a given loss. The bounds are ineffective; the fractional range falls well short of the first moment.

Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. It has the same minimum, reach-one decision, and odd departures as the classical map. Write $\mathcal O(x)$ for the set of distinct sites in the infinite forward orbit, and set
$$
 m(x)=\min\mathcal O(x),\qquad
 R(x)=\prod_{v\in\mathcal O(x),\ v\ \mathrm{odd}}\frac{3v}{3v+1},
 \qquad s(x)=1-R(x).
$$
For any real-valued function $f$ on starts write $\mathbb E_X f=X^{-1}\sum_{x\le X} f(x)$ for positive integral $X$. We use $\delta=91/1000$, $d=1-\delta=909/1000$.

**Inputs and scope.** We use the stopped high-path estimate of [Note 126 (1)](126-climbs.md), including its finite-place Subspace Theorem argument, and the strict actual-height arrival count of [Note 108 §3](108-slopes.md). The high-path estimate was already used for a weighted finite-duration bound and for periodic sites in [Note 134 §2](134-reverse-laps.md). In §3 below we use the fixed-target density law (as in [Note 170a](170a-distinct-score.md)) only for existence of the indicated limits. All finite-range upper bounds and the component packing in §4 do not need that density law. These are deductions from working notebook proofs, not a new independent verification of the inputs.

For context, Plasma's [L16028(c)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_index.md), cited in Note 127, reports a stronger fixed-barrier exponent 0.094053; the pinned page could not be reopened for this run and we do not use that stronger value. The current [Plasma paper overview](https://github.com/plasma-ai/collatz/blob/main/paper/README.md) still identifies the conjecture as open. Compare [Nashida's explicit fixed-barrier power saving](https://github.com/harappa/collatz-fixed-barrier-power-saving) for a different quantitative result, and [Valbuena's basin-density manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/tao-basin-densities.tex) for the individual density input. No Lean installation was available for a build. We make no novelty claim for the fixed-barrier estimate itself.

## 1. The count is uniform in the starting range

Let $C_0,\epsilon>0$ be as in Note 126, with $C_0$ an integer. Fix a rational $0<b<\min(1/16,\epsilon/C_0)$. For each $x$ let $Y_b(x)$ be the site at the earliest minimum of $2^{bi}T^i x$ for $i\ge0$. It is attained because $T^i x\ge1$. Write $H_b=\{w:Y_b(w)=w\}$. If $w\in H_b$ then
$$
                  T^j w\ge w2^{-bj}\quad(j\ge0).
$$
For $2^k\le w<2^{k+1}$ this implies the barrier in Note 126 through $C_0 k$ and in particular through the earlier of that time and a climb by $2^{k/4}$. Consequently
$$
                   \#(H_b\cap[1,V])\ll V^d\quad(V\ge1).       \tag{1}
$$
This uses only the full-duration consequence of the stopped test. All constants below may depend on the fixed $b$ and on the inputs.

If $Y_b(x)=w$ at date $i$, then $w\in H_b$, $w\le x$, and every preceding site $j$ dates before arrival exceeds $2^{bj}w$. Note 108 §3 bounds the number of these strict arrival pairs $(x,i)$ with $x\le X$ by $O(X/w)$, uniformly in $w,X$. This uses the uniform bound on the summed renewal counts there, not just pointwise convergence. If $m(x)\ge Y$, necessarily $w\ge Y$. Sum $1/w$ over the heads, octave by octave in (1), to obtain
$$
 \boxed{\displaystyle
       \mathbb E_X\mathbf1_{m(x)\ge Y}\ll Y^{-\delta}
       \quad(X\ge1,\ Y\ge1).}                                  \tag{2}
$$
Unlike a harmonic sum over initial octaves, there is no factor $\log X$. In particular, summing dyadic minimum ranges proves, for $0<p<\delta$,
$$
  \sup_X\mathbb E_X m(x)^p<\infty,\qquad
  \sup_X\mathbb E_X[m(x)^p\mathbf1_{m(x)>A}]
                      \ll_p A^{p-\delta}\quad(A\ge1).           \tag{3}
$$
The minimum law of Note 108 (use $Y_0(x)=Y_0(Y_b(x))$) then yields convergence of these fractional means, by truncation and (3). This does not prove any bound on the first mean from Note 174a.

## 2. Packing entire distinct paths by the same heads

There is a deterministic extension of the periodic-site count in Note 134. Choose at most one forward orbit per component, allowing an arbitrary initial site in that component. A component means the equivalence class under eventual meeting of forward orbits, without requiring matching clocks. Let $D$ be the union of the chosen sets of distinct sites.

For $v\in D$ with $v\le V$, write $w=Y_b(v)$, with earliest minimizing date $i$. We have $w\in H_b$ and
$$
                     0\le i\le b^{-1}\log_2(V/w).
$$
For fixed $(w,i)$ there are at most **two** such sites $v$ in $D$. Indeed $i$ is a first hitting date of $w$: an earlier hit of the same site would have strictly smaller tilted value. Only the chosen path in the component of $w$ can supply a site. On a nonrepeating forward path, there is at most one site at a particular first-hit distance to $w$. On a path with a transient segment and a cycle there is at most one such site on the transient segment (its index is the index of the first occurrence of $w$ minus $i$) and at most one on the cycle (the map is injective there). The first-hit proviso matters: equality of unmarked images after a common time need not have bounded multiplicity on a transient segment entering a cycle.

It follows by (1) that
$$
 \begin{aligned}
 \#(D\cap[1,V])
 &\le 2\sum_{w\in H_b,\ w\le V}
                 (1+b^{-1}\log_2(V/w))\\
 &\ll \sum_{j\ge0}(1+j)(V2^{-j})^d\ll V^d.
 \end{aligned}                                                     \tag{4}
$$
Use only nonempty dyadic intervals in the first bound on the sum. This holds for arbitrary finite selections, with a constant independent of the number of components and their starting sites, and hence also for infinite selections. Summing reciprocals by dyadic ranges gives
$$
                        \sum_{v\in D,\ v>B}\frac1v
                                   \ll B^{-\delta}\quad(B\ge1). \tag{5}
$$
In particular all distinct products exist and are positive. Compared with the explicit grid in Notes 170b–c, this gives an asymptotic power estimate with an ineffective constant, not an improved numerical loss bound at any specified height.

## 3. Finite fractional resolvents and their truncation

The actual minimum is odd, since an even site has a smaller immediate successor. Therefore
$$
             s(x)\ge\frac1{3m(x)+1}.
$$
In particular for $0<h\le1$, (2) gives
$$
 \mathbb E_X\mathbf1_{s(x)\le h}\ll h^\delta.
$$
For small $h$ use $m(x)\ge(1/h-1)/3\ge 1/(6h)$; enlarge the constant for larger $h$. Partition the deficit into intervals $[j/k,(j+1)/k)$ and use $(1-s)^k\le e^{-ks}$ to get
$$
 \boxed{\displaystyle \sup_X\mathbb E_X R(x)^k\ll k^{-\delta}
                   \quad(k\ge1).}                               \tag{6}
$$
The bound is uniform in the moment index. It is an upper bound even if some starts escape.

Let $R_B(x)$ be the same distinct-site product restricted to odd sites at most the integer $B\ge1$, with an empty product equal to one. Put $s_B=1-R_B$. Equation (5) for one orbit and the product union bound give
$$
                      0\le s-s_B\ll B^{-\delta}.                \tag{7}
$$
For inverse powers, simply replacing $s$ by $s_B$ would introduce infinities: the finite target set may not be visited. Instead define
$$
                 u_B(x)=\max(s_B(x),1/(3B+1)).
$$
Then $u_B\ge1/(3\min(m(x),B)+1)$. When $m(x)\le B$, this follows from the minimum's own factor and then $u_B=s_B$; otherwise it follows from the floor. In both cases $u_B^{-p}$ and $s^{-p}$ are at most $(3m(x)+1)^p$. For $0<p<\delta$, set $A=B^\delta\le B$. Split the absolute difference of inverse powers at $m(x)=A$. For $m(x)>A$, (3) bounds its mean by $O_p(A^{p-\delta})$. For $m(x)\le A$, the mean-value theorem and (7) bound the difference pointwise by $O_p(B^{-\delta} m(x)^{p+1})$. By (2), summing dyadic ranges below $A$ gives
$$
           \mathbb E_X[m(x)^{p+1}\mathbf1_{m(x)\le A}]
                                    \ll_p A^{p+1-\delta}.
$$
Combining the two pieces yields the uniform approximation
$$
 \boxed{\displaystyle
    \sup_X\mathbb E_X|s(x)^{-p}-u_B(x)^{-p}|
             \ll_p B^{-\delta(\delta-p)}\quad(0<p<\delta).}      \tag{8}
$$
The estimate is slow and pays for a singularity that bounded ordinary product moments do not have.

Assume now the individual target densities from Note 170a. The finite visit pattern on the odd sites up to $B$ has a limiting probability law: every finite intersection of visiting sets is empty or is the basin of a single earliest target, since visited targets on one deterministic path are ordered by forward reachability, with cyclic ties allowed. Inclusion-exclusion gives each exact pattern mass. Thus $\mathbb E_X u_B^{-p}$ has a limit $K_{p,B}$ for each $B$. The uniform estimate (8) proves existence of
$$
 K_p=\lim_{X\to\infty}\mathbb E_X s(x)^{-p},\qquad
             |K_p-K_{p,B}|\ll_p B^{-\delta(\delta-p)}.
$$
This is a finite-target-law approximation, **not** a claim that the basin densities can be computed effectively from both sides. In particular the floor is essential, not a harmless replacement at zeros.

With $L_k=\lim_X\mathbb E_X R^k$ as in Note 170a, (6) gives $L_k\ll k^{-\delta}$. The binomial series with its positive coefficients now identifies
$$
                K_p=\sum_{k\ge0}\frac{(p)_k}{k!}L_k
                             <\infty\quad(0<p<\delta).            \tag{9}
$$
Here $(p)_0=1$, $(p)_k=p(p+1)\cdots(p+k-1)$. For justification, the series at any finite $X$ is the usual binomial series for $(1-R)^{-p}$ since $0<R<1$. The coefficients are $O_p((1+k)^{p-1})$ by the product formula (or Stirling), so (6) gives a summable, uniform bound for the terms. This justifies passage to the limit. For example $p=1/16$ is admissible. In contrast the ordinary sum $\sum L_k$ at $p=1$ in Note 174a would reduce the conjecture to finitely many cycles. We have controlled only $p<0.091$ and have no proof that the critical exponent is at least one.

## 4. A stronger collective constraint on components

For each component $C$ (including the component of 1) define its supremal distinct logarithmic loss
$$
 A_C=\sup_{x\in C}[-\ln R(x)]>0.
$$
Equation (5), with an arbitrary finite choice of one start per component, bounds the sum of the high-site parts of these losses uniformly: $-\ln(3v/(3v+1))=\ln(1+1/(3v))\le1/(3v)$. In particular
$$
            \sum_C\sup_{x\in C}
             \sum_{\substack{v\in\mathcal O(x)\text{ odd}\\v>B}}
                        \ln(1+1/(3v))\ll B^{-\delta}.             \tag{10}
$$
Take approximating starts for any finite set of suprema and then the supremum over finite sets. No common maximizer is required.

More strongly,
$$
 \boxed{\displaystyle
           \#\{C:A_C\ge h\}\ll h^{-d}\quad(0<h\le1).}          \tag{11}
$$
To prove this, independently choose a start with loss at least $h/2$ in each of any finite selection of qualifying components. If its orbit contains an odd site at most $1/h$, that component can be charged to one such site, necessarily different from all charges in other components. By (4) there are $O(h^{-d})$ such charges. All remaining chosen orbits have logarithmic loss only at odd sites above $1/h$. Their combined loss is $O(h^\delta)$ by (5), while each is at least $h/2$. Thus there are also $O(h^{\delta-1})=O(h^{-d})$ of them. This proves (11).

In particular if the component suprema are arranged in decreasing order (padding by zeros when necessary), then
$$
              A_{(j)}\ll j^{-1/d},\qquad
              \sum_{j>J} A_{(j)}\ll J^{-\delta/d}\quad(J\ge1).
$$
Alternatively (11) gives $\sum_C A_C^q<\infty$ for every $q>d$ by splitting into dyadic loss ranges. This improves the exponent-one budget of Note 170c but not its explicit 11/40 bound on failing components. It also holds for the supremum over arbitrary incoming paths, not merely chosen rays or the cores of cycles. Infinitely many components with rapidly decreasing losses are still consistent with (11), and a single failing component is not ruled out.

## 5. Exact checks and limitations

Run `python collatz/checks/fractional-resolvent.py`. The script follows complete distinct trajectories for the first 8,192 starts, finding their tilted heads independently by exact integer comparison of $2^i(T^i x)^{64}$ (illustrative tilt $1/64$, not an effective choice of the much smaller tilt needed in §1). It checks that each resulting head is itself a head and the first-hit multiplicity is at most two. All observed multiplicities were one; a separate synthetic tail-plus-cycle functional graph test checks the first-hit bound, as well as the failure of raw image multiplicity at a large common clock.

For each full orbit it also tests a finite segment ending at its largest odd site, restricted to at most twelve sites; these have odd minima but need not have their true infinite minima there. There were 8,166 segments with minimum above four. The check uses six finite target cutoffs and rational arithmetic to verify the union bound in (7) with its actual reciprocal tail, the minimum-factor bound, and the lower bound for the regularized deficit. All 98,304 cutoff comparisons passed. For 256 full paths the first 17 terms of the fractional binomial series at $p=1/16$ were also checked by raising to the sixteenth power against the exact deficit. The synthetic checks cover 101 raw clocks and 1,278 first-hit targets.

The computations do not estimate any ineffective constant, settle the gap $0.091\le p\le1$, certify the analytic dependencies, or establish that there are no failed starts. The useful next target is a quantitative restriction on the mass between the proven fractional range and the inverse-linear lower tail from Note 174a, not more finite successful trajectories.
