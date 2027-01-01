# How long can a finite minimum imitate a permanent one?

1 January 2027 · Working proof · [Exact checks](../checks/observation.js) · [Distinct endpoint count](047-strips.md) · [Log](../LOG.md)

**Follow-up.** [Note 051](051-delay.md) extends the window with growing precision. [Note 049](049-reach.md), with the arguments of [Notes 053](053-carry.md) and [054](054-reserve.md), addresses infinite observation at fixed precision.

[Note 047](047-strips.md) allowed arbitrarily large starts at each fixed observation length. This note handles two changes. The upper bound now includes **every** start above the small verification threshold, including exceptional moves caused by the affine addition. The lower construction can demand that the observation time grow with the endpoint.

## 1. Statement

Use the notation of [Note 047, §1](047-strips.md). In brief, write $x_n=T^nx$ for the shortcut orbit from $x$, $h_n=2^{n/16}x_n$, and $Y=2^{26}$. Require $x\ge Y$ prime to three, dates $0=n_0<\dots<n_k=N$, all boundaries $z_i=x_{n_i}\ge x$, and $h_0$ minimal through $N+H$. Each $n_i$ for $i>0$ is the earliest minimum date on $[n_{i-1}+1,N+H]$. The last value $y=z_k$ lies in an eligible class, meaning $y\equiv3\bmod4$, $3\nmid y$ modulo $4\cdot3^{11k+1}$.

Write $V_k(H)$ for the fraction of eligible classes having **some** such witness, allowing $H$ to depend on $y$. Then for the same $0.7560<\rho<0.7561$,
$$
V_k(0)\ll \rho^k k^{-3/2}. \tag{1}
$$
This automatically bounds every longer test, including an infinite future, because shortening the window to $N$ preserves each chosen minimum. In fact the upper bound holds for the sum of the inverse fractions over distinct realized lists before removing overlaps.

Write $U_k$ for the fraction in Note 047 that passes with arbitrarily large starts at every fixed finite horizon. We also use $U_k$ for the corresponding set of classes. Put $q=15/(16\log_2 3)$ and fix any $\delta<1$. Take any nonnegative integer window length satisfying, for sufficiently large $y$,
$$
0\le H(y)\le \frac{\log_2 y+\delta\log_2\log_2 y}{q}.
$$
Then
$$
0\le V_k(H)-U_k\ll k^{15.3}3^{-11k}.\tag{2}
$$
**For $1\le k\le2183$ the two sets of classes agree exactly.** In general (2) gives $V_k(H)/U_k\to1$. Even watching for roughly $1.691\log_2 y$ steps after arrival leaves all classes from the earlier construction available, with the exact coefficient $1/q$ above. An observation window of $\lceil16\log_2 y\rceil$ suffices for all future comparisons, since every later integer is at least one.

## 2. Two ways the addition can affect acceptance

Shorten the window to $N$. As in [Note 046, §3](046-falls.md), multiply the comparisons with the first site of each move to get
$$
N\le k[1+16\log_2(3/2+1/(2Y))]<10.361k.
$$
Every intermediate value strictly exceeds the value at its next boundary by the earliest-minimum rule. Thus all inputs up to $N$ are at least $x$. Every move starts with an odd letter because a halving would immediately lower the tilted value below the current boundary.

For a word of $t$ letters including $j$ odd departures write $A=3^j/2^t$ and $G=2^{t/16}A$. Every proper nonempty suffix of a move has $G<1$ by the same intermediate comparisons. The realized list is accepted by the symbolic test of [Note 047, §1](047-strips.md) unless one of these occurs.

1. A whole move has $G<1$.
2. A full prefix ending at a boundary has $A<1$.

Neither comparison can tie. The inverse congruence already holds by realization.

On either offending segment the actual ratio of values is its slope times the product of $1+1/(3u)$ at its odd inputs $u$. The logarithm of this product is at most $t/(3x)$. In case 1 the actual tilted ratio is at least one, so $-\ln G\le t/(3x)$. In case 2 the endpoint is at least the start, so $-\ln A\le t/(3x)$.

The Simons–de Weger bound based on Rhin, as quoted in [Lagarias, proof of (2.4), p. 11](https://arxiv.org/pdf/math/0512006#page=11), gives for positive integer $b$ and integer $a$
$$
|a\ln2-b\ln3|>\frac{1}{484b^{13.3}}.
$$
Use $(a,b)=(15t,16j)$ in case 1 and divide by 16, or $(t,j)$ in case 2. Since $1\le j\le t$, either entails
$$
x<\frac{16\cdot484}{3}\,t(16t)^{13.3}=O(k^{14.3}).
$$

There are consequently only $O(k^{15.3})$ possible pairs $(x,N)$ for these exceptions. Each fixes one endpoint and one list because truncation to $N$ preserves the successive earliest minima. This counting argument applies also to repeated paths. Dividing by the $2\cdot3^{11k}$ eligible classes gives the upper error in (2). For the stronger statement about counting lists before removing overlaps, every exceptional list contributes at most $3^{-k}$ since there is an odd departure in each move. Hence the extra sum is $O(k^{15.3}3^{-k})$. All remaining lists together contribute $O(\rho^k k^{-3/2})$ by [Note 047, §3](047-strips.md), proving (1).

## 3. A finite range without the logarithm theorem

For $k\le2183$ the duration is at most 22618. Put $a_t=\lfloor qt\rfloor$ and $b_t=\lfloor t/\log_2 3\rfloor$. For $1\le t\le22618$ the script checks
$$
3^{16a_t}Y^{16}<2^{15t}(Y-12)^{16},\qquad
3Y\cdot 3^{b_t}<(3Y-t)2^t.
$$
The first excludes case 1 by the affine bound $c<12$ and $y'(1-G)\le c$ at the terminal value $y'\ge Y$ of the move, from [Note 046, §1](046-falls.md). The second excludes case 2 because that prefix needs $A\ge e^{-t/(3Y)}\ge1-t/(3Y)$. At duration 22619 the second inequality fails. This is a limit of this estimate only.

## 4. Extending the observation window

Fix $k$ and a class in $U_k$. Fix a qualifying list, so every move has $G>1$, its proper nonempty suffixes have $G<1$, and every nonempty prefix of complete moves has slope above one. By [Note 047, §1](047-strips.md) all earlier comparisons hold at sufficiently large compatible endpoint lifts. We arrange the future by forcing two runs of odd departures.

Write $M=3^{11k+1}$, $P=2M/3$ and let $v$ be the prescribed residue modulo $M$. Fix positive $u\equiv v+1\bmod M$ with $u\equiv7\bmod8$. For each integer $L\ge3$ choose $h$ a multiple of $P$ with
$$
P2^{L-2}\le h<P2^{L-1},\qquad 3^hu\equiv-1\bmod 2^{L+1}. \tag{3}
$$
Indeed $3^P-1$ is divisible by 8 but not by 16, since $P/2$ is odd and $9-1=8$. Each further squaring increases the exponent of two dividing the difference from one by exactly one, by factoring the difference of squares. Thus $3^P$ generates all $2^{L-2}$ units congruent to 1 modulo 8 at this precision. The required target $-u^{-1}$ is one of them. Add one period to the least nonnegative solution for $h/P$.

Put $y=2^hu-1$. It has the right binary class and $2^h\equiv1\bmod M$ by Euler's theorem, giving the required ternary class. The first $h$ departures are odd, leading to $3^h u-1$. One halving then leads to a value congruent to $-1\bmod 2^L$ by (3), giving another $L$ odd departures.

The tilted ratio from $y$ stays above one through these two runs, including the intervening halving since $h>q(h+1)$. At all subsequent dates $d$ after arrival with $d\le (h+L)/q$ the tilted ratio is at least
$$
3^{h+L}2^{-15d/16}>1
$$
regardless of the additional letters. The strict inequality uses irrationality of $q$. For fixed $k,u$,
$$
\log_2 y=h+O(1),\qquad \log_2\log_2 y=L+O(1).
$$
Hence for any fixed $\delta<1$ this covers $H(y)$ for all sufficiently large $L$. The resulting endpoints are arbitrarily large, proving the lower inclusion and completing (2).

## 5. Checks and limits

Run **node collatz/checks/observation.js**. The script brackets the powers for both tests using integers, checks the duration bound, tests 120 modular constructions and replays three examples directly. In the examples $u=63$ and only the class $8\bmod9$ needed for one preceding $O$ is prescribed. The predecessor $(2y-1)/3$ is integral and coprime to three. The final column compares every $2^d(T^d y)^{16}$ to $y^{16}$.

| Second odd run $L$ | First odd run $h$ | Bits of $y$ | Future comparisons passed |
|---:|---:|---:|---:|
| 6 | 48 | 54 | 91 |
| 9 | 336 | 342 | 583 |
| 12 | 2896 | 2902 | 4916 |

The example sizes and the numerical margins are checked separately from the cited linear-form inequality. No claim of formal verification is intended.

**Remaining question.** Can one prove that a window of length $c\log_2 y$ for some $1/q<c<16$ already eliminates a positive proportion of the classes in $U_k$ as $k$ increases? That requires a restriction the two odd runs do not supply. Even reducing the count would still leave the question of one fixed orbit.
