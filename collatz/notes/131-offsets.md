# What an escape would force at every observation time

1 January 2027 · A summable sequence of visitor probabilities · [Integer checks](../checks/offsets.js) · [Log](../LOG.md)

If a positive orbit escapes to infinity, how hard is it to find a smaller visitor to a nearby orbit? We vary the start while keeping two things fixed. Its first $t$ steps have the same parities as a chosen start $b$, and it agrees with $b$ in its first $R$ base-three digits. The visitor is allowed unlimited time.

An escaping component would have one distinguished start for which the chance of a smaller visitor is small at **every** observation time once enough ternary digits are fixed. We give a summable bound, a converse, and a lower bound on how slowly that probability must decay. The estimates allow such a sequence to exist. This is a criterion for escape, leaving the question of nontrivial cycles separate.

## 1. The dichotomy

Use $T(2v)=v$, $T(2v+1)=3v+2$. For $b,R\ge1$ and $t\ge0$ integers, let
$$
 p_{R,t}(b)=\Pr\big(\exists\,1\le x<n,\ \ell\ge0:\ T^\ell x=T^t n
                          \mid n\equiv b\bmod 2^t3^R\big),
 \quad p_R(b)=\sup_{t\ge0} p_{R,t}(b).
$$
Probability means relative natural density, first at fixed $b,R,t$. Existence and the finite-clock limit are explained in [Note 130 §1](130-arrival-mass.md). In fact $p_{R,t}$ is nondecreasing in $t$. A bounded-clock meeting at $t$ eventually depends only on the ternary digits of the progression parameter, by the affine word formula. Restricting that parameter to even integers preserves the density and imposes the next binary digit. Append one step to each path and then remove the bound on the visitor clock.

Two starts belong to the same component when their forward paths meet. On an escaping component define
$$
 G_i(x)=3^{J_i(x)}/2^i,\qquad
 W(x)=\lim_{i\to\infty}\frac{T^i x}{G_i(x)}
     =x\prod_{i\ge0,\ T^i x\ {\rm odd}}\left(1+\frac1{3T^i x}\right).
$$
Here $J_i(x)$ counts odd departures in $i$ steps. The bound on distinct departures in [Note 114 §3](114-precision.md) gives $x\le W(x)\le2^{48}x$. Thus the minimum of $W$ in this component is attained. Break ties by taking the smallest start.

**Theorem.** Exactly one of the following holds for any $b$.

* The component escapes and $b$ is its selected minimum. Then
$$
                \sum_{R\ge1}p_R(b)
       \le \sum_{w\ge1}\min\{1,W(b)^2/w^2\}<\infty .               \tag{1}
$$
* For every sufficiently large $R$ there is a finite $t$ with $p_{R,t}(b)=1$. The same $t$ works for all those $R$.

In particular an escaping positive orbit exists if and only if some $b$ satisfies $\liminf_R p_R(b)<1$. The quantifiers matter. Both the start and the number of prescribed ternary digits are fixed before taking the supremum in $t$.

## 2. Why all times can be charged together

Suppose $b$ escapes. For a start $w$ in its component, take any meeting $T^\ell w=T^t b$. Define
$$
 r(w)=J_\ell(w)-J_t(b),\qquad s(w)=\ell-t,\qquad
 D(w)=2^{s(w)}3^{-r(w)}=\frac{W(w)}{W(b)}.                            \tag{2}
$$
Both differences are independent of the meeting. Advance the earlier meeting along the common orbit to the later date on the $b$ side. A different clock on the $w$ side would give a repetition. The last identity follows from $W(T^i x)=G_i(x)W(x)$.

Take $b$ to be the selected minimum. Every $D(w)\ge1$, with equality possible only for $w\ge b$. Thus the preliminary test of [Note 130 §1](130-arrival-mass.md) never gives a smaller visitor. Its sum over cuts at $J_t(b)+R$ odd inverses is exactly
$$
 S_{R,t}=\sum_{\substack{w\ {\rm odd},\ r(w)=R\\
                          w\ {\rm reaches}\ T^t b}}D(w)^{-2},
$$
where all $w$ lie in the component of $b$. Indeed no path in this component repeats a site. These sums increase to
$$
 S_R=\sum_{w\ {\rm odd},\ r(w)=R}D(w)^{-2}.
$$
The two-sided estimate in Note 130 applies at every date. Its normalized height $T^t b/G_t(b)$ is at most $W(b)$. Consequently
$$
          \frac{2S_R}{33(W(b)+7)}\le p_R(b)\le S_R.                 \tag{3}
$$
Each odd $w$ is charged at most once in $\sum_{R\ge1}S_R$, regardless of how many dates see it. Since $D(w)\ge\max(1,w/W(b))$, this proves (1).

If another $w$ beats $b$ on the ordered pair $(W(x),x)$, take a fixed meeting. For $R\ge\max(1,r(w))$ and $n=b+2^t3^R k$, the integer $w+D(w)(n-b)$ reaches $T^t n$ in $\ell$ steps. Its displacement from $w$ is $2^\ell3^{R-r(w)}k$, so the prescribed word lifts. The visitor is smaller for all sufficiently large $n$, either by the strict slope comparison or by the tie rule.

Finally any positive orbit with a repetition is eventually periodic. The multiplier around a positive cycle is less than one, since the affine additive term is strictly positive. Thus some fixed $t$ has $G_t(b)<1$ and $T^t n<n$ on all sufficiently large representatives of the progression. Take $x=T^t n$ with visitor clock zero. This proves the second case for every $R$.

## 3. How the decay reflects individual meeting times

For a selected minimum as above, (3) gives two more equivalences. All implicit constants here may depend on $b$. Write $r_+(w)=\max(0,r(w))$ for odd starts in the component.

* Some exponential upper bound $p_R\ll e^{-cR}$ with $c>0$ holds if and only if $r_+(w)\ll\log(2w)$ for all such $w$.
* Some power upper bound $p_R\ll R^{-c}$ with $c>0$ holds if and only if $r_+(w)\ll w^C$ for some $C>0$ and all such $w$.

In either forward direction a single term in (3) gives $p_{r(w)}\gg_b w^{-2}$ when $r(w)>0$, since $W(w)\le2^{48}w$. In reverse, an offset $R$ forces $w$ above an exponential or power threshold respectively. Sum the reciprocal squares beyond that threshold. No such upper rate is assumed in (1).

## 4. A lower rate from inverse paths

For the selected minimum there is also an absolute $\lambda$ with $3/4<\lambda<1$ such that
$$
                          p_R(b)\gg_b\lambda^R .                   \tag{4}
$$
We give the details because using only typical binary word lengths would lose the strict improvement over $3/4$. This part uses the uniform inverse estimate in [Note 106 §§5–6](106-layer.md). The dichotomy in §1 does not require that estimate.

Use $F_p(z)$ from [Note 130 §4](130-arrival-mass.md), the sum of squared gains over all legal inverse words from $z$ stopped at odd inverse number $p$. We first show $F_p(z)\gg\lambda^p$ uniformly when $3\nmid z$.

Use the strict reverse paths of Note 106 at tilt $1/64$. In its notation $M_l(j)$ is the sum of the gains $3^j/2^l$ of those paths at length $l$ and odd count $j$. Take $l=\lfloor2k-\sqrt k\rfloor$. Uniformly on units,
$$
                         M_l(k+1)\gg k^{-1/2}.
$$
Indeed Note 106 writes $M=e*P$ in length and count, with $P_l(j)=2^{-l}\binom lj$. The absolute row sums of $e$ decrease faster than any power, and its total sum is uniformly positive on units. For each fixed shift $(a,c)$ the ratio $P_{l-a}(k+1-c)/P_l(k+1)$ tends to one by the factorial formula. For $a\le l/2$ it is bounded by a constant using the binomial maximum and $P_l(k+1)\asymp k^{-1/2}$ by Stirling. For larger $a$ use $O(\sqrt k)$ and the rapid tail. This proves the uniform claim by truncation.

Cut these paths immediately at the $k$th odd inverse. The endpoint there is a unit, since another odd inverse is possible after some doublings. For a prefix with $u$ steps left, all completions carry relative gain at most $3u/2^u\le3/2$ in total by placing the remaining odd inverse. The distinct prefixes thus have total gain $\gg k^{-1/2}$, and each gain is at least $3^k/2^l$. Their squared gains sum to at least
$$
                c_0 k^{-1/2}(3/4)^k\,2^{\sqrt k}
$$
with $c_0>0$ independent of the unit. Fix a large $k$ so this exceeds $(3/4)^k$ and choose $\lambda$ strictly between $3/4$ and 1 with $\lambda^k$ below this lower bound. Concatenate these blocks. Parsing is unique by odd count, gains multiply, and all block endpoints are units. For the bounded remainder one can always choose a gap of at most six steps ending in an odd inverse to a unit, since powers of 2 run through the units modulo 9. This proves the asserted bound on $F_p$.

The selected $b$ is odd, since an even start halves to a strictly smaller $W$. Hence $Tb$ is prime to 3. At $t=1$, (3) and Note 130 give
$$
              p_R(b)\gg_b S_{R,1}=F_{R+1}(Tb)/(3/2)^2,
$$
proving (4).

## 5. Reproduction and limit

Run **node collatz/checks/offsets.js**. The check uses segments without repeated sites and only the listed finite ranges. For odd $w<8192$ it compares forward intersections against reverse enumeration at the final date, keeping $1\le r(w)\le6$ and $s(w)\le16$. It checks the lifted meetings and the uniqueness of both offsets.

| $b$ | Final date | Meeting pairs counted by date | Distinct starts charged |
|---:|---:|---:|---:|
| 27 | 13 | 2,754 | 320 |
| 511 | 13 | 307 | 24 |
| 127 | 9 | 490 | 64 |

All three examples eventually reach 1. Their finite behavior illustrates the counting identity only. Summability is compatible with the lower bound (4). We have neither exhibited an escaping minimum nor excluded all of them. A possible next test is to use the exact rational recursion for $S_{R,t}$ to constrain the offsets from one date to the next.
