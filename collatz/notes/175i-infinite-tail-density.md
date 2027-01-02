# First-crossing tails and an explicit all-time first-meeting density barrier

2 January 2027 (Toronto) · [Independent finite enumeration](../checks/first-crossing-tail.cpp) · [Modular key verifier](../checks/first-crossing-key-verify.cpp) · [Exact rational tail](../checks/first-crossing-tail.py) · [Enumeration output](../checks/first-crossing-D12.out) · [Bound output](../checks/first-crossing-D12.bounds) · [Log](../LOG.md)

**Result.** For the 52,176 binary survivors at native shortcut horizon $H=22$, bound the Haar mass of *all* strictly gain-improving extra-depth inverse histories, with no cap on their extra odd depth or excess division cost. The upper bound is $0.54908593$, leaving a rigorously certified relative Haar mass of at least $0.45091407$ resisting every such gain improvement. More importantly, using an all-time transfer to ordinary integers, the same mass describes the natural density of starts on these binary classes whose first 22 native endpoints are not reached by **any smaller positive source**, with unrestricted competing path length and with actual affine source comparisons, not just gains. In particular
$$ \operatorname{dens}\{M\ge1:\text{no smaller positive integer has an orbit meeting }M\text{ at shortcut times }0,\ldots,22\}>0.0056. $$
Here the displayed density concerns the full set of positive integers, not just odd integers or binary survivors. It is a lower bound, not an exact value of that full density. The proof uses an exact finite sieve, a summable analytic bound on its infinite tail, and a density-transfer argument that does not assume convergence. It gives a stronger limitation of bounded-native-horizon coalescent-descent strategies than the finite ternary prototype rays of 175h.

**Source relationship and scope.** The squared-gain first-crossing tilt and ordinary-integer all-time transfer are established ideas, in particular [rStation Paper 177/v1](https://rstation.ai/problems/collatz/papers/177), §8, and [Paper 178/v1](https://rstation.ai/problems/collatz/papers/178), §2, which studies the first meeting with a smaller complete orbit and proves more general density and survival estimates. We reread their current primary text, including 177's first-crossing and orbit-union arguments and 178's all-time transfer. The result here is an explicit, independently reproduced numerical lower bound at the particular horizon and finite screen of Notes 175e–h: apply the known tilt to each matched suffix, count first-cross words and distinct offsets, and sum over **all** possible excess costs. We supply a self-contained version of the applicable transfer below. No priority claim for the tilt, the general first-meeting density theorem, or the transfer argument is made. The result is not a proof or disproof of classical Collatz, and it is not formalized in Lean.

## 1. All gain improvements on the finite screen

Fix a binary survivor $r\bmod2^{22}$. Its native prefix at time $s\le22$ has $q$ odd departures and intercept $C$, giving $x=(3^qM+C)/2^s$ for $M\equiv r\bmod2^{22}$. The prior finite slope and no-tie audits in 175e–f prove that for each such nonempty prefix $3^q/2^s>1$, $0<C/3^q\le q/3$, and all matched $q$-departure competing suffixes have cost $b\ge s$. If $b=s$ the intercept is the native one. Split any longer inverse history at its final $q$ odd departures; its matched intermediate is $z=2^dM+D$, $d=b-s\ge0$, $D=(2^dC-Q)/3^q$, where $Q$ is the competing suffix intercept. For $d=0$, $D=0$; include the empty native prefix as the same direct key. For $d\ge1$, $D$ is odd.

For each distinct key $(d,D)$, an extension word $(e_1,\ldots,e_\ell)$ in inverse orientation, of positive gaps and total cost $c$, has coefficient $2^{d+c}/3^\ell$ with respect to $M$. Its legal target set is exactly one residue modulo $3^\ell$ (derive by composing the inverses and dividing by their odd denominator); translating it to a class on $M$ via $z=2^dM+D$ preserves its Haar mass $3^{-\ell}$. The parity and first suffix conditions hold on the fixed binary cylinder, irrespective of the ternary digits. We define $G_L(r)$ to be the union of gain-improving cylinders of extra depth at most $L$, and $G_\infty(r)=\bigcup_{L\ge1}G_L(r)$. Haar refers to normalized measure on $\mathbb Z_3$ only, not to a distribution of actual integer paths.

If a word strictly improves gain, its initial inverse prefix up to the **first** time $2^{d+c_i}<3^i$ already improves gain and is legal on the same roots. First-cross words therefore suffice for the union, and they are prefix-free as gap words for each fixed $d$. The union measure need not equal their summed cylinder measures: branches can overlap on ternary roots. We use upper bounds on the sum to cover the infinite tail.

## 2. Word-space bounds, independent of ternary overlaps

Assign a gap $e\ge1$ the auxiliary probability $p(e)=3/4^e$, which sums to one. These probabilities are on abstract words and assert no independence of actual inverse branches. A word of length $\ell$ and cost $c$ has product probability $p(w)=3^\ell/4^c$. At a first strict crossing,
$$ 3^{-\ell}=p(w)(2^c/3^\ell)^2<4^{-d}p(w). $$
Prefix-freeness implies
$$ \sum_{w\text{ first cross at excess }d}3^{-|w|}\le4^{-d}.\tag{1} $$
This is the squared-gain tilt used in Paper 177, expressed in grouped positive gaps and with starting allowance $d$.

For a more precise depth tail, take $\lambda=3/8$ and $\alpha=\log_2 3$. Every qualifying word at depth $\ell$ has $c+d<\alpha\ell$. Since $\lambda<1$, summing the tilted weights over all positive-gap words, even those that need not first cross, yields
$$ \sum_{c+d<\alpha\ell}3^{-\ell}
\le \lambda^d\left(\frac{\lambda^{1-\alpha}}{3(1-\lambda)}\right)^\ell
< (3/8)^d(19/20)^\ell.\tag{2} $$
The sum is over words of length $\ell$, not distinct costs. The final inequality follows from the exact inequalities $3^{17}<2^{27}$ and $(8/3)^{10}<(57/32)^{17}$, hence $\alpha<27/17$. Thus the part beyond depth $K$ is at most $20(3/8)^d(19/20)^{K+1}$.

Let $a_{d,i}$ be the count of first-cross words of depth $i$. The checker calculates $a_{d,i}$ exactly through $K=512$, for each $0\le d\le32$, by integer DP on cost. Set $A_i=\lfloor i\alpha\rfloor$ via integer powers. Extend the noncrossed costs by a positive gap; remove a path and count it as a first cross when $c+d\le A_i$. For a word that could cross by $K$, its cost at depth $i$ must be at most $A_K-d-(K-i)$, because all remaining gaps are at least one and $A_j-j$ is nondecreasing in $j$. Thus that finite DP truncation loses no crossing up to $K$. Pascal-type cumulative addition counts the possible final gaps; no floating-point logarithm, integrality heuristic or simulation is used. The rigorously bounded tail after finite precision $R=14$ is
$$ T_d=\min\left(4^{-d},\quad \sum_{i=15}^{512}a_{d,i}3^{-i}+20(3/8)^d(19/20)^{513}\right).\tag{3} $$
All computations of (1)–(3) use exact rationals and integer powers.

## 3. Total offset tail, including arbitrarily large excess

Let $q_H$ be the native odd count at $H=22$ for the binary survivor. The affine intercept upper bound for positive-gap cost $s+d$ and $q$ odds is $Q/3^q<2^{s+d-q}$. Hence every matched offset on that binary class satisfies
$$ -W2^d<D\le(q_H/3)2^d,\qquad W=2^{H-q_H}.\tag{4} $$
Indeed $s-q\le H-q_H$ (the number of even departures cannot decrease), and $q\le q_H$. For $d\ge1$ the number of distinct keys is accordingly at most
$$ N_d(r)\le W2^{d-1}+\left\lfloor\frac{q_H2^d+3}{6}\right\rfloor.\tag{5} $$
Count the negative odd offsets in the stricter lower bound, then the positive odd offsets up to the upper bound. This is a count of possible integers, not a count of inverses, so it bounds even a very long matched suffix with huge cost. No extra-depth bound is needed.

Use exact distinct key counts up to $d=12$ from section 4. At $13\le d\le32$, use (5) and (3). For $d>32$ use (1), giving the uniformly valid infinite tail for each binary class
$$ \sum_{d>32}N_d(r)4^{-d}
\le\left(W/2+q_H/6\right)2^{-32}+4^{-32}/6.\tag{6} $$
The key count at $d=0$ is exactly one, not one for each prefix. This is where the old no-tie audit matters. Equations (3), (5), and (6) control the sum over every possible extra depth and every possible excess, including cases not in any earlier finite tabulation.

As a qualitative consequence for any fixed finite native horizon and analogous offset bound, the same construction yields a uniform exponential upper tail in depth: use (2) and the offset count proportional to $2^d$, and sum the geometric factor $(2\lambda)^d=(3/4)^d$. The quantitative certificate below is much sharper than this crude uniform tail.

## 4. Independent complete finite computation

The primary enumeration reconstructs the native binary survivor trie from the exact baseline of Note 175e. At a prefix of cost $s$ and odd count $q$, with intercept $C$, compute the positive representative $x_0$ of $2^{-s}C\bmod3^q$. Enumerate all legal $q$ inverse departures of total cost at most $s+12$ from $x_0$. For every completed word with actual odd ancestor $z_0$, recover $Q=2^b x_0-3^q z_0$ and $D=(2^dC-Q)/3^q$. Deduplicate $(d,D)$ along the native trie path with rollback; for a new key add that trie's descendant leaf count to the total for $d$. The finite baseline forces $d\ge0$ and its tie audit forces $D=0$ for $d=0$; assertions check these for every completed word. For $d\ge1$ assert oddness. This enumeration uses no old minimum-cost table for pruning. The terminal states and intercept computations are guarded by the finite cost cap $b\le34$ and exact 128-bit integer arithmetic; the largest possible desired numerator is below $2^{70}$.

The independent verifier instead uses literal native replay at every prefix, then recursively propagates inverse residues modulo $3^{n-1}$, with intercept recurrence $P_{i+1}=2^{e_{i+1}}P_i+3^i$. It does not compute any actual positive ancestor during its reverse enumeration. It independently deduplicates on the binary trie and reproduces every distinct-key total and every (not deduplicated) weighted word total through excess 12. Both pass on all 114,862 native trie nodes and 52,176 full leaves; the main enumeration visits 561,904,841 recursion nodes, 37,230,872 completed suffixes, and 2,200,054 new path keys. The independent modular recursion also has 561,904,841 nodes.

| Excess $d$ | Total distinct key incidences over 52,176 binary leaves |
|---:|---:|
| 0 | 52,176 |
| 1 | 52,174 |
| 2 | 56,867 |
| 3 | 59,212 |
| 4 | 80,590 |
| 5 | 181,465 |
| 6 | 312,166 |
| 7 | 529,646 |
| 8 | 939,336 |
| 9 | 1,630,531 |
| 10 | 2,648,419 |
| 11 | 4,265,931 |
| 12 | 6,992,115 |

In addition, independently enumerate every first-cross word through depth 14. For instance at $d=0$ there are 14,764 such words, whose legal-root cylinders reduce to 3,265 prefix-free classes. For each matched key with $d\le8$ (greater excess cannot cross by depth 14), project the extension classes onto $M$ by $M\equiv2^{-d}(z-D)\bmod3^\ell$. Reverse ternary digits at precision 14 to turn each cylinder into an ordinary integer interval. Count the union by sorted interval merge for each distinct signature of keys. There are 813 distinct small-excess keys, 13,481 binary key signatures, and exactly 127,120,620,689 covered mixed residues out of 249,556,190,544; this agrees with the old depth-fourteen cover of 175f, despite a different suffix and first-crossing enumeration.

Combine this finite coverage with the small-excess tail (exact matched-key totals through 12), middle-excess bound (5) through 32, and infinite-excess bound (6), averaging over the known distribution of $q_H$:

| Component | Certified upper bound (rounded upward) |
|---|---:|
| Finite union, depth at most 14 | 0.509386766 |
| Depth tail for excess 0–12 | 0.031131707 |
| Depth tail for excess 13–32 | 0.008567447 |
| Entire infinite excess tail above 32 | 0.000000012 |
| Total union (rounded from exact sum) | 0.549085930 |

Rounding individual components separately can give a slightly larger sum than rounding the exact total; the rational checker uses the exact sum. The certified complementary Haar mass, averaged over the retained binary list, is at least 0.45091407. The bound covers arbitrary $\ell$ and $d$; it is not an extrapolation of the finite cover. The 14-step union and all exact tail arithmetic are reproduced in [the output](../checks/first-crossing-D12.out) and [the bound](../checks/first-crossing-D12.bounds).

## 5. Transfer to all actual competing paths at bounded native horizon

We independently spell out the applicable version of the all-time transfer of Papers 177–178, without assuming finite or convergent orbits. The argument is qualitative in its ordinary-integer convergence rate, while the Haar bound above is quantitative.

Let $H$ be fixed. On a binary survivor each native endpoint $x=T^s(M)$ for $0\le s\le H$ is at least $M$ and at most $C_H X$ for $M\le X$, for a fixed constant $C_H$ by the all-odd shortcut upper bound. Suppose a smaller positive source reaches $x$. Among all positive integer sources reaching $x$ take the least, $y$, and choose its first arrival at $x$, time $t$. Then $1\le y<M$, and all states through this arrival are at least $y$: a smaller intermediate state would also be a source. Also $y$ is odd (an even least source other than the target would immediately halve to a smaller source). The case $x=y$ is excluded by $x\ge M$. We count the density of roots where such a least-source first arrival is very long.

### Small orbit unions

For any fixed positive constant $C$, put $k=\lfloor\log_2 X\rfloor$. Let $p_0=3/5<\log_3 2$ and
$$ B=(5/2)(3/2)^{-3/5}<2,\qquad \tau=B/2<1. $$
The number of binary words of length $j$ with at least $p_0j$ odds is at most $B^j$ by the binomial tilt $3/2$; $B^5=3125/108<32$ proves the strict inequality.

The complete image set $T^k([1,\lfloor C X\rfloor])$ has cardinality $o(X)$. Words with at least $p_0 k$ odds give $O_C(B^k)=o(X)$ initial integers, because each word defines exactly one residue modulo $2^k$. All others have endpoint at most
$$ 3^{p_0k} C X/2^k+(3/2)^k=o(X) $$
by the elementary affine all-odd offset bound. These two sets of images together are $o(X)$.

Now let $\mathcal U$ be the union of entire forward orbits of $N=O(X^b)$ sources, where $b<1$ is fixed. Add orbits one at a time, stopping a new piece at its first earlier intersection or its first repetition. This partitions the union into at most $2N$ disjoint simple finite/infinite paths or cycles. Discard at most the last $k$ vertices of each finite path; $T^k$ is injective on the remaining vertices within each piece and its image stays within that piece. Cycles are permutations. Thus
$$ |\mathcal U\cap[1,\lfloor CX\rfloor]|
\le |T^k([1,\lfloor CX\rfloor])|+2Nk=o(X).\tag{7} $$
The argument remains valid even if one or more of the orbits are divergent.

### Long least-source arrivals have vanishing upper-density tail

Separate the sources $y\le\sqrt X$, whose complete orbit union by (7) meets the target range in only $o(X)$ values. For $y>\sqrt X$ and any $j\le\min(t,k)$, all first $j$ sites are at least $y$. If there are $a_j$ odds,
$$ T^j(y)=\frac{3^{a_j}}{2^j}y\prod_{u\text{ odd departure}}(1+1/(3u))\ge y. $$
The product is at most $\exp(j/(3y))$. Uniformly for $j\le k$ and large $X$ this gives $3^{a_j}/2^j\ge1/2$. For all sufficiently large fixed $j$ we then have $a_j\ge p_0j$, since $p_0<\log_3 2$.

If $t\ge k$, such sources belong to the at most $O(B^k)$ integers $y\le X$ with a high-odd length-$k$ word. Apply (7) again: all their possible targets up to $C_HX$ occupy $o(X)$ integers. There are at most $2^s$ preimages under $T^s$ of a fixed target, so the corresponding native sources $M$ at any fixed $s\le H$ likewise occupy $o(X)$ integers.

For $J<t<k$ with $J$ larger than a fixed absolute threshold, count $y$ by its length-$t$ word: there are at most $B^t(X/2^t+1)\le2X\tau^t$ choices. For each such pair $(y,t)$ its target is determined, with at most $\sum_{s=0}^H2^s$ possible native sources. Summing over $t>J$ bounds their upper density by $O_H(\tau^J)$. Consequently, if $E_J(X)$ counts native sources up to $X$ having any smaller least-source arrival of time greater than $J$ at one of their first $H$ endpoints, then
$$ \limsup_{X\to\infty}E_J(X)/X=O_H(\tau^J).\tag{8} $$
This is the form of the previously published all-time transfer needed here.

### Squeezing the actual density

For fixed extra depth $L$, every gain-improving mixed cylinder of $G_L(r)$ has a certificate of bounded total cost $s+d+c\le H+\lfloor L\log_2 3\rfloor$. Its actual source value has coefficient strictly below one, so it is smaller than $M$ for all sufficiently large positive integers of that binary/ternary class. By CRT, the union over the fixed finite binary survivor list of these fixed-depth events has natural density
$$ \frac{52,176}{2^{22}}\,\frac1{52,176}\sum_r\mu(G_L(r)).\tag{9} $$
Taking the increasing limit in $L$ is a lower bound on the liminf of actual smaller-source events.

Conversely, suppose a smaller least source first reaches a native endpoint by cost $t\le J$. At fixed $H,J$, only finitely many parity words are involved. The native and competing affine maps have well-defined rational slopes and intercepts; as $M\to\infty$ any actual smaller competing source must have coefficient at most one with respect to $M$. Equality requires equal odd count $p=q$ and equal cost $t=s$ by unique factorization, and is then excluded by the native no-tie audit. If the coefficient is strictly less than one and $p\le q$, necessarily $t\le s\le H$; the baseline would have excluded this class using its exact minimum-cost table (the strict slope gap is at least $2^{-H}$, and $\beta\le22/3$). The zero-odd case cannot yield a smaller source. Thus $p>q$, and the extra-depth split of section 1 yields a gain-improving key with $\ell=p-q\le J$. These bounded-arrival events are contained, for all sufficiently large $M$, in $G_J(r)$. All remaining actual smaller-source events have upper-density error bounded by (8).

By (8)–(9), as $J,L\to\infty$, the natural density of actual smaller-source events on the binary survivor list exists and equals the mixed Haar mass of the full gain union, scaled by $52,176/2^{22}$. Taking the complement shows that the density of surviving actual sources on this list is at least
$$ \frac{52,176}{2^{22}}(1-0.54908593)\ >\ \frac{11}{2000}, $$
and using the exact rational bound the checker gives a certified lower bound of $0.005609248>0.0056$. On these sources **every** smaller positive integer is excluded from every native endpoint through time 22, not only every gain-improving or clock-bounded competitor. The asymptotic transfer of density is crucial; we do not equate Haar measure of an infinite union to integer natural density by CRT alone.

The other binary classes do not introduce a density-existence ambiguity: an even source descends in one shortcut, an odd source congruent to 1 modulo 4 descends in two unless it is 1, and the finite 175e screen gives an actual smaller source for each discarded class congruent to 3 modulo 4 above its fixed floor. Thus outside the retained list only finitely many positive integers can have no first meeting through 22. Density existence also follows from the general theorem of Paper 178.

As in prior first-meeting work, this provides no statement that a source survives *all native horizons*, diverges, or belongs to a nontrivial cycle. In particular any trajectory which eventually reaches one must eventually meet a smaller source. A positive density at a fixed native horizon is consistent with universal convergence.

## 6. Reproduction and next question

Run from the repository root (assertions enabled):

~~~sh
C=collatz/checks
g++ -O3 -std=c++17 "$C/directed-inverse-control.cpp" -o /tmp/fbase
/tmp/fbase 22 > /tmp/fbase.out
sha256sum /tmp/fbase.out
# dc020382111b33d2370b8f70aaffd49bcd911f67923988d372ace597f682f627
g++ -O3 -std=c++17 "$C/first-crossing-tail.cpp" -o /tmp/fct
/tmp/fct 12 /tmp/fbase.out > /tmp/fct.out
cmp /tmp/fct.out "$C/first-crossing-D12.out"
g++ -O3 -std=c++17 "$C/first-crossing-key-verify.cpp" -o /tmp/fckv
/tmp/fckv /tmp/fbase.out > /tmp/fckv.out
grep '^keys ' /tmp/fct.out > /tmp/fct-keys.out
cmp /tmp/fct-keys.out /tmp/fckv.out
python3 "$C/first-crossing-tail.py" /tmp/fct.out > /tmp/fbounds
cmp /tmp/fbounds "$C/first-crossing-D12.bounds"
~~~

The enumeration SHA-256 is `6caac66c0b8d1e66236df1f21b732d72224f427ff7e6c586bc22d7192e5cb153`, and the rational-bound SHA-256 is `b51897cec4b64cc067e6e750325012f764bf103b129a2013eaa3e71a338fd193`.

This extends a restricted strategy obstruction to unrestricted competing path length by rigorously bounded infinite tails and a known transfer principle, not by inferring a limit from finite samples. It relies on the previous finite native screen and its no-tie/slope audit, not on a general convergence hypothesis. The analytic transfer and exact enumerations are not Lean-verified. The next useful question is to increase or vary the **native** horizon with a pointwise invariant: the existing density estimates for first meeting (including 178) cannot alone show that an arbitrary integer, or a hypothetical least failure, ever meets a smaller source.
