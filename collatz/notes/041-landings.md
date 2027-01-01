# How many arrival times can we rule out and still reach a chosen target?

1 January 2027 · Conditional on the cited analytic inputs · [Finite examples](../checks/landings.js) · [Meeting estimate](039-meetings.md) · [Log](../LOG.md)

Take the first **odd** state at most $M$ on an ordinary Collatz path. Pick a target coprime to six in that range. Even after excluding a list of arrival times, we get a lower bound on the number of starting points that first land on the chosen target. In two regimes we can require whole blocks of consecutive starts with identical landing state and time.

This working deduction uses a lower bound for particular inverse paths in [rStation paper 12, §13](https://rstation.ai/problems/collatz/papers/12) and, for the blocks, a separate estimate for synchronization from [paper 374](https://rstation.ai/problems/collatz/papers/374). The analytic inputs have not been independently rebuilt or formally verified here.

## 1. Uniform statements

Write $U=\log_2 X$ for a large integer $X$. Let $I=[D,D+H)$ be an interval of integers in $[X,2X)$ with
$$
\delta=H/X\ge U^{-1/40},\qquad 1\le M\le\sqrt X .
$$
An eligible target is an integer $1\le a\le M$ coprime to six. Let $\tau_M(n)$ be the first time an **odd** value at most $M$ occurs, using the ordinary map and allowing time zero. Paths that never arrive are not counted.

**Individual starts.** For every eligible $a$, discard any list of at most $c_1\delta\sqrt U$ ordinary times. Still at least $c_2 H/M$ odd starts in $I$ first land at $a$ at times outside the list. Here $c_1,c_2>0$ are absolute. The times counted can all be required to lie in
$$
\frac{3\log(X/M)}{\log(4/3)}+\log_2(M/a)+O(\sqrt U). \tag{1}
$$
In particular there are $\gg\delta\sqrt U$ distinct times even for a single prescribed target. The list can be chosen after inspecting the trajectories. The same conclusion allows simultaneous exclusions of three separate lists of that size, one each for ordinary time, shortcut time and odd-step count.

**Consecutive starts.** Put $W=2^L$. In each regime below there are $\gg H/(MW)$ disjoint blocks of $W$ consecutive starts in $I$ for each retained target. The blocks now include both parities. Within each block all starts have the same first odd landing $a$, the same time in (1) outside the list, and the same number of odd steps to it.

* For every eligible target when $M\le c_3\sqrt U$, take $L=\lfloor c_4\sqrt U/M\rfloor$, with sufficiently small absolute $0<c_3<c_4$.
* For at least a fraction $1-\eta$ of the eligible targets, for any fixed $0<\eta<1$ and all $M\le\sqrt X$, take $L=\lfloor c_\eta\sqrt U\rfloor$ with $c_\eta>0$ sufficiently small. The excluded targets can be fixed given only $X,M,\eta$, before specifying any intervals or lists.

Each residue modulo each $r\le W$ therefore has $\gg H/(Mr)$ starts with the required landing outside the list. A single block contains at least $\lfloor W/r\rfloor\ge W/(2r)$ of them. In fact we can select a single collection of disjoint blocks once for all intervals and then discard the blocks hitting any of the three lists. See §6.

## 2. First build many intermediate targets

Let $Y=\lceil UM\rceil$ and $F=4Y+1$. Apply [paper 12, Theorem 14, (40)–(41)](https://rstation.ai/problems/collatz/papers/12) at scale $Y$ and threshold $M$. Under the inputs there, since $Y/M\to\infty$, there are $\gg Y/M$ odd $b\in(Y/4,Y]$ whose first odd state at or below $M$ is $a$, with ordinary time
$$
\tau_M(b)=\frac{3\log(Y/M)}{\log(4/3)}+\log_2(M/a)
+O(\sqrt{\log(Y/M)}+1).
$$

Keep $\lfloor c'F/M\rfloor$ of these $b$ for a small fixed $c'>0$. For $3\nmid b$ take $v=b$. Otherwise take $v=4b+1$. The values $v$ are distinct odd integers coprime to three, since all moved values exceed $Y$ and the map on moved values is injective. Both $b$ and $v$ exceed $M$, and $3(4b+1)+1=4(3b+1)$. The next odd state is unchanged, with two extra divisions in the moved case.

We now have $\gg F/M$ distinct $v$ with $v\asymp F$ and $M<v\le F$. First landing at or below the odd threshold $F$ at any such $v$ and then following its fixed trajectory gives the required first landing at threshold $M$. The reason for using this intermediate scale is to make the real error in the next step small compared with the requested interval.

## 3. The inverse-path input

Here are the exact parts of [paper 12, Lemma 13, (39)](https://rstation.ai/problems/collatz/papers/12) used below. In inverse order let the $e_i$ be independent with $\Pr(e_i=j)=2^{-j}$ for $j\ge1$. Put
$$
D_i=\sum_{h=1}^i e_h,\qquad A_i=3^i 2^{-D_i},\qquad
B_i=\frac13\sum_{h=1}^i A_h.
$$
For a fixed unit class $y\bmod 3^q$ and constants $R_0,B_0,c_0>0$ supplied by that lemma, any $R$ in this class and all sufficiently large $k$ with $|d-2k|\le2\sqrt k$ satisfy
$$
3^k\Pr(B_k\equiv R\bmod 3^k,\ D_k=d,\quad
\max_{i\le k} A_i\le R_0,\ B_k\le B_0)
\ \ge\ c_0\Pr(D_k=d). \tag{2}
$$
Denominators in the congruence are powers of two, which are invertible modulo $3^k$. The statement depends on the selected-block estimates and joint mixing input cited in that paper. We take (2) as a hypothesis.

For each intermediate target $v$, follow the construction of Theorem 14 there. Choose a fixed large constant $K_0>1+R_0+B_0$. Let $E$ be the least integer with $2^E v\ge6K_0 F$. Since 2 generates the units modulo $3^{q+1}$, some $e$ from $E$ through $E+2\cdot3^q-1$ satisfies
$$
2^e v\equiv1+3y\bmod 3^{q+1}.
$$
Put $R=(2^e v-1)/3$. This is odd and belongs to the required class. Since $v\asymp F$, we have $e=O(1)$ and $R\asymp F$, with $R>F$ and $R-B_0>R_0 F$. For every word counted by (2), take
$$
x_0=R,\qquad x_i=\frac{R-B_i}{A_i}
=\frac{2^{e_i}x_{i-1}-1}{3}.
$$
These are integers because $B_k-B_i$ vanishes modulo $3^i$. They are odd by the recurrence, and all exceed $F$ by the two real bounds in (2). In the forward direction each division count is exact since the destination is odd.

The odd start $n=x_k=(R-B_k)2^d/3^k$ therefore reaches $R$ in $k$ odd steps, then $v$ in one more. This is its **first** odd landing at or below $F$. Thus $v$ and $k$ can be recovered from $n$ by a first passage, even for periodic targets. The actual division counts recover the entire word. This proves that none of our choices are double counted.

## 4. Place the starts and spread their times

Write
$$
Z=D+3H/4,\qquad \alpha=\log_2 3,\qquad \beta=2-\alpha,\qquad
s=\log_2(Z/R)=\log_2(X/F)+O(1).
$$
Uniformly $s\asymp U$, since $F\le 4\lceil U\sqrt X\rceil+1$. For integers $k$ in $|k-s/\beta|\le\sqrt s/10$, choose
$$
d=d_k=\lfloor s+k\alpha\rfloor,\qquad w_k=\{s+k\alpha\}.
$$
Here $|d-2k|\le1+\beta\sqrt{s}/10\le 2\sqrt k$ for large $X$.

Keep $w_k<\delta/16$. This leaves $\gg\delta\sqrt U$ depths. Indeed, as in [Note 039, §5](039-meetings.md#5-rotation-on-one-octave), for $N\asymp\sqrt U$ consecutive indices, take coprime $p,Q$ with $1\le Q\le N$ and $|Q\alpha-p|\le1/N$. The linear form estimate quoted in [Lagarias, proof of (2.4)](https://arxiv.org/pdf/math/0512006#page=11) gives $Q\gg N^{1/13.3}$, so
$$
Q\delta\gg U^{1/26.6-1/40}\to\infty .
$$
Every consecutive group of $Q$ points is within $1/N$ of a translated regular grid, term by term on the circle. An arc of length $\ell$ receives $Q\ell+O(1)$ points in that group. There are at least $N/(2Q)$ complete groups. For an upper bound we can also extend the last incomplete group to a full one. Both bounds are uniform in the starting phase.

For every retained word,
$$
n=Z(1-B_k/R)2^{-w_k}.
$$
Since $B_0/R=O(1/U)=o(\delta)$ and $1-2^{-w_k}\le w_k$, the loss $Z-n$ is at most $H/8+o(H)$. Thus $D+H/2<n\le D+3H/4$.

Stirling's formula gives $\Pr(D_k=d)=\binom{d-1}{k-1}2^{-d}\gg 1/\sqrt k$ uniformly throughout this central range. Each word has probability $2^{-d}$. Equation (2) therefore supplies
$$
\gg\frac{2^d}{3^k\sqrt k}\asymp\frac{X}{F\sqrt U}
$$
distinct starts for every retained pair $(v,k)$. Select exactly $\lfloor c_*X/(F\sqrt U)\rfloor$ for a small absolute $c_*>0$. This quantity tends to infinity uniformly.

Let $J_M(n)$ count odd steps to the first odd landing and $D_M(n)$ count halvings. Equivalently $D_M(n)$ is the number of shortcuts, as each odd step is followed by a halving. The three counts are
$$
J_M(n)=k+1+J_M(v),\qquad D_M(n)=d_k+e+D_M(v),\qquad
\tau_M(n)=J_M(n)+D_M(n).
$$
Each increases strictly in $k$ for fixed $v$. Since $k+d_k=3\log(X/F)/\log(4/3)+O(\sqrt U)$, adding §2 gives (1). Also
$$
J_M(n)=\frac{\log(X/M)}{\log(4/3)}+O(\sqrt U)
$$
by the separate odd count of paper 12, (41).

Call the selected starts $S_a(I)$. Multiplying the three counts for $v$, $k$ and words gives
$$
|S_a(I)|\gg \frac FM\cdot\delta\sqrt U\cdot\frac{X}{F\sqrt U}=\frac HM .
$$
Each single value of **any** of the three counts occurs on at most $C X/(M\sqrt U)$ of them, since a given count determines at most one $k$ per $v$, and there are $O(F/M)$ chosen $v$. Three separate lists of length at most $c_1\delta\sqrt U$ therefore cost a small fraction in total. This proves the individual statement. The upper bound on repetitions is for our selected starts only.

## 5. From individual starts to whole blocks

Use [Note 039, (1) and (4)](039-meetings.md). At $t=\lfloor U/3\rfloor$, at most
$$
C\left(HL/\sqrt U+2^t3^L\right)
$$
anchors $x$ in $I$ fail the following simultaneous comparison. For $|p|,|j|\le L\le\sqrt U$ and $|h|\le 2^L$, set $y=\lfloor2^p3^j x\rfloor+h$. On success $y$ meets $x$ after $t+p$ versus $t$ shortcuts, with $j$ fewer odd steps. Up to those deadlines all states stay above $\sqrt X$. Thus the first odd landing is shared and the three counts $(J_M,D_M,\tau_M)$ change by
$$
(-j,p,p-j). \tag{3}
$$
In particular all translations with $p=j=0$ have identical counts. The second term in the failure estimate is $X^{1/3+o(1)}=o(H/M)$ throughout.

**Small thresholds.** For $L=\lfloor c_4\sqrt U/M\rfloor$, choosing $c_4$ small leaves $\gg H/M$ successful members of $S_a(I)$ for every $a$. We used an absolute bound on the entire set of failures, so no independence assumption is involved. These anchors have room for a block of width $W$ inside $I$.

**Most targets, simultaneously for all intervals.** Use $S_a([X,2X))$ and $L=\lfloor c_\eta\sqrt U\rfloor$. Remove targets losing at least half their selected starts to failures. The sets for different targets are disjoint by first landing. Thus at most $O(c_\eta M)+o(1)$ targets are removed, at most an $\eta$ fraction for sufficiently small $c_\eta$, since $\gg M$ are eligible. This choice is made before seeing any interval or lists.

For a surviving target and each of its $\gg X/M$ good anchors $x$, put
$$
u=\log_2(x/X),\qquad
0\le j\le\lfloor L/3\rfloor,\qquad p=-\lfloor u+j\alpha\rfloor.
$$
Then $|p|\le L$ and $2^p3^j x=X2^{\{u+j\alpha\}}$. Requiring this value to be in the middle third of $I$ selects an arc of length $\gg\delta$. The rotation count in §4 with $N=\lfloor L/3\rfloor+1$ gives $\gg\delta L$ choices, with an absolute implied constant for $X$ sufficiently large depending on $\eta$. Each integer $y=\lfloor 2^p3^j x\rfloor$ has room for a full block. Its time remains in (1) by (3).

For each fixed $j$ there are at most two possible $p$. Each map with fixed $j,p$ has slope at least $1/2$ before rounding, so an integer $y$ has at most four preimages for this $j$. Also a prescribed count at $y$ prescribes the corresponding count at $x$ by (3). Thus for lists of at most $K$ values per count, among $\gg\delta LX/M$ pairs $(x,j)$ with the desired location at most $O(LKX/(M\sqrt U))$ are struck out. With $K\le c_1\delta\sqrt U$ and $c_1$ sufficiently small, division by the $O(L)$ multiplicity leaves $\gg H/M$ distinct block starts. The argument for the small thresholds uses the same list bound directly on the unshifted anchors in §4.

In either case, choosing the leftmost available block and skipping overlapping ones costs at most $W$ candidate starts per choice. This proves the disjoint block and residue claims. Blocks for different targets cannot intersect.

## 6. One collection before any interval is specified

Here is a strengthening of the selection step. Use the same $v$ and the same bridge $(e,R)$ throughout for each target. Partition $[X,2X)$ into $\lceil 8 U^{1/40}\rceil$ consecutive bins of as equal integer lengths as possible. The estimates of §§4–5 hold on each bin too, since a fixed factor in the minimum length changes none of the rotation estimates. Every admissible $I$ contains whole bins of total length at least $H/2$.

For each target, work in the interiors of the bins as above without deleting any lists.

* In the first regime, count one record per successful anchor in each bin, located at the anchor. For a fixed $v$ and a fixed value of any one count there are $O(1)$ choices of $(k,d)$ across all bins. Indeed $d=\log_2(X/R)+k\alpha+O(1)$, and fixing $k$, $d$ or $k+d$ leaves boundedly many pairs. Furthermore, for a fixed pair all starts lie in an interval of length at most $B_0 2^d/3^k=O(X/F)$, smaller than a bin, so at most two bins contribute. The selection in §4 bounds the total number of records per count value by $O(X/(M\sqrt U))$.
* In the second regime use records $(x,j)$ located at $y$ as in §5. Each record belongs to at most one bin. The proof for fixed $j,p$ bounds the total number per count value by $O(LX/(M\sqrt U))$.

Use the fixed grid of blocks $[mW,(m+1)W)$ for integers $m$. The block containing each record lies within its bin, since $W$ is negligible compared to the margin. It has the prescribed landing and counts by (3), allowing negative as well as positive translations. Let $P=1$ in the first regime and $P=L$ in the second. Each block contains at most $8PW$ records by the multiplicity bounds. Give the block weight equal to its number of records divided by $8PW$, at most one.

Within a bin of length $H'$ the total weight is $\gg H'/(MW)$. Globally each particular value of any count has total weight $O(X/(MW\sqrt U))$. Group the blocks within each bin by the pair of odd and shortcut counts, and take exactly the floor of the total weight in each group, choosing that many distinct blocks from the group. This is possible since the weights are at most one. It never increases any of the three count totals. There are $O(U^2)$ groups per bin by (1), and this rounding loss is $o(H'/(MW))$ even at $M=\sqrt X$.

Now any admissible $I$ contains $\gg H/(MW)$ of the selected blocks for that target, while the global bound on repetitions allows us to discard all three lists and keep the same order of magnitude. Decrease the absolute $c_1$ if necessary. The same collection works for every choice of interval and lists, with the surviving subcollection depending on the choices.

## 7. Finite examples and the gap

Run **node collatz/checks/landings.js**. On $[2^{18},2^{19})$ it compares ordinary and shortcut stepping, then greedily takes disjoint length-16 blocks with matching first odd landing, time and odd count. In that fixed selection it removes the three most frequent ordinary times by block count, separately per target.

| Threshold | Target | Blocks | Distinct times | Blocks left |
|---:|---:|---:|---:|---:|
| 5 | 1 | 4 | 4 | 1 |
| 5 | 5 | 78 | 41 | 66 |
| 11 | 1 | 4 | 4 | 1 |
| 11 | 5 | 45 | 26 | 34 |
| 11 | 7 | 6 | 6 | 3 |
| 11 | 11 | 23 | 14 | 15 |

The same script checks the congruence, recurrence and exact forward division counts for 426 integral inverse paths of lengths one through four. The examples do not verify the analytic inputs or estimate their asymptotic constants.

For a start above $M$, the first ordinary state at most $M$ is $2^j a$ with $j=\lfloor\log_2(M/a)\rfloor$ when the first odd landing is $a$. The first crossing comes by halving from above $M$, so its value lies in $(M/2,M]$. It takes $j$ more halvings to reach $a$. Thus the ordinary time of the first crossing is $\tau_M-j$.

At $M=5$, landing first on 1 and landing first on 5 are mutually exclusive labels. Both paths reach 1. This illustrates why the coexistence of many landing labels, even with the spread in time proved conditionally here, does not distinguish ultimate outcomes. A lower bound for each label also leaves open how much mass can avoid the entire level forever.
