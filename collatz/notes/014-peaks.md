# Which record highs can one path reach?

31 December 2026 · Working proof · [Code](../checks/peaks.py) · [Counts](../data/peaks.csv) · [Log](../LOG.md)

From 171 the shortcut path reaches 386, then sets another record at 395. Over the 27 steps from 386 to 395 the multiplier alone is $3^{17}/2^{27}<1$. The additions at odd inputs make the difference.

We compare two ways of collecting the last $k$ digits of record highs written in base 3.

* Allow the starting integer to change. We identify the exact set of patterns that can persist at arbitrarily late records. Every one already has an example below $3^k$.
* Keep one starting integer. To collect **all** those patterns by the time the records reach height $X$ would require $X\ge3^{(2-o(1))k}$. This lower bound applies even if we choose the most favorable single start separately for each $k$.

We have no argument requiring one path to collect all patterns. That distinction is essential.

## 1. A finite test from the last digits

Use the shortcut $T(x)=x/2$ on even inputs E and $(3x+1)/2$ on odd inputs O. A **record** is a value at a positive date strictly larger than every earlier value, including the starting value.

Read a word backwards from a proposed record. For every nonempty prefix of this backwards reading, with $p$ odd letters in $d$ steps, require

$$3^p>2^d.\tag{1}$$

Stop at the $k$-th odd letter. Call a word passing (1) admissible. With its letters now in forward order, the start $x$ and endpoint $y$ obey

$$2^d y=3^k x+B,\qquad B=\sum_{j=1}^k 2^{a_j}3^{k-j},$$

where $a_j$ are the zero-based positions of the odd letters in forward order. Thus $y\equiv 2^{-d}B\bmod 3^k$. Let $R_k$ be the set of these residues, with duplicates removed, and $N_k=|R_k|$. When extending the backwards word, update $B$ to $2B$ for E or $2B+3^p$ for O, where $p$ counts the odd letters already read.

**Every positive integer in a listed class is a record for some start.** A forward parity word specifies one starting residue modulo $2^d$ by the parity bijection in [Note 010](010-targets.md). Choose its representative $m$ in $[1,2^d]$. It is odd because the first forward input is odd. Its endpoint $y$ is a record, since every nonempty terminal segment has multiplier greater than one and nonnegative additive part.

The signed start $m-2^d$ follows the same parities and remains negative. Its endpoint is $y-3^k$, so $0<y<3^k$. All larger representatives $y+3^k t$ are records from $m+2^d t$ for integers $t\ge0$. In particular the least nonnegative representative of every class in $R_k$ is a genuine record after at least $k$ steps.

**All sufficiently high records with at least $k$ odd inputs belong to the list.** Define

$$D_p=\lfloor p\log_2 3\rfloor+1,\qquad
U_k=\max_{1\le p\le k}\frac{(3/2)^p-1}{1-3^p/2^{D_p}}.$$

If a reversed prefix fails (1), its forward multiplier is $3^p/2^d<1$. Its additive part is at most $(3/2)^p-1$, by starting at zero and dropping even halvings. Its actual start is less than $y$, hence

$$y(1-3^p/2^d)<(3/2)^p-1.$$

The last departure into a record is odd, so $p\ge1$. For a failure by the $k$-th odd input, $d\ge D_p$ and $y<U_k$. Therefore at every $y\ge U_k$ the residue test is both necessary and sufficient for a record with at least $k$ preceding odd inputs.

In fact $U_k<3^k$. By [Note 012, §2](012-records.md), $2^{D_p}-3^p\ge 2^{D_p-p}-1$. Multiplying by $3^p/2^{D_p}$ gives a lower bound of $(3/2)^p-3^p/2^{D_p}>(3/2)^p-1$ on $3^p(1-3^p/2^{D_p})$. The logarithmic estimate there also gives $U_k=O(k^{14}(3/2)^k)$.

Up to height 59,048 there are exactly two values at which the maximum possible number of preceding odd inputs exceeds the maximum allowed by (1).

| Record | Actual maximum | Maximum with (1) |
|---:|---:|---:|
| 395 | 19 | 18 |
| 3644 | 45 | 44 |


For example, from 171 the path reaches 386 on step 2 and 395 on step 29. The suffix from 386 has 17 odd inputs. Since $3^{17}<2^{27}$, it fails (1). The search also checks that no different history with 19 odd inputs passes (1) at 395.

Every class in $R_k$ occurs at arbitrarily late dates and arbitrarily high records. Append O's in the backwards reading before taking the positive lift. The first $k$ odd inverses still fix the residue. Conversely, records at dates tending to infinity eventually pass the test for each fixed $k$. The path through a record is simple, since a repetition precludes any future strict record. Therefore a record at date $d$ is at least $d+1$. Also $x+1$ is multiplied by $3/2$ at O and by at most $2/3$ at E on positive integers. A record needs more O's than E's.

## 2. Counting the possible patterns

Write $\lambda=\log_2 3$, $\alpha=1/\lambda$ and $h=H_2(\alpha)=0.94995\ldots$, with $H_2$ binary entropy in bits. Then

$$N_k=3^{hk+o(k)}.\tag{2}$$

The [companion argument](014-count.md) sharpens this to $N_k\asymp 3^{hk}k^{-3/2}$ by controlling collisions. Here is a short independent proof at exponential scale.

**Upper bound.** Pad each backwards reading with E's to length $n=\lfloor\lambda k\rfloor$. This preserves (1) since each added prefix has $k$ odd letters and length less than $\lambda k$. It preserves the residue since each E doubles the numerator and denominator. Truncation at the last O recovers the original. Thus $N_k\le\binom nk=O(3^{hk}/\sqrt{k})$ by Stirling's formula.

**Lower bound.** Fix a large integer $\ell$ and $a=\lceil\alpha\ell\rceil$. Between two strings of $m=\lceil\alpha\ell/(1-\alpha)\rceil+1$ O's place $r$ arbitrary blocks of length $\ell$ with $a$ O's each. Both readings of the result pass (1). The initial string gives a surplus $p-\alpha d>\alpha\ell$, each complete block contributes positively, and an incomplete block can lose at most $\alpha\ell$.

These words have the same length $d=2m+r\ell$ and count $k=2m+ra$. Distinct words have distinct integer $B$ since $B$ determines the initial residue modulo $2^d$. For each $j$, the forward prefix before the $j$-th O gives $2^{a_j}\le3^{j-1}$. Therefore $0<B/3^k\le k/3$. At most $k+1$ of these integers $B$ can coincide modulo $3^k$, giving

$$N_{2m+ra}\ge\binom{\ell}{a}^r/(k+1).$$

Also $N_{k+j}\ge N_k N_j$. Choose one backwards word for each class at depth $k$, then concatenate an admissible reading for a class at depth $j$. The first word fixes the first $k$ digits. For this word the endpoint transformation $z\mapsto (3^k z+B)/2^d$ separates distinct inputs modulo $3^j$ at precision $3^{k+j}$. All concatenations pass (1).

By superadditivity the limit of $k^{-1}\log_3 N_k$ is its supremum. Letting $r$ tend to infinity gives a lower bound $a^{-1}\log_3\binom{\ell}{a}$, which tends to $h$ as $\ell$ grows. This proves (2).

## 3. The set of limits when the start may change

A 3-adic ball of radius $3^{-k}$ fixes the last $k$ ternary digits. Write $v_3(y-z)$ for the number of matching digits of $y$ and $z$, with $v_3(0)=\infty$. Put

$$\mathcal R=\{z\in\mathbb Z_3:z\bmod 3^k\in R_k\text{ for every }k\ge1\}.$$

This is exactly the set of 3-adic limits of records at dates tending to infinity, with the initial integer allowed to vary. Necessity follows from §1. For sufficiency, the least representative $y_k$ of $z\bmod3^k$ is itself a record at date at least $k$, with

$$k+1\le y_k<3^k,\qquad v_3(y_k-z)\ge k>\log_3 y_k.$$

In particular $\mathcal R$ contains no nonnegative integer. Each class in $R_k$ extends to a point of $\mathcal R$ by continuing with O's forever. This constructs compatible residues, without assuming an infinite trajectory from one positive start.

**Dimension.** Both the box and Hausdorff dimensions are $h$. Indeed (2) counts the occupied balls at each scale. The upper bound in §2 even gives zero Hausdorff measure in dimension $h$, since $N_k3^{-hk}\to0$.

For the lower bound, fix $k$ and concatenate representative backwards words for $R_k$ independently and uniformly forever. The separation in §2 gives mass at most $N_k^{-j}$ in a ball of radius $3^{-kj}$. Rounding any other scale to the next larger such radius costs a constant depending on $k$. Thus any cover of this probability space has sum of diameters raised to $\log_3(N_k)/k$ bounded below by a positive constant. Take the supremum over $k$.

## 4. How long can a path stay below its last record?

Let $F_\ell$ be the largest number of visits to $[1,2^\ell]$ by a finite segment of distinct positive states. Other states in the segment may exceed $2^\ell$. The following argument uses the elementary visit estimate in [Plasma, Sparse values](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p05_non_reaching_orbits/sparse_values.tex).

For a visit at $y\le2^\ell$ with at least $\ell$ steps left, let $J$ count odd inputs over those steps. The signed start $y-2^\ell\le0$ remains nonpositive. Thus $T^\ell y\le3^J$. When $J\le\alpha(\ell-1)$, the visit maps injectively to one in $[1,2^{\ell-1}]$. Each remaining word accounts for at most one $y$ by the parity bijection. Hence

$$F_\ell\le\ell+F_{\ell-1}+\sum_{j>\alpha(\ell-1)}\binom{\ell}{j}.$$

The tail is $O(2^{h\ell}/\sqrt{\ell})$ by Stirling and a geometric series since $\alpha>1/2$. Summing gives the same order for $F_\ell$. In particular $\sum 1/y=O(1)$ uniformly over simple segments by summing over dyadic bands.

**When every state is at most $X$**, the segment length satisfies the elementary bound

$$L_X\ll X^h\exp(-c(\ln X)^{1/3})\tag{3}$$

for some $c>0$. To see this take $\ell=\lceil\log_2 X\rceil$ large and $D=\lfloor a\ell^{1/3}\rfloor$ with a small fixed $a>0$. Omit the last $\ell$ starts and all starts with some state at most $2^{\ell-D}$ in the next $\ell$ steps including time zero. This removes at most $\ell+(\ell+1)F_{\ell-D}$ starts.

For each remaining start $y$, write $J_m$ for the count through $m$ steps. The signed argument at time $m$ and the positive affine formula give

$$3^{J_m}y/2^m\le T^m y\le 2^{\ell-m}3^{J_m}.$$

Since both $y$ and $T^m y$ are in $(2^{\ell-D},2^\ell]$, we have $|J_m-\alpha m|\le\alpha D$ for every $m\le\ell$. Under independent letters with O probability $\alpha$, split time into disjoint blocks of length $\lceil C D^2\rceil$. Each complete block has centered count of absolute value at most $2\alpha D$. By the maximum binomial atom bound this occurs with probability at most $1/2$ for sufficiently large fixed $C$. Independence gives a bound $O(\exp(-c_1\ell/D^2))$ on confinement.

Each such word has probability at least $2^{-h\ell}\exp(-c_2D)$ by its final count, and accounts for at most one actual start. Choosing $a$ sufficiently small makes $c_2D-c_1\ell/D^2$ negative of order $\ell^{1/3}$. The omitted starts satisfy (3) as well. This proves the bound. The argument uses a probability law to **count words** and makes no randomness assumption on an integer orbit.

## 5. The cost of keeping a single start

Let $A(X)$ be the largest number of records of height at most $X$ achievable on a single path, maximizing over the starting integer. We claim

$$A(X)\ll_\epsilon X^{h/2+\epsilon}\quad(\epsilon>0).\tag{4}$$

For any path with such records, stop at the last one. All states so far are distinct and at most $X$. Use the initial value as a baseline. For a gap of $d$ steps with $p$ odd inputs from one high $y$ to the next $y'$,

$$r=\ln(y'/y)=p\ln3-d\ln2+e,\qquad
e=\sum_{\text{odd inputs }u\text{ in the gap}}\ln(1+1/(3u)).$$

Here $r>0$, $e\ge0$, $\sum r\le\ln X$ and $\sum e=O(1)$ by §4. The absolute value of $p\ln3-d\ln2$ is at most $r+e$. It is also $\gg_\mu d^{-\mu}$, for either of the following inputs from [Note 010, §5](010-targets.md).

* The classical linear-form bound permits $\mu=4.12$.
* The recent curve-period approximation theorem permits every $\mu>1$ since $\ln3/\ln2$ has irrationality exponent two. The linked source and independent Lean verification concern the general theorem. Its application here is a separate deduction.

Indeed $1\le p\le d$ and $|p\log_2 3-d|\ge\|p\log_2 3\|$, distance to the nearest integer. No sign assumption about the multiplier is needed.

For $M$ records the sum of the gaps is at most $L_X$. By convexity,

$$M^{1+\mu}L_X^{-\mu}\le\sum d^{-\mu}\ll_\mu 1+\ln X.$$

Using $L_X\ll X^h$ and taking $\mu$ sufficiently close to one proves (4). With only the classical input the resulting exponent is $4.12h/5.12+\epsilon$. We cannot keep the saving in (3) at the exact exponent $h/2$ by letting $\mu$ decrease to one since the implied constant depends on $\mu$.

**Consequence for finite coverage.** If a single path sees all of $R_k$ at records at most $X$, then $N_k\le A(X)$. Combining (2) and (4) gives $\log_3 X\ge(2-o(1))k$. This holds in any order and even allows records with short histories. With changing starts every pattern is available below $3^k$.

**Consequence for infinite approximation.** For $\tau>0$, let $E_\tau$ consist of targets $z$ for which some one fixed positive start has infinitely many records $y$ satisfying

$$v_3(y-z)\ge\tau\log_3 y.$$

Then $E_\tau\subseteq\mathcal R$ and

$$\dim_H E_\tau\le \min(h,h/(2\tau)).$$

Indeed a single path contributes $O_\epsilon(2^{j(h/2+\epsilon)})$ balls of diameter at most $2^{-j\tau}$ in the band $[2^j,2^{j+1})$. For every $s>h/(2\tau)$ take $\epsilon<s\tau-h/2$. The sum of the $s$-powers of these diameters converges, so its tails give covers of arbitrarily small cost. Take the countable union over starting integers. For every $\tau>1/2$, the complement $\mathcal R\setminus E_\tau$ has full dimension $h$.

A stronger **external dependency** is available. If one accepts the deeper visit estimate in [Plasma's manuscript](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p05_non_reaching_orbits/sparse_values.tex), $L_X\ll_s X^s$ for every $s>s_0=0.9082961851\ldots$, the same proof replaces $h/2$ in (4) by $s_0/2$. The necessary coverage exponent becomes $2h/s_0>2.09$. We have not independently certified that estimate. None of (1)–(4) uses it.

## 6. Checks and remaining gap

From the repository root run

```sh
python -B collatz/checks/peaks.py --depth 18
```

The [table](../data/peaks.csv) counts backwards words, distinct residues and maximum multiplicity. The first collision is at $k=5$. The backwards words OOOOO and OOOOEEO both give 242. At $k=18$ there are 663,535 words, 262,243 residues and at most 25 words per residue.

The code checks all canonical lifts through depth 18, replays them forward through depth 12 and tests supermultiplicativity at all available splits. Independently, it follows every starting integer through 59,048, stopping at the first exit above that cap or the first repetition. Neither can be followed by a new record below the cap. For every actual record it computes the largest inverse depth passing (1). This search terminates because every accepted segment is a positive path ending at a strict record, so it has fewer steps than the record height. The last three columns, filled through $k=10$, count extra actual values with at least $k$ odd inputs below $3^k$, the most distinct values from $R_k$ that one path hits as records below $3^k$, and the least maximizing start. For the single-path score the history may be short. Each hit counts if its value is in the list.

At $k=10$ the best score is 10 of 254. From 27 the ten qualifying records are

$$242,\ 350,\ 395,\ 593,\ 890,\ 1079,\ 1619,\ 2429,\ 3644,\ 4616.$$

**Gap.** Even a divergent path could conceivably revisit a very small set of ternary patterns at its records, or approach a limit only slowly. The dimension comparison alone cannot exclude either behavior. A useful next test is to follow a prescribed set of record residues through the gaps between successive highs, retaining the same starting integer throughout.
