# A compactified component-energy maximizer and a finite-graph upper certificate

1 January 2027 · [Exact controls](../checks/component-energy-frontier.py) · [Log](../LOG.md)

This is a separate unrestricted-orbit increment, not a continuation of the finite cycle-shape census. We study the energy in [Wang, *Optimal Inverse Histories and Component Energies for the Collatz Map*, 27 December 2026, §§1.3, 5.3](https://hexagonmath.org/2612.09500v1). In particular, Wang's Proposition 5.3 gives attainment on each phase tail of an escaping component, but does not assume attainment over its entire component. We give a compactified attainment statement, an infinite-branch Bellman reduction, and a different finite upper certificate for the total extra-component energy. The latter requires only forward edges that have actually been observed, not successful completion of the corresponding trajectories.

The collective parity packing is prior work: see [Note 170c](170c-collection-packing.md), Note 170a, and the fixed-denominator theorem cited in Wang §1.5. We make its uniform high-state error explicit in a form convenient for the graph construction. Wang's [verification index](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/optimal-histories/verification.md) reports Lean 4 proofs of its numbered results and explicitly leaves Collatz open. We read the relevant statements and verification index, not a local Lean kernel replay. No priority claim for the elementary graph/compactness deductions.

## 1. Uniform high-state error for an injective forward collection

Let $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers and $e(x)=\log(1+1/(3x))$. On an escaping component $D$ put
$$
 E(x)=\sum_{j\ge0}e(U^jx),\qquad F_D=\sup_{x\in D}E(x).
$$
By an escaping component we mean a weak component of the positive odd functional graph with no cycle. Any two members eventually meet (possibly at different times); every forward orbit is injective. In a periodic component the selected energy is just the sum on its cycle, not on its incoming trees. Write $\Delta$ for the sum of the cycle energies other than the fixed point 1 and the $F_D$ of all escaping components. This is Wang's extra-component energy. It is zero iff classical Collatz holds.

Choose any number of the disjoint cycles away from 1 and at most one forward ray from each escaping component, or replace any such ray by an injective two-sided path. Their union $S$ is forward closed under $U$, and $U|_S$ is injective. Interpolate the even steps of the shortcut map $T(2v)=v,\ T(2v+1)=3v+2$ between its consecutive odds. This gives a positive forward-closed set $S'$ on which $T$ is injective: different odd edges leading to the same intermediate even value would lead to the same next odd and violate injectivity of $U$; within each individual edge all intermediate even values are distinct. We can allow infinitely many components; each counting interval is finite.

Let $N_m,O_m$ be upper bounds on the number of all and of odd sites of $S'$ at most $2^m$, respectively. Set $N_0=O_0=1$. For $0\le l<m$, put $j(l)=\min\{j:3^j>2^l\}$. Then valid recursive choices are
$$
\begin{aligned}
 N_m&=\min\left(2^m,\min_{0\le l<m}\left[N_l+\sum_{k\ge j(l)}\binom mk\right]\right),\\
 O_m&=\min\left(2^{m-1},\min_{0\le l<m}\left[N_l+\sum_{k\ge j(l)}\binom{m-1}{k-1}\right]\right).
\end{aligned} \tag{1}
$$
Indeed the first $m$ shortcut parities of $x\in[1,2^m]$ are shared by $x-2^m\le0$. The latter stays nonpositive and affine subtraction gives $T^m x\le3^k$ where $k$ is the number of odd parities. For $k<j(l)$ the images are in $S'$ at most $2^l$, all distinct by injectivity. The other parity words are counted once each modulo $2^m$, with the odd words starting in 1. The full-period parity bijection follows inductively since changing a lift by $2^r$ at known length $r$ changes the endpoint by the odd value $3^k$. There is no final-window loss because $S'$ is forward closed. This is the collective version of the earlier packing argument.

For an explicit geometric remainder, take $l=m-1$. Since $3^5<2^8$, the retained words satisfy $k>5(m-1)/8$. Weight their count by $2^{k-5(m-1)/8}$ to bound it by $2^{5/8}(3/2^{5/8})^m<2(39/20)^m$ (the last base comparison is an exact eighth-power inequality). Induction/summing the geometric progression gives $N_m\le8(39/20)^m$. With $B=2^M$, summing by parts in dyadic shells and using $e(x)\le1/(3x)$ yields, uniformly in the chosen collection,
$$
 \boxed{\sum_{x\in S,\ x>B}e(x)\le \tau(M,L):=
 \sum_{m=M+1}^{L}\frac{O_m}{3\cdot2^m}
 +\frac{320}{3}\left(\frac{39}{40}\right)^{L+1}} \qquad(L\ge M). \tag{2}
$$
For clarity, if $C_m$ counts the selected odd sites in $(B,2^m]$, the crude shell estimate is $\sum (C_m-C_{m-1})/(3\cdot2^{m-1})=\sum C_m/(3\cdot2^m)$; the boundary term tends to zero by the geometric envelope. Thus (2) holds for arbitrary distinct rays, not just rays with all sites above $B$; no distribution of a single path's parities is asserted. Also $\tau(M,L)\le(320/3)(39/40)^{M+1}\to0$ uniformly as $M\to\infty$. All its terms are rational. The code obtains the following illustrative upper bounds with $L=1024$ (decimals only for display):

| $M$ | $\tau(M,1024)$ |
|---:|---:|
| 20 | 1.8011990533 |
| 71 | 0.2130237679 |
| 128 | 0.0234535754 |
| 256 | 0.0002095735 |
| 512 | 0.000000021822 |

These are not claimed to improve the specialized floor-aware constants of Note 170c. Their use here is the uniform tail tending to zero without a convergence floor or any assumption on how long a path takes to reach the cutoff.

## 2. An escaping component has a maximizing path in a compactification

Assume $D$ escapes. Regard each forward ray in $D$ as its vertex membership indicator in $\{0,1\}^{D}$. A coordinatewise limit of rays is either empty, a complete forward ray, or a full two-sided injective path. Indeed a nonempty limit is forward closed (membership of a vertex forces membership of its successor); any two vertices of the limit are comparable under forward iteration, since both eventually occur in the same approximating ray. There is no cycle in $D$, so the resulting total ancestry order is a chain with consecutive forward iterates. If it has an earliest vertex it is exactly that vertex's ray. Otherwise every member has a predecessor in the chain, unique by comparability and absence of cycles. The chain is then two-sided. Conversely any two-sided path is a coordinatewise limit of rays begun at its successively earlier vertices; the empty set is approached by starting farther and farther along any escaping ray. These assertions involve only the countable discrete vertex set, not a probability model.

Every sequence of ray membership indicators has a convergent subsequence by diagonal selection on the countable coordinates. For the limit just described, its energy is continuous under that convergence: the sum below $2^M$ is eventually exactly the same as the limit's sum, and (2) controls the omitted energy of each approximant and of the limit. In particular, a sequence of forward rays with energies tending to $F_D$ has a subsequence converging to a path of energy exactly $F_D>0$. It cannot be the empty limit. This proves:
$$
 \boxed{F_D\text{ is a maximum over forward rays and full two-sided paths in }D.} \tag{3}
$$
A two-sided path's energy is at most $F_D$ because its earlier and earlier forward subrays have energies increasing to the full sum. If a maximizing path has an earliest odd vertex $v$, then $3\mid v$: otherwise there is a positive odd predecessor $(2^a v-1)/3$ for arbitrarily large exponents $a$ of the correct parity, and prepending it strictly increases the energy. Consequently when Wang's supremum over ordinary starts is not attained, it **is** attained by a two-sided path, whose vertices tend to infinity separately in both time directions (all vertices distinct). When it is attained, there is a maximizing forward ray rooted at a multiple of 3. This permits both possibilities and does not establish which, if either, occurs in a hypothetical extra component.

The same argument works with a prescribed vertex $y\in D$: restrict to rays containing $y$, a closed membership condition. Their limit paths still contain $y$, so the supremal strict-past energy
$$
 I(y)=\sup_{U^k x=y}\sum_{i=0}^{k-1}e(U^ix)
$$
is attained by a possibly infinite backward history. We subtract the common future energy $E(y)$, which is finite by (2).

There is a genuine maximum, not merely a supremum, in the predecessor Bellman equation (if there are no predecessors, $I(y)=0$):
$$
 I(y)=\max_{p:Up=y}\{e(p)+I(p)\}. \tag{4}
$$
For another proof of the maximum assertion, the strict pasts through distinct immediate predecessors of $y$ are disjoint. Otherwise the same vertex would have two forward histories to the first arrival at $y$; there can be no repeated visit to $y$ in an escaping component. For each cutoff $B$ only finitely many such branches can contain any vertex $\le B$. Every other branch's strict-past energy is at most $\tau(M,L)$ by (2) applied to the entire ray containing that finite history, and then taking the supremum. Thus $e(p)+I(p)\to0$ outside finite predecessor sets. If $y$ has at least one predecessor $p_0$, choose $M$ with $\tau(M,L)<e(p_0)$. Every maximizer must then pass through some odd vertex at most $2^M$ in its strict past. In particular the potentially optimal immediate predecessors are a finite subset of the last predecessors of $y$ on the forward paths of these bounded vertices. This is a finite candidate reduction **in principle**, not a terminating algorithm to discover all such arrivals. Unknown arrivals from bounded vertices may take arbitrarily long. It neither provides a strictly better history against every permanent winner nor excludes an optimal two-sided path.

## 3. A finite graph upper certificate for the total extra energy

Fix $B=2^M$. Start a finite directed graph with all positive odds $\le B$ as vertices and retain any finite collection of verified forward edges $u\to U(u)$, adding their endpoints. Include $1\to1$. All low vertices have weight $w(u)=1+1/(3u)$ except that $w(1)=1$; all other vertices have weight 1. Every graph vertex has outdegree at most one. Each weak graph component has either a unique sink (outdegree zero), or a discovered directed cycle. A selected injective forward collection from §1 has the following constraint in this graph:

* In a sink tree, it can contain low vertices on only one of the paths to that sink. If two incomparable branches were selected, their paths merge along observed edges; injection of the selected forward map at their first merger would be violated.
* In a component with a discovered cycle, it can contain only vertices of the cycle, not vertices of incoming branches: the true component is periodic, and we select just the cycle (none for the trivial cycle).

For each sink take the largest product of weights along any directed path to it; for each discovered cycle take the product of its cycle-vertex weights (ignore all incoming tree weights). Let $P_B(G)$ be the product of these factors. This is an exact rational computable by a leaf-to-sink dynamic program, then a traversal of the remaining discovered cycles. Each vertex is processed once, with rational multiplication and comparison (no claim of constant bit cost). The constraints above yield the simultaneous upper bound
$$
 \boxed{\Delta\le \log P_B(G)+\tau(M,L).} \tag{5}
$$
To justify the supremum across components, apply the bound to any finite collection of cycles and chosen escaping rays. The log product of their low weights is bounded by $\log P_B(G)$ and the sum of their high energies by (2). Approximate each involved $F_D$ by an actual ray and then take the supremum over finite families. Hence (5) includes all escaping components and extra cycles, not just the finitely many observed paths. Neither published numerical convergence nor an external analytic hypothesis is needed.

Adding actual edges can only decrease $P_B(G)$: the finite graph bound is the maximum over subsets of low vertices compatible with the two constraints. These constraints persist upon any extension. In particular incomparable branches witnessing a merger cannot later become simultaneously members of one directed path: if completed by a return cycle, at most one of those branches lies on the cycle. A discovered cycle will always remain a cycle. Thus one may extend any sinks without recomputing certified past trajectories. The independent brute implementation in the checker enumerates all low-vertex subsets obeying these constraints and compares its product with the dynamic program.

### Exact eventual value at fixed cutoff, without a known stabilization time

Define the truncated energy $\Delta_B$ by using only vertices $\le B$ in each extra cycle's sum, and taking, separately for each escaping component $D$, the maximum of the truncated energies of its forward rays (zero if it misses the cutoff). Add these quantities. Only finitely many components meet the cutoff. Every truncated maximum is attained on some low vertex's ray, since the set of low vertices is finite and the earliest visited low vertex determines the rest of the low history. By nonnegativity and (2),
$$
 0\le\Delta-\Delta_B\le\tau(M,L). \tag{6}
$$
For the second inequality, select full rays nearly maximizing each $F_D$ as in (5), so their low sum is no greater than $\Delta_B$.

Now extend every current graph sink one true odd step in each round, retaining all observed edges. For each low vertex, its forward path is exposed to arbitrary finite depth as the number of rounds grows, or its already-discovered cycle is known. In every periodic component meeting the cutoff the graph eventually sees the cycle and all low trajectories joining it. In each escaping component meeting the cutoff every pair of its finitely many low rays eventually merges, and every actual forward relation between its low vertices is eventually recorded. There is therefore a finite round after which the graph sink tree for these low vertices encodes exactly their comparabilities. The maximum product there is the ray's truncated maximum. Graph components from different true components can never join. It follows that
$$
 \boxed{\log P_B(G_t)\downarrow\Delta_B,\quad
 \text{with eventual exact equality for each fixed }B.} \tag{7}
$$
Here eventual equality is existential; we have no criterion certifying that a given round is the last change. In particular an unresolved sink is not evidence of escape. For a single decreasing upper approximation to $\Delta$ one may take the running minimum of the upper bounds in (5) for all $M\le t$ at round $t$ (for instance $L=\max(1024,M)$). By (6)–(7), its limit is exactly $\Delta$. The logs can be enclosed with rational errors tending to zero and the running minimum taken over those upper enclosures instead. Thus this gives a forward-observation alternative to Wang's inverse-record approximation; it requires only exact edge replays and a uniform tail. **Showing that the limit is zero remains precisely the unresolved global question.** There is no uniform depth at fixed $B$ furnished by the graph DP.

## 4. Controls and limits

Run `python collatz/checks/component-energy-frontier.py`. All comparisons of graph products, the parity histogram tests, scale counts and geometric tails use integers or exact rational values. The test on 480 small synthetic functional graphs reveals one edge at a time, enumerates every compatible vertex subset after each addition, and checks the DP and monotonicity (2,640 comparisons). Synthetic cycles are not assertions of Collatz cycles. Six actual bounded seed sets with cutoffs 32 through 32,768 require 211 aggregate sink-extension rounds and record 34,805 exact edges; all settle at the known trivial cycle. For the largest cutoff, before those arrivals were all resolved, the low product bound drops from about 4.94747 to 1.01436 after eight rounds with 270 unresolved sinks. It reaches exactly 1 at round 47. This is a useful example of upper-bound improvement from mergers rather than waiting for every start to terminate. The initial product counts all seeds individually. The checker separately enumerates all 8,190 parity representatives at lengths 1 through 12 and recovers both parity-count histograms, verifies the geometric envelope through scale 1,024, and evaluates (2) exactly.

The compactification and graph bounds concern arbitrary escaping paths and both types of nontrivial component, but supply no vanishing estimate for the limiting extra-energy mass. The controls are finite mathematical/implementation checks, not an independent human proof audit or a Lean formalization. Neither an extra cycle nor an escaping integer is exhibited or ruled out by these new results.
