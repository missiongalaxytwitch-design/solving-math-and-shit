# How many distinct endpoints survive a finite test?

1 January 2027 · Working proof · [Reproduction script](../checks/strips.js) · [Previous estimate](046-falls.md) · [Log](../LOG.md)

For fixed $k$, look for paths with $k$ successive moves between tilted minima, with each boundary at least as high as the start. We ask which endpoint residues can occur for arbitrarily large integers if the future minimum condition is tested for **any prescribed finite time**.

Write $U_k$ for their fraction among the eligible classes defined below. There is a constant $0.7560<\rho<0.7561$ such that
$$
\boxed{U_k\asymp \rho^k k^{-3/2}.}
$$
Here $\asymp$ allows fixed positive factors on both sides. Counting every qualifying history separately gives the same order. The proof controls duplications even when histories have different lengths and different odd counts.

The start can change with the required observation time. This quantifier matters. The calculation cannot tell us which integers remain tilted minima forever.

## 1. Precise finite question

Use the shortcut $T$, even letter $E$ and odd letter $O$ of [Note 046](046-falls.md). Let $x_n=T^n x$ for a positive start $x$ prime to three, and $h_n=2^{n/16}x_n$. Take $k\ge1$. The eligible classes are $y\equiv3\bmod4$, $3\nmid y$ modulo $4\cdot3^{11k+1}$.

A class passes if for every integer $H\ge0$ there are arbitrarily large starts with dates $0=n_0<n_1<\cdots<n_k=N$ such that

* $x_N$ belongs to the class and $x_{n_i}\ge x_0$ for $1\le i\le k$,
* $h_0$ is minimal through $N+H$,
* for each $i\ge1$, $n_i$ is the earliest minimizer of $h$ on $[n_{i-1}+1,N+H]$.

There is a finite equivalent test. Give a word of $t$ letters with $j$ odd departures the slope $A=3^j/2^t$ and tilted slope $G=2^{t/16}A$. Let $\mathcal L$ consist of nonempty words with $G>1$ whose nonempty proper suffixes have $G<1$. In reverse order each word stops exactly at the first upward crossing of the line $j=qt$, where $q=15/(16\log_2 3)$. Thus concatenations have unique parses from the right.

Consider all chronological lists $w_1,\ldots,w_k$ in $\mathcal L$. Let $N_m,J_m$ be the total length and odd count through word $m$ and put
$$S_m=J_m\ln3-N_m\ln2.$$
Require $S_m>0$ for every $1\le m\le k$. Finally require that the whole inverse at $y$ be integral and prime to three. By [Note 046, §2](046-falls.md) this gives a set of eligible classes of fraction $3^{-J_k}$ for each list.

**Equivalence.** For arbitrarily large starts satisfying the finite conditions, $N<11k$ once $x\ge2^{26}$ by multiplying the first-site comparisons as in [Note 046, §3](046-falls.md). Pass to a fixed list along a subsequence tending to infinity with $H=0$. The ratios of later to earlier values on every fixed segment converge to the segment slope since the additive term is fixed and every input tends to infinity. For positive lengths neither $G$ nor $A$ can equal one. Thus the tilted comparisons give exactly the strict word conditions, and the ordinary boundary comparisons give $S_m>0$.

In the other direction, $A(w)\le(3/2)2^{-(t-1)/16}$ by removing the initial $O$. Hence $S_k>0$ implies $N<11k$ here as well. Take any fixed eligible class passing the inverse test. For each desired $H$, the Chinese remainder theorem permits arbitrarily large $y$ in that class with
$$y\equiv -1\bmod 2^{\max(H,2)}.$$
These give $H$ consecutive odd shortcuts after arrival. The integral inverses are positive and supply starts tending to infinity. All required earlier comparisons hold for sufficiently large lifts by strictness of the limiting comparisons. In particular each intermediate tilted value exceeds the next boundary's tilted value, and boundary tilted values increase. The odd run supplies the remaining comparisons. This proves equivalence.

## 2. Choosing a probability law for the count

Write
$$W(s)=\sum_{w\in\mathcal L}3^{-j}A(w)^s,\qquad
\rho=\min_s W(s).$$
From [Note 046, §4](046-falls.md) the length tail is exponential throughout $[5/8,1]$, even on a small neighborhood by the strict exponent margin and $A\le3/2$. The sum is strictly convex wherever finite. Its value at $7/10$ is smaller than at either endpoint. Thus it has a unique interior minimizer $s_*$, with $W'(s_*)=0$. Section 6 certifies the bounds on $\rho$ and $5/7<s_*<3/4$.

Sample words independently with probabilities
$$p(w)=3^{-j}A(w)^{s_*}/\rho.$$
This is a device to count lists. It imposes no probability model on an integer orbit. The walk $S_m$ has independent centered increments $X=\ln A(w)$, positive variance and exponential tails. For any event $D$ on lists of $k$ words the sum of inverse fractions is
$$
\sum_{D}3^{-J_k}=\rho^k\mathbb E[e^{-s_*S_k}\mathbf1_D]. \tag{1}
$$

There is also a useful independent expression. In the [positive-walk identity, Eq. (1)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index.md#L161-L200) take threshold $q$, length marker $2^{-s}$ and odd marker $3^{s-1}$. A word with all tilted prefix gains above one, when reversed, ends at a strict record. Split this reversal at its successive strict records to obtain the reversed words of $\mathcal L$. The positive-walk series is therefore $1/(1-W)$, giving
$$
-\ln(1-W(s))=\sum_{t\ge1}\frac{2^{-st}}t
\sum_{j>qt}\binom tj3^{(s-1)j}
$$
whenever $W(s)<1$. This follows first as a formal series and then by nonnegative summation. Our bounds use the direct recursion.

## 3. Walk estimates

We give details because individual words have unbounded lengths. Write $\Pr_a$ for the walk started at $a\ge0$. We will use
$$
\Pr_a(S_i>0\ (1\le i\le n),\ S_n\in[b,b+1])
\ll (1+a)(1+b)(n+1)^{-3/2}\quad(b\ge0). \tag{2}
$$
The method extends the splitting argument in [Note 014](014-count.md) to this new step law.

**Concentration.** Any interval of length $L$ has probability $O((1+L)/\sqrt{n+1})$ at time $n$. Mark draws of either of two specific words $O$ and $OOE$, leaving their choice undisclosed. Except with exponentially small probability, a linear number are marked by the binomial tail estimate. Conditional on positions and all unmarked values, the marked sum is an affine function of a binomial count with nonzero fixed spacing, whose largest mass is $O(n^{-1/2})$ by Stirling's formula. This also works for the negated walk.

**Survival.** The probability $p_n(a)$ of staying positive from $a$ through time $n$ is $O((1+a)/\sqrt{n+1})$ for both signs of the walk. To see this, take small $d>0$ with $\mathbb E e^{2d|X|}<\infty$. Use $f(x)=x+B-e^{-dx}$ for $x\ge0$ and zero for $x<0$. With $B$ sufficiently large,
$$\mathbb E f(x+X)\le f(x)\qquad(x\ge0).$$
Indeed extending the formula to the whole line gives negative drift $-e^{-dx}(\mathbb E e^{-dX}-1)$. Choose $R$ large and then $B\ge R+e^{dR}+2$. Truncation can increase the expectation only on $x+X<-R$. There the increase is bounded by $|x+X|+e^{-d(x+X)}\le C_d e^{-d(x+X)}$. Its expectation on that event is at most $C_de^{-2dx-dR}\mathbb E e^{-2dX}$, absorbed by the drift for large $R$.

Consequently the expected terminal height restricted to survival is $O(1+a)$. Bound surviving endpoints above $\eta\sqrt n$ by this moment and lower endpoints by concentration on the last half. This yields
$$
p_n(a)\le C(1+a)/(\eta\sqrt n)+C(\eta+n^{-1/2})p_{\lfloor n/2\rfloor}(a).
$$
Choose $\eta$ small and then $n$ large so the coefficient of the last probability is below $1/2$. Induction proves the asserted rate.

Split the walk into thirds. The first must survive from $a$, the last in reverse with negated steps must survive from $b+1$, and conditional on these two portions the middle sum must land in a specified unit interval. Independence proves (2). Bounded $n$ is covered by enlarging the constant.

**Lower bound.** Set $b_0=\ln(3/2)$ and
$$D_k=\{S_i>0\ (1\le i\le k),\ 0<S_k<b_0\}.$$
Before imposing survival, $\Pr(0<S_k<b_0)\gg k^{-1/2}$. Use the same marked draws as for concentration. With probability bounded away from zero, the number marked is linear in $k$ and the conditional mean of $S_k$ is within $C\sqrt k$ of zero. Indeed the variance of that mean is at most $k\operatorname{Var} X$, so use Chebyshev with large $C$. The marked spacing is $\ln(4/3)<b_0$. Some count within $O(\sqrt k)$ of its conditional mean puts the sum in the strip, and has probability $\gg k^{-1/2}$ by the binomial formula and Stirling. This applies for sufficiently large $k$.

On that strip, at least one cyclic shift has all partial sums positive. Start just after the minimum of $S_0,\dots,S_{k-1}$, which is unique since no nonempty segment has slope one. Cyclic invariance and (2) give
$$\Pr(D_k)\asymp k^{-3/2}.$$
For the upper bound on all surviving lists, split $S_k$ into unit intervals in (1) and apply (2). The sum over heights converges by the exponential factor. Hence the count with multiplicity is $\asymp\rho^k k^{-3/2}$, already giving the desired upper bound on $U_k$.

## 4. Keeping offsets bounded

Let $c_i$ be the affine addition in word $i$. The full inverse is
$$x=e^{-S_k}y-C,\qquad C=\sum_{i=1}^k c_i e^{-S_i}.$$
By [Note 046, Eq. (1)](046-falls.md), $0\le c_i<12$. On $D_k$ the normalized offset $C$ has bounded conditional mean, uniformly in $k$. Indeed split at time $i$ with $S_i\in[u,u+1]$ for integer $u\ge0$. Use (2) before and after the split. This gives
$$
\mathbb E[C\mathbf1_{D_k}]\ll
\sum_{i=1}^k
\frac{\sum_{u\ge0}e^{-u}(1+u)^2}
{(1+i)^{3/2}(1+k-i)^{3/2}}
\ll k^{-3/2}.
$$
The last estimate splits at $k/2$ and sums the smaller index. Thus imposing $C\le K$ for a sufficiently large constant $K$ retains at least half the probability of $D_k$.

Also require, for every $m$, that word $m$ has odd count $j_m\le m/16+B$ and $J_m\le M m+B$, for sufficiently large fixed $M,B$. Each violation has probability $O(e^{-c(m+B)})$ by exponential moments and Markov's inequality. For $m\le k/2$ multiply this estimate by $O((1+m)k^{-3/2})$, using (2) on the continuation from $0<S_m\le m\ln(3/2)$. For $m>k/2$ the exponential estimate suffices. Summing and increasing $B$ retains probability $\gg k^{-3/2}$. Call the surviving lists in $D_k$ with these extra restrictions **retained lists**.

## 5. Overlap at different odd counts

Use uniform probability on the eligible terminal classes, denoted by $\mu$. Write $E_j$ for the classes passing some retained list with $J_k=j$. This event depends only on the residue modulo $3^{j+1}$.

For fixed $j$ the strip determines at most one $N_k$ since $b_0<\ln 2$. At fixed counts and common endpoint, compatible lists have offsets differing by integers. Equal offsets give the same positive initial integer, hence the same forward word and the same parse. Bounded offsets therefore bound the multiplicity by $1+\lfloor K\rfloor$. By (1) and §4,
$$\sum_j\mu(E_j)\asymp\rho^k k^{-3/2}.$$

The main step is a uniform conditional estimate. Reveal the endpoint modulo $3^{j+1}$ in any eligible class. For $r\ge1$,
$$
\mu(E_{j+r}\mid y\bmod 3^{j+1})\ll e^{-cr}. \tag{3}
$$
Only indices in the available modulus need consideration. Split a possible list with $J_k=j+r$ just after the first $m$ words with $J_m\ge r$. Then
$$
m\ge(r-B)/M,\qquad J_m-r\le m/16+B .
$$
For a fixed prefix the suffix has at most $j$ odd departures and has fixed total length because the entire length is fixed. Whether its inverse is integral is already determined by the revealed digits. The suffix offset obeys
$$
C_{\rm suffix}=e^{S_m}(C-C_{\rm prefix})\le K e^{S_m}.
$$
Applying the same integer spacing argument at a common lift of the revealed residue leaves $O(e^{S_m})$ possible suffixes. Here $S_m>0$. The empty suffix also satisfies the bound.

Each full list occupies at most two of the $3^r$ available lifts. Summing at a fixed split time, its group's conditional contribution is bounded by a constant times
$$
3^{m/16+B}\sum_{\text{possible prefixes}}3^{-J_m}e^{S_m}
\le 3^B(3^{1/16}W(1))^m .
$$
The last inequality drops the constraints on the prefix. Moreover
$$
3^{1/16}W(1)\le 3^{1/16}\rho(3/2)^{1-s_*}<1
$$
by $A\le3/2$, $s_*>5/8$ and $\rho<0.757$. Sum over $m\ge(r-B)/M$ to obtain (3).

Finally, for $Z=\sum_j\mathbf1_{E_j}$, estimate (3) implies $\mathbb E_\mu Z^2\ll\mathbb E_\mu Z$ by summing over $r$. Cauchy–Schwarz gives
$$
U_k\ge\mu(Z>0)\ge(\mathbb E_\mu Z)^2/\mathbb E_\mu Z^2
\gg\rho^k k^{-3/2}.
$$
This proves the two-sided estimate.

## 6. Numerical certificate and finite replay

Run **node collatz/checks/strips.js**. The first part uses the recursion of [Note 046](046-falls.md). Write $P$ for the sum truncated at length 6048. At $s_0=5/7$ the tail bound of that note is $1200\cdot2^{-36}$ because $1/42-(1-s_0)/16=1/168$. With outward rounding the script gives

$$
\begin{aligned}
0.75609919913470&\le P(s_0)\le W(s_0)<0.75609921662172,\\
-0.0004650&<P'(s_0)<-0.0004648,\\
W(3/4)&>0.75677 .
\end{aligned}
$$

The omitted terms have $A<1$, so $W'(s_0)<0$ and $s_0<s_*<3/4$. By the tangent to $P$,
$$
\rho\ge P(s_0)+P'(s_0)/28>0.7560,
$$
since $3/4-s_0=1/28$. Integer seventh and fourth roots enclose the powers in units of $10^{-14}$. For the derivative, enclose $\ln((d+1)/(d-1))$ for $d=2,3$ by the first 30 terms $2/((2i+1)d^{2i+1})$, $0\le i<30$, with tail at most $3/d^{61}$ by geometric summation.

The second part enumerates every qualifying list for $k\le3$, constructs both unit lifts for each, and replays a positive representative of each lift forward. Sorting the terminal congruences by modulus allows all nested duplicates to be discarded. Counts use the smallest common power $3^{1+\max J_k}$ for each row, always with the binary class fixed. Expanding to the modulus in §1 leaves the fractions unchanged.

| Moves | Lists | With multiplicity | Distinct | Eligible |
|---:|---:|---:|---:|---:|
| 1 | 2 | 8 | 8 | 18 |
| 2 | 1,245 | 261,002 | 241,286 | 1,062,882 |
| 3 | 36,400 | 12,422,524 | 10,889,302 | 86,093,442 |

For enumeration, an individual word must have $A(w)(3/2)^{k-1}>1$. Together with the length bound from §1 this limits the recursion. If reading backwards, a partial word below the line that cannot cross even by appending only odd letters to the limit can be discarded. Additional rows through five moves in the script cap each length at eight and concern only that restricted test.

**Open issue.** The theorem takes arbitrarily large lifts at fixed $k$. A fixed actual start may yield a move with $G<1$ because the affine addition changes the comparison. Can those exceptional moves alter the upper bound when the starting integer no longer varies freely?
