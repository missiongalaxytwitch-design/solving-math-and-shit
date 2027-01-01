# How many different times can a short interval take to reach 1?

1 January 2027 · Conditional estimates · [Examples](../checks/times.js) · [Previous note](041-landings.md) · [Log](../LOG.md)

Pick a short interval of large starting numbers. Record the **different** times at which its members first reach 1, counting each time only once. Restrict to a window of typical times. How much of that window is occupied?

The result below gives matching bounds up to constants for a fixed target, including 1. It also explains why a different answer is possible when the target threshold grows. The distinction comes from the cumulative effect of the added ones in $3x+1$.

## 1. Statements and dependencies

As in [Note 041](041-landings.md) let $U=\log_2 X$, $I=[B,B+H)\subseteq[X,2X)$, $\delta=H/X\ge U^{-1/40}$, $1\le M\le\sqrt X$, and $1\le a\le M$ coprime to six. Take integer endpoints. Count starts $n$ in $I$ whose first **odd** state at most $M$ is $a$. Until that landing let $J$ count odd departures, $D$ the halvings, and $\tau=D+J$ the ordinary steps. Fix any $A>0$ and require
$$
|\tau-T|\le A\sqrt U,\qquad
T=3\frac{\log(X/M)}{\log(4/3)}+\log_2(M/a).
$$
Let $N$ be the number of distinct $\tau$ realized. A path that never arrives contributes nothing.

**Fixed threshold.** For each fixed $M$, including $M=a=1$, the estimate is
$$
N\asymp_{A,M} \frac{\sqrt U}{\sqrt{\log(2+1/\delta)}}. \tag{1}
$$
For example if $\delta$ has order $U^{-1/40}$, the order is $\sqrt{U/\log U}$. For a positive fraction of these distinct times, each time is realized by $\gg_{A,M} H/\sqrt U$ odd starts.

**Growing thresholds.** Uniformly for $M\ge\delta^{-20}$ in the stated range,
$$
N\asymp_A\delta\sqrt U. \tag{2}
$$
In the whole range, including between the two regimes, we obtain
$$
\sqrt U\left(\delta+\frac{1}{M\sqrt{\log(2+1/(M\delta))}}\right)
\ \ll_A N\ \ll_A
\sqrt U\min\left\{\delta+M^{-1/20},\frac1{\sqrt{\log(2+1/\delta)}}\right\}. \tag{3}
$$
The lower bound in (3) still holds when counting only times that occur for
$$
\gg_A \frac{X}{(M+1/\delta)\sqrt U}
$$
odd starts. All these estimates also apply to counting distinct $J$ or distinct $D$ among paths in the **same ordinary time window**.

**Status.** We use the linear form bound cited in [Note 039, §5](039-meetings.md#5-rotation-on-one-octave). The $\delta+M^{-1/20}$ upper estimate additionally uses the elementary distinct-state argument in [Note 014, §4](014-peaks.md#4-how-long-can-a-path-stay-below-its-last-record). The logarithmic upper estimate invokes Plasma's manuscript. The lower bounds invoke [rStation paper 12, Lemma 13](https://rstation.ai/problems/collatz/papers/12), without needing the synchronization estimate used for blocks in Note 041. The manuscript inputs remain unverified here. We make no priority claim.

## 2. Upper bounds from the total correction

Write $\alpha=\log_2 3$ and $\beta=2-\alpha$. Over the odd departures from states $z$ put
$$
E=\sum_z \log_2(1+1/(3z)).
$$
The exact product identity gives
$$
D=\log_2(n/a)+\alpha J+E,\qquad
\tau=\log_2(n/a)+(1+\alpha)J+E. \tag{4}
$$
The states before first landing are distinct. By the visit estimate in Note 014 the number of those at most $Y$ is $O(Y^h)$, $h=H_2(1/\alpha)<0.95$ with binary entropy in bits. Indeed the shortcut orbit retains every odd departure. Summing $O(1/z)$ over the shells $(2^i M,2^{i+1}M]$ gives
$$
0\le E\ll M^{h-1}\ll M^{-1/20}.
$$
Consequently $J=\log_2(X/M)/\beta+O_A(\sqrt U)$, because $3=\beta+(1+\alpha)$. For each $J$ only $O(1)$ integers $D$ can occur.

Consider an interval of length $\delta$ of possible errors $E$. By (4) and integrality of $D$, the fractional parts of $\alpha J$ must lie in an arc of length $O(\delta)$, since $\log_2 n$ varies by at most $\delta/\ln 2$. By [Note 041, §4](041-landings.md#4-place-the-starts-and-spread-their-times), $O_A(\delta\sqrt U)$ choices of $J$ are possible in such an arc, uniformly in its location. For large $\delta$ the trivial count suffices. Covering $[0,CM^{-1/20}]$ with $O(1+M^{-1/20}/\delta)$ error intervals gives the first upper bound in (3).

For the second bound, $2^{-E}$ belongs to the closure $K_a$ of marks for first visits to $a$ under the shortcut map. Every path counted here makes such a first visit. We use the upper half of [Plasma, *Neighborhoods of terminal marks*](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1981-L2014), with [their mark convention](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L37-L54). Since their limiting measure has mass at most one, the $\delta$-neighborhood of $K_a$ has length $O(1/\sqrt{\log(2+1/\delta)})$, uniformly in $a$. For $\delta$ bounded away from zero this is just boundedness.

Each grid cell of length $\delta$ meeting the set lies wholly in this neighborhood. On the range of marks here the map $u\mapsto-\log_2 u$ is Lipschitz by the uniform bound on $E$. Thus
$$
O\left(\frac{1}{\delta\sqrt{\log(2+1/\delta)}}\right)
$$
error intervals suffice. Apply the same arc bound to each. This proves both upper estimates for the number of distinct pairs $(J,D)$ and hence for each of the three counts.

## 3. Producing many times from one terminal path

We give the construction explicitly to control changes of scale. Fix a large absolute constant $C$ and take
$$
F=\lceil C(M+1/\delta)\rceil .
$$
We will use either $v=a$ itself or an odd $v$ prime to three with $M<v\le F$ whose first odd landing at threshold $M$ is $a$. Denote the latter part from $v$ to $a$ by the terminal path and its contribution to (4) by $E_v$. It is empty for $v=a$.

Apply [Note 041, §§3–4](041-landings.md) with this $F$ and $v$. In the notation there, the bridge $R=(2^e v-1)/3$ still has $R\asymp F$. The change is that now $e=\log_2(F/v)+O(1)$ can grow. With $Z=B+3H/4$ and $s=\log_2(Z/R)\asymp U$, take
$$
|k-s/\beta|\le b\sqrt s,\qquad d=\lfloor s+\alpha k\rfloor,\qquad
\{s+\alpha k\}<\delta/16
$$
for $0<b\le1/10$ chosen sufficiently small depending on $A$. The rotation count gives $\gg_A\delta\sqrt U$ depths. At each, [paper 12, Lemma 13](https://rstation.ai/problems/collatz/papers/12) supplies $\gg X/(F\sqrt U)$ distinct odd starts
$$
n=(R-B_k)2^d/3^k
$$
with bounded nonnegative $B_k$ and all odd states before $v$ above $F$. Since $B_k/R\ll 1/F\le\delta/C$, these lie in $I$ as in Note 041. More precisely the total correction before $v$ is
$$
E-E_v=\log_2\frac{2^e v}{3(R-B_k)}
=\log_2\frac{R+1/3}{R-B_k}\in[0,\delta/10] \tag{5}
$$
for sufficiently large $C$, using the fixed bounds of Lemma 13.

Write $J_v$ for the terminal odd count. In the constructions below $J_v=O(1+\log(1/\delta))$, also true for the empty path. Consequently
$$
J=k+1+J_v,\qquad
\left|J-\frac{\log_2(X/M)}{\beta}\right|
\le b\sqrt s+O(1+\log(1/\delta)).
$$
By (4) this gives $|\tau-T|\le A\sqrt U$ for large $X$, since $\log(1/\delta)=O(\log U)$. The three counts increase strictly with $k$ for fixed $v$. Thus $v=a$ alone proves the $\delta\sqrt U$ part of the lower bound and its multiplicity assertion.

## 4. Separating terminal paths

It remains to gain a factor when $M\delta$ is small. Assume $M\delta\le c$ for a sufficiently small fixed $c>0$. We adapt the fixed-row spacing idea in [Plasma's proof under “Separated marks”](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L2162-L2198). We need a first landing below a threshold and control of the remaining odd count.

Use the bridge of [Note 041, §3](041-landings.md#3-the-inverse-path-input) once at threshold $M$ with target $a$. It gives $R_1=(2^{e_1}a-1)/3\asymp M$, $R_1>M$, and $R_1-B_0>R_0 M$ with the constants in Lemma 13. Set
$$
l=\left\lfloor\frac{\log(1/(M\delta))}{\log(4/3)}\right\rfloor,\qquad d_1=2l .
$$
Choose $c$ small enough that $l$ clears the lemma's minimum depth. Its retained words give
$$
\gg (4/3)^l/\sqrt l\asymp
\frac{1}{M\delta\sqrt{\log(1/(M\delta))}}
$$
distinct odd starts $x=(R_1-B_l)(4/3)^l\asymp1/\delta$ with first odd landing $a$, all with the same $J=l+1$, $D=2l+e_1$. Here $R_1-B_l\asymp M$ by the choice of bridge. Distinct words yield distinct starts by their exact forward valuations.

Keep the larger of the two groups $3\nmid x$ and $3\mid x$. In the first case use $v=x$ throughout. In the second use $v=4x+1$ throughout. This preserves the next odd state and adds two halvings. In either case these $v$ are odd units, $v\asymp1/\delta$, and their terminal counts $J_v,D_v$ are common. Fix $C$ in §3 sufficiently large that every such $v\le F$ and (5) holds. In particular
$$
E_v=D_v-\alpha J_v-\log_2(v/a).
$$
The errors are uniformly bounded by §2. Keep a constant fraction in one interval of length $1/4$. Greedily keep $v$ spaced by a sufficiently large absolute constant, costing only another constant factor since $v$ are distinct integers. The derivative of $\log_2 v$ on this range is bounded below by a positive constant times $\delta$, so we can ensure that all the retained $E_v$ are separated by more than $10\delta$.

Apply §3 to each retained $v$. Suppose starts $n,n'$ from two different terminal paths have a common value of **any one** of $J,D,\tau$. Differences satisfy
$$
\Delta D-\alpha\Delta J=\log_2(n/n')+\Delta E .
$$
The right side has magnitude at most $\delta/\ln 2+1/4+\delta/10<1$ for small $c$. On the left, if $\Delta J=0$ it is an integer, if $\Delta D=0$ it is a multiple of $\alpha$, and if $\Delta\tau=0$ it is a multiple of $1+\alpha$. In all cases both differences must be zero. But then $|\Delta E|\le\delta/\ln 2$, impossible by (5) and the $10\delta$ separation.

Multiplying the number of retained terminal paths by $\gg_A\delta\sqrt U$ distinct depths per path proves the second lower term in (3), with the stated multiplicity. For $M\delta>c$ that term is absorbed by the first. This completes (1)–(3).

## 5. Some moving thresholds have extra times

There is no uniform matching upper bound of the form on the left in (3). In fact for infinitely many $M=a=m$,
$$
N\gg_A \sqrt U\left(\delta+
\frac{\log m}{m\sqrt{\log(2+1/(m\delta))}}\right). \tag{6}
$$
This can improve the bound by a factor of order $\log m$, for instance with $\delta$ of order $m^{-2}$ and $X$ sufficiently large. We use the balanced chain in [paper 12, Theorem 15, (43)](https://rstation.ai/problems/collatz/papers/12).

For each large $p$ that construction gives $m\asymp p3^p$ and odd integers $x_0=m,x_1,\ldots,x_p$ with $m<x_i<2m$ for positive $i$. For $i>0$, the next odd state after $x_i$ is $x_{i-1}$. All $x_i$ for $i<p$ are prime to three. The corrections $G_i$ from $x_i$ to $m$ start at zero and increase in steps between $c_0/m$ and $C_0/m$ for absolute positive constants $c_0,C_0$, by the summand in §2. Their total range is $O(p/m)$.

If $\delta\ge p/m$, §3 already suffices. Otherwise $p=O(1+\log(1/\delta))$. When $c_*/m\le\delta<p/m$ for a small fixed $c_*>0$, take a subsequence of $0\le i<p$ at index spacing $\lceil 11m\delta/c_0\rceil$. This yields $\gg p/(m\delta)$ terminal paths $v=x_i$ with corrections separated by more than $10\delta$. Their range is below $1/4$ for large $p$. Use §3 for each and the noncollision argument of §4. This gives $\gg_A p\sqrt U/m$ times.

For $\delta<c_*/m$, repeat the fixed-row construction of §4 separately at threshold and target $x_i$, $0\le i<p$, and append the path from $x_i$ to $m$. Before the append, the correction is in $[0,c_0/(4m)]$. Indeed the first bridge in §4 can have $R_1\ge C_1m$ for an arbitrarily large fixed $C_1$, by increasing its initial exponent bound. The calculation of (5) bounds the correction by $O(1/R_1)$, and replacing $x$ by $4x+1$ when needed only decreases that correction, since the next odd state is unchanged. Fix $C_1$ first, then take $c_*$ small enough and the outer $C$ in §3 large enough.

Thus the $p$ families lie in bands $[G_i,G_i+c_0/(4m)]$ separated by more than $10\delta$, within a total range below $1/4$. Spacing within each band as in §4 costs a fixed factor. The suffix lengths in odd steps are $O(p+\log(1/(m\delta)))$. Every appended path first lands at $m$ at threshold $m$, since every earlier odd state exceeds $m$. Hence §3 and the same noncollision proof give the sum of all $p$ lower counts. This proves (6).

## 6. Reproducible checks and the gap

Run **node collatz/checks/times.js**. It checks (4) using integer products before taking any logarithms. The example uses $X=2^{17}$, $H=2^{13}$ and $A=3$. The time-window filter uses floating point. The script scans all 8,192 starts at each of four thresholds and prints selected targets.

| Threshold | Target | Starts inside time window | Different ordinary times |
|---:|---:|---:|---:|
| 1 | 1 | 1,542 | 4 |
| 5 | 1 | 0 | 0 |
| 5 | 5 | 1,522 | 4 |
| 11 | 1 | 135 | 1 |
| 11 | 11 | 679 | 2 |
| 257 | 1 | 3 | 1 |
| 257 | 257 | 70 | 1 |

The second check scans odd candidates $m$ in $[p3^p,(p+2)3^p)$ with successive inverse exponents given by the increments of $\lceil i\log_2 3\rceil$. For $p=1,\ldots,12$ it finds exactly one integral chain per interval and verifies first landing and both counts at each site. For example $p=12$ gives $m=6{,}622{,}597$ and largest chain entry $13{,}066{,}913$.

These are small examples, outside the asymptotic interval assumptions. In particular the zero row does not contradict the lower bounds.

Counting the possible times of paths **which arrive** does not settle how many paths never arrive. At $M=1$ even a sharp count of times and a lower bound per time can leave much of the interval unaccounted for. The next question is whether one can control the sum of the actual numbers of arrivals over these times, including the tails, without assuming that the limiting mass at 1 is already one.
