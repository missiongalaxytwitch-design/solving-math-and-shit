# A finite calculation for the whole odd-count distribution

1 January 2027 · Conditional approximation theorem and direct checks · [Code](../checks/restart.js) · [Log](../LOG.md)

[Note 096](096-one-date.md) asks for enough starts in one tail of the odd count after roughly $4.82m$ steps from an octave of $2^m$ starts. We can approximate that fraction using a table of fair-bit counts and **exact trajectories from much smaller starts**. The calculation never needs to guess whether a path eventually reaches 1.

For a cutoff $r$ the cost is polynomial in the bit length $m$, step budget $n$ and $2^r$. Under the cited one-residue estimate, the error in the entire count distribution is smaller than any fixed inverse power of $r$ as $r$ grows. Taking $r$ of order $\log m$ gives polynomial work and an error smaller than any inverse power of $\log m$. **The implied constants are unknown.** This is an asymptotic statement. We also give a finite error bound that can be expensive and can exceed 1.

## 1. What the calculation retains

Use $T(2x)=x,\ T(2x+1)=3x+2$. Draw an integer uniformly in $[2^m,2^{m+1})$ for integers $m\ge r>s\ge0$. Let $J_t$ count odd departures before step $t$. For an arbitrary integer $n\ge0$ keep the following joint record.

* The count $J_n$ and the residue of $T^n x$ modulo any one chosen $q\le2^s$ with $3\nmid q$.
* The first visit through time $n$ to $[1,2^s]$, including date zero. Keep the time, site and count at entry, or a missing symbol.

With these data we can replay everything after entry. In particular, the same record gives all first visits to smaller targets through $n$.

**Claim.** For every fixed $A>0$, the following calculation approximates the joint law in total variation to $O_A((r-s)^{-A})$ as $r-s\to\infty$, uniformly in the other parameters. Total variation here is the largest probability discrepancy over all events on this record.

The only manuscript estimate needed is [Plasma T1, residue lemma (iii)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p07_machinery/ternary_digits.tex#L634-L654). We have not verified its full proof chain. The method adapts the [one-step comparison in the fair-walk coupling](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/fair_walk_coupling.tex#L118-L190) with a second stopping rule near the observation date. A statement about a Gaussian limit alone would not justify this approximation to arbitrary sets of counts.

## 2. The three rules

At a node with $i$ steps used and $j$ odd steps credited, write
$$
 k=n-i,\qquad w=m-i+\theta j,\qquad Z=2^w=2^{m-i}3^j,\qquad
 \theta=\log_2 3.
$$
Start with weight one at $(0,0)$. The node stands for a uniform integer $y\in[Z,2Z)$ with no previous small visit. All interval ends and comparisons are rational or reduce to integer powers. Use the first applicable rule.

1. **Low height, $w\le r$.** Enumerate every integer $\lceil Z\rceil\le y<\lceil 2Z\rceil$ with equal weight. Follow $T$ exactly for $k$ steps. Add $i$ and $j$ to the local date and count wherever appropriate.
2. **Short time left, $2k\le w-s$.** Report no entry. Return count $j+\operatorname{Bin}(k,1/2)$ and an independent uniform residue modulo $q$. This means adding binomial weights, with no random sampling needed.
3. **Otherwise.** Split weight equally between $(i+1,j)$ and $(i+1,j+1)$. Add together weights reaching the same node.

In rule 3 the lower endpoint is halved for an even departure and multiplied by $3/2$ for an odd one. The additive term and the class restriction of the true odd rule are the sources of the comparison error. The recursion defines an approximating distribution. It does not assert that the true count determines a uniform distribution of sites.

There are $O((n+1)^2)$ nodes and at most three terminal nodes per positive date. A low crossing has $r-1<w\le r$. A new short-time stop has $0\le w-s-2k<1+\theta$ by the preceding step. Since consecutive possible $w$ at a fixed date differ by $\theta>1$, these bands allow at most one and two indices respectively. The first rule inspects at most $2^{r+1}$ starts per node. One may use exact rational weights. The common denominator divides $2^n q$ times the product of the low-node interval sizes, which has polynomial bit length. The paths have at most $O(r+n+1)$ bits per site. This proves the stated cost even if the whole record distribution is stored.

## 3. Proof of the approximation

Put $a=w-s$ and $g=r-s$. At a non-low node $a>g$.

**Short time left.** The input residue modulo $2^k q$ is uniform up to total variation at most $2^k q/\#([Z,2Z)\cap\mathbb Z)=O(2^{-a/2})$, by counting complete blocks. For a uniform residue every length-$k$ parity word occurs with probability $2^{-k}$. Within each word, increasing the start by $2^k$ increases $T^k y$ by $3^{J_k(y)}$, a unit modulo $q$. This gives precisely the independence in rule 2 on complete blocks, also for even $q$. All sites are at least $Z/2^k>2^s$.

**One split.** The even probability differs from $1/2$ by $O(2^{-w})$. The even outputs are exactly the integers in $[Z/2,Z)$. The odd outputs are the class $2\bmod 3$ in $[3Z/2+1/2,3Z+1/2)$. Dropping the shift changes the conditional law by $O(2^{-w})$ in total variation, by counting at most two endpoints.

We compare this last restricted law with the unrestricted odd child, after $d=\lfloor a/4\rfloor$ further steps. Since $k>a/2$, $k-1\ge d$ for $g$ sufficiently large. Every candidate path remains above $2^s$ through that comparison because $Z/2^{d+1}>2^s$. Thus after crediting the first odd step the desired record is a function of just the site and count after those $d$ further steps. The residue lemma (iii) compares the two laws of that pair on any interval of at least $\max(3,2^d)$ consecutive positive integers, which the odd child contains. Its total variation cost is $O_B(d^{-B})$ for each $B>0$. Hence the local cost of the split, **with both children still run exactly**, is $O_B(a^{-B})$.

**Accumulation.** Compare exact and approximate records recursively by the triangle inequality. The error is at most the sum of local errors weighted by the node probabilities of the algorithm. These are fair-walk weights, with no conditioning on any earlier successful comparison.

Along a fair path the height increments are $-1$ and $\theta-1$, with common mean $-\gamma$ for $\gamma=1-\theta/2>0$. The expected number of visits to any interval of width 1 is bounded absolutely. Indeed after first entry a return $l\ge1$ steps later needs displacement at least $-1$. Hoeffding's inequality bounds the probability by
$$
             \exp\left(-2(\gamma l-1)_+^2/(\theta^2 l)\right).
$$
These bounds are summable and stopping can only reduce the number of visits. Summing the local errors on unit strips above $g$ gives $O_B(g^{1-B})$. Take $B>A+1$. This proves the claim.

**A direct finite bound.** One may replace each local $O$ term by an explicit distance without using T1. For a short stop use the smaller of 1 and the complete-block bound above. For a split enumerate the parent interval and form the empirical law of
$$
       (y\bmod 2,\ T^{d+1}y,\ J_{d+1}(y)).
$$
Compare in total variation with a fair choice of child, uniform $u$ in that child's interval, and the record $(e,T^d u,e+J_d(u))$ for the chosen bit $e$. This is a valid local bound whenever $d+1\le k$ and $Z/2^{d+1}>2^s$. Otherwise use 1. The weighted sum, capped at 1, bounds the final error. Directly enumerating high nodes for this bound can cost more than the original calculation. The faster complexity claim is for producing the model distribution.

There is also a shorter finite check. At a split choose any delay $1\le d\le k-1$ with $Z/2^{d+1}>2^s$. Write $I=[3Z/2,3Z)\cap\mathbb Z$ and $I_2$ for its class $2\bmod3$. Let $I'_2$ include the actual shift by $1/2$ in the interval. Compute $\Delta_d$ as the variation distance between the two laws of $(T^d u,J_d(u))$ on the full block $1\le u\le3\cdot2^d$, unrestricted and conditioned on class 2. The same distance holds on each aligned translate by $3\cdot2^d l$, since for fixed count $j$ the image changes by $3^{j+1}l$. In the union of the complete aligned blocks contained in $I$, both laws put the same fractional weight on each such block after renormalizing. Let $L$ be the leftover sites in $I$. A valid split cost is
$$
 |p_{\rm odd}-1/2|+\tfrac12\left(
 d_{\rm TV}({\rm Unif}(I'_2),{\rm Unif}(I_2))
 +\frac{|L|}{|I|}+\frac{|L\cap I_2|}{|I_2|}+\Delta_d\right).
$$
Here $p_{\rm odd}$ is the exact odd fraction in the parent. This follows by discarding leftovers on both sides and using convexity on the complete blocks. Use 1 when no complete block remains. Choosing a smaller delay saves work but the resulting global bound can be vacuous.

## 4. Applying it to the lower bound

Take $s=0$, $q=1$, $n=N=\lfloor m/\gamma\rfloor$, $D=N-2J_N$. At a high terminal node even an all-even continuation has
$$
 D\le N-2j = (2/\theta)(m-\gamma N-w+k)<0
$$
because $2k\le w$ and $w>r\ge8$. So only the low rows matter for $A_m=\Pr(D\ge7)$ and $B_m=\Pr(D\ge\sqrt N)$. Denote the model fractions by $\widehat A_{m,r},\widehat B_{m,r}$.

In particular, with $r=\lceil\log_2 m\rceil$ the model for $B_m$ is computable in polynomial time in $m$. Under T1 it differs from the true probability by $o(1)$. Combined with the other inputs of [Note 096](096-one-date.md), it would suffice to prove
$$
                \widehat B_{m,r}\ge F_m-o(1)
$$
on an unbounded sequence, where $F_m$ is the binomial reference probability there. The costly part of the model now uses only starts below $4m$. The step budget on these small starts still varies with the row. No bound on delayed or missing arrivals is built into this reduction.

## 5. Numerical checks

Run **node collatz/checks/restart.js**. It implements the two tails, checks total terminal weight, tests the high-row exclusion at every high stop, and directly enumerates full octaves through $m=20$ for the selected examples. It bounds the rounding loss before displaying the model fractions truncated to six decimals. The numerical precision concerns evaluation of the model only.

| $m$ | $r$ | Steps | Low rows | Model $A$ | Model $B$ | Exact count for $B$ out of $2^m$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 12 | 57 | 1 | 0.277343 | 0.133300 | 546 |
| 16 | 10 | 77 | 42 | 0.305005 | 0.201927 | 13,207 |
| 16 | 14 | 77 | 43 | 0.301864 | 0.200862 | 13,207 |
| 20 | 12 | 96 | 52 | 0.271752 | 0.195247 | 207,455 |
| 20 | 16 | 96 | 53 | 0.277494 | 0.198369 | 207,455 |
| 64 | 10 | 308 | 158 | 0.372142 | 0.161873 | — |
| 64 | 14 | 308 | 159 | 0.371861 | 0.161234 | — |
| 128 | 12 | 616 | 312 | 0.412435 | 0.150919 | — |
| 256 | 12 | 1,233 | 621 | 0.449823 | 0.148931 | — |
| 512 | 12 | 2,467 | 1,238 | 0.464685 | 0.154881 | — |

At $m=16$ the larger cutoff makes the $B$ estimate slightly worse. We have no monotonicity in the cutoff. With $r$ fixed, every low restart comes from a fixed finite set. If that set has already been verified, larger heights alone do not test what happens beyond it. The unresolved question concerns **growing** cutoffs.
