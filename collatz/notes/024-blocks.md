# How often can one sum occur along a Collatz path?

1 January 2027 · Working proof · [Exact checks](../checks/blocks.py) · [Log](../LOG.md)

Pick a sum $S$. Mark every value $x$ in a trajectory for which $S-x$ also appears. How many marks can there be?

[Note 023](023-multiplicity.md) bounded the number of pairs between two short stretches. If there are a thousand stretches, that leaves roughly half a million comparisons between stretches. Here we count all matches together. The key is that matches sharing a stretch must obey the same system of equations.

## 1. Result

Let $T(x)$ be $x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Take $N$ consecutive **distinct** positive states $x_0,\ldots,x_{N-1}$ and an integer $S\ge2$. Put

$$r_N(S)=\#\{(i,j):0\le i,j<N,\ x_i+x_j=S\},
\qquad B=2+\frac{N}{\log_2 S}.$$

We count ordered pairs, including any double. The proposed bound, with an absolute implied constant, is

$$\boxed{\quad r_N(S)\ll B(\log_2 B)^2.\quad} \tag{1}$$

The previous bound was $O(B^2)$. We always have $r_N(S)\le N$ by uniqueness of the partner. For $S\ge2^{\sqrt N}$ the new estimate is $O(\sqrt N\,\log^2(2N))$. For $S\ge2^{cN}$ with fixed $c>0$ it is $O_c(1)$.

In particular, **if at least a fixed fraction $\delta>0$ of the states have partners, then $\log_2 S=O_\delta(\log^2 N)$ for sufficiently large $N$.** Indeed $B\le N+2$, so (1) forces $B\gg_\delta N/\log^2 N$ and the additive 2 can be absorbed. No lower growth hypothesis is needed.

Two separate paths of $N$ distinct states each work as well, with one member of each pair on each path. More generally take two lists, each made of at most $b$ windows of diameter at most $c\log_2 S$ steps. Require distinctness within each list. There are $O_c(b\log^2(2b))$ matches between lists. We give the parameter choices in §2.

**Scope.** The argument gives a restriction on repeated sums. A hypothetical escape or a single lap of a cycle could obey it. Nothing here forces the number of marks to be large. The estimate can be weaker than $N$ at polynomial values of $S$.

## 2. From states to short blocks

Write $R=\lceil20\log_2 B\rceil$ and $D=\lfloor(\log_2 S)/(100R)\rfloor$. Split each list into blocks of at most $D+1$ consecutive states, keeping the two copies separate. For a single path of $N$ states the total number of block vertices satisfies

$$w=2\lceil N/(D+1)\rceil\le 2+200RB,\qquad w<2^R.$$

The second inequality follows from $B\ge2$, $R\le21B$ and $2^R\ge B^{20}$. In the more general window version choose $B=2+b(1+c)$ and split windows individually. Then $w\le2b+200Rbc\le 202RB<2^R$. If $D=0$ the count is at most $w$ and we are done.

Join a left and a right block for each pair with sum $S$. Parallel edges are allowed. At a given block every incident edge uses a **different site**, since a partner in the other list is unique. For a site at date $s$ from a block start $X_v$, with $p$ odd departures so far, write

$$x=aX_v+e,\qquad a=3^p2^{-s},\quad 2^{-D}\le a\le2^D,\quad 0\le e\le 2^D.$$

These follow by composition. The largest offset after $s$ steps is at most $(3/2)^s-1$. Also $0\le p\le s\le D$, and the change in $p$ between two sites is at most their distance in dates.

Remove matches having a value below $S2^{-4D}$. This loses at most $w$ edges. The opposite site lies in $(S(1-2^{-4D}),S)$. Two such sites in one block would differ by at least $2^{-D}S(1-2^{-4D})-2^D>S2^{-4D}$, using the intervening nonidentity multiplier $3^q/2^h$ at distance $1\le h\le D$. Its distance from 1 is at least $2^{-D}$. Here and below $S\ge2^{100RD}$. On every remaining incident vertex,

$$Z_v=X_v/S\ge2^{-6D}.$$

Indeed $2^D X_v+2^D\ge S2^{-4D}$.

**A dense part of small radius.** Suppose $m>0$ edges remain. Delete vertices of current degree strictly below $m/w$ until none qualify. Fewer than $m$ edges can disappear, so some graph survives. In this graph take balls about any surviving vertex. For some $0\le j<R$, the ball of radius $j+1$ has at most twice as many vertices as the ball of radius $j$, since $2^R>w$. Every edge incident to the smaller ball lies in the larger. Counting the smaller ball's degrees gives at least $mn/(4w)$ edges in the larger ball, where $n$ is its vertex count.

We will show this ball has $O(n\log(2n))$ edges. Then $m=O(w\log(2w))$, which yields (1) since $w=O(B\log B)$.

## 3. An exact system on the ball

For every edge with slopes $a,b$ at vertices $u,v$ we have

$$|a Z_u+b Z_v-1|\le2^{D+1}/S.$$

**Claim.** There are positive rational numbers $Y_v$ on the ball such that simultaneously

$$aY_u+bY_v=1 \quad\text{on every edge}.\tag{2}$$

Take a spanning tree rooted at the center with depths at most $R$, and put $L=RD$. Start with $F_0(z)=z$ at the root, then propagate $F_v=(1-aF_u)/b$ from parent to child. Write $F_v=A_v z+C_v$. The denominators of both coefficients divide $6^L$, since each step multiplies by $a/b$ or adds $1/b$, each a product of powers of 2 and 3 with exponents in $[-D,D]$. Expanding along the path gives

$$|A_v|\le2^{2L},\qquad |C_v|\le R2^{2L}\le2^{3L},
\qquad |F_v(Z_0)-Z_v|\le 2^{4L}/S.$$

For the error, each step multiplies the previous error by at most $2^{2D}$ and adds at most $2^{2D+1}/S$. Thus the accumulated error is at most $2R\,2^{2L}/S$.

Substitute the forms into each edge equation. Multiply by $H=6^{(R+1)D}\le2^{6L}$ and write the result as $Pz=Q$. Both $P,Q$ are integers. With $M=2^{16L}$ the bounds above give

$$|P|,|Q|\le M,\qquad |PZ_0-Q|\le M/S.$$

Indeed the unscaled residual is at most $(2^{D+1}+2^{D+1+4L})/S$. Any row with $P=0$ has $Q=0$. For any two rows,

$$|P_1 Q_2-P_2 Q_1|\le2M^2/S<1.$$

The determinant vanishes by integrality. If any $P\ne0$ use $z=Q/P$ from that row, otherwise take $z=Z_0$. Then $|z-Z_0|\le M/S$. Setting $Y_v=F_v(z)$ gives (2), and

$$|Y_v-Z_v|\le(2^{2L} M+2^{4L})/S\le 2^{19L}/S<2^{-6D}.$$

This proves positivity. The fitted numbers need not be the true starts divided by $S$.

## 4. A matching at each binary split

For a nonzero rational $r$, let $\nu_\ell(r)$ count powers of the prime $\ell$ in its numerator minus those in its denominator. A 2-unit has $\nu_2=0$, so it has an odd numerator and odd denominator. Such fractions have well-defined residues modulo powers of two.

Discard edges for which either term in (2) has $\nu_2=0$. This costs at most $n$ edges, since $\nu_2(aY_v)=\nu_2(Y_v)-s$ is distinct at the sites of a block. On any remaining edge the two valuations must be equal and negative. Otherwise their sum could not have valuation zero. Write their common value as $-t$. With $U_v=Y_v/2^{\nu_2(Y_v)}$ we have

$$3^pU_u+3^qU_v=2^t,\qquad t\ge1.\tag{3}$$

Here $U_u,U_v$ are positive 2-units. The label $t$ is distinct on edges incident to the same vertex. Its differences there are exactly the differences of the dates $s$.

**Counting lemma.** Suppose a graph on $n$ vertices has rational values $W_v$ with odd denominators, and each edge $uv$ has a positive integer label $t=\nu_2(W_u-W_v)$ distinct at each end. Then there are at most $n\log_2 n$ edges.

Group vertices successively by residues modulo $2,4,8,\ldots$. An edge of label $t$ crosses the split of its residue class modulo $2^t$ into two classes modulo $2^{t+1}$. At that split, all such edges form a matching, meaning no two use the same vertex. Charge one unit per edge to the endpoint in the smaller child, breaking ties consistently. A charged vertex sees its class size at least halve, so it pays at most $\lfloor\log_2 n\rfloor$ times. Equal vertex values cause no problem since no edge joins them.

**When does the lemma apply?** Orient (3) from $u$ to $v$ and give this direction weight $p-q$, with reverse weight $q-p$. Call a set of edges balanced if the directed sum of weights around every cycle is zero, including cycles of two parallel edges. Then we can choose integer potentials $d_v$ with $d_u-d_v=p-q$ by propagating along a spanning forest. After multiplying (3) by $3^{d_u-p}=3^{d_v-q}$ and changing signs on one side of the bipartite graph, the numbers $W_v=\pm3^{d_v}U_v$ satisfy the counting lemma. Each balanced set therefore costs $O(n\log(2n))$ edges.

**A test for balance.** On any cycle with labels at least $h\ge3$, reduce (3) modulo $2^h$. Each step gives $U_v\equiv-3^{p-q}U_u$. Every cycle has even length, and $U_u$ is invertible, so $3^K\equiv1\pmod{2^h}$ for the cycle weight $K$. Thus either $K=0$ or $|K|\ge2^{h-2}$. For odd $j>0$, $\nu_2(3^j-1)=1$, and for even $j>0$ it equals $2+\nu_2(j)$, by factoring successive differences of squares. Negative $K$ gives the same conclusion after inversion. It is enough to test simple cycles, which have length at most $n$.

We cannot declare all cycles balanced. In the first example of §7, two surviving parallel edges have weights 0 and 2 and labels 3 and 6. Their cycle weight has magnitude $2=2^{3-2}$, exactly the first exception allowed by the test.

## 5. An elementary bound that already improves the quadratic estimate

Here is a short route using just §4. It establishes (1) with an extra factor $1+\log^*_2 N$ on a single path, where $\log^*_2$ is the number of iterated base-two logarithms needed to reach 1 or less. Section 6 removes this factor, independently of §5.

Take $M_0=\lceil16\log_2(2n)\rceil$ and $M_{i+1}=2^{\lfloor M_i/2\rfloor}$. Labels $t\le M_0$ cost at most $nM_0$. For $M_i<t\le M_{i+1}$, the change in odd count between any two incident edges in the band is at most the change in their dates in absolute value, hence at most $M_{i+1}$. Regrouping a cycle sum by vertices gives $|K|\le n M_{i+1}<2^{M_i-2}$ on simple cycles. The whole band is balanced.

Once $M_{i+1}\ge\min(D,N)$ the same argument applies to **all** $t>M_i$, since even if the labels themselves are enormous the local date range is at most $\min(D,N)$. As $M_{i+2}\ge2^{M_i}$, there are $O(1+\log_2^*N)$ bands. Applying the counting lemma to each and using §2 proves the stated elementary estimate.

## 6. The uniform bound

We now prove $O(n\log(2n))$ for all edges of (3) with no dependence on the range of labels. We use a theorem on linear forms in logarithms only at the last step.

### Separate the powers of 3

If the terms in (3) have equal $\nu_3$, then $p-q=\nu_3(U_v)-\nu_3(U_u)$. All such edges form one balanced graph. For every other edge the smaller valuation is zero since the right side is a 3-unit. Orient from the term of valuation zero to that of positive valuation. Make separate source and target copies of vertices, so that each side has a fixed role. Write $m'$ for the number of vertices in this new bipartite graph, at most $2n$. Empty graphs need no further work.

Strip the power of 3 from each vertex value. Each edge now reads $A_s+3^{k_0}C_d=2^t$ for a source $s$, a target $d$ and $k_0>0$, with $A_s,C_d$ fixed positive 2-units of 3-valuation zero. Remove the smallest-label edge at each source. Every remaining edge then has $A_s<2^{t-1}$. At each remaining target set $k_*=\min k_0$ over its **remaining** edges, put $V_d=3^{k_*} C_d$ and write $k=k_0-k_*$. Thus

$$A_s+3^k V_d=2^t,\qquad
2^{t-1}<3^k V_d<2^t,\qquad 0\le k<t.\tag{4}$$

At the minimizing edge $V_d>2^{t-1}\ge1$, proving the last inequality on $k$ everywhere. Also $\nu_3(V_d)\ge0$. Both endpoints remain 2-units. The weights of §4 are now $-k$ from source to target. Distinctness of incident $t$ persists.

### When a component first determines its values

Insert edges of (4) in order of increasing $t$, breaking ties arbitrarily. Use the full graph of edges inserted so far for every decision. A connected component is **free** if its equations have more than one rational solution and **fixed** otherwise. Solutions always exist by (4).

In a free component, the homogeneous equations $a_s+3^k v_d=0$ have a nonzero solution. Its entries are all nonzero by connectivity. Propagating around a cycle shows its weight is zero. Conversely, when all cycle weights vanish one can propagate a nonzero homogeneous solution from any chosen vertex. Thus free is equivalent to balanced on a connected component. Once fixed, a vertex stays fixed, since any newly connected values are determined along paths from it.

Classify each insertion as follows.

1. If the resulting component is free, put the edge in a first set. The whole first set is balanced. For any cycle in it, its last inserted edge saw the complete cycle in a free component.
2. If the resulting component is fixed and some vertex first becomes fixed, charge one edge to such a vertex. There are at most $m'$ of these insertions.
3. All remaining edges joined two vertices that were already fixed. These are the only edges still to count.

For each fixed vertex $v$ let $T_v$ be its label at first fixation. For a positive reduced rational $a/b$ put $H(a/b)=\log_2\max(a,b)$. At the moment of fixation the component has a unique solution, so we may take a square system of linearly independent rows. All coefficients and right sides are integers of magnitude at most $2^{2T_v}$ by (4). Cramer's rule and the determinant expansion give the bound

$$H(A_s)\ \text{or}\ H(V_d)\ \le 2m'T_v+m'\log_2 m'\tag{5}$$

for the vertex in question. This bound stays valid because the vertex value no longer changes.

### Group the remaining edges by size

Let $F_0=(10^8 m')^{12}$, and $F_{i+1}=F_i^2$. Labels $t<4+\lceil\log_2(2m'F_0)\rceil$ cost $O(m'\log(2m'))$ by distinctness. Between that cutoff and $F_0$ (exclusive) every simple cycle has weight of magnitude at most $m'F_0$, so the balance test applies. Each later band

$$F\le t<F^2,\qquad F=F_i,$$

is also balanced since $m'F^2<2^{F-2}$. Summing a bound involving every vertex over all bands would lose uniformity. Instead, call a vertex in the band early if $T_v<F^{1/3}$, and recent otherwise. On a third-set edge every recent endpoint satisfies $F^{1/3}\le T_v<F^2$. Any given $T_v$ meets this condition in at most three bands, since the band starts square each time. By (5) every early value has $H\le\sqrt F$.

Edges between recent vertices in this band cost at most $r\log_2(2m')$ by the counting lemma, with $r$ the number of recent vertices incident to third-set edges in the band. We claim there are no edges between early vertices and at most one edge to an early neighbor per recent vertex in this band.

### Exclude repeated contacts with early vertices

For any positive rational $V$ of height $H(V)\le\sqrt F$ and integers $|a|,|b|\le F^2$, the following holds whenever the expression is nonzero.

$$\log_2 |3^a 2^b V-1|>
-10^{12}(1+2\ln F)\sqrt F>-F/4.\tag{6}$$

Use [Matveev's theorem as stated by Bravo and Luca, Theorem 4](https://cs.uwaterloo.ca/journals/JIS/VOL17/Bravo/luca37.pdf#page=5) in degree one with the three rationals $3,2,V$, exponent bound $F^2$ and height parameters $2,1,\sqrt F$. These dominate both natural logarithmic heights and absolute logarithms. The constant after converting to base two is at most $1.4\cdot30^6\cdot3^{4.5}\cdot2/\ln 2<10^{12}$. The second inequality holds already at $F=10^{96}$ and the ratio $(1+2\ln F)/\sqrt F$ decreases thereafter.

* **Both vertices early.** Equation (4) gives $|3^k2^{-t}V_d-1|=2^{-t}A_s\le2^{\sqrt F-F}$, positive and too small by (6).
* **Two early sources at one target.** Write $z_i=3^{k_i}2^{-t_i}V_d=1-A_{s_i}2^{-t_i}$ for these two edges. Each lies between $1-2^{\sqrt F-F}$ and 1. Their ratio $3^{k_2-k_1}2^{t_1-t_2}$ differs from 1 because $t_1\ne t_2$. Its distance from 1 is at most $2^{1+\sqrt F-F}$, contradicting (6) with $V=1$.
* **Two early targets at one source.** By (4), $k_i\log_2 3>F-1-\sqrt F$, so $k_i>F/4$. Subtract the equations at their common source. Since $\nu_3(V_{d_i})\ge0$, we get $\nu_3(2^{t_1}-2^{t_2})>F/4$. But for $j=|t_1-t_2|\in[1,F^2)$, $\nu_3(2^j-1)$ is zero for odd $j$ and $1+\nu_3(j)$ for even $j$. The latter follows by writing $2^j=4^{j/2}$ and factoring successive differences of cubes. Both are at most $1+2\log_3 F$.

These exclusions prove the claim. Since $\sum r\le3m'$ over the bands, the total cost is $O(m'\log(2m'))$. Adding back all previous sets and deletions proves the desired $O(n\log(2n))$ on the ball. Section 2 now gives (1).

## 7. Examples and reproducibility

Run the [Python check](../checks/blocks.py) from the repository root with assertions enabled.

```sh
python -B collatz/checks/blocks.py
```

* For $a=2^{4100}$ start two independent windows at $339+448a$ and $99+128a$. At the sum $438+576a$ their matches are $(0,0),(3,4),(6,7)$. Section 3 gives the unique fitted starts $7/9,2/9$. After the zero-valuation deletion in §4 the two labels are 3 and 6, with weights 0 and 2.
* Nineteen independently started blocks with one step each make an 18-edge chain. This tests the free root case. An additional pair checks the near-endpoint deletion.
* The script checks both prime valuation identities for exponents through 2,048. On abstract binary cubes through dimension 10 it checks the matching argument directly. A synthetic graph for (4) exercises all three insertion cases. Its 101 vertices give 48 first-set edges, 48 edges first fixing vertices and 12 edges joining vertices already fixed.

These finite checks test parts of the proof. They do not verify the asymptotic result or Matveev's theorem. The paper [A uniform power saving for the additive energy of Collatz trajectories](https://rstation.ai/problems/collatz/papers/357) studies the sum of the squares of the multiplicities over all totals. The question here is the largest possible count at one prescribed total, including totals that grow rapidly with path length. For a related graph method using a different arithmetic ingredient, see [Schwartz on unit distances, §2](https://arxiv.org/pdf/1211.4948). Neither paper is an input to (1). This is a working proof with no claim of priority or formal verification.

**Next question.** For sums of polynomial size in $N$ this argument can lose to the elementary bound $N$. Can the parity words of the two reflected values $x$ and $S-x$ give a saving there?
