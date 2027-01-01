# A conditional lower bound even when sign errors are allowed

1 January 2027 · Conditional on a manuscript estimate for two paths · [Checks](../checks/separated-columns.js) · [Log](../LOG.md)

In [Note 165](165-two-coordinates.md) we ruled out fixed two-dimensional strict sign classifiers for a nonconstant Collatz-invariant label. Here we obtain a stronger conclusion in arbitrary dimension with an important external assumption.

Take every integer of **exactly** $L$ digits in any fixed base $q\ge2$. Give each input its true label for eventual arrival at 1. If Collatz has a counterexample, then, under the inputs below, a matrix product reading the digits and classifying by the sign of its final real score needs dimension at least $cL$ for all sufficiently large $L$. The conclusion allows

* different matrices at different digit positions and different lengths,
* scores of arbitrarily small magnitude or arbitrarily large magnitude,
* wrong answers on up to a fixed positive fraction of the inputs.

The error fraction and $c>0$ may depend on the label and base. They are not estimated numerically. The same deduction applies to the question of whether a path visits **5**, without assuming a counterexample to Collatz.

This gives a limitation on one type of representation. A proof that sublinear dimensions suffice at arbitrarily large lengths for the actual reach-1 labels would settle the conjecture under the stated inputs. We have no such construction.

## 1. Statement as a table

Fix a binary function $f$ with $f(Tn)=f(n)$ outside a finite set, where $T(2n)=n$, $T(2n+1)=3n+2$. Assume its natural density $\rho$ lies strictly between 0 and 1. Split the input before the last $k$ digits. Form
$$
 H_{n,r}=f(q^k n+r),\qquad
 q^{L-k-1}\le n<q^{L-k},\qquad 0\le r<q^k .
$$
Every column uses exactly $k$ digits, allowing leading zeros. The rows likewise have the same digit length.

Assume the separated-scales estimate of §2. There exist constants $\eta,c,\epsilon>0$ with $\eta<1/2$ such that at $k=\lfloor\eta L\rfloor$ and every sufficiently large $L$, any real score matrix $Z$ whose signs predict $H$ with at most $\epsilon$ fraction of errors has
$$
                           \operatorname{rank}Z\ge cL.               \tag{1}
$$
Use one fixed rule for ties. A scalar product of digit matrices factors through the dimension at the cut, so (1) implies the stated model bound. An extra constant threshold costs at most one in rank by subtracting a constant table. The argument permits arbitrary row and column factors, without requiring a digit representation.

## 2. External inputs and their scope

We use the following claims from the [pinned Plasma manuscript](https://github.com/plasma-ai/collatz/tree/71b53079bf1e9524b1e8b6272414136e5109a76c). We have not independently established the full estimates.

* [Positive mass at 1 and the density of misses](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L847-L908) give $0<\rho<1$ for visits to 1 **if** any start fails. [Passing through five](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L916-L925) gives it for visits to 5, with a single possible defect at 5.
* Use [the definition of the centered product](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/shifts_and_residues.tex#L328-L350) and the [separated scales lemma](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/shifts_and_residues.tex#L810-L817) at zero translation. For $z$ uniform on $[1,2]$ and $\widetilde f=f-\rho$, we require
$$
 \lim_{B\to\infty}\limsup_{w\to\infty}
 \sup_{B\sqrt w\le h\le 2w^{0.6}}
 \left|\mathbb E\,\widetilde f(\lfloor2^w z\rfloor)
              \widetilde f(\lfloor2^w3^h z\rfloor)\right|=0.          \tag{2}
$$
Here $h$ is integral and $w$ real. For the manuscript formulation, record a first visit to the finite defect set or the forward component when there is none. Such a label determines $f$.

Write $V=\rho(1-\rho)>0$. Choose $B$ sufficiently large in (2). Both marginals have mean $\rho+o(1)$ by natural density and subtraction of initial intervals. Thus for all sufficiently large $w$ and all indicated $h$, the two labels in (2) differ with probability at least $V$, by expanding the square of their difference. We use this one lower bound. We will transfer it to pairs on sparse integer progressions without assuming a pair estimate on those progressions.

## 3. Many different offsets force many different parities

Write $q=2^a Q$ with $Q$ odd. We choose $k=\lfloor\eta L\rfloor$ where $\eta>0$ will be a sufficiently small constant depending only on $q$ and the mark. Start with **any half or more** of the columns. Put $N=q^{L-k-1}$ and take rows $N\le n<2N$ for now. After $ak$ shortcuts the site is
$$
         T^{ak}(q^k n+r)=Q^k3^j n+c_r,\qquad
         j=J_{ak}(r),\quad c_r=T^{ak}r ,
$$
where $J_s$ counts odd departures. This follows by lifting, as the difference before each of those $ak$ steps is even. For odd $q$ there are no steps here. The labels are unchanged since each shortcut can at most halve a site and every path stays above $N-1$, well above the finite defects. All $c_r$ lie in $[0,(3^a Q)^k)$ by $T(x)+1\le(3/2)(x+1)$.

At a fixed endpoint there are $O(\varphi^s)$ possible nonnegative starts of length $s$, with $\varphi=(1+\sqrt5)/2$. Indeed the two potential inverse steps from $y$ are doubling and $(2y-1)/3$. When both are available, $y\equiv2\bmod3$, so the doubled site is $1\bmod3$ with only one possible predecessor. The maximum count at depth $s\ge2$ is thus bounded by the sum of the maxima at depths $s-1,s-2$, with initial bounds 1 and 2. This includes endpoint zero.

Keep one representative per distinct $c_r$, then a most frequent value of $j$. We retain $\gg(q/\varphi^a)^k/(ak+1)$ columns. Since $q>\varphi^a$, this is at least $2^{\mu k}$ for some fixed $\mu>0$ and large $k$. We now have a common **odd** slope $R=Q^k3^j$.

Fix $C_q>\log_2(3^a Q)+1$ and $t=\lceil C_q k\rceil$. Take $\delta>0$ so small that $\sum_{i\le\delta t}\binom ti\le2^{\mu k/4}$ for all large $k$ by the binary entropy bound. For fixed $x$ the $t$-step parity words at $x+I$, $1\le I<(3^a Q)^k$, are all distinct. Indeed changing an input by $2^i$ fixes all earlier parities and toggles the parity at date $i$ by the odd slope. This gives the parity bijection modulo $2^t$.

Thus for fixed $x$ at most $2^{\mu k/4}$ of those shifts give words within Hamming distance $\delta t$ of the word at $x$. Averaging $x$ uniformly modulo $2^t$, at most $2^{\mu k/2}$ shifts have probability greater than $2^{-\mu k/4}$ of this event. Greedily select an offset, discarding all its neighbors in either direction at these exceptional differences. Each choice consumes at most $1+2\cdot2^{\mu k/2}$ offsets. At least $2^{\mu k/3}$ selections can be made for large $k$.

## 4. Accumulating a large odd-count difference

Take two selected offsets $c<c'$, and $x=Rn+c$, $x'=Rn+c'$. In the experiment with fair low bits of $n$, $x$ is uniform modulo $2^t$. The difference $D_i=J_i(x')-J_i(x)$ starts at zero. Given the first $i$ low bits, the two next parities are either identical or opposite, and each parity is fair. Thus, on dates when they differ, the increments are fair signs. The decision whether to move is made before seeing the new bit. Equivalently use an independent supply of fair signs for moving dates and a separate supply for the other dates.

Put $W=L\log_2 q$, choose $H>2B$ using §2 and stop at the first $s\le t$ with
$$
                          |D_s|=h=\lceil H\sqrt W\rceil .
$$
To estimate this event imagine continuing to $t$ even if the level was already reached. For any fixed small $\eta>0$ the stopping event has probability at least $p_*>0$ for large $L$, uniformly over the selected pairs. Indeed take the first $\lfloor\delta t\rfloor$ signs from the moving supply. Their sum reaches at least $h$ with probability bounded below by the ordinary central limit theorem, since $h/\sqrt{\lfloor\delta t\rfloor}$ has a finite limit. The probability of using too few of those signs is at most $2^{-\mu k/4}$ by §3. No conditioning of the fair signs on their number being used is necessary. The lower bound can be very small.

For actual uniform $n$ in $[N,2N)$ the total variation cost on the first $t$ bits is at most $2^t/N$, negligible by choosing $\eta$ small. Through the stopping date no site reaches the finite defect set, since $N/2^t$ grows exponentially. We retain probability at least $p_*/2$.

## 5. Smoothing the two progressions

Fix one stopped prefix $n\bmod2^s$. Conditional on this prefix, $n$ is uniform on that residue class intersected with $[N,2N)$. Name the lower-count site $U$ and the higher-count site $Y$, with the lower count $i$. By the affine formula,
$$
 U=3^i2^{-s}Rn+E,\qquad Y=3^h U+I .
$$
Here $I$ is an integer, $E$ need not be, and $|E|+|I|+R\le 2^{O_q(k)}$. This follows from $s\le t$, $h\le s$, the bounds for the original offsets and the additive correction at $s$ shortcuts being at most $(3/2)^s$. As $n$ runs through its conditional progression, $U$ has odd stride $D=3^iR$.

Take $Z$ independent uniform on the real interval $[0,D)$. Put $2^w=2^{-s}DN$. Then $w=W+O_q(k)$, and $U+Z$ is uniform on an interval differing at its ends from $[2^w,2^{w+1})$ by at most $|E|+2D$. Indeed the intervals for consecutive values of $U$ tile that interval up to the endpoint discrepancies. Choose $\eta$ sufficiently small. The relative discrepancy is exponentially small, $W/2\le w\le 2W$, and $B\sqrt w\le h\le 2w^{0.6}$ for large $L$. By §2,
$$
          \Pr\big(f(\lfloor U+Z\rfloor)\ne
                    f(\lfloor 3^h(U+Z)\rfloor)\big)\ge V-o(1).       \tag{3}
$$

**Cost of changing the inputs.** We spell out the fair-bit bound used here. For a fixed additive shift $e$, reading $m$ fair bits of a common variable with odd stride gives probability at most
$$
          C\sqrt{(1+\log_2(1+|e|))/m}                               \tag{4}
$$
of no common site with equal counts through $m$ steps. Only strides of the form $Q^k3^j$ are needed. A common odd factor in both slopes changes no conditional bit probabilities.

To derive (4) from [Note 157 §2](157-mixtures.md) and [Note 158 §3](158-shifted-blocks.md), put $l=\lceil C_0(1+\log_2(1+|e|))\rceil$. We can suppose $l\le m/2$ by increasing $C$ in (4). The normalized offset $R_i$ of Note 157 starts at $|e|/2$. Its square-root contraction gives $\mathbb E\sqrt{R_l}=O(1)$ for sufficiently large $C_0$. The centered count gap has mean absolute value at most $\sqrt l$ by its martingale second moment. From any pair with initial gap $g$ and normalized offset $R_0'$, the occupation proof of Note 157 bounds the expected number of unmerged ties by $O(1+\sqrt{R_0'})$ and the expected absolute gap by $|g|+O(1+\sqrt{R_0'})$. Thus the upper-bound argument of Note 158 gives survival through $m-l$ further steps at most
$$
                 O((1+|g|+\sqrt{R_0'})/\sqrt{m-l}).
$$
Indeed the mean visits before merging in the band of radius $\lceil\sqrt{m-l}\rceil$ are at most a constant times this radius times the numerator, and the probability of leaving the band is at most a constant times the numerator divided by the radius. Average the estimate at the restart to obtain (4).

Fix $Z$. The shifts from $U,Y$ to the two arguments of (3) are respectively $\lfloor Z\rfloor$ and $\lfloor3^h Z\rfloor-I$. Both have absolute values at most $2^{O_q(k)}$. The starting integers $U,Y$ each run through an odd-stride progression of length at least $\lfloor N/2^s\rfloor$. For $m=\lfloor W/4\rfloor$ its first $m$ bits differ from uniform by at most $2^m/\lfloor N/2^s\rfloor$ in total variation, exponentially small. All original and shifted starts exceed $2^{W/2-1}$ for sufficiently small $\eta$ and large $L$, so no one can meet the finite defects during these $m$ steps. By (4) each label changes with probability $O_q(\sqrt\eta)+o(1)$. Average over $Z$.

The constants in this cost bound do not depend on the probability $p_*$. We choose $\eta>0$ small enough for the combined cost to be less than $V/2$ for large $L$, **then** use the positive stopping probability for that fixed $\eta$. Conditional on each stopped prefix the original labels differ with probability at least $V/3$.
 The interval $[N,2N)$ is a fraction $1/(q-1)$ of the whole row range. It follows that each selected pair of columns differs on at least a fraction
$$
                      \Delta=\frac{p_* V}{6(q-1)}>0
$$
of all rows.

## 6. Allowing wrong answers

Take $\epsilon=\Delta/8$. If the fraction of wrong entries is at most $\epsilon$, at least half the columns have error fraction at most $\Delta/4$. Start §3 with these columns. On the $M\ge2^{\mu k/3}$ selected columns the **predicted** label vectors now differ pairwise on at least $\Delta/2$ of the rows.

Sample $s=\lceil 6\log M/\Delta\rceil$ rows independently and uniformly, with natural logarithms. The expected number of indistinguishable pairs of predicted columns is at most $\binom M2 \exp(-s\Delta/2)<1$. Fix a sample distinguishing them all.

Let $d$ be the real rank of $Z$. Its columns on this sample belong to a space of dimension at most $d$. With a fixed rule for zero scores, we may add or subtract a common sufficiently small positive constant on this finite table to make all classifications strict, increasing rank by at most one. In $r=d+1$ real parameters, $s$ homogeneous linear tests give at most $\sum_{i=0}^r\binom si$ strict sign patterns. Indeed adding a hyperplane splits at most as many regions as the old arrangement cuts on that hyperplane. Induction gives the bound, also allowing degenerate arrangements.

If $r\le s/2$, the sum is at most $\exp(s\mathcal H(r/s))$ with $\mathcal H(u)=-u\log u-(1-u)\log(1-u)$, by the binomial theorem. Since $\log M/s$ stays positive and $\mathcal H(u)\to0$ as $u\downarrow0$, we must have $r\gg_\Delta s$. The same conclusion holds when $r>s/2$. Hence $d\gg_{q,f}L$, proving (1).

## 7. Finite controls and remaining gap

Run **node collatz/checks/separated-columns.js**. The first check labels inputs by visits to 5, stopping at 5 or 1 and caching only established answers. It starts with all columns, checks the inverse multiplicity bound, keeps the first representative of each offset and selects a largest common-count group. It checks the lifted endpoints and marks directly on $[N,2N)$. The last column of the table is the smallest number of different labels between any two retained columns **before** removing exceptional differences.

| Base | Digits | Suffix digits | Rows | Distinct offsets | Retained columns | Minimum disagreements |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 16 | 5 | 1,024 | 16 | 5 | 91 |
| 3 | 10 | 3 | 729 | 27 | 27 | 36 |
| 5 | 7 | 2 | 625 | 25 | 25 | 32 |
| 6 | 7 | 2 | 1,296 | 27 | 15 | 81 |
| 10 | 5 | 2 | 100 | 76 | 42 | 2 |

The second check exhausts every starting residue and shift modulo $2^t$ for $t=6,8,10,12$, including shift zero. The number of ordered pairs with parity distance at most two was exactly $2^t(1+t+\binom t2)$ at each length.

These counts do not establish (2) or estimate the allowed error rate. For the general result the specific missing input is a uniform lower bound for disagreements in §2. It suffices to establish one positive lower bound on a band of gaps proportional to $\sqrt w$, wide enough to accommodate the variation of $w$ in §5. Even that would leave the problem of constructing a small classifier for visits to 1, or finding a different way to rule out the complexity predicted here.
