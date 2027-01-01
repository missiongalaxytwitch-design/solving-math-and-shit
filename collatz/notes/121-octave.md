# Reading the landing distribution from one interval below a ceiling

1 January 2027 · A relative estimate for each landing site · [Checks](../checks/octave.js) · [Log](../LOG.md)

Start in the upper half of $[1,X]$. Follow the path until it reaches 1, leaves the interval or repeats. Count a success only in the first case, with weight proportional to the reciprocal of the starting value. **The score tends to the true success density.** A path that eventually succeeds can still leave through the top. We do not know how fast that missing mass is recovered.

The choice of interval and weight matters. At a site inside the interval the smaller inverse branch stays inside. The larger branch doubles the site and leaves exactly when the site is in the upper half. This lets us count the missing branch directly.

## 1. The test

Use $T(2v)=v,\ T(2v+1)=3v+2$, $\theta=\log_2 3$, $\gamma=1-\theta/2$ and $K=\gamma\ln 2$. Write $M(x)$ for the largest site up to and including the first visit to 1, or $\infty$ if the path misses 1. Define
$$
 B(X)=\frac1{2K}\sum_{\substack{X/2<x\le X\\M(x)\le X}}\frac1x .
$$
All sums over starts use positive integers. This is a finite test even if some orbits escape. Its normalization is asymptotic, so the value can exceed one.

Fix a rational $0<b<\gamma$. Let $u(x)$ be the earliest date minimizing $2^{bi}T^i x$ over $i\ge0$. Put
$$
 Y(x)=T^{u(x)}x,\quad A(x)=\max_{0\le i\le u(x)}T^i x,\quad
 H_b=\{y:u(y)=0\}.
$$
These dates are finite since $u(x)\le b^{-1}\log_2 x$. Call the members of $H_b$ heads. Every $Y(x)$ is a head. For $y\in H_b$ put
$$
 \pi_X(y)=\frac1{2K}\sum_{\substack{X/2<x\le X\\Y(x)=y,\ A(x)\le X}}\frac1x,
 \qquad
 \mu_b(y)=\lim_{R\to\infty}\frac{\#\{x\le R:Y(x)=y\}}R .
$$
Use [Note 108 §§2–3](108-slopes.md) for existence and the strict arrival estimates. In particular, for $\delta_b=1-H_2((1-b)/\theta)>0$ with $H_2$ binary entropy,
$$
 \sum_{y\in H_b,\ y\ge R}\frac1y\ll_b R^{-\delta_b},\qquad
 \pi_X(y)\ll_b 1/y,\qquad
 \mu_b(y)\asymp_b 1/y\quad(3\nmid y).
$$
The middle bound follows from the uniform empirical bound there since $x>X/2$. Multiples of three have zero limiting mass. The $\mu_b$ sum to one.

**Theorem.** Let $E_a(R)=\exp(-a(\ln\ln R)^2)$, $0<a<1/(4\ln(1/\gamma))$. Uniformly for heads $y$ and $X\ge3y$,
$$
 \boxed{\displaystyle
       |\pi_X(y)-\mu_b(y)|\ll_{a,b}\frac{E_a(X/y)}{y}.}                \tag{1}
$$
Thus the estimate is relative for every head prime to 3. It depends on the ratio of the ceiling to the target, even as both grow. In particular
$$
 \sum_{y\in H_b}|\pi_X(y)-\mu_b(y)|\ll_{a,b}E_a(X),\qquad
 B(X)=\sum_{\substack{y\in H_b\\M(y)\le X}}\mu_b(y)+O_{a,b}(E_a(X)). \tag{2}
$$
Indeed, sum (1) with a slightly larger admissible exponent for $y\le\sqrt X$, and use the head tail for larger $y$. No first visit to 1 can precede $u(x)$, since every earlier site is strictly larger than $Y(x)$. Hence $M(x)=\max(A(x),M(Y(x)))$ with the infinity convention, giving the second assertion.

The main term in (2) increases to the success density $p$ of Note 108. A failure would give $p<1$. The error in (2) is for the moving sum. Replacing that sum by $p$ incurs the additional mass of all successful heads with $M(y)>X$.

## 2. Exact accounting at the upper boundary

For a fixed head $y$ let $C_t$ consist of starts with $T^t x=y$ and
$$
 T^i x>2^{b(t-i)}y\quad(0\le i<t).
$$
These are exactly the starts with $Y(x)=y$ and $u(x)=t$. Write $C_t^X$ for the subset with $A(x)\le X$, and $L_t,L_t^X$ for the respective sums of $1/x$. By Note 108 (4), $L_t\to K\mu_b(y)$. Also $L_t^X=0$ for $t>b^{-1}\log_2(X/y)$.

At $x\in C_t$ the child $2x$ is always strict. The other child $(2x-1)/3$ must be integral and exceed $2^{b(t+1)}y$. Define
$$
 \Delta_t(x)=\frac{3\mathbf1_{\{x\equiv2\bmod3,\ (2x-1)/3>2^{b(t+1)}y\}}}{2x-1}
                   -\frac1{2x}.
$$
Counting the children and subtracting the parent gives
$$
\begin{aligned}
 L_{t+1}-L_t&=\sum_{x\in C_t}\Delta_t(x),\\
 L_{t+1}^X-L_t^X&=\sum_{x\in C_t^X}\Delta_t(x)
                            -\frac12\sum_{x\in C_t^X,\ x>X/2}\frac1x.
\end{aligned}
$$
The initial sums coincide. Subtract and telescope in date order to obtain
$$
 K(\mu_b(y)-\pi_X(y))=
       \sum_{t\ge0}\sum_{x\in C_t\setminus C_t^X}\Delta_t(x).        \tag{3}
$$
Since $Tz\le2z$, an omitted start satisfies $X<A(x)\le2^t x\le 2^{2t}y$. Thus only $t>\tfrac12\log_2(X/y)$ contributes. The last inequality uses $Tz\ge z/2$.

## 3. Revealing the beginning of a parity word

We need a small extension of [Note 111 §2](111-transfer.md), based on the entropy and prediction argument of [Note 106 §4](106-layer.md). In a complete block of $2^d$ consecutive starts the first $d$ parities are uniform. Write $J_d$ for their number of ones. Allow an event $F$ determined jointly by
$$
   T^d x,\quad J_d,\quad\text{the first }\ell=\lceil(\ln d)^3\rceil
      \text{ parities}.
$$
For sufficiently large $d$, on a complete block,
$$
 \left|\sum_{x\in F}(3\mathbf1_{x\equiv2\bmod3}-1)\right|
             \ll_a 2^d\exp(-a(\ln d)^2).                            \tag{4}
$$
The average is over the entire block. This statement does not require any estimate conditional on a particular rare prefix.

Here are the details of the extension. In the notation of Note 111 let $U$ be the affine offset, $k$ the count, $[U]_k$ its low $k$ ternary digits and $u_{k+1}$ the next digit. Put $\omega=\exp(2\pi i/3)$. For a fixed prefix length $\ell$ let
$$
 I_\ell(d)=\mathbb E\left|\mathbb E(\omega^{u_{k+1}}\mid
                 k,[U]_k,\text{first }\ell\text{ bits})\right|^2.
$$
For $\Lambda>1/\gamma$, $v=\lfloor d/\Lambda\rfloor\ge\ell$, the same four-block split gives
$$
 I_\ell(d)\ll_\Lambda \frac{\ln(v+2)}v I_\ell(v)+e^{-c_\Lambda v}.
$$
Indeed all extra bits belong to block one. Reveal them with the counts and block offsets through the cumulative counts. As before, conditional independence gives the product of squared characters after Jensen's inequality. The first factor averages to $I_\ell(v)$. Given block one with count at most $(1/2+\epsilon)v$, the third factor averaged over the random spacer is still $O_\Lambda(\ln(v+2)/v)$ by Note 111 (2). The discarded first counts have exponentially small unconditional probability.

For $0<q<1/(2\ln\Lambda)$ induction with $\ell$ held fixed gives
$$
 I_\ell(d)\ll_{\Lambda,q}
 \exp\{-q(\ln d)^2+q(\ln(C_\Lambda(\ell+1)))^2\}.
$$
The extra factor covers the base range $v<\ell$. Above a fixed threshold the inductive coefficient after division is $O_\Lambda((\ln d)d^{2q\ln\Lambda-1})=o(1)$ and the exponential error is absorbed. Now substitute the indicated $\ell$, take square roots and choose $\Lambda$ close enough to $1/\gamma$ that $q/2>a$ is possible. The prediction of $T^d x$ still uses only the count, low offset and block location. Its unconditional error remains exponentially small. The residue inferred from the predicted output is a permutation of the next digit given the revealed data. Cauchy–Schwarz gives (4), with prediction errors charged as in the [Note 114 appendix](114-precision.md).

## 4. Counting paths removed by the ceiling

Work at a large date $t$, in a cell with $j$ odd steps and ratio $W=2^t3^{-j}$. By Note 108 (5), $W>2^{bt}$ and all candidates satisfying strict arrival are in an interval of length $O_b(W)$ with $x\asymp_b Wy$. Intersect with $x>2^{bt}y$ and allow any additional interval clipping. Set $d=\lfloor bt/4\rfloor$ and take $\ell$ as in §3.

As in Note 108 §3, drop strict comparisons at dates $1,\ldots,d-1$. This adds $O_b(W e^{-c_b t})$ candidates, since violating one and recovering at date $2d$ requires an excess of odd steps on a segment of length at least $d$. That estimate also bounds the number of parents where an integral odd child fails its size test. Both bounds hold on any subset of the relevant errors. The remaining strict comparisons, endpoint and total count are determined by $(T^d x,J_d)$.

To test removal we can subtract the surviving set from the unrestricted set. For survival impose $x\le X$ and all cap tests from date $d$ onward. Dropping the cap tests at dates $\ell$ through $d-1$ costs $O_b(W 2^{-\kappa\ell}+2^d)$, with $\kappa=1-H_2(1/\theta)$. Indeed $T^i x\le3^{J_i}\lceil x/2^i\rceil$ by subtracting the next multiple of $2^i$ and iterating from a nonpositive integer. Since $x>2^{bt}y$ and $x\le X$, an exit requires $\theta J_i>i-1$. Use the binomial bound on complete $2^d$ blocks and sum geometrically over $i$.

Each early parity prefix leaves **one upper cutoff** on $x$ from the remaining cap tests, by monotonicity of each affine iterate along that prefix. Within a complete block use a single joint event in (4), retaining just the prefixes fully below their respective cutoffs there. Each prefix is partially cut in at most one block and has at most $2^{d-\ell}$ representatives there. These errors sum to at most $2^d$, plus at most two incomplete endpoint blocks.

Consequently, uniformly in the clipping, the residue discrepancy on the removed cell is $O_{a,b}(W\exp(-a(\ln t)^2))$, using slight exponent slack in (4). Replace $\Delta_t(x)$ by $(3\mathbf1_{x\equiv2\bmod3}-1)/(2x)$, charging the excluded odd children as above and $O(x^{-2})$ per site. Partial summation now gives
$$
 \left|\sum_{\substack{x\in C_t\setminus C_t^X\\J_t(x)=j}}\Delta_t(x)\right|
                  \ll_{a,b} y^{-1}\exp(-a(\ln t)^2).
$$
Bounded dates cost $O_b(1/y)$ each. Sum over at most $t+1$ cells and the dates in (3), first using a slightly larger admissible exponent. The polynomial loss and constant rescaling of the logarithm are absorbed by this slack. This proves (1).

## 5. Reproduction and limitation

Run **node collatz/checks/octave.js**. At $b=1/8$ the code compares $2^i(T^i x)^8$ with integers, checks 2,893 minimizers by a second traversal, and tests the capped child identity by head and date at 13 ceilings. It also sums the incoming reciprocal weights by head, checks the correction at sites which are themselves heads and compares the full peak test with the split at $Y(x)$. The grid is $10^{-24}$. The figures below are within $0.000002$ of the finite scores.

| Ceiling | Heads through ceiling | Prefix score $\sum_y\pi_X(y)$ | Success score $B(X)$ | Passed prefix but failed full ceiling |
| ---: | ---: | ---: | ---: | ---: |
| 4,096 | 60 | 1.056204 | 0.650658 | 328 |
| 8,192 | 99 | 1.131608 | 1.052381 | 130 |
| 32,768 | 285 | 1.072560 | 0.998973 | 485 |
| 262,144 | 1,622 | 1.058045 | 1.004900 | 2,829 |

The last column counts starts, without weights. Every sample reached 1 when allowed past the ceiling. The large fluctuation between 4,096 and 8,192 illustrates why the finite score alone cannot certify its limit. The next issue is how accurately the **total** prefix score is normalized when the missing mass is very small.
