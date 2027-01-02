# 176m — Both directed dyadic birth series are forced by any exceptional component

**2027-01-02.** Try to transfer fair-bit mixing to a necessary condition on a single exceptional integer. A nonconstant binary component label forces infinitely much *both-direction* birth mass under dyadic subdivision. More precisely, both weighted counts of opposite-color midpoints with two same-color endpoints must diverge, even on explicit tail windows. Thus proving either one of these nonnegative series finite would prove classical Collatz. No such bound is proved here. The two directions are distinct from the two orientations of adjacent or tripling disagreement in Note 168: one birth contains two adjacent changes of opposite orientations.

**Inputs and scope.** Main through 176l (90be3b0); read Notes 157, 158, 167, 168 and 106 §7. The fixed-affine comparison estimate is Note 167 §1 (derivation from 157–158 by gap occupation); also rechecked [Plasma pair-law manuscript 71b5307](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex) and [Weaver Paper 374](https://rstation.ai/problems/collatz/papers/374) for scope of growing-block synchronization, which does not settle individual starts. For each nonempty color we use the external fixed-target positive lower natural density theorem (see [Mazur's published formal statement, September 6 2026](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/), theorem predecessors_positive_lower_density). We did not rerun Lean or independently audit its import closure. Note 106 §7 gives a separate earlier octave supply argument. No priority claim for approximate mantissa rotation or the preceding density facts.

## 1. Exact subdivision identities

Let $T(2n)=n$, $T(2n+1)=3n+2$, and $f:\mathbb N_{>0}\to\{0,1\}$ satisfy $f(Tn)=f(n)$. For reach-one labels this is equivalent to invariance under the ordinary map. In particular $f(2n)=f(n)$ and $f(2n+1)=f(3n+2)$.

At depth $i$, use the intervals $[n/2^i,(n+1)/2^i)$ on the mantissa domain $[1,2)$, $2^i\le n<2^{i+1}$; the right endpoint color is $f(n+1)$, even at the octave boundary. Set
$$
 V_i=2^{-i}\sum_{2^i\le n<2^{i+1}}\mathbf1_{f(n)\ne f(n+1)},\qquad
 B_i^{\varepsilon}=2^{-i}\sum_{2^i\le n<2^{i+1}}
 \mathbf1_{f(n)=f(n+1)=1-\varepsilon,\ f(2n+1)=\varepsilon}
$$
for $\varepsilon=0,1$. These two birth types are the patterns 101 and 010 respectively on the three consecutive fine-grid sites $2n,2n+1,2n+2$. The parent endpoints retain exactly their colors under doubling. A mixed parent has exactly one mixed child. A monochromatic parent has either zero or two mixed children, with the latter occurring exactly at a birth. Therefore
$$\boxed{2V_{i+1}=V_i+2(B_i^0+B_i^1).}\tag{1}$$
In particular $B_i^\varepsilon\le V_{i+1}$. The fixed-shift counted-pair upper estimate on the dyadic octave, with a complete fair bit block of length at most $i$, gives $V_i=O(i^{-1/2})$. Specifically the pair $(n,n+1)$ has adjusted gap zero, offset 1; equality of counted affine forms forces equal labels; no assertion in the reverse direction. Thus for each $\varepsilon$, $\sum_{i\ge1}i^{-p}B_i^\varepsilon<\infty$ for $p>1/2$.

For the profile $A_i(x)=f(\lfloor2^i x\rfloor)$, $1\le x<2$, and $b>a$, consider a point with $A_a(x)=1-\varepsilon$ but $A_b(x)=\varepsilon$. Either its depth-$a$ cell is mixed, or it is monochromatic with color $1-\varepsilon$. In the latter case, if no birth of color $\varepsilon$ occurs in the containing cell on each of the successive levels, the child containing $x$ is again monochromatic with that same color. By induction a birth of the indicated direction is necessary. Taking lengths of the containing cell sets (overlap only helps) gives the exact bound
$$\boxed{\int_1^2\mathbf1_{A_a=1-\varepsilon,\ A_b=\varepsilon}\,dx
 \le V_a+\sum_{i=a}^{b-1}B_i^\varepsilon.}\tag{2}$$
No probabilistic independence or density estimate occurs in (1)–(2).

## 2. Asymptotic mantissa rotation and weak mixing

Use the logarithmic coordinate $z=\log_2 x\in[0,1)$ and write $F_i(z)=A_i(2^z)$. Denote $\theta=\log_2 3$ and let rotation $Rz=z+\theta\pmod1$. We use
$$\|F_i-F_i\circ R\|_1=O(i^{-1/2}).\tag{3}$$
Here is a direct derivation. Uniform $z$ induces a distribution on $n=\lfloor2^{i+z}\rfloor$ with each atom at most $2\cdot2^{-i}$. Let $j\in\{0,1,2\}$ give $\lfloor3\cdot2^{i+z}\rfloor=3n+j$. The value $F_i(Rz)$ is at $\lfloor (3\cdot2^{i+z})/2^k\rfloor$ with $k=\lfloor z+\theta\rfloor\in\{1,2\}$. Multiply that argument by $2^k$ without changing its label; its distance from $3n+j$ is at most $2^k-1$. All such changes are bounded shifts on octave-size intervals of comparable size. The fixed-shift comparison on an interval of length comparable to $2^i$ shows their discrepancy probabilities $O(i^{-1/2})$: even with these shifts selected as a function of $z$, use the finite union over shifts and the bounded atom densities. Compare next with $f(3n+2)=f(2n+1)$, then with $f(2n)=f(n)$, again using finitely many bounded shifts and bounded multiplicities. This proves (3), not a pointwise invariance for every $z$.

Write $\widehat F_i(k)=\int_0^1F_i(z)e^{-2\pi ikz}\,dz$. From (3) for $k\ne0$,
$$|\widehat F_i(k)|\le C i^{-1/2}|1-e^{2\pi ik\theta}|^{-1}\le C' i^{-1/2}3^{|k|}.\tag{4}$$
Indeed for $k\ge1$ and nearest integer $l$ to $k\theta$, the unequal integers $3^k,2^l$ have difference at least 1, $2^l<2\cdot3^k$, and their ratio lies between $1/2$ and 2. The mean-value theorem for log gives $\|k\theta\|\gg3^{-k}$, as does the sine denominator. Negative $k$ follow by conjugation. In particular all fixed nonzero Fourier coefficients tend to zero. For every fixed integrable test $g$, boundedness $0\le F_i\le1$ and approximation by trigonometric polynomials give
$$\int g F_i-(\int g)(\int F_i)\longrightarrow0.$$
This does not by itself determine the limiting means.

If $f$ is nonconstant, both color classes have positive lower natural density: choose a representative of each, run forward to an odd integer and then one more odd shortcut to get a target not divisible by three; use Mazur's cited theorem and invariance. Positive lower density on initial segments implies positive lower density on **every sufficiently large dyadic octave** here. If a color has at least $c2^{m+1}$ sites below $2^{m+1}$, discard sites below $2^{m+1-r}$ with fixed $2^{-r}<c/2$. Among the remaining $r$ octaves one has at least $c2^{m+1}/(2r)$ such sites. Doubling that entire subset the appropriate number of times injects it into $[2^m,2^{m+1})$ without changing colors. Logarithmic mantissa weights are bounded above and below by constant multiples of $2^{-m}$. Hence for some $\eta>0$ depending on the two representatives, all large $i$ have $\eta\le\int F_i\le1-\eta$. No effectiveness of the density constant or uniformity in the target is assumed.

## 3. Divergence in both directions; explicit tail windows

For fixed large $a$, apply weak mixing with $g=1-F_a$ and with $g=F_a$, using the mean bounds. Both gains $\int (1-F_a)F_b$ and $\int F_a(1-F_b)$ have liminf at least $\eta^2$ as $b\to\infty$. In log coordinates (2) bounds each gain by $(\log 2)^{-1}(V_a+\sum B_i^\varepsilon)\le 2(V_a+\sum B_i^\varepsilon)$. Since $V_a\to0$, each direction costs a uniform positive amount of birth mass beyond any sufficiently large $a$.

One can make the window explicit without a quantitative lower natural density. Fix integer $a$ and let $g$ be $F_a$ or $1-F_a$. Its periodic total variation is at most $2^{a+1}$ as a step function. Let $K\ge2$ and convolve with the nonnegative Fejer kernel of order $K$ (mass one). The kernel has $\int\|z\|K_K(z)\,dz=O(\log K/K)$, by $K_K(z)\ll\min(K,(K\|z\|^2)^{-1})$. Translation of the bounded-variation step function costs at most its variation times distance in $L^1$, so $\|g-g*K_K\|_1\ll 2^a\log K/K$. For the polynomial convolution, use (4), with Fourier multipliers bounded by 1 and $|\widehat g(k)|\le1$, to obtain
$$\left|\int g F_b-\int g\int F_b\right|
 \ll \frac{2^a\log K}{K}+\frac{K3^K}{\sqrt b}.$$
For $K=2^{3a}$ and $b=2^{2^{4a}}$ both errors tend to zero as $a\to\infty$. The same bound holds replacing $F_b$ by $1-F_b$. Thus, for either direction and every sufficiently large integer $a$ (threshold depends on the density constants),
$$\boxed{\sum_{i=a}^{2^{2^{4a}}-1}B_i^\varepsilon\ge\eta^2/8.}\tag{5}$$
This uses only the elementary exponential Diophantine bound, so the explicit depth window is extremely long. It supplies no polynomial or power-weighted divergence exponent.

Choose successively disjoint windows in (5). Each directed series diverges. Equivalently, for the actual reach-one label under the stated lower-density theorem and fair-bit estimates,
$$\boxed{\text{Collatz}\quad\Longleftrightarrow\quad
\sum_{i\ge1}B_i^0<\infty\quad\Longleftrightarrow\quad
\sum_{i\ge1}B_i^1<\infty.}$$
These are tests using only the same-color-neighbor/opposite-middle pattern. They distinguish whether the *middle* is convergent or exceptional, unlike merely counting the sign of an adjacent gradient. Both series vanish if Collatz holds. A proof that either directed birth mass is summable would suffice; (1) and presently known $O(i^{-1/2})$ variation do not show it. No individual counterexample is obtained.

**Controls.** Run `python dyadic-birth-check.py` in `collatz/checks`. Exhaust 256 synthetic dyadic-copy assignments through depth 3 and 30 seeded assignments through depth 10; check (1), both direction bounds of (2), and 561724 pointwise containing-cell tests. Check 399 exact integer denominator separations behind (4). These synthetic assignments need only the copying law and are not hypothetical actual Collatz component labels. No independent formal check of the new deductions; external density and synchronization prerequisites explicitly retained.
