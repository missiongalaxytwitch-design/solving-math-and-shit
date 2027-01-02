# 176h — Global unmasked basin-merger moments and small-ancestor tail

**2027-01-02.** Extend the escaping-component collision identity of 176g to all components, including unknown periodic cycles. The ordinary-density input gives a local nonnegative expression that automatically cancels at cycle vertices without an explicit period test. Its sum is exactly a moment of a countable probability partition; equality to one is equivalent to the *classical* conjecture, including exclusion of extra cycles. A uniform small-ancestor estimate controls the contribution outside finitely many seed orbits. The corresponding weighted trace moments have an explicit extra loss term. None of the equalities to one is proved.

**Inputs and audit.** Main through 176g (62a4fcb). Read current Valbuena revision [a7275d5, basin-density source](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), in particular `prop:ct-label-laws`, `prop:ct-basin-density`, `prop:ct-weighted-density`, `prop:ct-basin-boundary` (both its small-ancestor conclusion and the fixed-basin consequence), `prop:ct-forward-components`, `thm:ct-inverse-linear-basin-floor`. The source proves the fixed-basin consequence by intersecting the finitely many small-seed forward orbits with a fixed basin; all those intersections are finite. Its small-ancestor result uses transported bounds on a fixed first-passage atom and dyadic closure, not a finite search. The component exhaustion uses tightness of global minima, not arbitrary countable additivity of natural density. We need only these cited inputs for the ordinary merger theorem; in particular it admits a different proof of the 176g collision identity without that note's binary inverse-clock limit. Rechecked recent Shaik [v1](https://hexagonmath.org/2701.00789v1); no new Fourier estimate or finite verification threshold is needed here. The weighted comparison also uses the distinct-path product tail of 175u. No new independent peer verification or local Lean executable.

## 1. Local merger expression with automatic cycle cancellation

Write $T$ for the shortcut map, $\mathcal B_y$ for its full backward basin (including $y$), $a(y)=d_{\log}(\mathcal B_y)$ for its ordinary unweighted density. These densities sum on finite disjoint unions. For each vertex $y$ one predecessor is $e=2y$ and the other $o=(2y-1)/3$ exists exactly when $y\equiv2\pmod3$. Treat the missing predecessor as a null state with $a(o)=0$. Set
$$A(y)=a(y)-a(e),\qquad B(y)=a(y)-a(o).$$
Both are nonnegative, by inclusion of backward basins. For any real $r>1$ define
$$\boxed{\Phi_r(y)=(A(y)+B(y))^r-A(y)^r-B(y)^r\ge0.}\tag{1}$$
If $y$ is nonperiodic, its predecessor basins are disjoint and cover its basin except the singleton $y$. Hence $a(y)=a(e)+a(o)$ and
$$\Phi_r(y)=a(y)^r-\sum_{Tx=y}a(x)^r.$$
For a periodic $y$, its cycle predecessor has exactly the same full backward basin as $y$; one of $A,B$ is zero. Thus $\Phi_r(y)=0$ for every periodic vertex, even if an incoming off-cycle predecessor has positive density. The same zero holds at a unary vertex. For $r=2$ the universal expression is $2A(y)B(y)$, not $2a(e)a(o)$: the latter would count spurious mergers on cycles because their predecessor basins overlap.

## 2. Fixed backward tree identity without a clock limit

Fix nonperiodic $N$. Put $L_k(N)=\{x:T^k x=N\}$, so paths are first hits and the sets are disjoint; all are finite. Finite predecessor addition gives $\sum_{x\in L_k(N)}a(x)=a(N)$ for every $k$. Each fixed integer appears at most once in the sequence of levels; hence the minimum height of a nonempty level tends to infinity. Valbuena's fixed-basin boundary estimate gives $\sup_{x\in L_k(N)}a(x)\to0$. It follows directly that
$$\sum_{x\in L_k(N)}a(x)^r
\le a(N)\left(\sup_{x\in L_k(N)}a(x)\right)^{r-1}\longrightarrow0.$$
At finite depth $K$, summing the local identity (1) gives
$$\sum_{k=0}^{K-1}\sum_{y\in L_k(N)}\Phi_r(y)
=a(N)^r-\sum_{x\in L_K(N)}a(x)^r.$$
Pass to the nonnegative limit:
$$\boxed{\sum_{y\in\mathcal B_N}\Phi_r(y)=a(N)^r.}\tag{2}$$
No inverse path clock, tilted measure, rate in depth, or assumption of an absolutely summable full basin occupation is needed.

For a hypothetical escaping component $D$, its distinct forward spine $y_j=T^j u$ has increasing backward basins exhausting $D$ and $a(y_j)\to\mu_D$ by the source's component exhaustion. From (2),
$$\boxed{\sum_{y\in D}\Phi_r(y)=\mu_D^r.}\tag{3}$$
At $r=2$ this is precisely the ordinary collision flux of 176g. Its weighted survival-flow version also follows directly by replacing $a$ by $b(x)=w_\infty(x)D_x$ on $D$: $b$ adds over predecessors, $b\le a$ gives the same fixed-basin boundary, and $b(y_j)\to d_D$. Thus the earlier collision identity itself does not need the stronger diffusive phase assertion.

## 3. Periodic entry labels and the global criterion

For a finite shortcut cycle $C$, write $D_C$ for its entire component, and define its finite set of off-cycle entry roots
$$Z_C=\{z\notin C:Tz\in C\}.$$
The backward basins $\mathcal B_z$, $z\in Z_C$, are mutually disjoint and their union is $D_C\setminus C$: each nonperiodic start has a unique last noncycle vertex before its first cycle hit. In particular
$$\sum_{z\in Z_C}a(z)=\mu_{D_C}.$$
This is a *finite* partition of the component up to a finite cycle. Each $z$ is nonperiodic, so (2) applies. Cycle terms of (1) vanish, yielding
$$\sum_{y\in D_C}\Phi_r(y)=\sum_{z\in Z_C}a(z)^r.$$

Define a countable label partition of the positive integers up to the countable cycle sets as follows: one label for each escaping component and one for each off-cycle entry tree in each periodic component. Its list of masses is $(m_\ell)_\ell$, given by $\mu_D$ and $a(z)$ respectively. The cited tight component law ensures $\sum_D\mu_D=1$. The finite partitions of each periodic component therefore give $\sum_\ell m_\ell=1$ even if there are infinitely many cycles. We have not silently discarded a potentially positive-density countable union of cycles: tightness of the component law makes the mass outside finitely many components small, and the cycles of those finitely many components form a finite set.

Taking nonnegative sums over components and using (2),(3),
$$\boxed{\mathcal C_r:=\sum_{y\ge1}\Phi_r(y)=\sum_\ell m_\ell^r\le1.}\tag{4}$$
For $r=2$ the right side is the probability that two independent draws from the limiting label law share the same label. Under independent logarithmically uniform integer sources the empirical label pair law converges to this law in TV: within any finite family of components and entry trees each label density exists, and their masses exhaust one. Precisely, the singleton cycle sources may be assigned a cemetery with limiting mass zero by the tightness just discussed. For integer $r\ge2$ this is the analogous $r$-source agreement probability.

The known shortcut cycle $1\leftrightarrow2$ has the single off-cycle entry root $4$. Its label has mass $m_1=a(4)=\mu_{\mathcal B_1}>0$. Every other nonempty component has positive mass by the cited inverse-linear floor (it contains a unit); every such periodic component contributes at least one positive entry label. Hence for any $r>1$,
$$\boxed{\mathcal C_r=1\quad\Longleftrightarrow\quad
\text{classical Collatz holds}.}\tag{5}$$
Indeed a probability vector has $r$-moment one exactly when one mass equals one, and that mass must be the positive label $m_1$. In particular the entirely unmasked quadratic criterion is
$$2\sum_{y\equiv2\ (3)}
 [a(y)-a(2y)]\,[a(y)-a((2y-1)/3)]=1.$$
Unlike the leakage criterion restricted to $\mathcal B_1$ in 175u, this uses no membership test for the basin of 1 or a periodic-vertex test. It uses ordinary basin densities, not arbitrary finite-height empirical densities.

For a quantitative comparison let $m=m_1$. From (4),
$$m^r\le\mathcal C_r\le m^r+(1-m)^r.$$
Thus $2m(1-m)\le1-\mathcal C_2\le1-m^2$. If $m\ge1/2$, the deficit is between $1-m$ and $2(1-m)$. More generally $\lim_{r\to\infty}\mathcal C_r^{1/r}=\max_\ell m_\ell$ (a maximum exists for a nonzero summable vector). No exact mass $m$ or moment value is established. In particular a lower bound less than one, however close, is not a solution.

## 4. Uniform small-ancestor tail and finite orbit truncation

Let $S_M=\bigcup_{1\le u\le M}\{T^j u:j\ge0\}$ be the forward-closed set generated by a finite interval. The source small-ancestor estimate gives
$$y\notin S_M\ \,\Longrightarrow\ \, a(y)\le\varepsilon(M),\qquad
\varepsilon(M)=O((\log M)^{-c})\to0.$$
Use $\varepsilon(M)\le1$ by clipping at one. This does not bound the heights of vertices in $S_M$.

In each component meeting $S_M$, every source eventually meets $S_M$ (coalescence with some seed orbit, including upon a finite cycle). The part outside $S_M$ partitions into backward trees rooted at the last vertex before entry into $S_M$. These roots are nonperiodic, have pairwise disjoint backward basins, and have $a\le\varepsilon(M)$. So (2) gives the sum of their $r$-moment merger masses, bounded by $\varepsilon(M)^{r-1}$ times their total ordinary basin mass. In a component disjoint from $S_M$, an escaping component has $\mu_D\le\varepsilon(M)$ by spine exhaustion; a periodic one has every off-cycle entry root of mass at most $\varepsilon(M)$. The same bound follows from (3) and the entry-tree formula. All the cut trees and untouched-component labels are disjoint sets of sources, so their total density mass is at most one (finite additivity then monotone supremum). This proves
$$\boxed{\sum_{y\notin S_M}\Phi_r(y)\le\varepsilon(M)^{r-1}.}\tag{6}$$
The bound is uniform over all integer heights and all components; it does not use phase CLTs or a growing-conductor estimate. More generally the same argument for the backward-closed set of nonperiodic vertices with $a(y)\le\eta$ gives a bound $\eta^{r-1}$ on its total flux: in a periodic entry tree cut the maximal small subtrees; in an escaping component of mass $>\eta$, all small vertices eventually reach a large vertex; components of mass $\le\eta$ are handled as whole labels.

There is also a concrete finite orbit-tail bound. Let $F_{M,L}=\{T^j u:1\le u\le M,0\le j\le L\}$. Along any forward path, $a(T^j u)$ is nondecreasing and tends to its component mass, whether periodic or escaping. At each successor,
$$\Phi_r(Tx)\le a(Tx)^r-a(x)^r.$$
For a nonperiodic successor subtract the other nonnegative predecessor power in (1); for a periodic successor the left side is zero. Therefore the sum of all future flux after the first $L$ steps of a seed is at most $\mu_{D(u)}^r-a(T^L u)^r$. Repeated terms across seeds only enlarge this upper bound. Combining with (6) gives
$$\boxed{0\le\mathcal C_r-\sum_{y\in F_{M,L}}\Phi_r(y)
\le\varepsilon(M)^{r-1}+\sum_{u=1}^M\big[\mu_{D(u)}^r-a(T^L u)^r\big].}\tag{7}$$
For fixed $M$ the second term tends to zero with $L$. This specifies the order of limits and a controlled off-orbit tail. It does not supply an effective uniform convergence rate along the finitely many spines, or a computable exact density oracle. The component masses on the right are still unknown. A related finite cut uses one nonperiodic root $N_i$ in each of finitely many **distinct labels** with mass $m_i$ from §3: their full basin flux sums to $\sum_i a(N_i)^r$; the remaining flux is at most $r(1-\sum_i a(N_i))$ by $m^r-t^r\le r(m-t)$ on $[0,1]$. At finite depth $K_i$ add the exact omitted term $\sum_{x\in L_{K_i}(N_i)}a(x)^r$ in each selected tree, from (2). Distinct labels matter for this estimate.

One corollary of the same small-ancestor theorem is a global structure statement for the ordinary densities. For any $\eta>0$, choose $M$ with $\varepsilon(M)<\eta$. Every $y$ with $a(y)>\eta$ lies on one of the finitely many seed paths. In each periodic component these paths contain only finitely many vertices; in each escaping component their union differs from one eventual spine by finitely many vertices. Since the spine density tends monotonically to its component mass, the high-density set, up to finitely many terms, consists exactly of tails of one spine in each escaping component of mass $>\eta$ (none if its mass equals $\eta$). All such components must meet $S_M$. In particular the positive subsequential limits of $a(n)$ as $n\to\infty$ are exactly the escaping masses $\mu_D$, and zero is always a subsequential limit (multiples of three have zero basin density). The analogous positive limit values of $D_n$ are exactly the escaping weighted masses $d_D$, since $D_n\le a(n)$ and $D_n\to d_D$ along their spines. This latter statement is about the first-hit $D_n$, not $g(n)/n$ on periodic vertices where a return factor may be large. These are stronger descriptions of the exceptional sets than a limsup criterion alone, but do not rule out an exceptional spine.

## 5. Weighted first-hit merger and loss identity

For each positive $x$ use $D_x$ as in the source and $c(x)=3x/(3x+1)$ on odd input, one on even input. At a nonperiodic target the first-hit weights concatenate and
$$D_y=\sum_{Tx=y}c(x)D_x.$$
Set the nonnegative local weighted merger at a nonperiodic vertex to
$$\Psi_r(y)=D_y^r-\sum_{Tx=y}(c(x)D_x)^r,$$
and zero at periodic vertices. Equivalently, at a binary branch use the moment expression on the two arguments $c(e)D_e,c(o)D_o$ only if $A(y)B(y)>0$, else zero. This is equivalent because either zero basin mass forces $D=0$, and the projection eliminates a periodic branch automatically. Define edge loss $\ell_r(x)=(1-c(x)^r)D_x^r$. For nonperiodic $y$ we have
$$\Psi_r(y)=D_y^r-\sum_{Tx=y}D_x^r+\sum_{Tx=y}\ell_r(x).$$
The local merger expression in two nonnegative arguments is increasing in each for $r>1$. Since $c(x)D_x$ is the density of first-hit prefix weight to $y$ from the basin of its predecessor $x$, it lies between $a(x)/P_0$ and $a(x)$ by distinctness; thus $P_0^{-r}\Phi_r(y)\le\Psi_r(y)\le\Phi_r(y)$ at every vertex.

The fixed-root telescoping proof in §2 applies with $D_x\le a(x)$ to dispose of the final level powers. It yields
$$\sum_{y\in\mathcal B_N}\Psi_r(y)=D_N^r+
\sum_{x\in\mathcal B_N\setminus\{N\}}\ell_r(x).$$
All relevant leakages are summable globally: $\ell_r(x)\le r D_x(1-c(x))$, and the nonperiodic odd first-hit losses have sum at most one by telescoping each source path, finite-set density addition and monotone supremum (175u). For an escaping component, exhaust by the spine basins with $D_{y_j}\to d_D$ and nested sets $\mathcal B_{y_j}\setminus\{y_j\}$ exhausting the same component. For a periodic component, apply the fixed-root formula at each entry root. Consequently
$$\boxed{\sum_{y\ge1}\Psi_r(y)=
\sum_{D\,\mathrm{escaping}}d_D^r+\sum_C\sum_{z\in Z_C}D_z^r
+\sum_{x:\,Tx\,\mathrm{nonperiodic}}\ell_r(x).}\tag{8}$$
Here an odd entry root's edge into the cycle is intentionally excluded from the last sum: the first-hit density $D_z$ stops before that correction. In a classical component the right side is $D_4^r$ plus the losses along all nonperiodic-to-nonperiodic edges. Thus the weighted merger total need not be one even under classical convergence.

There is a stronger relative comparison off the finite seed-orbit set: any first-hit prefix to $y\notin S_M$ lies wholly above $M$ (otherwise $y$ would be in $S_M$). By 175u its correction product lies in $[e^{-\tau(M)},1]$ uniformly. Applying this separately to each predecessor density in the merger gives
$$0\le\sum_{y\notin S_M}(\Phi_r(y)-\Psi_r(y))
\le(1-e^{-r\tau(M)})\varepsilon(M)^{r-1}.\tag{9}$$
This is an additional controlled joint ordinary/weighted tail, not a relation forcing either total to a prescribed value. Any strict upper bound on the deficit sufficient to prove it zero still requires new mathematical input; the sums here do not turn finite evidence into a convergence proof.

## 6. Reproducible finite algebra controls

Run `python global-merger-check.py > global-merger-check.out` in `collatz/checks`. Five finite killed binary inverse trees, with separate formal labels and rational synthetic leaf masses totaling one, test the local projected moment expression, boundary-diagonal correction, weighted prefix loss, maximal small-subtree bound and forward-path tail bound at powers 2,3,4. The root-4 tree is separately attached to the real shortcut cycle 1↔2 to verify exact cycle cancellation (the naive sibling product there would be nonzero). There are 1,400 nodes, 3,138 local moment checks, and 165 cutoff checks; all pass exactly. Copies of the finite trees are not asserted to be different actual Collatz components. These are algebraic tests only. The new criterion and estimates rely on the cited basin-density and boundary theorems; no independently verified proof or counterexample.
