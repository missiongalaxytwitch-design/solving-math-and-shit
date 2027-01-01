# A probability law that includes any failures

1 January 2027 · Invariant sets, cycles and escape · [Checks](../checks/components.js) · [Log](../LOG.md)

Successive odd steps reduce a reciprocal weight. A cycle eventually uses all of it, no matter which cycle it is. An orbit escaping to infinity would leave a positive remainder. We separate those cases, starting with a probability law which can be computed without deciding the fate of any input.

For the classical shortcut map, the unresolved task is to show that **both** the remainder and the mass of any cycles other than $1,2$ vanish. We do not assume either conclusion.

## 1. A law on odd starts

Use $T(2v)=v$, $T(2v+1)=3v+2$, $\theta=\log_2 3$, $\gamma=1-\theta/2$, $K=\gamma\ln2$ and $a=1/16$. Use [Notes 112](112-charges.md)–[114](114-precision.md) for
$$
 A_i=2^i3^{-J_i},\qquad P_i(x)=A_i(x)T^i x/x,\qquad
 D_i=\log_2 A_i-ai,\qquad s(y)=\min\{i>0:D_i(y)>0\}.
$$
Here $J_i$ counts odd departures, and $s=\infty$ is allowed. A record has $D_i>D_j$ at every earlier $j$, including the empty comparison at date zero. Let $V_i(y)$ be the sum of $1/A_i(x)$ over record arrivals $T^i x=y$, and $r(y)=\lim_i V_i(y)$. This is computable, uniformly bounded and uniformly positive on units ($3\nmid y$), vanishing on nonunits.

Define
$$
 C_*(y)=
 \begin{cases}
  1-1/P_{s(y)}(y),&s(y)<\infty,\\
  1,&s(y)=\infty,
 \end{cases}
 \qquad
 q(y)=\frac{r(y)}{Ky}C_*(y).
$$
At a final record we allocate its entire remaining weight, even if further odd steps would use only a part of that weight. This distinction matters in §3.

**Claim.** The numbers $q(y)$ form a computable probability distribution supported on exactly the odd units. For every completely invariant set $E$ (meaning $x\in E$ if and only if $Tx\in E$), its natural density satisfies
$$
                      d(E)=\sum_{y\in E}q(y).                         \tag{1}
$$
We use existence of the natural density from [Note 108 §§2–3](108-slopes.md). Indeed $x$ and its selected head have the same membership, and the limiting head masses sum to 1. We will prove (1) by logarithmic averaging, which gives the same density by partial summation. Compare the weighted first-hit and divergent-component results in [Valbuena's manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex) and [the canonical inverse laws manuscript](https://rstation.ai/problems/collatz/papers/12). We work directly with the shortcut and the strict record sums.

Here are the effective bounds. If no positive score has occurred by $m$, replacing $C_*$ by 1 costs at most $y2^{-am}$, since any later first record has $P_s(y)>2^{as}/y$. Thus $C_*$ is computable even though we might never determine that $s=\infty$. Also
$$
 \sum_{y\ge2^M}\frac{C_*(y)}y
 \le\sum_{k\ge M}\left(2^{-\delta_a k}
                 +\frac{2^{-(1-a)k}}{3(2^a-1)}\right),
 \qquad \delta_a=1-H_2((1-a)/\theta)>0 .                             \tag{2}
$$
The proof in Note 113 §2 applies unchanged because the case $s>k$ already bounds the full weight. Here $H_2$ is binary entropy. The upper bound on $r$ in Note 114 makes the tail of $q$ effective. At even $y$ the first step is a record with no loss, and at odd $y$ the initial loss alone gives $C_*(y)\ge1/(3y+1)$.

## 2. Proof of the law

For a fixed $x$, begin with weight 1. At record date $i$ give $T^i x$ the amount $C_*(T^i x)/P_i(x)$. This is the drop in reciprocal product from that record to the next, with all the balance assigned at a last record. With infinitely many records, $P_i(x)\ge2^{ai}/x$ along them, so the remaining weight goes to zero. Either way the assignments sum to 1.

For a target $y$ and $X\ge2$ put
$$
 W_X(y)=\frac1{\ln X}\sum_{i\ge0}
        \sum_{\substack{x\le X,\ T^i x=y\\i\ {\rm record}}}1/A_i(x).
$$
We have $W_X(y)\ll1$ uniformly. Up to $2\log_2 X/a$ sum the bounded $V_i(y)$. Beyond that there are at most $X$ starts per date, each with weight at most $2^{-ai}$.

We claim $W_X(y)\to r(y)/K$ for every fixed $y$. For any fixed $\epsilon>0$, the weight in $V_i$ with
$$
                   |\log_2 A_i-\gamma i|\ge\epsilon i
$$
is $O_{\epsilon,L}((1+i)^{-L})$ for every $L>0$. This follows from the convolution $M=e*P$ in [Note 106 §6](106-layer.md), where $P$ there is the fair binomial kernel. Split the error dates at a sufficiently small fixed fraction of $i$. Later dates have rapidly decreasing total absolute mass. For earlier ones the count shift is smaller than half the required deviation, so the fair binomial tail is exponentially small. This argument uses absolute errors even though the convolution is signed.

For $0<\epsilon<\gamma/2$, below $\log_2(X/y)/(\gamma+\epsilon)$ all the typical terms are included since $x\le A_i y$. Above $\log_2 X/(\gamma-2\epsilon)$ their total before division by $\ln X$ is at most
$$
                  \sum_{i>\log_2 X/(\gamma-2\epsilon)}X2^{-(\gamma-\epsilon)i}
                  =o(1).
$$
The atypical terms cost $O_\epsilon(1)$ in total. Use $V_i(y)\to r(y)$ for the lower and upper cutoffs, divide by $\ln X$ and let $\epsilon$ tend to zero. This proves the claim.

Finally $1/(xP_i)=1/(A_i y)$ at the target. Summing each start's assignments divided by $x\ln X$ gives
$$
 \frac1{\ln X}\sum_{\substack{x\le X\\x\in E}}\frac1x
                 =\sum_{y\in E}\frac{C_*(y)}y W_X(y).
$$
The uniform bound and (2) permit passage to the limit. This proves (1), including normalization by taking all positive integers.

## 3. Separate cycle weight from escape

Put $P_\infty(y)=\lim_i P_i(y)$ in the extended reals. It is infinite on eventual cycles because each lap has an odd departure. Every other orbit is distinct and escapes to infinity. On those paths $P_\infty\le 2^{48}$ by Note 114 §3. Define
$$
 \lambda(y)=\frac{r(y)}{Ky}
          \frac{\mathbf1_{s(y)=\infty}}{P_\infty(y)},\qquad
 \Lambda(E)=\sum_{y\in E}\lambda(y).
$$
Interpret $1/\infty=0$. Then, for the unrestricted weight $U(z)$ of Note 112,
$$
 \boxed{\displaystyle
 d(E)=\sum_{\substack{z\in E\\z\ {\rm odd}}}
        \frac{U(z)}{Kz(3z+1)}+\Lambda(E).}                            \tag{3}
$$
Indeed split $C_*(y)$ into reciprocal drops at odd dates $0\le h<s(y)$ plus the residual at infinity if $s(y)=\infty$. The drop at $z=T^h y$ is $1/(P_h(y)(3z+1))$. Since $yP_h(y)=z A_h(y)$, summing the nonnegative terms first by $z$ gives precisely the expansion of $U$ in Note 112 (1). Invariance ensures all sources in that expansion are in $E$ when $z$ is.

Write $\mathcal E$ for the escaping starts and $e=d(\mathcal E)$. Write $\Lambda=\Lambda(\mathbb N_{>0})$. We have
$$
       2^{-48}e\le \Lambda\le e,\qquad
       \Lambda=1-\sum_{z\ {\rm odd}}\frac{U(z)}{Kz(3z+1)}.              \tag{4}
$$
For the first comparison, on escape $D_i\to-\infty$, hence every escaping path has a last record. At that record the unspent weight after all future odd drops, including the prefix factor, is exactly $1/P_\infty(x)$. On all other paths this is zero. Repeating the dominated logarithmic averaging in §2 with $\mathbf1_{s=\infty}/P_\infty$ in place of $C_*$ therefore gives
$$
         \Lambda=\lim_{X\to\infty}\frac1{\ln X}
                         \sum_{x\le X}\frac1{xP_\infty(x)} .
$$
The product bound proves (4). A single escaping path gives an escaping odd unit after an odd step and removal of twos, hence $e>0$ by (1).

A sharper comparison is possible for small $e$. If $m$ is the least escaping start then $e\gg1/m$ by taking the unit head after one odd step, of height at most $2m$, and applying Note 108 (4). Every escaping path stays above or at $m$, so [Note 107 (4)](107-density.md) gives $P_\infty\le\exp(O(m^{-\kappa}))$, $\kappa=1-H_2(1/\theta)$. Thus
$$
                        0\le e-\Lambda\ll e^{1+\kappa}.              \tag{5}
$$
This also holds if there is no escape.

The missing density $1-p$ consists of $e$ and the mass of all other cycles' basins. Equation (4) shows exactly why proving that all odd drops sum to one would settle the escape question while leaving the other cycles to be excluded separately.

## 4. Which decisions are encoded?

Both $e$ and $\Lambda$ admit decreasing rational upper approximations. More precisely,

* $e$ is computable if and only if eventual periodicity is decidable.
* $\Lambda$ is computable if and only if **both** eventual periodicity and the visit relation $(x,z)\mapsto[\exists i\ge0:T^i x=z]$ are decidable.

For $e$, the eventual cycles can be recognized by waiting for any repetition. Use (1) to approximate $1-e$ from below. If $e$ is computable, subtract upper estimates for the other escaping terms from a lower estimate for $e$, using the effective tail of $q$. This approximates each $q(y)\mathbf1_{\mathcal E}(y)$ from below as well. Equivalently, for each odd unit its positive weight must be placed on exactly one side of the partition. Testing for a positive escaping term in parallel with repetition decides the case. Any start can be taken to an odd unit by removing twos, taking an odd step and removing twos again. The converse follows by summing the computable weights with the effective tail.

For $\Lambda$, each $\lambda(y)$ admits upper approximations by simulating the record test and using the increasing products. They are dominated by $q(y)$ with effective tail. If $\Lambda$ is computable, each $\lambda(y)$ is then computable uniformly by subtracting the others as above. An escaping unit has a last record, and its site is a unit with $\lambda>0$. Searching for a positive term along the orbit in parallel with a repetition test decides eventual periodicity. The searches over sites and precision are interleaved. In addition every odd $U(z)$ is computable because (4) gives the total of its nonnegative weighted terms and each is approximable from below by Note 114. Even targets follow by rearranging the recurrence in Note 112 §2 to express $U(2z)$ using $U(z)$ and, when present, the odd predecessor of $z$. Now apply Note 114 to obtain a uniform visit decision.

Conversely, with both decisions we can compute each $\lambda(y)$. On eventual cycles it is zero. On escape, a positive score at date $i$ requires $2^{ai}<2^{48}y$ by the uniform product bound, so the test for $s=\infty$ is finite. To evaluate $P_\infty$ within any desired error, decide visits to all targets through $Y$ and simulate until all those with positive answers have been visited. After those departures every later site exceeds $Y$ by distinctness. The bound in Note 107 (4) is effective. For example, in the recurrence in Note 114 §3 the binomial term after division by $2^j$ is at most $(3/2)(31/32)^j$. Iterating the recurrence gives a computable geometric bound on the tail of $\sum_j2^{-j}N_j$, and hence on the reciprocal sum for remaining sites above $Y$ by taking $j\ge\lfloor\log_2 Y\rfloor$. This controls the remaining product. Sum using the effective tail (2).

None of these equivalences asserts undecidability. In the absence of escape the algorithms for the two decisions would simply simulate until repetition.

## 5. Finite check

Run [components.js](../checks/components.js) to test the pathwise decompositions on 16,384 starts at six horizons. Integer comparisons determine records, and reciprocals are enclosed on a grid of spacing $10^{-25}$. The entries below are ordinary finite sample means, rounded to nine decimal places. They illustrate the bookkeeping only.

| Shortcut steps | Starts with at least two visits to 1 | Odd drops so far | Remaining product reciprocal |
|---:|---:|---:|---:|
| 8 | 13 | 0.002137020 | 0.997862980 |
| 64 | 9,366 | 0.558495326 | 0.441504674 |
| 128 | 16,226 | 0.980989444 | 0.019010556 |
| 256 | 16,384 | 0.999999997 | 0.000000003 |

Even at 256 every finite reciprocal product is strictly positive despite every sampled start already reaching the known cycle. A finite remainder cannot certify escape. The next mathematical issue is how to bound (4) from above without waiting for all future visits.
