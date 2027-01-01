# When a signed label gives an actual meeting

31 December 2026 · Working proof · [Integer checks](../checks/align.py) · [Research log](../LOG.md)

The earlier meeting test singles out some visits by their last few binary digits. Here we determine exactly which visits stay in agreement with a signed reference path until the reference reaches $-1$. There is a simple way to find them by looking at the **later** positive value.

Two consequences are useful. On any one escaping orbit, the inverse gains at these visits have a strict ordering. And the existence of infinitely many successes of this enlarged test, for a fixed leftover factor, is equivalent to the recurrence of that factor on some escape. We have no proof that either event occurs.

## 1. Example and notation

From 55 the shortcut path begins $55\to83\to125\to188$. Later it passes $251\to377\to566$. Take $n=62$, so $N=n+1=63=3^2\cdot7$. The two odd sites are $2N-1$ and $4N-1$. The two even sites satisfy

$$188+1=3^3\cdot7,\qquad 566+1=3^4\cdot7.$$

The factor left after removing every 2 and 3 is 7 in both cases. We will also see why the first normalized gain $9/8$ must exceed the second one, $1162261467/1073741824$.

Use the shortcut $T(x)=x/2$ for even inputs E and $(3x+1)/2$ for odd inputs O. Let $x_j=T^j(m)$, let $K_j$ count odd inputs strictly before $j$, and let $g_j=3^{K_j}/2^j$.

Fix $n\ge1$ and write $N=n+1=2^t3^k q$ with $\gcd(q,6)=1$. At an odd site $x_i=2^bN-s$, take $b\ge1$ and $0<s<2^b$. Run the minus map $f(s)=-T(-s)$ until it first hits 1, if it does. It halves even inputs and sends odd inputs to $(3s-1)/2$. Denote the odd and even counts to that hit by $a,\ell$, both zero at $s=1$.

We call the visit **aligned** if that first hit exists and

$$\ell\le b,\qquad a+\ell\le b+t.$$

The first condition is the restriction in [Note 010](010-targets.md). The second ensures that the signed reference hits $-1$ within the steps for which the parities agree. A **win from $m$** means $g_i>2^b$. A win with any positive source is the inverse-gain condition of that note.

## 2. An exact correspondence, including the boundary

Set $j=i+b+t$. An aligned visit gives an even endpoint

$$x_j+1=3^A q,\qquad A=k+t+b-\ell.$$

Indeed $x_i+s=2^{b+t}3^k q$. The sum of the positive and minus magnitudes divides by 2 at each step and picks up a factor of 3 at an odd input. The parities agree for $b+t$ steps. After reaching 1 the minus path stays there by odd steps, so exactly $p=t+b-\ell=A-k$ steps are odd. In particular $p\ge1$ because $x_i$ is odd.

There is also a literal meeting. Put $d=b-\ell$ and $n_d=2^dN-1$. Its first $p=t+d$ inputs are odd. At the first minus hit,

$$x_{i+a+\ell}+1=2^{p-a}3^{a+k}q=T^a(n_d)+1.$$

A positive $d$ changes the comparison start. Only $d=0$ gives $n$ itself. A further matched suffix is needed to draw the earlier conclusion for the original start when $d>0$.

**Reverse construction.** Given an even endpoint $x_j=3^Aq-1$, put $p=A-k$. It gives an aligned visit precisely under these conditions.

* $1\le p\le K_j$ and $p\ge t$.
* Counting backwards from $j$, the $p$-th preceding odd input occurs at a date $i$ with $L=j-i>t$.

The visit is unique. To see this, reverse the actual path from $x_j$ and in parallel reverse at $-1$, using the same branches. The difference starts at $3^Aq$ and is multiplied by 2 at every reverse step, with division by 3 at every reverse O. Each odd inverse is integral on the reference path because there is still a factor of 3 in the difference before that inverse. On magnitudes the branches are doubling and $v\mapsto(2v+1)/3$.

The result at the cut is an odd $s$ with $x_i+s=2^L3^kq$. Following the minus path forward shows that it first reaches 1 by time $L$. All $L-p$ even inputs occur before then, so $\ell=L-p$. Taking $b=L-t$ gives $\ell\le b$ and $x_i=2^bN-s$. Since the odd minus steps never decrease the input, $s\le2^\ell\le2^b$. The last inequality for $s$ against $2^b$ is strict by parity. Conversely any aligned visit ending here starts at exactly that $p$-th previous odd input.

The case $A=t+k$ is allowed. It has $p=t$, $\ell=b$ and needs $L>t$. For example $n=1$, $b=2$, $s=3$ gives $5\to8\to4\to2$. A cut with $L=t$ would instead have $b=0$.

On a nonrepeating orbit and for fixed $N$, each $d\ge0$ can occur at most once. It specifies $A$, hence the endpoint and the cut. In particular, for **every** $\alpha>0$,

$$\sum_{\rm aligned}(s/2^b)^\alpha\le\sum_{d\ge0}2^{-\alpha d}=\frac1{1-2^{-\alpha}}.$$

This is stronger than the estimate for the larger set of restricted visits in Note 010.

## 3. A strict threshold even at equality

Define $B_j=(x_j+1)/g_j$. An O preserves $B_j$. An E increases it by $1/g_j$. For the corresponding visit in §2,

$$\frac{g_i}{2^b}=\frac{N}{B_j}.\tag{1}$$

This follows by substituting $g_j/g_i=3^p/2^{b+t}$ and $x_j+1=3^{k+p}q$. Thus the gain is tested at the later endpoint. A win implies $m+1=B_0\le B_j<N$, so $m<n$.

On an escape, [Note 010, §2](010-targets.md) gives a finite limit $C(m)=\lim x_j/g_j$. Since $x_j\to\infty$, also $B_j\to C(m)$. There are infinitely many even inputs, as a positive run of odds exhausts the factors of 2 in $x+1$. Hence $B_j<C(m)$ at every finite date.

For fixed $N$, the normalized gains in (1) decrease strictly in order of the endpoints, since each endpoint is even. This is also the order of visits by [Note 010, §3](010-targets.md), as the extra $t$ is fixed. Thus if $C(m)\le N$, **every aligned visit wins from $m$**, including at equality. If $C(m)>N$, only finitely many win. In fact after $B_j>\lceil C(m)\rceil-1$ the test for all integer $N$ simultaneously is simply $N\ge\lceil C(m)\rceil$.

**All sources in one component.** Two starts are in the same component when their forward paths eventually meet. If one escapes, all do. On such a component there is a minimum $C_*$ of $C(z)$ over its starts. Indeed $C(z)>z+1$, so only finitely many starts can improve any one candidate. Call a minimizer $z_*$. For $T^u(z)=y$ with multiplier $g$, taking limits gives $C(y)=gC(z)$. Hence after the path from $z_*$ has merged into the chosen orbit, the largest gain over all legal inverses from $y$ is exactly $C(y)/C_*$. The same threshold applies with $C_*$ in place of $C(m)$, using the path from $z_*$ at these late visits.

## 4. What infinitely many wins would mean

For fixed $N=2^t3^kq\ge2$, these statements are equivalent.

1. Infinitely many distinct aligned targets for this $N$ admit a win from some positive source.
2. Some escape from $m$ with $C(m)\le N$ visits infinitely many sites $x$ at which removing all factors of 2 and 3 from $x+1$ leaves $q$.

For the forward implication, all winning sources are below $n$, so one source accounts for infinitely many distinct targets. Its path escapes. The endpoint formula and §3 give the claim.

Conversely write $x+1=2^u3^v q$ at such sites. The following $u$ odd steps lead to $3^{u+v}q-1$, an even endpoint. Infinitely many distinct sites require unbounded $A=u+v$. At a large such endpoint $j$, there have been enough odd inputs for the reverse construction. Indeed

$$3^Aq=x_j+1\le(m+1)(3/2)^{K_j},$$

so eventually $K_j>A$. Also $p=A-k>t$ eventually. Section 2 supplies the visits and §3 supplies their strict gains. The targets are distinct because the representation of $y$ for fixed $N$ is unique and fixes its forward endpoint.

**Limit of the earlier test.** In [Note 008](008-individual.md) the possible shifts $d$ arise from an equal offset $B(W)=B(V)$, where $W$ starts with E and has $p_W$ odd and $r$ even letters, and $V$ has $p_W-d$ odd and $r+d$ even letters. A first E contributes $3^{p_W}$ to $B(W)$. Putting all even letters first maximizes $B(V)$, since swapping OE to EO adds $2^i$ at that pair's output before later multiplications. Thus

$$3^d\le2^{r+d}-1,\qquad d<r\log_{3/2}2.$$

As $3r\le t$ there, $d$ is bounded for fixed $n$, even across varying allowed suffixes. For those shifts there are only finitely many aligned winning targets. Each endpoint is fixed by $d$, and each smaller source has either a bounded path or a simple one. The equivalence above deliberately allows unbounded shifts. It does not assert that an escape must repeat a fixed leftover factor.

## 5. Checks and sources

~~~sh
python collatz/checks/align.py
~~~

The script uses Python 3.9 or later with assertions enabled and imports [targets.py](../checks/targets.py). It independently enumerates labels forward and reconstructs them backwards on the paths from 1 through 1024 up to the first repeat, including only endpoints inside those paths. Both enumerations give the same 57,259 rows, including 6,609 boundary cases and 5,300 strict wins from the selected starts. It also checks 8,002 successive pairs. Counts include different thresholds on the same path. The example with 55 uses the shortcut clocks 2 and 28 at the two visits, and 3 and 30 at their endpoints.

The signed first-hit method comes from [paper 178, §7](https://rstation.ai/problems/collatz/papers/178). [Paper 230, §7](https://rstation.ai/problems/collatz/papers/230) already uses the increasing shifted ratio and the limiting coefficient to study meetings of crests with matched clocks. [Plasma L15665](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/_index.md) uses the reflected path with padding. Our focus here is the exact correspondence for individual targets and the threshold in (1). These are working deductions without a formal build or claim of priority.
