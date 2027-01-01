# Comparing a coloring at two different scales

1 January 2027 · Working proof · [Checks](../checks/scales.js) · [Log](../LOG.md)

If Collatz fails, there are numbers that reach 1 whose triples do not, and numbers with the reverse behavior. [Note 068](068-weights.md) gave a seventh-root lower bound on the first count. Here we obtain an exponent above **0.274** for both counts, uniformly in the size of the first failure, using a published estimate on logarithms. There is a stronger version using recent preprints. Neither conclusion asserts that there are any failures.

The main step is a finite inequality. When the final count is small, earlier colorings have few runs and successive doublings change little. We can count intervals at a coarse scale and measure the effect of rotation at a much finer scale. Only the two endpoints of each rotation comparison need to switch scales.

## 1. Statement

Write $T(2n)=n$, $T(2n+1)=3n+2$. A unit is a positive integer prime to three. Let $Y$ be a positive integer. Let the binary color $f$ agree across every edge of $T$ with both endpoints in $[1,132000Y]$. Fix either ordered pair $(i,j)=(1,0)$ or $(0,1)$. Define
$$
 W=\#\{v\in(Y,25000Y]: v\equiv5\bmod6,\ f(v)=i,\ f(3v)=j\}.
$$

**Consequence.** If there are two differently colored units at most $B$, for all sufficiently large $Y/B$ we have
$$
 W\gg (Y/B)^{10117/36819}.                                  \tag{1}
$$
The constant and threshold are independent of $B,Y,f$ and the orientation. The exponent is about $0.274777$. We spell out the inputs in §5. Section 6 gives optional stronger versions.

Apply this to the indicator of reaching 1. A failed start at most $N$ gives a failed unit at most $2N$ by removing twos and applying an odd shortcut. Take that unit and 1, with $B=2N$. The same deduction holds if failure means failing to get to 1 within a height cap of $132000Y$ or higher. A high excursion alone can cause that finite failure.

**Finite inequality.** Put
$$
 P=Y/400000,\quad \beta=1/7,\quad
 C=1599864\cdot136\cdot100000/36508,\quad U(d)=CW(d/P)^\beta.
$$
Take integers $1\le D\le F\le P$ with $F/D$ a power of two. Let $M(D)$ be the smaller color count among **all units** in $(3D,6D]$. For any reduced fraction $p/q$ with $q>0$ and $|q\log_2 3-p|<1/q$, at least one of
$$
 \boxed{\quad q\le1104\,U(D)\qquad\text{or}\qquad
 M(D)\le193\,U(D)+64q\,U(F)D/F\quad}                           \tag{2}
$$
holds. This version uses no external irrationality estimate.

## 2. Paying for all the smaller scales

Keep the notation $A_b=f(3b+1)$, $C_b=f(3b+2)$ and $E_b=[A_b\ne C_b]$ from [Note 071](071-rotation.md). Put $K(d)=\sum_{d\le b\le6d} E_b$. For **every** integer $1\le d\le P$,
$$
                           K(d)\le U(d).                      \tag{3}
$$

Indeed Note 071 §5 gives at least $K(d)/1599864$ witnesses of the chosen orientation in $(d/3000,400000d)$. Its ordinary edges have height at most $2000000d\le5Y$. Cover that interval by 136 successive bands $(a,7a/6]$ starting at $a=d/3000$. This works since $(7/6)^{136}>1200000000$. Keep the most populated band.

Use the trees of [Note 068 §§2–4](068-weights.md) from the retained witnesses, complementing $f$ if needed. Each tree has at least $(36508/100000)(Y/(400000d))^\beta$ terminal witnesses counted by $W$. The trees are disjoint. Each child identifies a unique parent and occurrence, so a collision would require one root to be an ancestor of another. A jump multiplies the argument by at least $7/6$, impossible between distinct roots in the same half-open band. An expanded argument $v\le Y$ requires height at most $44000(3v)\le132000Y$. The terminal comparisons and their ordinary edges also fit. This proves (3).

## 3. Bounding the number of runs without a logarithm

Let $m$ be the minority count among $C_D,\ldots,C_{2D-1}$, breaking ties arbitrarily. The units in $(3D,6D]$ are exactly the pairs indexed by $D\le b<2D$. Counting instances of the chosen minority color in both entries gives
$$
                         M(D)\le 2m+K(D).                     \tag{4}
$$
If $m=0$ this proves the second alternative of (2). Otherwise $K(D)\ge1$ by Note 071 §2.

For an internal boundary $D<k<2D$ with $C_{k-1}\ne C_k$, start at $j=k$. This time **halve directly**. Stop at $j=2$. At $j=2a+1\ge3$ charge $E_a$ or $E_j$, one of which must hold. At $j=2a\ge4$ charge $E_a$ or $E_{j-1}$ if possible, otherwise there is a boundary at $a$ and we continue from there. These are the two halving rules of Note 071 §2. All their ordinary edges are available here, including at small indices.

For each fixed $j$ at most one original $k$ is possible since $k=2^h j$ lies in $(D,2D)$. Thus at most one boundary stops at 2, and each $E_b$ receives at most four charges, from $j=2b,2b+1,b,b+1$. Count all the $E_b$ for $1\le b<2D$ by dyadic bands with left endpoints $2^h\le D$. The number $r$ of minority runs therefore satisfies
$$
 r\le2+4\sum_{h\ge0:\ 2^h\le D} K(2^h)
   \le 2+\frac{4U(D)}{1-2^{-\beta}}\le46U(D),                 \tag{5}
$$
where $U(D)\ge1$ and $(1-2^{-1/7})^{-1}<11$.

## 4. Rotation at the fine scale

Use the same minority color at every scale, even when it ceases to be the minority. On the circle $0\le x<1$ put
$$
 S_d=\{x:C_{\lfloor d\,2^x\rfloor}\text{ has the chosen color}\},
 \qquad R(x)=x+\log_2 3\pmod1 .
$$
Write $\mu$ for normalized length. By [Note 071 §§3–4](071-rotation.md),
$$
 \frac{m}{2D\ln2}\le\alpha=\mu(S_D)<\frac34,\qquad
 \delta_F=\mu(S_F\triangle R^{-1}S_F)\le\frac{4U(F)}{F\ln2}.
$$
In a cell $b\le d\,2^x<b+1$, passage from $d$ to $2d$ gives colors $C_{2b},C_{2b+1}$ on the two halves in the original linear coordinate. These can differ from $C_b$ only at $E_b,E_{2b+1}$, respectively. Thus the linear length of the difference is at most $K(d)$.
 Summing over $d=D,2D,\ldots,F/2$ gives
$$
 \Delta=\mu(S_D\triangle S_F)
 \le\sum_d\frac{K(d)}{d\ln2}
 \le\frac{U(D)}{D\ln2}\sum_{h\ge0}2^{-6h/7}
 \le\frac{3U(D)}{D\ln2}.                                      \tag{6}
$$

If $q<24r$, (5) gives the first alternative of (2). Otherwise for every $x\in S_D$ at least $q/8$ of the points $R^j x$, $0\le j<q$, are outside $S_D$ by the grid argument of Note 071. But for each $j$,
$$
 \mu(S_D\triangle R^{-j}S_D)\le 2\Delta+j\delta_F .
$$
Here the switches between $S_D$ and $S_F$ occur only at the start and end. Integrate over starting points in $S_D$ and average over those $j$ to obtain
$$
 \frac{m}{16D\ln2}\le\frac{\alpha}{8}\le2\Delta+\frac{q\delta_F}{2}
 \le\frac{6U(D)}{D\ln2}+\frac{2qU(F)}{F\ln2}.
$$
With (4) this gives the second alternative of (2).

## 5. Optimizing the scales

Set $Z=\max(1024,64B)$, taking $B$ integral, and $H=P/Z$. Double the two differently colored units into $(Z/2,Z]$. Each resulting unit is at least 512 and at least 32 times its odd part. For $D/Z\ge2048$, [Note 070 §2](070-defects.md) with lower cutoff $3D$ gives
$$
                M(D)\ge(3D/(2048Z))^{3/4}/13
                   \ge (D/Z)^{3/4}/3000 .                    \tag{7}
$$
All the supplying paths stay below or at $6D$. In particular their colors must agree with those of the chosen roots.

More generally take $M(D)\gg(D/Z)^\gamma$ for large $D/Z$, with $0<\gamma\le1$. Suppose $\theta=\log_2 3$ satisfies
$$
            |q\theta-p|\ge c q^{-\kappa}
          \quad(q\ge1,\ p\in\mathbb Z),\qquad c>0,\quad\kappa\ge1 .     \tag{8}
$$
For each real $X\ge1$ there is a reduced fraction as in (2) with $X\le q\ll X^\kappa$. Indeed take $N=\lceil X^\kappa/c\rceil$ and put the fractional parts of $0,\theta,\ldots,N\theta$ in $N$ equal half-open intervals. Two land in the same interval. Subtract and reduce the fraction, giving $q\le N$, $|q\theta-p|<1/N$. Now use (8).

Choose
$$
 t=\frac{6}{6+7\gamma\kappa},\qquad
 D=Z\,2^{\lfloor t\log_2 H\rfloor},\qquad
 F=Z\,2^{\lfloor\log_2 H\rfloor},\qquad X=(D/Z)^\gamma .
$$
For large $H$ we have $D/Z\asymp H^t$ and $F\asymp P$. In the first alternative of (2),
$$
                 W\gg H^{t\gamma+(1-t)/7}.
$$
In the second,
$$
 H^{t\gamma}\ll W\left(H^{-(1-t)/7}+H^{t\gamma\kappa+t-1}\right).
$$
The two exponents in parentheses are equal. Consequently both alternatives give
$$
          W\gg H^{a(\gamma,\kappa)},\qquad
          a(\gamma,\kappa)=\frac{\gamma(6+\kappa)}{6+7\gamma\kappa}.    \tag{9}
$$

[Fan, Queffélec and Queffélec, *The Furstenberg set and its random version*, Theorem 2.1, pp. 70–71](https://ems.press/content/serial-article-files/47663?nt=1#page=11) give $\|n/\theta\|\gg n^{-4.117}$, where the norm means distance to the nearest integer. They cite work of Rhin and Wu–Wang. For the nearest $p$ to $q\theta$, $q\le p\le2q$, and $|q\theta-p|=\theta|p/\theta-q|$. This proves (8) with $\kappa=4.117$. With $\gamma=3/4$ from (7), (9) gives (1), since $H$ is comparable to $Y/B$ by absolute constants. The constants here can be very small.

An alternative with explicit input is [Rhin's bound as quoted by Waldschmidt, p. 12-4](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LIL.pdf#page=106). It gives $|q\ln3-p\ln2|\ge(2q)^{-13.3}$ for the nearest $p$ as above. This suffices for (8) with $\kappa=13.3$, hence an exponent $193/1011$.

## 6. Additional inputs and what remains open

**Recent logarithm estimates.** [Chudnovsky, October 2026, Theorem 11.1](https://arxiv.org/pdf/2610.28079#page=36) reports an irrationality exponent at most 3 for the ratio of logs of multiplicatively independent positive rationals. [His November 2026 preprint, Corollary 1.2 and Appendix A](https://arxiv.org/abs/2611.30820) also gives the needed linear form estimate by taking 2 and 3. The latter reports Lean verification. We have not independently rebuilt those files. Taking this input gives (8) for every $\kappa>2$, **not** necessarily for $\kappa=2$. Equation (7) then gives every exponent below $4/11$.

**Longer inverse blocks.** There is a further asymptotic version if we use the inverse entropy argument of [Notes 053](053-carry.md) and [054](054-reserve.md), adapting [Skryl's construction](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md). This step is separate from the small finite certificate in (7).

Use [Note 050 §§2–3](050-abundance.md) only through its word count, now with $a=2$. The restriction $a<a_c$ there is needed for the later tilted minimum argument, which we do not use. Note 054 §1 supplies the random words at $a=2$ since $h(2)=2\ln2>\ln3$. The transfer to a stationary law and the subblock argument thus give, for each sufficiently small $\epsilon>0$, a fixed length $l$ and at least $e^{ls}$ legal inverse words from **every** unit, with
$$
  s=\ln(4/3)-4\epsilon,\qquad
  \text{cost}\le bl,\quad b=2+3\epsilon .
$$

Put $A=\exp(l(b\ln2-\ln3))>1$ and $J=2^{\lceil bl\rceil}$. Concatenate $n$ full words from a specified doubled root. Each inverse step has the form $(2^e z-1)/3$. Each block multiplies the value by less than $A$, and every intermediate value in it is at most $J$ times the block input. Take $n$ maximal with $JZA^n\le3D$, for large $D/Z$. All inverse values are then at most $3D$ and the intervening forward shortcuts stay below $6D$.

The final odd values are distinct. At a known depth, recover each preceding odd value by taking the odd part of $3z+1$, except at the last recovery where the original doubled root is specified. These values determine all the exponents. Double the distinct odd values into $(3D,6D]$. They are still distinct and their colors are preserved. Applied to both roots this gives
$$
 M(D)\ge e^{nls}\gg_\epsilon
          (D/Z)^{s/(b\ln2-\ln3)}.
$$
Thus this additional argument gives every $\gamma<1$ arbitrarily close to 1. With the published logarithm estimate, (9) then gives every exponent below $10117/34819$. With both additional inputs it gives every exponent below $2/5$. We have not formalized the entropy or transfer argument.

**Reproduction.** Run **node collatz/checks/scales.js** for the arithmetic, the dyadic boundary accounting and the comparison of colorings in two finite examples. The script checks exact integer inequalities. Here are the doubling checks, measuring changes in cells at the final resolution $F$.

| Height cap | $D$ | $F$ | $M(D)$ | $m$ | Runs | Changed cells | Sum over doublings |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 300,000 | 513 | 16,416 | 8 | 3 | 3 | 3,286 | 5,590 |
| 1,048,576 | 1,703 | 54,496 | 11 | 6 | 6 | 10,478 | 17,996 |

These examples use the indicator of reaching 1 before leaving the indicated height cap. The local identities fit these caps. The tests do not attempt to fit the much larger path tables inside them. The script does not verify the outside theorems. The finite certificates used in §§2 and 5 are linked in [Note 068](068-weights.md), [Note 069](069-annulus.md) and [Note 070](070-defects.md).

**Gap.** A large lower bound still allows the two outcomes to coexist. We need either an incompatible upper bound on actual tripling disagreements, or another argument ruling out their coexistence. In particular, growth of both counts in a graph with a height cap can be caused entirely by orbits leaving the graph.
