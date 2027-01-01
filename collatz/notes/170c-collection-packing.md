# A single reciprocal-loss budget for all failing components

1 January 2027 · Collective packing of cycles and rays · [Exact certificate](../checks/collection-packing.py) · [Log](../LOG.md)

The bounds of [Notes 170a](170a-distinct-score.md) and [170b](170b-odd-unit-packing.md) concerned a single orbit. Here the budget is shared across **one arbitrarily chosen orbit from every different failing component**, and also across all additional cycles and one escaping ray per escaping component. The estimate is independent of the number of components. It uses global injectivity (or a controlled multiplicity at cycle entry), not an assumption that their densities are known.

## 1. Collective results

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ and the reciprocal product $R(x)$ over distinct odd sites of its orbit $\mathcal O(x)$:

$$
 R(x)=\prod_{\substack{v\in\mathcal O(x)\\v\text{ odd}}}\frac{3v}{3v+1}.
$$

Two starts are in the same component if their forward paths meet, with arbitrary relative clocks. Let $\mathscr E$ be the set of failing components (no member reaches 1). Use the [published verification below $B=2^{71}$](https://doi.org/10.1007/s11227-025-07337-0) and the resulting explicit bound $1/R(x)<25/23$ for failing orbits from Note 170b. No density law is used for the collective conclusions.

For each failing component $E$, choose any start $x_E\in E$. Then

$$
 \boxed{\sum_{E\in\mathscr E}\ \sup_{x\in E}(-\ln R(x))<11/40.}   \tag{1}
$$

In particular, for any finite family of pairwise nonmeeting failing starts, the **product of their distinct-visit products** exceeds $3/4$. Indeed $\ln(4/3)>5/18>11/40$. This is stronger than bounding each of their corrections separately. It does not hold for a family with repeated components, which would count the same forward sites several times.

A sharper result applies to the cycles themselves and escaping components. Take all nontrivial cycles, each once, and one ray from an odd unit in each escaping component. Denote the cycle length in shortcuts by $t_C$ and its number of odd departures by $J_C$. Write $\theta=\log_2 3$. Then

$$
 \boxed{\begin{aligned}
 &\sum_{C\ne\{1,2\}}\ln(2^{t_C}/3^{J_C})+
 \sum_{E\ \mathrm{escaping}}\sup_{\substack{x\in E\\3\nmid x}}(-\ln R(x))
 <1/12,\\
 &\sum_{C\ne\{1,2\}}(t_C-\theta J_C)<0.121.
 \end{aligned}}                                                    \tag{2}
$$

The latter bound also holds for any finite family, regardless of its total period. The unit-start restriction in the first line avoids the possible first nonunit odd site; (1) does not require this restriction. The series of suprema in (1)–(2) are countable sums, whether or not any failing component exists.

**Related prior work.** The finite uniform reciprocal-sum bounds on individual paths in [Nikzad, Frinkle and Bagherzadeh, November 2026](https://hexagonmath.org/2611.00033v1) and the distinct-trajectory packing lemma in [Valbuena's manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/tao-basin-densities.tex) also use parity/endpoint counting. Our proof is the collective version of the height-grid recurrence in Note 170b. We rechecked the published threshold's source and the scope of Knight's [2026 result about extremal rational cycles](https://doi.org/10.1016/j.disc.2025.114812): it does not exclude arbitrary integer cycles. We do not rely on that result, the other reciprocal-sum proof, or a formal replay.

## 2. A short-cycle exclusion sufficient for the grid

Every odd site of a nontrivial cycle is above $B$. For $J>0$ odd departures, the shortcut period $t$ must satisfy

$$
 1<2^t/3^J=\prod_{v\text{ odd in a lap}}(1+1/(3v))
            \le(1+1/(3B))^J.
$$

The least possible integer $t$ is $t_0=\lceil\log_2(3^J)\rceil$, computed exactly as the binary length of $3^J$, which is not a power of two for $J>0$. The checker verifies for every $1\le J\le1024$ that

$$
                   2^{t_0}(3B)^J>3^J(3B+1)^J.
$$

Thus no possible additional cycle has $J\le1024$ (and its shortcut period is also larger than 1024). This is only a small exact certification needed for the argument, not a new best lower bound on cycle length. It uses the verified minimum height and does not assume the absence of longer cycles.

## 3. Two collections and their collision counts

An **injective collection** consists of any number of nontrivial cycles and at most one forward ray, starting at an odd unit, from each escaping component. These sets are disjoint. Its union of all shortcut sites is forward invariant, and $T^m$ is injective on it for any $m\ge0$: a ray is a one-sided shift and a cycle is a permutation, with no cross-component meetings. The odd-to-odd map $S(v)=(3v+1)/2^{\nu_2(3v+1)}$ similarly acts injectively on its odd sites.

A **representative collection** starts at an arbitrary unit in each of any family of different failing components and includes every distinct site visited from these starts. A component now contributes either a ray or a preperiod followed by a cycle. Write $V(X)$ for the count of odd unit sites at most $X$ in this union. A cyclic target may be hit from both the cycle and the preperiod, but the multiplicity is controlled.

More precisely, number distinct sites in a preperiod followed by a cycle, with preperiod length $a$ and period $p$. Among the preperiod origins arriving at a specified cyclic target after exactly $m$ further steps, their indices must lie in the last $m$ preperiod positions (a consecutive interval), and in a single congruence class modulo $p$. There are at most $\lceil m/p\rceil$ such origins. There is also exactly one periodic origin on that cycle. A nonperiodic target has at most one origin. This same counting proof works on the odd-index orbit, with $p=J_C$ and $m=j$ denoting the odd-step count. It is crucial that there is just one chosen path per component: there is no bound of this type for the full basin tree.

By §2, if $j\le512$ every odd target has multiplicity at most one off cycles and at most two on cycles. Also, every segment of $j$ odd departures in a representative collection uses distinct odd sites: on entry to a cycle it cannot traverse a full lap and repeat an odd site in at most $j$ steps. Thus its correction is bounded by $C=25/23$ according to Note 170b. This justifies even the comparisons wrapping part of a cycle; no correction from repeated laps is counted.

## 4. Global grid recurrence

Use $D(B,X;h,j)$ from Note 170b (the exact upper count of odd unit starts in $(B,X]$ having total valuation less than $h$ at their $j$th subsequent odd site). Briefly, $A(h,j)=\sum_{k=j}^{h-1}\binom{h-1}{k}$ counts the eligible odd residue classes modulo $2^h$; put $q=\lfloor(X-B)/2^h\rfloor$, $r=(X-B)\bmod2^h$, and $u(q)=q-\lfloor q/3\rfloor$. Then

$$
 D=u(q)A(h,j)+(u(q+1)-u(q))\min(A(h,j),\lceil r/2\rceil).
$$

This upper bound uses the restriction modulo 3 on each consecutive list in a fixed residue class modulo $2^h$.

For odd unit sites at most $X$ choose $Y<X$ and $j<h$ with

$$
                            C3^j X\le 2^h Y .
$$

An odd origin with total valuation at least $h$ at its $j$th odd step maps to an odd unit at most $Y$. At the finite grid's odd budgets $j\le512$, the map is injective on the first collection and has the two multiplicities of §3 on the second collection. High origins are bounded by $D$ regardless of which collection they belong to. Let $U(X)$ be the maximum count in the sense of an upper array applying to *every* injective collection, and let $V(X)$ denote an upper array for all representative collections. Recurrences giving valid such upper arrays at successive grid points are

$$
 \boxed{\begin{aligned}
 U(X)&\le U(Y)+D(B,X;h,j),\\
 V(X)&\le V(Y)+U(Y)+D(B,X;h,j).
 \end{aligned}}                                                    \tag{3}
$$

Here the additional $U(Y)$ bounds the number of cycle targets at most $Y$, since the cycles alone are an injective collection. There is no discarded-suffix term $j$: each selected orbit continues, and multiplicities from cycle entry are already covered. Interpreted precisely as upper bounds, we initialize each new array entry by $X/2$ and replace it by the minimum of all the right sides of (3) using certified earlier entries. These recurrences do not assert that a maximizing collection exists.

At $X=B$ both upper arrays vanish. We use the grid of Note 170b, with 32 subdivisions per dyadic interval for levels 72 to 512 and its same finite choices of $h,j$ and upward rounding of $Y$. This is exact integer arithmetic. The number of collection members does not enter this bound.

## 5. Analytic tail for an arbitrarily large collection

For this step count **all** shortcut sites through $2^m$, not just the odds. Put $\rho=39/40$, $Q=2\rho=39/20$. As in Note 170a, the parity bijection and comparison with $v-2^m$ show that at most

$$
 A_{m,1}=\sum_{3^j>2^{m-1}}\binom mj<2 Q^m
$$

starts through $2^m$ have image under $T^m$ above $2^{m-1}$. This bound is for all integer starts, so it also bounds every collection's exceptional starts. On an injective collection, its count $N_m$ therefore satisfies $N_m\le N_{m-1}+A_{m,1}$. With the empty barrier, $N_m\le8Q^m$ is a valid (generous) upper bound.

For a representative collection write $M_m$ for the count. A cyclic target receives at most $\lceil m/p\rceil\le1+m/1024$ *additional* preperiod origins, where $p>1024$ is the shortcut period. The count of those cycle targets is at most $8Q^{m-1}$. Consequently

$$
 M_m\le M_{m-1}+8(1+m/1024)Q^{m-1}+2Q^m.
$$

Since $M_0=0$, summing gives

$$
 M_m\le\left(\frac{8(1+m/1024)}{Q-1}+\frac{2Q}{Q-1}\right)Q^m
      <(13+m/100)Q^m.                                               \tag{4}
$$

This is valid for arbitrarily large $m$, including periods short enough for several wraps at that clock. The extra multiplicity is not discarded in the infinite tail. For positive periodic sites (cycles alone, including the known cycle with a bounded correction to the base) it also gives sublinear packing independently of any orbit-density law.

Let $X_0=B,\ldots,X_n=2^{512}$ be the finite grid. For either collection the sum of $1/(3v)$ over its odd sites is bounded by

$$
 \frac13\sum_{i=1}^n Z(X_i)(1/X_{i-1}-1/X_i)+\text{tail},            \tag{5}
$$

where $Z=U$ or $V$. This follows by integrating the cumulative counts against $t^{-2}$, as in Note 170b. For $L=512$ and $a=\rho^{L+1}/(1-\rho)$, the analytic tails from (4) are respectively

$$
             \frac83 a,\qquad
             \frac a3\left(13+\frac{L+1+\rho/(1-\rho)}{100}\right).
$$

Because all our bounds concern the integer union itself rather than an expected count, (5) also applies to countably infinite collections. At a finite height all sets are finite and every injection/multiplicity comparison remains valid; alternatively take monotone limits through finite subcollections.

## 6. Certified bounds and allowing nonunit starts

The exact checker evaluates the two arrays (14,113 grid points including the barrier) and gives the following rational upper bounds (decimal displays only).

| Collection | Finite grid | Analytic tail | Total reciprocal upper bound |
| --- | ---: | ---: | ---: |
| Injective | 0.082929255141 | 0.000244003793 | 0.083173258933 |
| Representative with unit starts | 0.109200300685 | 0.000564868780 | 0.109765169465 |

The first total is less than $1/12$, the second less than $11/100$. Since $\ln(1+1/(3v))\le1/(3v)$, any choice of one unit-start ray for each escaping component and all nontrivial cycles has logarithmic loss less than $1/12$ in total, proving the first line of (2) by choosing finite collections that approach the respective suprema. The second line uses the rational bound on $\ln 2$ in Note 170b.

For arbitrary chosen starts, there may be one nonunit odd site $y$ in each orbit, but never two, since after the first odd departure all subsequent sites are units. Let $z=S(y)$ be the next odd unit. It belongs to the unit portion of the representative collection, and these $z$ are distinct across components. Since $z\le(3y+1)/2$ and $y>B$,

$$
            \frac{1}{3y}\le \frac{3+1/B}{2}\frac{1}{3z}.
$$

The unit portion of each chosen path is a unit-start representative path, including its cycle if any; even sites dropped from the prefix have no loss. Charge each possible nonunit site to its own $z$. Hence the bound on the full reciprocal sum divided by 3 is at most the second total in (5) times $5/2+1/(2B)$. The exact result is below $11/40$ (approximately $0.274412923662$). For any finite set of components, choose starts approaching their individual supremal losses, sum, then take the supremum over finite component sets. This proves (1), without a density input.

One optional consequence using the density law and individual-basin densities of Note 170a is as follows. Write $d_*=\sup_{E\in\mathscr E} d(E)$ (zero for an empty family), and $F$ for the failing set. By its occupation identity (7),

$$
        \sum_{v\in F,\ v\text{ odd}}d(B(v))\ln(1+1/(3v))
         \le \sum_{E\in\mathscr E}d(E)\sup_{x\in E}(-\ln R(x))
         \le (11/40)d_*.
$$

This is different from the earlier bound proportional to the *total* failing density, and can be useful if the failing mass is spread over many components. It does not estimate $d_*$ or that total from above by something tending to zero.

There is also a finite one-sided test. Compute the distinct-odd products along any finite observed prefixes of a family of starts. If their product is at most $3/4$, then at least one start reaches 1 **or** two starts in the family belong to the same forward-meeting component. Otherwise every start would fail in a different component, and shortening the full products can only increase the product, contradicting (1). This is an obstruction to a proposed collection of disjoint failures, not a decision procedure for membership or for a single start.

## 7. Reproduction and scope

Run `python collatz/checks/odd-unit-packing.py` for the per-orbit constant, then `python collatz/checks/collection-packing.py` for the collective bound. The second script independently excludes the odd counts through 1024 at the verified minimum, checks the parity tail constants and the cycle-multiplicity tail using exact rationals, compares Pascal rows to direct binomial formulas, and checks the finite grid. It checks 17,136 synthetic preperiod/cycle and clock combinations against the collision bound, including clocks longer than a lap. Those synthetic graphs are tests of the combinatorial multiplicity statement, not claimed Collatz trajectories or examples of extra positive cycles. All assertions passed.

No formal Lean build or independent replay of the large published verification was performed. The conclusions constrain any collection of failing components but do not prove that there are none. In particular positive irrational approximation defects can tend to zero and form a summable sequence, so (2) alone cannot rule out infinitely many additional periods or even one. A proof still needs a condition forcing the missing failure mass or all possible defects to vanish.
