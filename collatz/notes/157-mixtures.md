# Can two infinite mixtures of starting rules hide a difference?

1 January 2027 · Working proof for random bits and a conditional result for integers · [Checks](../checks/mixtures.js) · [Log](../LOG.md)

Take two different probability distributions on the formulas
$$
            A_i(n)=3^{p_i}n+b_i,\qquad p_i\ge0,\quad b_i\in\mathbb Z,
$$
with integral exponents. Each distribution can give weight to infinitely many formulas. Given $n$, draw a formula and ask whether its value reaches 1. Count a nonpositive value as a miss.

If Collatz is false, **any two such fixed distributions give detectably different answers**, subject to the manuscript inputs below. On at least a constant times $N/\sqrt{\log N}$ inputs up to $N$, their probabilities of success differ by a fixed positive amount. Both constants may depend on the distributions and the label. There is no bound here on when this becomes visible. For the Collatz equivalence use **nonnegative offsets** so that if every positive integer succeeds, both answers always equal 1.

We can first separate the mixtures in an experiment on random bits without assuming any results about integer orbits. The transfer to success labels is conditional. We have no pair of distinct mixtures proved to agree on the actual success label.

## 1. Two statements

Let $T(2m)=m$, $T(2m+1)=3m+2$, also on signed integers. Write $J_t$ for the number of odd departures during $t$ steps. Give the common input $n$ independent fair low bits, equivalently uniform modulo $2^t$ for an observation at time $t$. Define the adjusted count
$$
                    Z_i(t)=p_i+J_t(A_i(n)).
$$
Combine identical formulas. Let $c_i$ be real, not all zero, with $\sum |c_i|<\infty$ and $\sum c_i=0$. These are differences of mixtures up to a constant factor.

**Random bits.** There are $\eta,\delta>0$ so that, for every sufficiently large $t$,
$$
   \mathbb E\ \#\left\{q\in\mathbb Z:
       \left|\sum_{Z_i(t)\le q}c_i\right|\ge\eta\right\}\ge\delta.       \tag{1}
$$
The count concerns thresholds, so (1) is an expectation, not a lower bound on the probability of seeing a separation. No moment of the exponents or offsets is required.

**Integer labels.** Let $f$ be binary, invariant under $T$ outside a finite exceptional set of positive integers, with natural mean $\rho$ strictly between 0 and 1. Extend by zero on nonpositives. Under the fixed-pair asymptotic in §4,
$$
 \liminf_{N\to\infty}\frac{\sqrt{\log_2 N}}{N}
 \#\left\{1\le n\le N:\left|\sum_i c_i f(A_i(n))\right|\ge\eta\right\}>0 .
                                                                    \tag{2}
$$
One can take $\eta=|c_*|/2$ for **any** nonzero coefficient at the smallest exponent in the support. For the reach-one label we additionally use the [density input](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzNaturalDensity.md) to assert an intermediate mean if a counterexample exists.

[Note 058](058-triangular.md) separated finitely many formulas using a comparison with a whole family of paths. Here we need only comparisons of pairs, with all parameters fixed before $N$ goes to infinity. The key is to introduce one extra formula partway between the adjusted counts. This makes each unwanted coincidence cost only a bounded amount in the pair estimate.

## 2. A bound for two paths

For two formulas with current exponents differing by $D$, write their current sites as $X,Y$ with $Y=3^D X+I$. At any fixed prefix these are affine functions of the same unread integer, with odd slopes. Define
$$
                 R=\frac{|I|}{1+3^D}.
$$
Swap the paths if necessary. The value of $R$ is unchanged. The following estimate holds for every duration $t$, with an absolute $C$.
$$
 |D_0|\le\mathbb E|D_t|\le |D_0|+C(1+\sqrt{R_0}).
                                                                    \tag{3}
$$
Moreover $\mathbb E|D_t|$ increases weakly to a finite limit $L$. Only bounded $R_0$ will be needed for isolation. A sharper dependence on large offsets appears in [Plasma's pair estimates](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex#L736-L798). We give details for (3) to keep (1) independent of assumptions about integer densities and asymptotics.

**Proof.** Stop using a pair once both sites and both exponents agree. They agree forever afterwards. Given the bits read so far, each next parity is fair. Indeed reading the next bit changes each current site by an odd integer modulo two. The parities $p,q$ of $X,Y$ are either identical or opposite. Thus $D'=D+q-p$ is a martingale step with moves of size at most one. The expected number of moves out of level $d$ before time $t$ equals
$$
                \mathbb E|D_t-d|-|D_0-d|.
$$
Only a step from $d$ increases this expected distance. If $A$ is the expected number of dates $j<t$ with $D_j=0$ before stopping, the display is at most $A+2|d|$ by comparison with $d=0$.

At a nonzero level $d$, remaining there for $j$ more steps requires identical parity sequences of length $j$. That implies equal residues modulo $2^j$ by reversing the steps modulo powers of two. Orient the pair with the larger exponent second. Its intercept is then integral. The congruence
$$
           (3^{|d|}-1)X+I\equiv0\pmod{2^j}
$$
has conditional probability at most $\min(1,2^{v-j})$ with $v=\nu_2(3^{|d|}-1)$, since $X$ is uniform modulo $2^j$ at entry. Each stay thus has expected length at most $v+2=O(1+|d|)$. The number of entries is at most the number of exits plus one. With $w(d)=\exp(-\epsilon |d|)$, for any fixed $\epsilon>0$ we obtain
$$
                  \sum_{j<t}\mathbb E w(D_j)\ll_\epsilon A+1,       \tag{4}
$$
where here and in the occupation sums below contributions stop at agreement.

For $G=\sqrt R$, the update satisfies
$$
 R'\le \frac{1+3^D}{2(3^{-q}+3^D3^{-p})}R+1.
$$
Indeed the new intercept is $(3^q I+q-3^{D'}p)/2$. By convexity of $z^{-1/2}$ on positive $z$, the conditional mean of the square root of the multiplier is at most
$$
                  \kappa=\frac{1+\sqrt3}{2\sqrt2}<1 .
$$
Choose $\epsilon$ with $e^\epsilon\kappa<1$. Since the weight changes by at most a factor $e^\epsilon$ in one step, summing the resulting contraction and using (4) gives
$$
          \sum_{j<t}\mathbb E[w(D_j)G_j]\ll G_0+A+1.
$$
Consequently the expected number of ties $D_j=0$ with $R_j>M$ is $\ll (G_0+A+1)/\sqrt M$.

At remaining unabsorbed ties the nonzero integral offset has magnitude at most $2M$. Each admits a finite choice of bits forcing agreement. After swapping let the offset be $h>0$. For even $h$, take both inputs even and halve the offset. For odd $h$, take the lower site even. The new relation is $Y'=3X'+(3h+1)/2$. While this new intercept is even choose the left site even, halving the intercept. When it is odd choose the left site odd, restoring equal slopes with offset
$$
                  \frac{\operatorname{oddpart}(3h+1)-1}{2}<h
$$
because $3h+1$ is even. Iterate. This is the elementary gap reduction behind [paper 64, Lemma 17 and its attribution to Said Duran](https://rstation.ai/problems/collatz/papers/64).

Take a common length bound $m=m(M)$ for these finitely many offsets. The conditional probability of agreement within $m$ steps is at least $2^{-m}$. Summing over dates gives an expected number at most $m2^m$ of such small ties since each first agreement can be counted at most $m$ times. Fix $M$ so large that the coefficient of $A$ from the large ties is at most $1/2$. Now $A\ll 1+G_0$ uniformly in $t$. The move identity at zero proves (3) and monotonicity.

## 3. Isolating one formula for all future count experiments

Fix a finite list of distinct formulas and a target $x=A_*(n)$ of least exponent $p_*$. Write all others as $y_i=3^{a_i}x+I_i$ with $a_i\ge0$, so $I_i=0$ requires $a_i>0$. Choose a large integer $r$, set $s=16r$ and $H=2s+1$. Take $r$ large enough that $|I_i|$ and $3^{a_i}$ are below $2^{s/2}$.

Force the target's first $H$ departures to have parities
$$
              \underbrace{E\cdots E}_{s}\ O\
              \underbrace{E\cdots E}_{s}.
$$
This specifies just one residue $n_0$ modulo $2^H$. Indeed $x=2^s w$ with $3w\equiv-1\bmod 2^{s+1}$, and its coefficient in $n$ is odd. Write $n=2^H u+n_0$.

At time $H$ the target's adjusted count minus $p_*$ is 1. For the others put $z_i=a_i+J_H(y_i)$. Then $z_i\ge4r$. For $I_i\ne0$ the first $s$ steps have the parities of that signed integer. A nonzero signed integer $v$ cannot reach zero, so
$$
                    1\le |T^s v|\le |v|2^{2J_s(v)-s}.
$$
For $I_i=0$, both paths first halve $s$ times and then both take an odd step. The new offset is $(1-3^{a_i})/2$, nonzero and below $2^{s/2}$ in magnitude. Apply the same argument during the second set of halvings of the target.

Set $U=T^H x$, $V_i=T^H y_i$. Introduce an auxiliary formula **after** the forced steps,
$$
                    B=3^r U .
$$
It has exponent $p_*+1+r$ in $u$. Every formula here has an odd slope in $u$. For each pair among $(U,B),(B,V_i),(U,V_i)$ the normalized offset $R$ at this restart is bounded by an absolute constant, independent of $r$ and of the list. To see this, write
$$
 U=\frac{3x}{2^H}+2^{-s-1},\qquad
 V_i=\frac{3^{z_i}x}{2^H}+\frac{3^{z_i-a_i} I_i}{2^H}+F_i,
 \qquad 0\le F_i\le(3/2)^{z_i-a_i}-1.
$$
The largest additive correction for a given number of odd steps comes from placing them last. For the pair $(B,V_i)$ divide the absolute intercept by $3^{z_i-1-r}$, giving an upper bound
$$
               3^{1+r} 2^{s/2-H}+3^{1+r}2^{-z_i}+3^r2^{-s-1}.
$$
This is bounded since $z_i\ge4r$. Omitting the auxiliary multiplier only improves this bound.

For two integer counts $v,w$, the number of thresholds separating them is $|v-w|$. At any later date consider thresholds that separate the target from the auxiliary formula. By (3) their expected number is at least $r$. A threshold is bad for index $i$ if it puts $V_i$ on the target side. With the letters now denoting their adjusted counts at that date, the number bad for $i$ among the separating thresholds is
$$
              \tfrac12\bigl(|U-B|+|B-V_i|-|U-V_i|\bigr).           \tag{5}
$$
The initial distances cancel because $B$ starts between $U$ and $V_i$. By (3) the expectation of (5) is at most an absolute constant $C_0$ at **every** later date. The expected number of thresholds separating the target alone from the entire remaining list is therefore at least $r-C_0 m$ conditionally on the prefix, where $m$ is the number of other formulas. This uses no independence between different paths.

For (1), select the target in the whole support as specified in §1. Take a finite sublist containing it and leaving total absolute weight less than $|c_*|/2$ outside. Choose $r$ with $r-C_0m\ge1$ and meeting the size conditions above. Every good threshold then has cumulative weight of magnitude at least $|c_*|/2$, using zero total weight if the target is above the threshold. Multiply by the prefix probability $2^{-H}$. This proves (1) for all $t\ge H$.

## 4. The additional step for integers

Use [paper 355, main display and C1358](https://rstation.ai/problems/collatz/papers/355). For a fixed pair of distinct formulas with slopes powers of three, as $u$ ranges over $[Y,2Y)$, the fraction whose two binary labels differ is
$$
         \frac{K_\rho L+o(1)}{\sqrt{\log_2 Y}},\qquad
 K_\rho=2\rho(1-\rho)\sqrt{2(2-\log_2 3)/\pi}>0.                     \tag{6}
$$
Indeed, with smaller slope first this pair is $X=3^g u+c_0$, $Y'=3^h X+c$. The fair bits of $X$ are uniform, so the paper's capacity is precisely $L$ of §2. Equation (6) adds the two ordered directions. See also [Plasma, permanent disagreement and changes of a mark](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex#L954-L1093). We have not independently verified the full asymptotic or the density results it uses.

Restrict $n$ to the single prefix from §3. For each retained original formula every site through $H$ tends to infinity with $u$, so the label of its initial value equals the label after $H$ steps for sufficiently large $u$. We make **no** such assertion simultaneously for the omitted formulas.

Now use (5) on the three **binary labels**. It indicates precisely that the target differs from $B$ but agrees with the competitor. By (6) and (3), after multiplying frequencies by $\sqrt{\log_2 Y}$, each such loss has upper limit at most $K_\rho C_0$, whereas the target differs from $B$ with scaled frequency at least $K_\rho r$ in the limit. Thus the target is alone on its side on a set of scaled lower frequency at least $K_\rho(r-C_0m)$. The same tail bound works even for infinitely many omitted formulas with nonpositive values. Take $Y=\lfloor N/2^{H+1}\rfloor$ to stay inside $[1,N]$, choosing $0\le n_0<2^H$. This proves (2).

## 5. A consequence for the distance between formulas

For a finite list let $L_{ij}$ denote the limiting expected absolute adjusted count difference between formulas $i$ and $j$. It is a distance by (3), the triangle inequality and the fact that at equal exponents a nonzero intercept eventually gives differing parities. This distance is of **strict negative type**. For every nonzero real vector with $\sum c_i=0$,
$$
 -\tfrac12\sum_{i,j}c_i c_j L_{ij}
   =\lim_{t\to\infty}\mathbb E\sum_{q\in\mathbb Z}
               \left(\sum_{Z_i(t)\le q}c_i\right)^2>0 .             \tag{7}
$$
Expand each distance into separating thresholds and use zero total weight. Strictness follows from (1). The same identity holds on the countable family when the two mixtures have finite first moment in this distance. Indeed $\mathbb E|Z_i(t)-Z_j(t)|\le L_{ij}\le L_{io}+L_{jo}$ for a fixed reference $o$. This dominates the absolute double sums before taking the limit, using the separating indicator at each threshold. In particular the distance has **strong negative type** on this countable space. The direct separation results (1) and (2) do not require that moment.

## 6. What to try to falsify

The argument permits any label with only finitely many violations of invariance. Visiting 5 is a useful control because it can distinguish trajectories even if all positive starts reach 1. A proposed cancellation from invariance that would work unchanged after discarding any finite initial segment deserves immediate scrutiny. The remaining opening is to find an identity using precisely the edges at small integers, with coefficients independent of $n$. One can also ask whether a genuinely nonlinear relation produces a contradiction when every linear combination survives.

The question grew out of [paper 64](https://rstation.ai/problems/collatz/papers/64) on finite automata. [Plasma L16134 §7](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/_proof.md) also studies fixed substitutions. Our tests here combine **the unknown label itself at other inputs**. No claim of priority is intended.

## 7. Reproduction

Run `node collatz/checks/mixtures.js`. It checks the forced prefixes and the restart offset bound on 1,476 pairs, constructs equal-count mergers for initial gaps 1 through 1,024, and enumerates two full sets of 16,384 continuations. The longest merger constructed in that range took 25 steps. The table sums over inputs and integer thresholds, counting a threshold once per input unless specified otherwise.

| Six formulas, 14 further bits | Target separated from auxiliary | Bad thresholds counted per competitor | Target isolated from all five | Sum of squared cumulative weights |
|---|---:|---:|---:|---:|
| Without a prescribed prefix | 20,946 | 31,395 | 3,717 | 322,704 |
| After a prescribed prefix, $r=2$ | 40,600 | 15,664 | 36,684 | 4,967,806 |

These two lists are different. The checks compare (5), the move identity and the finite version of (7) with direct counts within each list. They do not verify (6) or rule out any orbit.
