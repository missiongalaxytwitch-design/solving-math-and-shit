# Counting high paths when a rapid climb ends the test

1 January 2027 · A translated interval estimate · [Integer certificate](../checks/climbs.js) · [Log](../LOG.md)

A candidate for the first failure cannot drop below its starting height. A finite search has a complication. The path can climb out of the search range before we have seen enough steps to apply a long-duration test.

Here we count both ways of passing a test. A path can stay high for the whole observation period **or reach a prescribed high value early**. After an early crossing we impose no conditions on the path. As a consequence, among any $D$ consecutive integers there are $O(D^{0.909})$ possible new peak records. This still permits a first failure.

## 1. The finite test

Use $T(2u)=u$, $T(2u+1)=3u+2$. All logs here are binary. Set $\theta=\log 3$, $\beta=\theta-1$. For a positive start $x$ and integer $m\ge1$ write
$$
 t_m(x)=\inf\{i\ge0:T^i x\ge 2^{m/4}x\},
$$
using infinity when the set is empty.

**Theorem.** There exist an integer $C\ge1$ and a real $\epsilon>0$ such that on every interval of $2^m$ consecutive integers $x\ge2^m$,
$$
 \#\{x:T^i x\ge 2^{-\epsilon m}x
             \text{ for }0\le i\le\min(t_m(x),Cm)\}
                     \ll 2^{0.909m}.                              \tag{1}
$$
The constants are independent of the position of the interval. They are ineffective. The proof counts starts directly, including ones that later merge.

**Peak records.** Let $M(x)$ be the largest site through the first visit to 1, or infinity on failure. A strict record means $M(x)>M(y)$ for every $1\le y<x$. For large $x$ let $k=\lfloor\log x\rfloor$. The smaller start $2^k-1$ reaches $3^k-1$ after $k$ odd steps. If it fails then $x$ cannot be a strict record. Otherwise the earlier peak is at least $3^k-1>2^{m/4}x$ whenever $k\ge m$ and $k$ is sufficiently large. Dropping below $x$ before the high crossing would append the successful orbit of a smaller start and preclude a record. If the crossing never occurs, a record must be a failure that never descends below $x$. Thus (1) applies. For arbitrary $D$ round up to a power of two, applying (1) above that power and summing the bounds on dyadic intervals below it. This proves the claimed $O(D^{0.909})$ bound.

**Method and sources.** This argument adapts the parity projections in Plasma's [L13886](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof.md), [L14098 §§1–3](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof.md) and [L15440 §§1–2](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_proof.md). Those manuscripts develop estimates for persistent high paths and image counts, with stronger numerical exponents for some tasks. The issue here is loss of the entire end of the observations after a rapid climb. Sections 4–5 handle a profile with a finite terminal time. We give the local certificate, separation and counting details used here so that the proof does not require the manuscripts' numerical assertions. We use the classical finite-place Subspace Theorem in the form recalled by [Corvaja and Zannier, p. 741](https://www.numdam.org/article/JTNB_2005__17_3_737_0.pdf#page=5). This is a research argument, without formal verification or a priority claim.

## 2. One bound on pairs of residues

For a set $A$ modulo $2^l$ whose elements all make $j$ odd departures in $l$ steps, put $P_A(v)=\#\{x\in A:x+v\in A\}$. With counting measure let
$$
  q=11,\qquad z=839/500,\qquad V=38207/10000.
$$
We will use
$$
                         \|P_A\|_q\ll V^l z^{-2j}.                 \tag{2}
$$
This also holds if each residue carries one additional integer and differences are taken in the product group. For each residue difference the counts over all additional differences sum to the original count, so splitting cannot increase the norm.

Here is a finite verification of (2). On $R_n=\mathbb Z/2^n\mathbb Z$ let $J_n$ count the first $n$ odd departures and define
$$
 G_n(h,w)=\sum_{x\in R_n} z^{J_n(x)+J_n(3^h x+w)} .
$$
Negative powers of 3 use its modular inverse. Each parity class maps bijectively to $R_{n-1}$. On the branch of parity $e$ set $f=(w+e)\bmod2$. After one step the two arguments are related by exponent $h'=h+f-e$ and offset
$$
                    w'=(3^f w+f-3^{h'}e)/2.
$$
Thus $G_n(h,w)$ is the sum over $e=0,1$ of $z^{e+f}G_{n-1}(h',w')$. At fixed low residue of $w$ and fixed branch, the offsets map injectively to the new precision, by the inverse formula $w=3^{-f}(2w'-f+3^{h'}e)$.

Take $M_0=256$. A label $i$ keeps $h\bmod128$ and $w\bmod256$. The lift $\nu\in\{0,1\}$ adds $256\nu$ to the low representative of $w$. The new label $i(\nu,e)$ is fixed since $3^{128}=1\bmod512$. The check constructs positive integers $X_i$ for all 32,768 labels and verifies
$$
 \sum_{\nu=0,1}
   \left(10^4\sum_{e=0,1} 839^{e+f}500^{2-e-f} X_{i(\nu,e)}\right)^{11}
               < (38207\cdot500^2 X_i)^{11}.                       \tag{3}
$$
At fixed full $h$, bound the $q$-norm over offsets of one low label by $C_0 V^n X_i$. Start at $n=8$ with a large fixed constant. For each lift the triangle inequality and injectivity give the sum of the two weighted child bounds. Combine the two lifts in $q$th powers by (3). This proves the induction. Sum over the finitely many low offsets at $h=0$ and use $z^{2j}P_A(w)\le G_l(0,w)$. Bounded lengths are absorbed into the constant. This proves (2).

## 3. Common profiles and observations

If (1) fails, take $C=n$, $\epsilon=1/n$ with $n\to\infty$, and choose arbitrarily large $m$ at each $n$ with at least $2^{0.909m}$ passing starts. Pass to a family of size $2^{(\alpha+o(1))m}$ with $\alpha\ge0.909$ having a common limiting profile as follows.

Write $y_i=T^i x$, $L_i=3^{J_i(x)}2^{-i}$, $W_i=y_i/L_i$. Interpolate $m^{-1}\log L_i$ against $i/m$, up to the stopping time divided by $m$. Freeze the stopping date and the counts at a grid of mesh at most $2/n$ in scaled time. The loss is $O(n^2\log(nm))=o(m)$ bits, by choosing $m$ sufficiently large at each $n$. The interpolations have slopes in $[-1,\beta]$. Extend constantly at their ends for compactness. After subselection there is a common limit $F$ on $[0,T_*]$ or on $[0,\infty)$, uniformly on bounded time intervals. Here $T_*$ denotes the limit of the scaled stopping dates.

On the tested segment
$$
 W_{i+1}-W_i=\frac{y_i\bmod2}{2L_{i+1}},\qquad
 \frac{W_{i+1}}{W_i}\le 1+\frac1{3y_i}.
$$
Since $y_i\ge x2^{-m/n}$, the relative correction over $nm$ steps is $1+o(1)$ in product, and $W_i=x+O(2^{o(m)})$ in absolute size of the error. These estimates hold for arbitrarily translated intervals. Hence $F(0)=0$, $F\ge0$ and a finite terminal time satisfies $F(T_*)=1/4$, since the final crossing overshoots by at most a bounded factor.

Let $g(t)=\inf_{s\ge t}F(s)$ over the available domain. It is nondecreasing, $\beta$-Lipschitz and constant on any interval with $F>g$. Choose a small tolerance $\xi>0$. A window begins at $t_i$ with $F(t_i)\le g(t_i)+\xi$, has width $b_i$, ends at $u_i=t_i+b_i$, and gains $d_i=g(u_i)-g(t_i)$. Start at zero and take the next start at the first eligible time at or beyond $u_i$. This exists by the definition of the infimum, including at a finite end. Skipped gaps have no gain, so $g(t_{i+1})=g(u_i)$. Always $0\le d_i\le\beta b_i$.

Use only finitely many windows at a time. Actual dates $r_i$ and lengths $l_i$ are rounded to the integer scale with $r_i/m\to t_i$, $l_i/m\to b_i$, preserving order. At a finite end we may rescale all dates by the ratio of the actual scaled end to $T_*$ before rounding. Freeze the odd counts at all these boundaries, losing $o(m)$ bits. At window $i$ retain the symbol
$$
 \left(y_{r_i}\bmod 2^{l_i},
       \left\lfloor 2^{m g(u_i)}(W_{r_i+l_i}-W_{r_i})\right\rfloor\right).
$$
The residue determines the word by parity lifting and hence determines the second entry, since the entering count is frozen. The odd count in the window is at least $m(b_i+d_i-\xi)/\theta+o(m)$. We may append one final residue alone at an eligible start. Its width can extend beyond the stopping date because no future steps are tested by it. For such a symbol set $u_i=t_i$ and $d_i=0$ in gain comparisons while retaining the chosen residue width $b_i$.

## 4. Separation of signed observations

Take the difference of two rows, or the difference of two such differences. Let $U_i$ be this signed combination of the sites at $r_i$ and $X_i'=U_i/L_{r_i}$. For $j>i$ the increment formula and monotonicity of $g$ give
$$
 |X_i'|\le 2^{m+o(m)},\qquad
 |X_j'-X_i'|\le2^{-m g(t_i)+o(m)} .
$$
The common interval origin cancels in the first bound. If the signed second entry is zero at $i$, the latter bound improves to $2^{-m g(u_i)+o(m)}$ by rounding and bounding the subsequent increments. All estimates are uniform at fixed observation times.

**Separation rule.** Suppose the signed symbols vanish on a nonempty set $O$ with last index $j$. If
$$
       \sum_{i\in O}(b_i+d_i)>1+g(u_j)+|O|\xi,                     \tag{4}
$$
then $U_i=0$ for at least one $i\in O$, for large $m$. Vanishing of the first entry means divisibility by $2^{l_i}$.

Here is the Subspace Theorem step, including the reduction if there is a linear relation. Suppose all those integers are nonzero along a subsequence. At places 2 and 3 take the coordinate forms on $(X_i')_{i\in O}$. Their absolute values are bounded respectively by $2^{-r_i-l_i}$ and $3^{J_{r_i}}$. At infinity use consecutive differences in observed order and the last coordinate. These forms are linearly independent at each place. Using $F(t_i)\le g(t_i)+\xi$, the normalized log of their total product is at most
$$
             1+g(u_j)-\sum_{i\in O}(b_i+d_i)+|O|\xi+o(1).
$$
This is strictly negative. Clearing denominators with a common power of 3 preserves the product by the product formula. The resulting integers have size at most $2^{O(m)}$. Hence in dimension at least two the finite-place Subspace Theorem puts a subsequence on a fixed proper rational subspace, so there is a fixed nonzero rational relation. The same conclusion holds for bounded integer vectors in dimension at least two. In dimension one the product for a nonzero integer is at least one.

For the dimension reduction, maintain consecutive groups of observed indices, retaining the last coordinate of each group with the 3-adic bound of its first index times a fixed constant. Initially all groups are singletons. Let the last participant of the relation be the end of a group starting at index $\iota$. It cannot be the first surviving coordinate since all coordinates are nonzero. Denote its immediately preceding surviving index by $i$. By the ultrametric inequality the 3-adic bound of that preceding group, up to a fixed constant, applies to the last participant, even if $i$ has coefficient zero. Delete $i$ and merge the two groups. The real difference entering $i$, if present, still has its earlier bound when continued to the next survivor. The increase in the normalized log product bound is at most
$$
 t_i+b_i+g(u_i)-\theta J_{r_\iota}/m+o(1)\le o(1)
$$
since $t_\iota\ge u_i$ and $F(t_\iota)\ge g(u_i)$. The strict saving persists. Repetition reaches the impossible one-dimensional case. This proves (4).

For two rows with identical observed symbols a zero implies $|x-x'|\le2^{o(m)}$ since $W_i=x+O(2^{o(m)})$. Thus those symbols determine the original start up to $2^{o(m)}$ possibilities. We will also need the four-row version in §6.

## 5. Why an early crossing leaves enough observations

Fix a large integer $k$, use width $b=k^{-2}$ and tolerance $\xi=b^3$. In this section all limiting inequalities take $m\to\infty$ first, then $k\to\infty$. Write $W$ for cumulative window width and $D$ for cumulative gain, separate from the orbit coordinates $W_i$. Stop as soon as
$$
                     S=(6W-5D)/11\ge1+k^{-1/2}.                    \tag{5}
$$
Each window contributes at least $(6-5\beta)b/11>0$. Thus $O(k^2)$ windows suffice on the infinite domain. We may round up to the end of a block of $22k$ windows, changing $S$ by $O(1/k)$.

Suppose the finite profile runs out of windows before this rounded stop for arbitrarily large $k$. Include a last partial window when necessary. Since gaps cost no gain, $D=1/4$. We must have $S\le1+o_k(1)$ and hence $W\le49/24+o_k(1)$.

We show that so little width cannot carry this gain. Take a consecutive group of windows with starting level $g_0$, total width $w$ and gain $d$. If $w>1+g_0$ by a fixed margin, then (4) applies since the gain cancels and $O(k^2)\xi=o_k(1)$. If the group is a final one, we can pad it with an unrestricted residue at $T_*$ up to any width $w'>1+g_0$ by a fixed margin. Its level is still $g_0+d$.

The ordinary residues in a group give binary words with total odd count at least $m(w+d-O(k^2)\xi)/\theta+o(m)$. Here and below widths can be rounded at whole windows with error $O(b)$. At total integer length $l$, summing $3^{\#\text{ ones}}$ over all words gives $4^l$. Thus the log of the ordinary alphabet size divided by $m$ is at most $w-d+o_k(1)+o_m(1)$. With padding it is at most $w'-d$ up to the same errors. For a full group of positive width the binomial bound also gives
$$
                wH_2((w+d)/(\theta w))+o_k(1)+o_m(1).
$$
The fraction is above $1/2$ in the limit. Each applicable upper bound must be at least $\alpha$ by the two-row consequence of (4).

* Take width $1.001$ from the beginning. If it needs padding, the cost is at most $1.001-0.25<0.909$ in the limit. Otherwise its gain must be below $0.075$ for large $k$, since the entropy bound at that gain is less than $0.90724$ and decreases thereafter.
* The remaining width is at most $49/24-1.001+o_k(1)<1.076$. Pad this final group to $1.076$. Its starting level is below $0.075$, leaving strict slack in (4). Its gain is at least $0.25-0.075$, so its cost is at most $1.076-0.175=0.901$ up to vanishing errors.

Both ways of running short contradict $\alpha\ge0.909$. Thus (5) is available with the stated rounding, including on the finite profile. A residue at the next eligible start can be taken even at the terminal point.

## 6. Counting pairs on the two sides

Take the rounded list in (5) and append one terminal residue of width $b$ at the next eligible start. Freeze that residue and the first symbol of every block of $22k$ windows. The loss is $O(m/k)+o_m(m)$ bits because each symbol is determined by its residue. Use all ordinary positions, including the frozen ones.

Color the positions alternately left and right in each block. Orient the block so that the color with smaller accumulated gain gets the larger gain of this block. The total imbalance is $O(kb)$. On each side sort by gain and partition into batches of 11. Make 11 lists by rank within the batches. The list lengths agree, and the largest and smallest list gains differ by at most $\beta b$ by summing the spreads of consecutive batches. Thus each list on either side has gain $D/22+O(kb)$.

Observe an entire side and one list on the other, together with all frozen observations. The observed size in (4) minus the terminal gain is at least
$$
                       (6W-5D)/11-O(kb).
$$
It exceeds $1+|O|\xi$ for large $k$. Between consecutive observed positions at most one ordinary window is missing, including across block boundaries because first positions are frozen.

We need the following consequence. Take any signed difference as in §4 vanishing on this projection. A supplied zero propagates to the last observation. Indeed if $U_i=0$ at an observed ordinary position, its vanishing second entry and the improved difference bound give at the next observed position $j$
$$
          |U_j|\le 2^{m(\beta b+\xi)+o(m)}.
$$
Only one gain can have been skipped. Since $\beta b+\xi<b$, divisibility by $2^{l_j}$ gives $U_j=0$. From the last zero, all earlier $U_i$ have magnitude at most $2^{m\xi+o(m)}$ by the ordinary difference bound of §4. Given consecutive signed integers at window starts, the signed rounded increment is determined up to $2^{o(m)}$ possibilities. Indeed it equals $2^{m g(u_i)}(X'_{i+1}-X'_i)$ up to $O(2^{o(m)})$ by the bound on increments during the skipped gap and rounding. The appended residue supplies the final integer. Thus the number of possible full signed symbol vectors is at most
$$
                     \mathcal B=2^{m O(k^2\xi)+o_m(m)}.             \tag{6}
$$

Draw a bipartite graph joining the two side vectors of every remaining start. It is simple. For equal side vectors the difference has the final zero and hence $|U_1|\le2^{m\xi+o(m)}$. Since $t_1=0$ and the initial residues agree, $U_1=0$ forces identical starts.

Let $P_L,P_R$ count ordered vertex pairs sharing at least one neighbor on their respective sides, including equal pairs. The square of the edge count is at most $P_LP_R$. For each vertex the number sharing some neighbor is at least the average degree of its neighbors. Summing gives bounds by a sum of degree ratios over edges and the sum of their reciprocals. Use Cauchy–Schwarz.

For each realized difference of a left pair choose a witness consisting of two edges at one right vertex. If two left differences agree on one list, their difference of differences vanishes on that list and on the entire right side and the frozen positions. By (6), fixing the projected difference allows at most $\mathcal B$ full differences, by comparison with one fixed witness.

Let $P_i(v_i)$ count ordered pairs in the local symbol alphabet with difference $v_i$. At fixed full left difference $v$ the number of pairs is at most $\prod_{i\text{ left}}P_i(v_i)$. Apply Hölder over the 11 lists to the sum over realized differences. For each list project to its coordinates with multiplicity at most $\mathcal B$ and then sum freely. This gives
$$
 P_L\le\prod_{\text{lists }I}
          \left(\mathcal B\prod_{i\in I}\sum_{v_i} P_i(v_i)^{11}\right)^{1/11}
       =\mathcal B\prod_{i\text{ left}}\|P_i\|_{11}.
$$
The same argument applies on the right.

## 7. Exponent and checks

Put $e=(\log z)/\theta$, $f=(\log V)/2$ and $\Gamma=11(f-e)/6$. Taking logs in the graph inequality, using (2) and the odd counts in §3, and letting $m\to\infty$ at fixed $k$ gives
$$
 \begin{aligned}
 \alpha&\le(f-e)W-eD+O(k^{-1}+k^2\xi)\\
       &=\Gamma S-(e-5\Gamma/11)D+O(k^{-1}+k^2\xi).
 \end{aligned}
$$
The certificate gives $\Gamma<0.908924$ and $e>5\Gamma/11$. By (5) with rounding $S=1+O(k^{-1/2})$, and $D\ge0$. Sending $k\to\infty$ contradicts $\alpha\ge0.909$ and proves (1).

Run **node collatz/checks/climbs.js**. A floating-point iteration proposes the vector, then integer arithmetic checks every inequality (3) independently of convergence of the iteration. Logarithms for the numerical comparisons are bounded by rational intervals. A further 1,270 direct enumerations compare the branch recursion with the actual parity counts through length seven. The program checks the numerical parts of the argument, including the finite endpoint margins. It does not verify the Subspace Theorem argument by machine.

A strict record can stay first indefinitely if its orbit never reaches 1. A sparse set can contain such a point. The next question is how the early-climb bound affects the weight of all paths that remain unresolved at a finite ceiling.
