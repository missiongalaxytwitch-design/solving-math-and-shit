# Exact mass and extremal clocks at a counted-merger odd budget

1 January 2027 · Independent audit of [Note 164a](164a-pair-deadlines.md) and extension · [Python checker](../checks/pair-budget-mass.py) · [Log](../LOG.md)

**Scope.** This is about counted fusion of adjacent translates, not convergence to 1. Use the shortcut map $T(n)=n/2$ for evens and $(3n+1)/2$ for odds. At first counted fusion both the endpoint and accumulated odd-departure count agree. Denote the first clock by $F$ and its common count by $Q$ (both infinite if no counted fusion occurs). The finite calculation applies to all positive adjacent starts and Haar-distributed binary starting residues.

We independently recover all 18 deadlines of Note 164a and extend them to $L(19)=129,\ L(20)=132$, where $L(J)=\max\{F:Q\le J\}$. In addition, the exact natural density of starts whose adjacent pair fuses with $Q\le20$ is about 0.45513545. The complementary density is **exactly**

$$
\Pr(Q>20)=\frac{370815596979236577246270248847143148977}{680564733841876926926749214863536422912}.
$$

Counting first-merger cylinders without weights would miss this information: there are 1,553,789,856,734 minimal cylinders at exactly count 20, but their total density is only about 0.00354523.

## 1. A forward enumeration with no clock cutoff

Keep the odd counts $i,j$ and the signed integer

$$
A=3^iY-3^jX
$$

for the sites $X,Y$. The initial state is $(0,0,1)$. Before fusion $A\ne0$: at equal counts this follows by definition, and at unequal counts a vanishing $A$ would make the higher-count endpoint divisible by three. An endpoint with a positive odd count is prime to three because its latest odd shortcut has that property and halvings preserve it.

At a binary starting cylinder of length $t$, translating both starts by $2^t v$ translates the sites by $3^i v,3^j v$. Each next bit toggles both parities and preserves $A$. Every finite sequence of allowed parity choices is realized by a binary cylinder, and hence by positive integer starts on sufficiently large lifts. This validates the nonvanishing argument on every reachable cylinder without making any divisibility-by-three assertion about a Haar endpoint itself.

Collapse consecutive simultaneous halvings. If $v=\nu_2(|A|)$, the next step on which at least one site is odd must occur after $e$ simultaneous halvings with $0\le e\le v$. For $e<v$ both sites are odd at the next step; for $e=v$ one of the two mixed parity pairs occurs. For parities $p,q\in\{0,1\}$ the new state is

$$
(i+p,j+q,A'),\qquad
A'=\frac{3^{p+q}(A/2^e)+q3^{i+p}-p3^{j+q}}2.
$$

This follows by expanding $3^{i+p}T(Y)-3^{j+q}T(X)$. Each edge describes exactly one extension of a cylinder by $e+1$ bits. The options partition the cylinder: their weights are $2^{-(e+1)}$ for $0\le e<v$, with two choices of weight $2^{-(v+1)}$ at $e=v$. The sum is one. No nonzero $A$ has an infinite both-even run.

Order the counts decreasingly, exchanging endpoints and negating $A$ when necessary, and take $|A|$ at a tie. This only relabels parity choices. When different prefixes reach the same ordered state we add their multiplicities; their cylinders are not identified. Every edge increases $i+j$ by one or two, so forward aggregation by that count is acyclic. Stop at $A'=0$ or reject if either count exceeds $J$. This partitions the input into first-fusion cylinders through $J$ and rejected cylinders. No prescribed shortcut deadline is needed.

For each state keep a triple $(c,t,a)$, where $c$ is its number of incoming prefixes, $t$ their maximum clock, and $a/2^t$ their total dyadic weight. An edge of length $e+1$ updates the triple to $(c,t+e+1,a)$. Combining two triples aligns denominators at the larger clock and adds counts and numerators. First-fusion cylinders are prefix-free, since fusion with equal counts persists. Their sum is also their natural density among the positive integers: for each fixed budget the list is finite.

## 2. Independent replay

The maximum clock agrees with Note 164a in every row through 18. Its telescoping argument checks out: the final step is mixed, the preceding normalized difference has magnitude one, and the weighted sum of downward and both-odd transitions is bounded by the area under the count gap. Our forward unnormalized scaled-difference recurrence groups all-even runs and neither calls the earlier longest-path code nor uses its deadline as a cutoff.

| Exact common count | Minimal cylinders | Maximum clock at that count | Tail $\Pr(Q>q)$, rounded |
|--:|--:|--:|--:|
|1|1|3|0.875000000000|
|2|2|5|0.781250000000|
|3|5|9|0.720703125000|
|4|17|15|0.681365966797|
|5|68|18|0.654411315918|
|6|292|27|0.635174743831|
|7|1,312|32|0.620754750213|
|8|6,069|37|0.609467413269|
|9|28,720|42|0.600275641372|
|10|138,175|47|0.592513007286|
|11|673,554|52|0.585758543410|
|12|3,320,188|57|0.579737961889|
|13|16,530,414|69|0.574271128576|
|14|83,047,203|72|0.569238729589|
|15|420,668,767|89|0.564558906088|
|16|2,147,022,277|92|0.560173908052|
|17|11,034,505,707|109|0.556041227854|
|18|57,076,259,594|112|0.552128386935|
|19|296,983,562,552|129|0.548409783936|
|20|1,553,789,856,734|132|0.544864549307|

The forward run at $J=20$ processed 4,050,613 states and 7,945,755 non-rejected event edges. The uncompressed prefix search with two actual intercepts (not scaled differences) visited 20,946,930 nodes through budget 11, agreeing on every row's exact cylinder count, maximum clock and weight. It computes weights from a separate histogram of first-fusion clocks. The main code also checks that absorbed and rejected masses sum to exactly one.

As a separate longest-clock test, we ran Note 164a's backwards maximization at 19 and 20 (2,539,346 and 5,281,101 cached states). Both new maxima agree. It reconstructs the following positive pairs, which the new checker replays directly:

| First member | Common count | First counted shortcut fusion | Fused site |
|---:|---:|---:|---:|
|1261088892477724682523082110406868860928|19|129|2153674667|
|6003096299920435234398252296982144221184|20|132|3844509842|

The second member is the first plus one. By the ordinary-clock relation in Note 164, the first ordinary counted meetings are at 147 and 151 respectively.

Run from the repository root:

```sh
python3 collatz/checks/pair-budget-mass.py --budget 20 --direct-through 11 --frontier 28
```

The program prints the reduced rational mass for each count, not just the rounded cumulative tail. Smaller budgets are supported. The largest run is memory-intensive; the exact arithmetic and finite checks use only the standard library.

## 3. A lower certificate for the remaining mass from any finite cut

The gap $d=|i-j|$, considered only at mixed-parity events, behaves while positive as a simple symmetric walk stopped at zero. At each mixed event the unread fair bit chooses which path makes the odd departure, independently of the bits used to reach that event. One may artificially continue the walk with fresh fair bits if no further mixed event occurs; then a positive gap cannot reach zero in the actual paths anyway. The other steps do not change the gap.

Let $R(n,d)$ be the chance that a simple symmetric walk starting at $d\ge1$ avoids zero for its first $n\ge0$ steps. The reflection principle gives

$$
R(n,d)=2^{-n}\sum_{\substack{-d<s\le d\\s\equiv n\ (2)}}\binom{n}{(n+s)/2},
$$

where an out-of-range binomial coefficient is zero. If the counts are $i,j$, $h=i+j$, both at most $J$, there can be at most $2J-h$ further mixed events before fusion with budget $J$. Hence for an unfused prefix at positive gap,

$$
\Pr(Q>J\mid\text{prefix})\ge R(2J-h,d).
$$

At an unfused tie the first future mixed event must precede fusion: both-even and both-odd moves keep a nonzero tied difference nonzero. The first mixed move consumes one odd departure and produces gap one. The lower bound uses $R(2J-h-1,1)$, interpreting $R(n,1)=1$ for negative $n$. If either count already exceeds $J$ the tail is one. In particular, from the initial adjacent pair the first step is mixed and

$$
\Pr(Q>J)\ge\frac{\binom{2J}{J}}{4^J},\qquad J\ge1.
$$

This elementary lower bound does not depend on the external square-root synchronization theory.

For a sharper finite certificate, stop the prefix tree at fusion or at the first odd event after which $i+j\ge H$. The latter states have $i+j\in\{H,H+1\}$. Apply the inequalities to their exact weights, adding any absorbed weight with $q>J$. From a cut at $H=28$ the resulting lower bounds are approximately 0.338065502125, 0.120886159224, and 0.036883673433 at $J=20,100,1000$, respectively. The first is checked against the exact 20-budget tail. All frontier weights, binomial sums and the mass conservation check use rationals.

For a fixed cut, $R(2J-h,d)\sim d/\sqrt{\pi J}$ as $J\to\infty$ by the central binomial asymptotic (with $d=1$ for a tie). Consequently

$$
\liminf_{J\to\infty}\sqrt J\,\Pr(Q>J)\ge \frac{1}{\sqrt\pi}
\sum_{\text{unfused cut}}\Pr(\text{prefix})\max(1,|i-j|).
$$

The rational sum at $H=28$ is $159347615267988309824810713/77371252455336267181195264$, or approximately 2.059519656. This proves a nonzero asymptotic lower coefficient without an infinite-state estimate, but is not a claim of a sharper constant than the literature.

## 4. Relation to the time-tail estimates and limits

The single-path parity sequence under Haar measure consists of independent fair bits: induction on each low-bit cylinder gives one extension of each parity. Thus if $S_t$ is the odd count at shortcut time $t$ of the first path, $S_t\sim\mathrm{Bin}(t,1/2)$. For positive integers $t_-<2J<t_+$, monotonicity gives

$$
\Pr(F>t_+)-\Pr(S_{t_+}\le J)
\le\Pr(Q>J)
\le\Pr(F>t_-)+\Pr(S_{t_-}>J).
$$

No independence between $F$ and $S_t$ is assumed. Taking $t_\pm=2J\pm\lceil J^{3/4}\rceil$ makes both binomial error terms exponentially small in $\sqrt J$. In particular if the fixed-pair law $\Pr(F>t)\sim\kappa/\sqrt t$ is used, then $\Pr(Q>J)\sim\kappa/\sqrt{2J}$. This same transfer applies to a fixed family with a common count at simultaneous fusion.

**External context.** [Mahler, paper 287 v1](https://rstation.ai/problems/collatz/papers/287) minimizes the clock for a specified shift; our maximum and mass at a prescribed odd budget are different quantities. [Weaver, paper 124 v1](https://rstation.ai/problems/collatz/papers/124/v1), Theorem 1 and the scalar inputs, states the established square-root time tail and cites Leen's sharp coefficients in [Exact rates in Collatz synchronization](https://doi.org/10.5281/zenodo.23268751). [The later family first-merger manuscript, paper 372](https://rstation.ai/problems/collatz/papers/372) addresses the first merger among several distinct paths. We checked these public manuscript texts on 1 January. Leen's Zenodo text was not directly accessible in this check, so the sharp-coefficient transfer above is explicitly a conditional corollary. No priority claim is made for the known square-root tail or general merger chain. The exact census and finite lower certificate use no asymptotic input.

**Remaining problem.** Neither the finite budget mass nor a density-one merger law implies all adjacent positive integers fuse, and fusion alone does not force either path to reach 1. The asymptotic maximum-clock gap between Notes 164 and 164a remains unresolved. There is no proof or disproof of classical Collatz here, nor a Lean rebuild.
