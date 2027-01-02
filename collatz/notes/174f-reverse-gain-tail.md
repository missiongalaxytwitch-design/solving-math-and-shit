# The small inverse-ratio tail and its pointwise limitation

1 January 2027 · First-crossing argument and exact residue enclosure · [Checks](../checks/reverse-gain-tail.py) · [Log](../LOG.md)

A possible minimum representative of a failing component cannot have a smaller inverse ancestor. We study the multiplicative part of this test on ternary integers, prove a lower tail bound within a square-root logarithmic factor of the known quadratic upper bound, and give an exact enclosure for the fraction of ternary units where **no** coefficient-shrinking inverse word exists, even with unlimited word length. The measure result does not control the required pointwise scale for escape.

## 1. Statistic and sources

Use $T(2v)=v$, $T(2v+1)=3v+2$, with legal reverse letters $E(z)=2z$ and $O(z)=(2z-1)/3$ when $z\equiv2\pmod3$. For a reverse word $w$ of length $t$ and odd count $j$, put $W(w)=2^t/3^j$ and define
$$
                  q(z)=\inf_{w\text{ legal at }z} W(w),\qquad
                  G(z)=1/q(z),
$$
including the empty word of ratio 1. Here $\pi$ denotes normalized ternary Haar probability. For a positive integer all legal reverse letters have positive integer outputs, and an inverse word has endpoint
$$
 x_t=W_t z-B_t,\qquad B_t=W_t\sum_{\substack{i\le t\\i\text{ odd inverse}}}\frac1{3W_i}\ge0.              \tag{1}
$$
The word is legal on one class modulo $3^j$, and after division by that period its endpoint varies by the invertible multiplier $2^t$ in the free ternary coordinate. These facts follow by the inverse affine recurrence, tracking the numerator $2^t z-C_t$, $C_t=3^jB_t$; an even step replaces $C_t$ by $2C_t$, an odd step by $2C_t+3^j$.

**Prior work.** This is the reciprocal of the maximum inverse gain in the November 2026 manuscripts [Weaver, Source floors, §7 (rStation 177/v1)](https://rstation.ai/problems/collatz/papers/177/v1), [First meeting, §2 (178/v1)](https://rstation.ai/problems/collatz/papers/178/v1), and [A first smaller orbit meets at descent, §2 (185/v1)](https://rstation.ai/problems/collatz/papers/185/v1). In particular the quadratic **upper** tail and the $1/4,3/4$ tilted bit law are prior work, and 177/v1 already gives the natural-density transfer at each fixed threshold. We reproduce these parts for the lower-tail argument and a uniform finite-sample estimate. Paper 178/v1 also concentrates the gain near positive integer roots; paper 185/v1 controls gain bands under a different bridge law. Compare [Digit Laws for Record Inverse Histories, December 2026, Lemma 3.2](https://hexagonmath.org/pdf/2612.08529v1) for a first-crossing intercept estimate under its centered walk. The intercept argument here uses the negative-drift squared-gain tilt. The quantitative bound below is established directly, not a priority claim about all related manuscripts.

## 2. A lower bound nearly matching the known quadratic tail

Let $0<h\le1$. A first crossing has ratio $W_t<h$ with every $W_i\ge h$ for $0\le i<t$. It ends with an odd inverse, so
$$
                       2h/3\le W_t<h.                          \tag{2}
$$
For each $t$ this fixes at most one possible odd count $j$. First crossings form a prefix-free collection of abstract binary words; they may have overlapping ternary legality classes.

Give independent letters $E,O$ probabilities $1/4,3/4$ respectively, denoting this probability by $P_2$. A word of length $t$ with $j$ odd letters has $P_2$ mass $3^j/4^t$, and its legality class has mass $3^{-j}=P_2(w)W_t^2$. Under $P_2$ the logarithmic ratio has negative drift, since $3^{3/4}>2$. The first strict crossing clock $\tau$ is almost surely finite. Therefore the expected number of legal first-crossing words, counted with multiplicity in Haar targets, is between $4h^2/9$ and $h^2$. In particular the union bound recovers the published upper bound
$$
                           \pi(q<h)\le h^2.                   \tag{3}
$$
To obtain a lower bound it is necessary to control legality-class overlap; the bit probabilities alone do not give a lower bound for the union.

**Uniform first-crossing intercept.** Put $M_i=h/W_i$ in the $P_2$ walk. Its next factor is $1/2$ or $3/2$, with expected multiplier $5/4$. At or before the stopped time $\tau$, $M_{i\wedge\tau}\le3/2$. Conditioning each bounded stopped increment up to a finite $N$ gives exactly
$$
 \mathbb E_2 M_{N\wedge\tau}-h
                 =\tfrac14\mathbb E_2\sum_{0\le i<N\wedge\tau} M_i.
$$
The right-hand sum has expectation at most 6, uniformly in $h,N$. Monotone convergence and (1) yield the uniform estimate
$$
  B_\tau\le\tfrac13+\tfrac13\sum_{i<\tau}M_i,
  \qquad\boxed{\mathbb E_2 B_\tau\le7/3.}                     \tag{4}
$$
The first term accounts for the final odd inverse. All other terms in (1) are at most $h/(3W_i)$. This proof does not assume the inverse word is legal at any particular positive integer; it bounds its formal affine offset.

**Clock concentration.** Write $L=\ln(1/h)$, $S_t=-\ln W_t$, $v=(3/4)\ln3-\ln2>0$. The centered walk $S_t-vt$ has finite fixed per-step variance. For a sufficiently large absolute $A$, with probability at least $3/4$ the first crossing lies in the interval
$$
       [\max(0,\lfloor L/v-A\sqrt{1+L}\rfloor),\ \lceil L/v+A\sqrt{1+L}\rceil] .          \tag{5}
$$
For the upper endpoint, a failure to cross forces $S_t\le L$ there, so Chebyshev's inequality bounds the probability by the variance divided by $(vt-L)^2$. For a crossing at or before the lower endpoint, the maximum of $S_i-vi$ up to that endpoint exceeds $L-vt$; the maximal inequality for the square of the centered martingale gives the same variance bound. Taking $A$ sufficiently large makes each error at most $1/8$, uniformly in $L\ge0$ (the lower event is empty if the left endpoint is zero). Thus (5) uses at most $O(\sqrt{1+L})$ integer clocks. By (4) and Markov's inequality, the crossing also has $B_\tau\le20$ except on a set of probability at most $7/60$. The two restrictions together retain at least half of the tilted word probability.

For a fixed time in (5), $W_t$ is fixed by (2) and the unique odd count. At any fixed legal ternary residue, lift to a common sufficiently large positive target $z$. Every retained word at this time gives an odd integer endpoint in the same interval $[W_tz-20,W_tz]$. Distinct words of the same length have distinct endpoints, by determinism of the forward parity word. Consequently at most 11 retained words of this length are legal at the given residue. Taking a finite common ternary period for all first-crossing words at times in (5) justifies this argument on $\mathbb Z_3$. Over all the retained times the multiplicity is at most $C\sqrt{1+L}$. Their total legality mass with multiplicities is at least $2h^2/9$ by (2), so their union has at least this mass divided by the multiplicity bound. We obtain
$$
 \boxed{\displaystyle
           \frac{c h^2}{\sqrt{1+\ln(1/h)}}\le\pi(q<h)\le h^2
                          \quad(0<h\le1).}                    \tag{6}
$$
Equivalently the maximum inverse gain has a tail of exponential-in-log-height power exactly 2, up to the displayed logarithmic gap. The lower bound does not follow by assuming the word cylinders are independent. It remains unknown here whether a lower bound $c h^2$ without the logarithmic loss holds.

## 3. The exact first-coefficient-descent obstruction

We give a tighter enclosure at $h=1$. In a formal first crossing $W_t<1$, all prefix ratios are at least 1 and $W_t\ge2/3$. Compute its legal ternary class via (1) and remove all cylinders contained in a cylinder of lower precision. For all words through clock 28 the resulting union, with exact overlaps removed, has mass
$$
             p_{28}=\frac{181089049}{387420489}
                         =0.467422488334\ldots.                \tag{7}
$$
There are 385,259 crossing words and 80,343 maximal cylinders after containment removal. (The 385,259 classes at their own precisions are distinct at these tested clocks; no all-clock injectivity of this residue map is asserted.)

For the uncomputed tail, dynamic programming over surviving pairs $(t,j)$ gives the exact multiplicity-counted mass $s_N$ of first crossings through $N$, summing $3^{-j}$ for each crossing word. For all crossings at a later clock $t$, their total legality mass is at most
$$
         \sum_{j:2^t<3^j}\binom tj3^{-j}
             \le\left(\frac{1+\sqrt3}{2\sqrt2}\right)^t
             <(29/30)^t .                                      \tag{8}
$$
The middle bound follows by multiplying each permitted summand by $W_t^{-3/2}>1$ and summing all words. The last inequality is certified by squaring, using $\sqrt3<391/225$. Summing (8) after clock 512 adds at most $30(29/30)^{513}$. Thus
$$
    p_{28}\le\pi(q<1)\le p_{28}+s_{512}-s_{28}+30(29/30)^{513},
$$
and exact rational comparisons give
$$
                  \boxed{0.4674<\pi(q<1)<0.474.}               \tag{9}
$$
Every nonunit has $q=1$ (only doubles are legal). Conditioning on ternary units, (9) says that the proportion with $q=1$ lies strictly between $0.289$ and $0.2989$. Hence even an unlimited catalogue of coefficient-shrinking inverse words cannot cover the entire unit space. This concerns inverse descents at the target itself, not a two-arm coalescence certificate at a later forward date. Paper 177/v1's probability of missing a rival through the pre-descent excursion is a different statistic.

These safe units form a closed nowhere dense subset of the units with positive Haar probability. In fact for every unit cylinder and every $h>0$ there is a subcylinder admitting an inverse word of ratio below $h$. To prove this, for a cylinder modulo $3^p$, choose $p$ odd inverse letters with intervening doubles, keeping their outputs units at a fixed positive representative. At a unit one can always choose the least possible positive exponent of two or that exponent plus 2 or 4 in the odd-to-odd inverse $(2^g z-1)/3$ to preserve unit status: among these three valid exponents the numerators modulo nine cycle through the three possible lifts of 1. The resulting word is legal on the entire original cylinder. Its endpoint after $p$ odd inverses ranges over all ternary integers when the free digits are varied. Require the endpoint to be $-1\bmod3^r$ to permit $r$ consecutive odd inverses; their additional ratio $(2/3)^r$ can make the overall ratio less than $h$. This gives a full subcylinder. Thus $\{q<h\}$ is open dense in the units for each $h>0$, and the units with $q=0$ form a dense countable intersection of open sets, but have Haar measure zero by (3). No positive integer can lie in that intersection, since positivity and (1) give $q(z)\ge1/z$. Topological largeness and measure largeness here answer different questions.

## 4. A uniform finite-integer transfer

We reproduce the orbit-union method of Paper 177/v1, §7, tracking the cutoff error uniformly in the threshold. Let $a=H_2(\log_3 2)=0.949955527\ldots$, $\rho=2^{a-1}$, $\theta=\log_2 3$, and $X\ge4$, $k=\lfloor\log_2 X\rfloor$. Write $U_h=\{z:q(z)<h\}$. By the entropy bound and a geometric comparison of adjacent binomial coefficients, the number of words with $j\ge t/\theta$ is $O(2^{at}/\sqrt{1+t})$ (even the weaker $O(2^{at})$ suffices for the elementary exponent below).

The union of first-crossing legality cylinders through clock $k$ has rounding error in counting positive starts through $X$ at most the total number of its words, $O(X^a/\sqrt{1+k})$: remove contained cylinders and count each disjoint arithmetic progression with error at most one. Its omitted Haar tail is at most $\sum_{t>k}O(\rho^t/\sqrt{1+t})$, by $3^{-j}\le 2^{-t}$ for crossings. Multiplying by $X$ gives the same error order. Both assertions are uniform in $h\le1$.

A late crossing at a target $z\le X$ yields a positive source $s<hz\le X$. In forward order from $s$, every nonempty prefix has gain greater than 1, since its ratio is $W_t/W_{t-i}<1$ at prefix length $i$ of the forward path. If the crossing length is greater than $k$, its first $k$ parity bits thus lie among the high-odd-count words. The parity bijection modulo $2^k$ shows that there are at most $N_0=O(X^a/\sqrt{1+k})$ candidate sources. All omitted targets lie in the union $\mathcal U$ of their full forward orbits.

For any $K\ge1$,
$$
             |\mathcal U\cap[1,X]|\le |T^K([1,X])|+N_0 K.       \tag{10}
$$
Add the source orbits one by one, retaining their disjoint new pieces. A piece is a ray, a finite path preceding a previously retained piece, or a preperiod followed by a cycle. Delete at most the last $K$ sites of each finite path or preperiod. On the remainder, $T^K$ is injective with images in the same piece (on the cycle it is a permutation). The images of the surviving points in $[1,X]$ are therefore distinct and lie in $T^K([1,X])$. This justifies (10) even without termination of any of the selected paths.

For a fully elementary choice $K=k$, split the parity words at $j=(3/5)k$. There are $O(X^\beta)$ starts in the high group with $\beta=H_2(3/5)=0.970950594\ldots$. The remaining distinct output values lie below $O(X^{(3/5)\theta}+X^{\theta-1})$ by the affine formula and the all-odd offset bound $(3/2)^k-1$. Both exponents are smaller than $\beta$; for the first this follows from $5^5>4\cdot3^6$, and $a<\beta$ since $2^5>3^3$. Use (10) and the finite-word errors to get
$$
 \boxed{\displaystyle
  \left|\#\{1\le z\le X:q(z)<h\}-X\pi(q<h)\right|
                            \ll X^\beta\qquad(0<h\le1).}       \tag{11}
$$
The constant is independent of $h,X$. This gives an explicit quantitative version of the fixed-level transfer from the cited manuscript, rather than a pointwise estimate on $q$.

Using the later-clock image estimate (2) of [Note 173](173-image-times.md) as an additional working input, take $K=O(\log X\log\log X)$ and embed $[1,X]$ in an interval of the next power-of-two size. Its image has size $O(X^a/(1+\log X)^{3/2})$. Equation (10) and the same terminal binomial count then give the improved uniform error $O(X^a\sqrt{1+\log X}\log(2+\log X))$ in (11). This does not use the stronger external eventual image exponent.

In particular (6) describes integer counts up to the same logarithmic gap for $h=X^{-\epsilon}$ if $0<2\epsilon<1-\beta$, or $0<2\epsilon<1-a$ with Note 173's input. The primary finite-depth counts give the lower bound, and the all-time transfer gives the matching power upper bound. For fixed $h$, the natural density equals Haar; in particular (9) also encloses the integer coefficient-safe density. Paper 178/v1, Theorem 1, separately identifies the all-time density of starts without any smaller ancestor *at that site* with $\pi(G=1)$, using its actual affine comparison. We do not rebuild that latter assertion here; a coefficient-safe target may still have a smaller actual ancestor with a nonshrinking coefficient because of the offset.

## 5. The pointwise scale for a failing component

Let $n$ be the least positive member of a component (two starts are equivalent if their forward paths meet at arbitrary clocks). Any ancestor of any site $z$ in the component is at least $n$. Equation (1) then implies $zq(z)\ge n$. If $z$ lies on the forward path from $n$, use its first visit from $n$ at a finite date, with no repeated departures. For a failing component the distinct-path correction bound of [Note 170b](170b-odd-unit-packing.md), with the stated published verification input, gives the other direction:
$$
                \boxed{n\le zq(z)<(25/23)n.}                  \tag{12}
$$
Indeed the inverse word furnished by that forward segment has ratio $(n/z)$ times its correction product, which is below $25/23$. At $n$ itself $q(n)=1$. Neither (9) nor (11) can exclude this condition for an arbitrary unit least member; a nonunit least member trivially passes the coefficient test as well.

An all-integer escape criterion follows using the same bound: **every orbit is eventually periodic if and only if $G(z)/z\to0$ as positive integers $z\to\infty$**. If escape exists, (12) holds along its unbounded path starting from the component's least member, forcing $G(z)/z>23/(25n)$ along that path. Conversely if all orbits are bounded, the union of the orbits of the finitely many starts at most any $B$ is finite. If $zq(z)<B$, a legal word with $Wz<B$ exists (or use $B+1$ for equality), and its positive integer endpoint is below $B$; hence $z$ lies in that finite union. Thus $zq(z)\to\infty$. The criterion separates escape from periodicity but not infinitely many or additional cycles.

The scale in (12) for a putative escape is $h\asymp1/z$, far below the range of useful relative estimate from (11). The measure of such small inverse ratios is quadratic in scale up to a logarithmic factor, but a finite-shell upper count with an error of size $X^\beta$ (or the sharper working error) cannot exclude even one exceptional positive integer. No argument giving the needed pointwise upper bound on inverse gain appears here. This is not a counterexample or a proof of the conjecture.

## 6. Exact controls

Run `python collatz/checks/reverse-gain-tail.py`. The checker counts every coefficient first crossing through the displayed finite clocks by both word recursion and an independent count by $(t,j)$, computes the affine legality class and removes contained ternary cylinders. At clock 11 it separately checks all 2,187 residues by direct inverse iteration. It replays 3,331 first crossings through clock 19 at large positive lifts in both directions, including the strict crossing and forward high-prefix inequalities. It tests the per-time overlap bound used above (even without the intercept restriction, (1) gives $B_t\le t/3$, hence at most $\lfloor t/6\rfloor+1$ legal words at a given time and residue). The rational union and remaining mass yield these enclosures:

| Clock | Crossing words | Maximal cylinders | Exact union (decimal summary) | Upper including all later clocks |
| ---: | ---: | ---: | ---: | ---: |
| 11 | 41 | 13 | 0.4631916 | 0.4878976 |
| 19 | 3,331 | 767 | 0.4664469 | 0.4774581 |
| 22 | 14,764 | 3,265 | 0.4669692 | 0.4755900 |
| 25 | 72,804 | 15,584 | 0.4672553 | 0.4745279 |
| 28 | 385,259 | 80,343 | 0.4674225 | 0.4738885 |

The depth-28 recursion visits 4,253,217 prefix states, and all terminal counts agree with the dynamic program through clock 512. For $h=2^{-k}$, $0\le k\le6$, a separate exact dynamic program evolves the $P_2$ probability and the affine intercept weight, checking the stopped-potential identity and (4) as finite rational inequalities. Across 27,219 states the first-crossing multiplicity mass divided by $h^2$ lies between 0.5085 and 0.7338 at the chosen cutoffs; the expected stopped intercept on crossings is below 1.484 in every test. All 360 direct orbit-union comparisons on finite certified paths pass. The tests check the algebra, finite cylinder arithmetic and finite transfer ingredients, not the infinite tail by sampling. The elementary tail follows from (8), and the lower bound from (2)–(5). No Lean executable was available; we retain the external pointwise correction and optional image bounds as stated inputs. No independent complete formal verification or resolution is claimed.
