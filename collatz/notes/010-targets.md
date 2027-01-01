# A test that would miss almost every visit

31 December 2026 · Working proof · [Arithmetic checks](../checks/targets.py) · [Research log](../LOG.md)

An escaping trajectory would have to visit numbers beginning with any prescribed binary digits over and over again. This looks like a way to force the meetings in [Note 008](008-individual.md). There is a catch. That test also cares about the digits **after** the prescribed beginning.

For any fixed beginning, we get a uniform bound on how often the extra condition can hold away from the upper edge of the interval. Even allowing the whole interval, the resulting count grows more slowly than the square root of the number of odd steps, using a recent theorem on approximation. We give a weaker estimate using a classical published result as well.

This is a limitation of one approach. It does not prove or disprove Collatz.

## 1. Two sets of visits

Use the shortcut map $T$, halving even integers and taking odd integers to $(3x+1)/2$. Let $x_i=T^i(m)$ for $m\ge1$. An unbounded orbit has no repeated sites and tends to infinity. Call it an escape.

Fix a positive integer $n$. At an odd site $y=x_i$ whose binary digits begin with those of $n$ followed by at least one further digit, write

$$y=2^b(n+1)-s,\qquad b\ge1,\qquad 1\le s<2^b,\qquad \lambda=s/2^b.$$

Here $s$ is odd. The number $\lambda$ measures distance down from the upper edge after rescaling. In this note $b$ is always positive, so we omit the $b=0$ case of the earlier test. The exponent $b$ is unique, since the intervals $[2^b n,2^b(n+1))$ are disjoint. This is an **unrestricted visit**.

For a **restricted visit** require that $s$ reach 1 under the minus map

$$f(v)=\begin{cases}v/2&v\text{ even},\\(3v-1)/2&v\text{ odd},\end{cases}$$

using at most $b$ even inputs before first arrival. Write $a,\ell$ for the odd and even counts to that arrival. At $s=1$ both vanish. This condition comes from [paper 178, §7](https://rstation.ai/problems/collatz/papers/178) and the matched tests of Note 008 with nonnegative shifts. We allow all such labels and drop the other restrictions on shifts, odd counts and inverse gain.

**Example.** Start at 459 and take $n=1$. The first site is $2^8\cdot2-53$. The minus orbit from 53 is

$$53\to79\to118\to59\to88\to44\to22\to11\to16\to8\to4\to2\to1.$$

It has four odd and eight even inputs. So this visit qualifies even though twelve steps are needed. After eight steps the positive path has value $146=3^4\cdot2-16$. Later the positive path passes 125, where the label 3 reaches 1 in just three steps. The proof must handle both kinds.

**Claims for an escape.**

1. Every open subinterval of $0<\lambda<1$ has a positive limiting frequency among all odd sites and bounded gaps in the sequence of odd sites. This refers to unrestricted visits.
2. On the restricted visits to the fixed beginning $n$, we have $\sum \lambda^{4/5}\le C$ with an absolute constant independent of $n$ and the orbit. In particular at most $C\delta^{-4/5}$ visits have $\lambda\ge\delta>0$.
3. In any $N$ consecutive odd sites, restricted visits number at most $O_\varepsilon(N^{97/197+\varepsilon})$ for every $\varepsilon>0$, using the approximation input in §5. Here $97/197=0.49238\ldots$. The classical alternative gives $O(N^{4/5})$.

Claim 3 still holds if the allowed number of even inputs increases to $b+\lfloor p/14\rfloor$, where $p$ counts odd inputs in the first $b$ steps from $y$. We prove a weighted bound with exponent $97/100$ for this larger set too.

## 2. A uniform estimate and the unrestricted visits

Set $\theta=97/100$. On a sequence of distinct successive positive sites for either $T$ or $f$, finite or infinite,

$$\sum x_i^{-\theta}\le C_0.$$

Here and below constants may change from one estimate to the next. To prove this, group the sites into $[2^k,2^{k+1})$. Set aside at most $k$ sites near the end without $k$ further steps. Each parity word of length $k$ occurs on one residue modulo $2^k$. Indeed adding $2^j$ preserves the first $j$ letters and changes the value after them by $3^r$, where $r$ counts the odd letters among those $j$ steps. This flips the next bit.

At most $2^{kH_2(0.61)}$ starts in the bin have more than $0.61k$ odd inputs in those steps, by the binary entropy bound. One can see this by giving letters probabilities $0.61$ for odd and $0.39$ for even. Each such word then has probability at least $2^{-kH_2(0.61)}$, where $H_2(t)=-t\log_2 t-(1-t)\log_2(1-t)$.

The remaining $k$-step images are distinct and at most $2\cdot3^{0.61k}+(3/2)^k$. The additive part is bounded by iterating $z\mapsto(3z+1)/2$ from zero. Both $H_2(0.61)$ and $0.61\log_2 3$ are less than $\theta$. Multiplying the counts by $2^{-k\theta}$ and summing proves the estimate. This is a version of the simple-path argument in [Note 004, §6](004-third.md).

For $T$, let $A_i$ count odd inputs before date $i$ and put

$$g_i=3^{A_i}/2^i,\qquad C_i=x_i/g_i=m\prod_{\substack{k<i\\x_k\ {\rm odd}}}(1+1/(3x_k)).$$

On an escape $C_i$ increases weakly to a finite $C(m)$ by the estimate above. At successive odd sites $A_i$ runs through the nonnegative integers. Modulo one,

$$\log_2 x_i\equiv A_i\log_2 3+\log_2 C_i.$$

The rotation angle is irrational by unique prime factorization. The fractional parts are uniformly distributed by irrational rotation and convergence of the added term. For example the nonconstant Fourier averages of the rotation tend to zero by the geometric sum formula. Replacing a constant translation by a converging one changes these averages by $o(1)$.

The condition $u<\lambda<v$ corresponds, after discarding an initial segment, to the circular interval from $\log_2(n+1-v)$ to $\log_2(n+1-u)$. Its length is the claimed positive frequency. Returns have bounded gaps too. The translates of a smaller open interval by the backwards rotation cover the circle, hence a finite subcollection suffices. Eventually the perturbation is smaller than the margin to the original interval's ends.

Related rotation arguments appear in [paper 64, §10.1](https://rstation.ai/problems/collatz/papers/64) and [Manoharan, §3](https://www.alphaxiv.org/abs/2612.collatz-irrational-rotations-arithmetic-closure).

## 3. Projecting a visit forward

At the visit $x_i=y$, run both $T$ from $y$ and $f$ from $s$ for exactly $b$ steps. The inputs have equal parities throughout because their sum starts divisible by $2^b$ and each step divides the sum by 2, multiplying by 3 at odd inputs. Thus with $v=f^b(s)$ we have

$$x_{i+b}=3^p(n+1)-v. \tag{1}$$

**Distinct visits give distinct pairs $(p,v)$.** Indeed their projected dates $i+b$ are strictly increasing. For visits at $i<j$, the first departure is odd, so $2^{j-i}x_j\ge3x_i$. If $j+b_j\le i+b_i$, we would have

$$3\cdot2^{b_i}n\le3x_i\le2^{j-i}x_j<2^{b_i}(n+1),$$

impossible for $n\ge1$. The orbit is simple, so (1) proves the assertion. The two time intervals used for projection may overlap. This argument works on a finite segment of distinct sites too, provided every projected date stays in the segment.

If $s$ first reaches 1 within $b$ steps, it stays there. Then $v=1$ and $p=b-\ell$. As odd steps never decrease a positive input under $f$, we have $s\le2^\ell$. Thus $\lambda\le2^{-p}$. There is at most one such visit for each $p$.

Otherwise suppose the first arrival exists. Let $q=a+\ell-b>0$ be the remaining time from $v$ to 1 and $e$ the remaining number of even inputs. Write

$$k=b-\ell=p-e,\qquad a=q+k.$$

Multiplication of the minus-map ratios gives

$$\lambda=2^{\ell-b}(2/3)^a F=(2/3)^q3^{-k} F,\qquad
F=\prod_{\text{odd inputs }w\text{ before arrival}}(1-1/(3w))^{-1}.$$

The inputs before first arrival are distinct, so $1\le F\le C_1$ by §2 and $-\ln(1-1/(3w))\le1/(2w)$ for $w\ge3$. See also [paper 339, Appendix](https://rstation.ai/problems/collatz/papers/339) for an explicit bound on a related product. For each fixed $v$, the numbers $q,e$ are fixed too. Every choice of $k$ specifies $p$ and can occur at most once. This is where following one actual orbit helps.

## 4. Counting possible remaining paths

Let $B_q$ count positive integers first reaching 1 under $f$ in exactly $q$ steps. We use the elementary bound

$$B_q=O(\rho^q),\qquad \rho=689/500=1.378.$$

From $x$ the reverse branches are $2x$ and, when $x\equiv1\bmod3$, $(2x+1)/3$. First count only branches that avoid multiples of 3. Give the unit residues modulo 27 the weights below. The last row of each group gives the largest sum of unit-child weights over the three lifts modulo 81.

| Residue | 1 | 2 | 4 | 5 | 7 | 8 | 10 | 11 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Weight | 1000 | 328 | 451 | 762 | 1081 | 621 | 1049 | 414 | 500 |
| Maximum | 1377 | 451 | 621 | 1049 | 1488 | 855 | 1444 | 570 | 689 |

| Residue | 14 | 16 | 17 | 19 | 20 | 22 | 23 | 25 | 26 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Weight | 726 | 855 | 785 | 715 | 363 | 570 | 520 | 948 | 689 |
| Maximum | 1000 | 1176 | 1081 | 984 | 500 | 785 | 715 | 1305 | 948 |

Each maximum is at most $\rho$ times the parent weight. Induction bounds the weight at depth $q$ by $1000\rho^q$, even including paths that loop at 1. A branch first reaching a multiple of 3 has only one possible continuation, repeated doubling. Summing over its first entry depth gives another $O(\rho^q)$.

For the original restriction we have $k\ge0$. At each $v$ sum the geometric series in $3^{-4k/5}$ from §3. Including the terms with $v=1$, this gives

$$\sum \lambda^{4/5}\ll1+\sum_{q\ge1}\left(\rho(2/3)^{4/5}\right)^q<\infty.$$

For the larger allowance $\ell\le b+\lfloor p/14\rfloor$, we have $-14k\le p=e+k$, hence $k\ge-q/15$. Start the geometric sum there and use $\theta=97/100$. The resulting ratio is

$$\rho\left((2/3)3^{1/15}\right)^\theta<1.$$

All comparisons in the tables and both strict inequalities use integer arithmetic in the [check](../checks/targets.py).

**A pointwise consequence.** Under the original restriction we have $p=e+k\le q+k$ for $v>1$. Thus $\lambda\le C_1(2/3)^p$ in both cases. Put $\beta=\log_3(3/2)$. Equation (1) gives

$$x_{i+b}<(n+1)(C_1/\lambda)^{1/\beta}.$$

For any fixed $0<\alpha<\beta$, a restricted visit with $\lambda\ge2^{-\alpha b}$ therefore forces a drop to $O_n(x_i^{\alpha/\beta})$ in exactly $b$ steps. At a sufficiently large site that is the minimum of its entire future this is impossible. An escape would have infinitely many such minima, but the rotation argument does not control their leading digits.

## 5. Converting weights into a count of visits

Select any $K\ge2$ visits with this fixed $n$ in a window of $N$ odd sites. No minus-map condition is needed here. Let $d$ be the number of odd departures between consecutive selected dates $i<j$, counting the departure at $i$. Then $d\ge1$ and the sum of these $K-1$ gaps is less than $N$. Write $\|z\|$ for distance to the nearest integer.

The product formula in §2 gives

$$\|d\log_2 3\|\ll\lambda_i+\lambda_j+\sum_{i\le h<j}1/x_h.$$

Indeed $\log_2 x_i=b_i+\log_2(n+1-\lambda_i)$, and changing $\lambda_i$ to zero costs at most $\lambda_i/\ln2$ since $n\ge1$. The remaining error is the sum of logarithmic corrections along the actual path. Raising to $\theta=97/100$, using subadditivity and summing over gaps, we get

$$\sum_{\rm gaps}\|d\log_2 3\|^\theta\ll 1+\sum_{\rm selected}\lambda_i^\theta=:W.$$

Suppose $\|d\log_2 3\|\gg_\mu d^{-\mu}$ for all positive integers $d$. Convexity of $z^{-\mu\theta}$ gives

$$(K-1)^{1+\mu\theta}N^{-\mu\theta}
\le\sum_{\rm gaps}d^{-\mu\theta}\ll_\mu W.$$

Thus, including $K=0,1$,

$$K\ll_\mu N^r W^{1-r},\qquad r=\frac{\mu\theta}{1+\mu\theta}. \tag{2}$$

For the two restrictions in §4, $W$ is bounded absolutely. Our two inputs are as follows.

* **Classical.** [Bondareva, Luchin and Salikhov, Theorem 1, p. 18](https://www.mathnet.ru/eng/cheb619) gives an exponent $4.116201$ for a linear form in $\ln2,\ln3,1$ at large coefficient height. Take coefficients $-\operatorname{round}(d\log_2 3),d,0$. The height is at most $2d$. Dividing by $\ln 2$ and absorbing finitely many nonzero distances permits $\mu=4.12$, giving $r<4/5$.
* **Recent.** The [curve-period approximation theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L42-L64) gives irrationality exponent 2 for irrational real numbers in the curve-period field. The [logarithm lemma](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/PeriodBasic.lean#L142-L195) puts $\ln 2$ and $\ln 3$ in the field because their exponentials are algebraic. The field contains their quotient, which is irrational. For each $\delta>0$ only finitely many denominators can approximate this quotient within $d^{-2-\delta}$. Multiplication by $d$ therefore permits $\mu=1+\delta$, giving the stated $97/197+\varepsilon$ bound by continuity.

[Andrew Sutherland's independent verification](https://math.mit.edu/~drew/leopoldt/) reports the CurvePeriodApproximation challenge passed at the linked revision. We inspected the statements and the specialization above. We did not rebuild Lean locally. The application to Collatz here is a separate mathematical argument.

## 6. What if the minus orbit never reaches 1?

We can also handle visits to any small positive value, without assuming the minus orbit ever reaches 1. The concrete consequence for $n=1$ is this.

Take any window of $N$ odd sites of an escape. At each such $y$ take $b=\lfloor\log_2 y\rfloor$ and $s=2^{b+1}-y$. **All but $o(N)$ sites** satisfy

$$f^j(s)>N\qquad\text{for every }0\le j\le b+\lfloor(\log_2 N)/40\rfloor. \tag{3}$$

The cutoff refers to the number of odd sites in the window. The result is asymptotic.

**An interval bound.** Any interval of $R$ consecutive integers contains $O(R^\theta)$ sites of the escape. To see it, use $k=\lceil\log_2 R\rceil$ and split by the next $k$ parities as in §2. At most $2^{kH_2(0.61)}$ sites have more than $0.61k$ odd inputs. For each fixed remaining odd count $h$, the images lie in an interval of length at most $3^h+(3/2)^k$. Indeed the slope is $3^h/2^k$ and the additive term is between zero and $(3/2)^k$. Count distinct integer images, then sum over $h$. This proves the bound also far from zero. Stronger interval bounds are studied in [Plasma, Sparse values](https://github.com/plasma-ai/collatz/blob/main/paper/parts/p05_non_reaching_orbits/sparse_values.tex).

**First entry by step $b$.** Fix $n$ as before. Suppose $t=f^j(s)$ is the first visit to $[1,R]$ and $j\le b$. Write $M=b-j$ and let $a_0$ count odd inputs among the first $j$ steps. Then

$$x_{i+j}=2^M3^{a_0}(n+1)-t,\qquad
\lambda\le \min(1,C_1 R\,2^{-M}3^{-a_0}).$$

The second relation follows by multiplying the minus-map ratios up to the first entry, when all preceding inputs are distinct. For fixed $M,a_0$ the projected sites are distinct since $i+j=i+b-M$ increases. They occupy an interval of $R$ integers. Consequently

$$\sum_{\text{first entry by } b}\lambda^\theta\ll R^\theta\ln^2(2R). \tag{4}$$

Indeed the sum of the displayed minimum to the power $\theta$ over $M,a_0\ge0$ is $O(\ln^2(2R))$. For a direct bound use $3^{-a_0}\le2^{-a_0}$, group by $M+a_0$ and sum the geometric tail after $\lceil\log_2(C_1 R)\rceil$.

If any visit to $[1,R]$ occurs by $b+D$ for an integer $D\ge0$, there is one to $[1,R2^D]$ by $b$, since a step cannot decrease the input by more than half. Apply (4) with this larger cutoff. In (3) it is at most $N^{41/40}$. As $(41/40)\theta<1$, the resulting $W$ is $o(N)$. Equation (2) proves (3) even with the classical input.

**A longer time for small cutoffs.** For a first entry strictly after $b$ but by $b+D$, the value $v=f^b(s)$ lies within $D$ inverse steps of some $t\le R$. The same weight table works at every root, with only doubling at a multiple of 3. Thus there are $O(R\rho^D)$ possibilities for $v$. For each one,

$$v/3^p\le\lambda\le C_1 v/3^p.$$

This follows from the same product calculation, now through step $b$. The path has no repeat before first entry. Since $\lambda<1$, we have $3^p>v$. The geometric sum over these $p$ is bounded independently of $v$, and (1) permits each pair only once. Combining with (4) gives

$$\sum_{\text{first entry by } b+D}\lambda^\theta
\ll R^\theta\ln^2(2R)+R\rho^D.$$

In particular with $R=1$ the number of visits in the window for which $s$ reaches 1 by $b+D$ is $O_\mu(N^r\rho^{(1-r)D})$. For any fixed $0<\eta<1$, taking $D=\lfloor(1-\eta)\log_\rho N\rfloor$ gives $o(N)$ such visits.

## 7. Where the unrestricted test leads

There is a precise connection to [Note 008](008-individual.md). Call a target $y=2^b(n+1)-s$ a **win** if some finite legal inverse word from $y$ has gain greater than $2^b$. A reverse E doubles. A reverse O takes $z$ to $(2z-1)/3$ when integral. The gain of a word of length $j$ with $a$ odd inverses is $3^a/2^j$. Here there is no bound on either count.

For fixed $n$, the following statements are equivalent.

* Some $\epsilon>0$ admits wins at arbitrarily large $b$ with $\lambda\ge\epsilon$.
* Some escape from $m$ has $C(m)<n+1$, where $C(m)$ is the limiting ratio in §2.

Indeed each forward step on $x+1$ grows by at least its homogeneous multiplier. A winning word from $y$ back to $m$ therefore satisfies $2^b(m+1)<y+1\le2^b(n+1)$, so $m<n$. Among infinitely many wins choose a single $m$ accounting for an unbounded subsequence. Its orbit is unbounded. At those sites $C_i=y/g_i< n+1-\epsilon$, so $C(m)\le n+1-\epsilon$.

Conversely take a nonempty interval strictly inside $(\max(n,C(m)),n+1)$. By §2 there are frequent odd sites with $y/2^b$ in the interval. At each, $y/g_i=C_i\le C(m)$, so the actual path gives a winning inverse. Their $\lambda$ are bounded below by a positive constant.

For every $n>C(m)$ we can use the middle half $1/4<\lambda<3/4$. Even the set of **exponents** $b$ with such wins has bounded gaps. For each large $b$, take the first odd site at least $2^b(n+1)$. Among the preceding $L$ odd sites is a middle-half visit, for a fixed $L$ by §2. Its exponent is at most $b$ by first crossing. Consecutive odd sites grow by at most a factor of two, so its exponent is at least $b-L$.

In contrast, for every fixed $n$ and $\epsilon>0$ only finitely many restricted targets with $\lambda\ge\epsilon$ can be wins, **whether or not Collatz holds**. There are only finitely many possible sources $m<n$. A bounded orbit visits finitely many values. For each unbounded one use §4.

This separates two tasks. Ruling out all escapes would follow if one could find arbitrarily large $n$ for which the middle-half wins have arbitrarily long gaps in $b$. The restricted test already has that property, but §4 explains why it cannot justify the same conclusion for unrestricted wins. Nontrivial cycles are a separate question.

## 8. Reproduction

~~~sh
python collatz/checks/targets.py
~~~

Python 3.9 or newer, standard library only, with assertions enabled.

* At $1\le b\le16$ the script checks all 65,535 odd labels for each of $n=1,7,100$. Of the labels, 234 reach 1 by the projection, 780 more meet the even budget with the arrival still pending, and 64,521 are outside the budget. Missing a budget says nothing about eventual arrival.
* The label 365265162059711 has 25 odd and 63 even steps to 1. At $b=62$ it passes the enlarged budget and at $b=61$ it fails. The script constructs this boundary case by inverse steps.
* At starts 2 through 1001 it stops each trace before the first repeat and counts only projections inside that trace. The 139,114 projections include different choices of $n$ on the same trajectory and repeated values across traces. There are 5,889 cases where the path from the chosen start itself witnesses strict gain. Testing first entry for $R=1,8,32$ through $b+10$ gives 256,714 entries by projection, 55,299 later entries and 105,329 outside the time window.

The checks exercise the finite identities and inequalities. They do not simulate an escaping orbit or certify the asymptotic deductions. The proof is open to review.
