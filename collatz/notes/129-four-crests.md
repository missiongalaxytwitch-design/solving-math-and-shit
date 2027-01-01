# Two tripling tests and the cost of leaving four crests

1 January 2027 · A directed comparison and an unrestricted visitor count · [Exact checks](../checks/four-crests.js) · [Log](../LOG.md)

Write $T(2b)=b,\ T(2b+1)=3b+2$. Let $G(x)$ mean that the positive integer $x$ reaches 1. A **witness** is an integer $u\equiv5\bmod6$ with $G(u)$ true and $G(3u)$ false. [Note 060](060-tripling.md) shows that excluding all such witnesses would prove Collatz.

Here we focus on a family where a very long initial rise could hide a first failure. Two tests suffice to transfer a hypothetical failure to a witness in this family. We also identify an exact limitation on finding a cheaper test by looking for visitors to four specified sites. Visiting times are unrestricted.

## 1. The family and the two tests

Fix $t\ge9$. Work in the single nonempty arithmetic progression
$$
 m=2^t v-1,\qquad 3^t v\equiv3\pmod4,\qquad 3^{129}\mid m.             \tag{1}
$$
The conditions prescribe $v$ modulo 4 and modulo $3^{129}$ independently. Define the four crests $c_j=3^{t+j}v-1$ for $0\le j\le3$. The start $b_j=2^j(m+1)-1$ reaches $c_j$ by $t+j$ odd steps. The crests in each pair meet two steps later at
$$
 Y_0=(3^{t+1}v-1)/4,\qquad Y_2=(3^{t+3}v-1)/4.
$$
Indeed $c_0,c_2$ use an even then an odd step, while $c_1,c_3$ halve twice. Write $\mathcal A_j$ for the positive integers ever reaching $Y_j$ for $j=0,2$, and $\mathcal A=\mathcal A_0\cup\mathcal A_2$.

Put
$$
                 U=6m+5,\qquad V=512m/81+5.
$$
Both are $5\bmod6$ by (1). For every member of (1),
$$
 T^3(3U)=T^3(b_1),\quad U=T(b_2),\quad
 T^8(3V)=U,\quad T^8(V)=2m/3+1<m.                                 \tag{2}
$$
For the first identity use OEE against OOO, where O and E denote odd and even departures. For $3V$ use four odd steps then four halvings. For $V$ use its agreement with 5 modulo 256 and the three odd departures in eight steps from 5.

**Consequence.** If $m$ is the smallest positive integer failing to reach 1, either $U$ or $V$ is a witness. In fact $3U$ meets $m$, so $3U$ fails. If $U$ succeeds it gives the witness. If $U$ fails then $3V$ fails and $V$ succeeds by minimality. This deduction is exact for every $m$ in the progression.

## 2. A sharp cost within the two specified ancestor sets

For **more than 99.9941%** of (1), in relative natural density with $t$ fixed, all the following hold simultaneously.

* Exactly 111 positive starts at most $19m$ belong to $\mathcal A$. The smallest is $m$.
* The only $u\equiv5\bmod6$ with $3u\in\mathcal A$ and $3u\le19m$ are
$$
          3m+2,\quad 9(m+1)/2-1,\quad U,\quad V .
$$
* The first two are $T(b_1)$ and $T^2(b_1)$, hence in $\mathcal A_0$. The third, $U$, belongs to $\mathcal A_2$. The fourth, $V$, lies outside $\mathcal A$.

Thus the cheapest test $3u\mapsto u$ leaving $\mathcal A$ has argument exactly $V$. In fact the cheapest one leaving $\mathcal A_0$ is $U$. The first two tests stay in the first set, and $U$ is in the second set only on the stated event. This concerns membership in these specific ancestor sets. A pair outside them might still meet later.

## 3. Listing the small visitors

Both endpoints $Y_j$ and both immediate predecessors of each exceed $19m$, since even $(3^t v-1)/2>19m$ at $t\ge9$. The immediate predecessors are $1\bmod3$, so each has only the doubling predecessor. Consequently a visitor through $19m$ must pass one of the four crests. We count odd starts first. An even start can be divided by its full power of two before the visit since it starts below both endpoints and initially decreases.

Fix a crest with index $j$ and put $h=t+j$. Follow a visitor backwards from $c_j$. Compare with the same operations from $-1$, as in [Note 005 §4](005-patterns.md). The comparison is legal through $h$ odd inverses because the difference starts divisible by $3^h$. On negative magnitudes the forward rule is $s\mapsto s/2$ for even $s$ and $s\mapsto(3s-1)/2$ for odd $s$. The magnitude 1 is fixed. Let $s$ run through odd magnitudes reaching 1 with $e$ even and $p_s$ odd steps to first hit, including $s=1$ with zero counts. For $s>1$, an odd step increases the magnitude by at least $4/3$ before the first hit, so $s\le3\cdot2^e/4$.

**Direct case.** If the odd visitor uses $h-r$ odd steps, $0\le r\le h$, its value is
$$
       x=D(m+1)-s,\qquad D=2^{e+j}(3/2)^r,\qquad p_s+r\le h.       \tag{3}
$$
This follows by subtracting the signed orbit. We have $D\ge s$, so $D\le19$ is necessary. In this range $e\le4$, giving only $(e,s)=(0,1),(2,3),(4,11)$. Conversely pad the negative trajectory at 1 to the prescribed odd count. The difference $D(m+1)$ is divisible by $2^{e+h-r}$, hence lifts the same parity word and adds exactly $3^h v$ at the end. This proves sufficiency.

**Extra odd steps.** Otherwise stop first just after the $h$th odd inverse. That odd site is
$$
               2^{e+j}m+a,\qquad a=2^{e+j}-s,\qquad p_s\le h.
$$
The case $a=0$ is the site $m$, a multiple of three from which only doublings are possible backwards. Otherwise $a$ is positive odd, $2^{e+j}\le4a$, and $a<2^{e+j}$.

Take $d$ more odd inverses over $B$ steps, stopping on the last such inverse, where $d$ is the number still needed or 129, whichever is smaller. The start of this reverse segment agrees with $a$ modulo $3^{129}$. Applying it at $a$ gives a positive odd $w$ and the actual site is
$$
        Dm+w,\qquad D=2^{e+j+B}/3^d,\qquad T^B w=a,\qquad
        0<w\le2^B a/3^d<D.                                         \tag{4}
$$
For $d<129$ this is the source. We need only $w=1,3,\ldots,17$. Follow each $w$ until $2^B T^B w/3^d\ge19$ where $d$ counts the odd steps. This last quantity never decreases and (4) excludes every later possibility. At odd endpoints test $a+s=2^{e+j}$ and $D\le19$. Conversely the difference $Dm$ is divisible by $2^B$ so each retained path lifts, followed by the signed lift already described. These finite searches all finish within 30 steps.

Here are the counts, retaining odd sources first and then adding all their doublings through $19m$.

| Crest index | From (3) | From (4) with $d<129$ | Total including doublings |
|---:|---:|---:|---:|
| 0 | 13 | 10 | 44 |
| 1 | 9 | 19 | 48 |
| 2 | 5 | 4 | 14 |
| 3 | 3 | 1 | 5 |

The [verifier](../checks/four-crests.js) generates these lists. The bounds $D\le19$ in (3) and $2^{e+j}\le4a$ in (4) limit the required negative tree. Its inverse moves are doubling and $(2s+1)/3$ when integral, omitting the loop at 1. The computed range needs fewer than 12 doublings for (4). All retained odd-count requirements hold already at $t=9$. All slopes after the allowed doublings are strictly below 19 and the next doubling takes them strictly above 19. The formulas are independent of $t$ and distinct as affine functions, verified by distinct values on one admissible input. Thus the list works without coincidences for all sufficiently large $m$. Parity is fixed by lifting, and divisibility by 3 and 9 for the tests follows by reducing the formulas using $3^{129}\mid m$. The two small test triples in §2 occur at crest 0, $3U$ at crest 1 and $3V$ at crest 2. All listed values are at least $m$ and (2) gives the visits for $U$ and $3V$. The list contains no $V$.

## 4. Visitors of unrestricted length

It remains to bound visits that use the cut $d=129$. For each odd $w$ follow exactly 129 odd departures, including all intervening and trailing halvings to the next odd value $a_w$. This uniquely specifies the length $B_w$ in (4), since both ends there are odd. Write
$$
        N_w=B_w+1+\lfloor\log_2 a_w\rfloor .
$$
For this $w$, all possible cut slopes are among $D=2^N/3^{129}$ with $N\ge N_w$. The smallest such $D$ is larger than $w$. The computation below also verifies that it exceeds 19 for every $w$.

For fixed $N,w$, the actual cut $2^N(m/3^{129})+w$ is uniform modulo every power of three as (1) varies. An inverse path from the cut to a source at most $19m$ must have gain at least $D/19$ in the fixed-word limit, where the gain is $3^p/2^l$ for $p$ odd inverses in $l$ steps. Equality is impossible by the factor 19. The cost in relative density is at most $(19/D)^2$ by [Note 005 §3](005-patterns.md). In detail, each word is legal in one residue modulo $3^p$. Multiplying its probability by the squared gain gives the binary product weight with odd probability $3/4$. First crossings are prefix-free. Identical cuts cost only once even if different crests generate them.

This calculation first restricts visitor times to a fixed bound. To remove it use [Note 004 §1](004-third.md) on an interval of size $O_t(X)$ containing all relevant sources and targets for $m\le X$. The number of distinct sites there reached at times beyond the cutoff is $o(X)$ in the successive limits of $X$ and then the cutoff. Both $Y_j$ are injective affine functions of $m$ and the progression has fixed positive density. Hence we may use finite-word comparisons and then let the cutoff tend to infinity. This also gives existence of the relative densities used in §2.

Summing the squares over the doubling sequence of slopes gives an upper bound on the proportion with omitted visitors of
$$
 \frac{4\cdot19^2}{3}\sum_{w\ {\rm odd}}\frac{9^{129}}{4^{N_w}}.       \tag{5}
$$
Take $W=2^{22}$. For $w<W$ the minimum $N_w$ is 222 and the partial bound in (5) is at most $878485/10^{12}$. For $w>W$ use $2^{N_w}/3^{129}>w$ and $\sum_{w>W,\ w\ {\rm odd}}w^{-2}\le1/(2(W-1))$ by integration. The total loss is strictly below $59/10^6$, proving §2.

## 5. Reproduction and limitation

Run **node collatz/checks/four-crests.js**. The check uses an exact 12-step parity table to compute the histogram of $N_w$ over 2,097,152 odd inputs. It checks integer ranges and sums the histogram with integer fractions. The independent direct trajectory checks of the visitor formulas use $t=9,10,21,64$.

The two-test implication in §1 does not require the percentage estimate. The estimate tells us which smaller tests are forced to stay inside these particular sets, even with no bound on visitor times. It cannot tell whether the smallest failure, if any, belongs to the typical part of a progression, or to this progression at all. It also does not prove the tripling implication at $U$ or $V$.
