# A bounded subsequence of signed deficits would force a polynomial time bound

1 January 2027 · Moment and rate comparisons · [Reproducible integer bounds](../checks/deficit.js) · [Log](../LOG.md)

The reciprocal total of starts first reaching 1 on a given date can overshoot its predicted value. Could the overshoots cancel a persistent shortage? We prove a bound on this cancellation, for every fixed positive power used to weight the dates. The result gives a concrete sufficient condition for Collatz. It also shows why that condition is demanding.

**Open step.** No bounded subsequence of the kind required here has been proved to exist. Early numerical values of either sign are inconclusive.

## 1. The finite statistic

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$, first date $\tau(x)$ at 1, $\theta=\log_2 3$, $\gamma=1-\theta/2$, and $K=\gamma\ln 2$. Put $\tau=\infty$ on failure. For any fixed $\alpha>0$ set
$$
 Q_n=\frac1K\sum_{\tau(x)=n}\frac1x,\qquad
 a_n=(n+1)^\alpha-n^\alpha,\qquad
 D_\alpha(N)=\sum_{n=0}^{N-1}a_n(1-Q_n).
$$
Here $Q_n$ uses a shortcut **date**, unlike the odd-depth quantities in Note 106. It is finite since each start in the sum is at most $2^n$. Date zero contributes $1-1/K$, a negative number.

**Main conclusion.** For each $\alpha>0$, either $D_\alpha(N)$ tends to positive infinity or the series converges absolutely. An upper bound along even one unbounded sequence of $N$ forces the latter case and implies
$$
          \tau(x)<\infty\quad\text{for all }x,\qquad
          \tau(x)=o(x^{1/\alpha})\quad (x\to\infty).                 \tag{1}
$$
Existence of **some** such $\alpha$ is equivalent to a polynomial upper bound on $\tau(x)$ for every positive integer. We do not claim (1) suffices at the same exponent.

**Background.** [Plasma L16020 §7](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_proof.md) compares odd-count layers with delays at tilted minima, with absolutely summable errors. We use the shortcut-date identity of [Note 108](108-slopes.md) and bound the errors with growing weights, including the contribution of labels divisible by three. The argument also gives a logarithmic adjustment for the slope distribution of that note.

## 2. Compensation for the signed errors

Fix a rational $0<b<\gamma$. Let $Y_b(x)$ be the earliest minimizing site of $2^{bi}T^i x$, $H_b$ its fixed sites, $\mu_b$ its limiting law, and $M_j^b(y)$ the normalized reciprocal sum on strict arrivals to $y$ at date $j$, all as in [Note 108 §§2–3](108-slopes.md). Include multiples of three in $H_b$. Put
$$
 R_b(t)=\sum_{y\in H_b,\ \tau(y)>t}\mu_b(y),\qquad
 B_r(N)=\sum_{y\in H_b}\mu_b(y)\min(\tau(y),N)^r \quad(r>0).
$$
Failures are included. Set $B_0(N)=1$. We claim
$$
 \boxed{\quad
 |D_\alpha(N)-B_\alpha(N)|
 \le\sum_{n<N}a_n\,|1-Q_n-R_b(n)|
 \ll_{\alpha,b} 1+B_{\max(\alpha-1,0)}(N).
 \quad}                                                               \tag{2}
$$
The left inequality follows by telescoping since $\sum_{n<N}a_n R_b(n)=B_\alpha(N)$.

For the right inequality we first show that for any fixed $r\ge0$,
$$
 \sum_{y\in H_b}\frac{(1+\min(\tau(y),N))^r}{y}
                  \ll_{r,b} 1+B_r(N).                                \tag{3}
$$
The issue is that a nonunit has zero $\mu_b$ mass. Fix a rational $b<d<\gamma$. Every $y\in H_b$ is odd, so $u=Y_d(Ty)$ is a unit. If it is reached after $j$ steps from $Ty$, then
$$
             2^{dj}u\le Ty\le 2y,\qquad
             2^{b(j+1)}u\ge y .
$$
Consequently $j\le(1+b)/(d-b)$. At each such distance the binary reverse tree gives bounded multiplicity. Also $1/y\le2/u\ll_d\mu_d(u)$, and $\tau(y)\le1+j+\tau(u)$, including at $y=1$. Thus the left side of (3) is bounded by a constant times the corresponding truncated moment of $1+\min(\tau,N)$ with law $\mu_d$.

Finally $Y_b(Y_d(x))=Y_b(x)$ by Note 108 (3), so $Y_b$ sends $\mu_d$ to $\mu_b$. The time from $u$ to $Y_b(u)$ is at most $(\log_2 u)/b$. The law $\mu_d$ has finite moments of every order in $\log_2 u$ by its power tail. Applying $(v+w)^r\ll_r v^r+w^r$ for $r>0$ proves (3). At $r=0$ use the summable head bound directly.

The exact first-visit decomposition of Note 108 gives
$$
   1-Q_n-R_b(n)=
    \sum_{\substack{y\in H_b\\\tau(y)\le n}}
        \big(\mu_b(y)-M_{n-\tau(y)}^b(y)\big).                         \tag{4}
$$
Each summand is $O_{b,L}((1+n-\tau(y))^{-L}/y)$ for every fixed $L>0$. Write $r=\max(\alpha-1,0)$. At $n=\tau(y)+j$ we have
$$
       a_n\ll_\alpha(1+\tau(y))^r(1+j)^r .
$$
Sum first over $j$ with $L>r+1$, then apply (3) to the heads with $\tau(y)<N$. This proves (2).

If $B_\alpha(N)$ grows without bound, the error in (2) is of smaller order. Indeed for $\alpha>1$, Jensen gives $B_{\alpha-1}(N)\le B_\alpha(N)^{1-1/\alpha}$, and for $\alpha\le1$ the error is bounded. Therefore $D_\alpha(N)\sim B_\alpha(N)$ in the divergent case. If the moment stays bounded, (2) gives $\sum a_n|1-Q_n|<\infty$. This proves the dichotomy, including the assertion about a subsequence.

## 3. Individual starts

A bounded $B_\alpha$ means the full $\alpha$ moment under $\mu_b$ is finite, by monotone convergence. By (3) and the upper bound on $\mu_b$ this is equivalent to
$$
                        \sum_{y\in H_b}\frac{\tau(y)^\alpha}{y}<\infty . \tag{5}
$$
For any $x$, strip initial twos, take one odd shortcut and then take $Y_b$. This reaches a unit head $y\le2x$ after at most $C_b\log_2(2x)$ steps. Hence
$$
                  \tau(x)\le C_b\log_2(2x)+\tau(y).                   \tag{6}
$$
This also holds if 1 was visited earlier. Equation (5) excludes any failure and gives $\tau(y)^\alpha=o(y)$ along growing heads. For bounded $y$ the times are bounded. Equation (6) proves (1).

Conversely, if $\tau(x)\ll x^P$ for all starts and some $P>0$, (5) holds for every $\alpha$ with $\alpha P<\kappa=1-H_2(1/\theta)$. Indeed take $b$ small enough that $\delta_b=1-H_2((1-b)/\theta)>\alpha P$ and sum the head tail of Note 108 by octaves. The statistic $D_\alpha$ itself is independent of $b$.

A weaker growth requirement also suffices. For $0<q<\alpha$,
$$
           D_\alpha(N)\le O(N^{\alpha-q})\quad\Longleftrightarrow\quad
                            R_b(t)=O(t^{-q}).                         \tag{7}
$$
Here the left side means only an upper bound by a constant times the power for **all** large $N$. By (2) this is equivalent to the same bound on $B_\alpha$. Use $N^\alpha R_b(N)\le B_\alpha(N)$ in one direction and the telescoping identity in the other. The tail bound forces $\tau(x)\ll x^{1/q}$ by (6), since a unit head with $\tau(y)>t$ contributes at least a constant times $1/y$ to $R_b(t)$. Taking $\alpha=1$ shows that **some** power saving in the ordinary partial sums is equivalent to **some** polynomial bound on all times.

## 4. Exactly which part of the slope distribution matters?

Write $W(c)=\nu([0,c])$ for $0<c<b$ in [Note 108](108-slopes.md), including any mass at zero. Put $L(c)=\log_2(1/c)/c$, with $L(0)=\infty$ and $L(*)=0$. We have
$$
 \begin{aligned}
      R_b(t)=O(t^{-q})
           &\iff W(c)=O(L(c)^{-q}) \quad(q>0),\\
      \sup_N B_\alpha(N)<\infty
           &\iff \int L(s)^\alpha\,d\nu(s)<\infty.                   \tag{8}
 \end{aligned}
$$
The logarithm is important in these comparisons.

For the forward implications we already have a polynomial bound $\tau(v)\le C v^P$ on every start. If a successful head $y$ has a small slope $s$, let $v>1$ attain it. Then
$$
              \tau(y)\ge\tau(v)=\log_2(v)/s,\qquad C v^P\ge1/s.
$$
So $\tau(y)\gg_P L(s)$ for sufficiently small $s$. The remaining part of $L$ is bounded. Since $\nu$ is the image of $\mu_b$ under the label, both implications follow.

Conversely, for any $c\in(0,b)$,
$$
                     R_b(t)\le W(c)+O_b(2^{-\delta_b ct}).           \tag{9}
$$
A head with $\tau(y)>t$ and $y\le2^{ct}$ has slope at most $c$ by the initial-site test or by failure. The larger heads have the indicated tail. Take $c=A\log_2(t)/t$ with a sufficiently large fixed $A$. Then $L(c)\asymp_A t$. This proves the reverse power implication. For the reverse moment implication, use $W(c)\le\nu\{L\ge c_A t\}$ for some $c_A>0$ at this choice of $c$, multiply (9) by $\alpha t^{\alpha-1}$ and integrate over large $t$, taking $\delta_b A>\alpha$. The integral of the tail gives the moment.

Thus a positive power bound on $W$ forces a polynomial time bound. Merely proving $W(c)\to0$ would already prove Collatz, without giving a polynomial rate.

## 5. Integer checks

Run **node collatz/checks/deficit.js**. The reverse tree omits the step back from 2 to 1, ensuring first visits. Independent forward enumeration checks every layer through date 18. The script encloses each reciprocal at spacing $10^{-30}$ and bounds $K$ by the first 24 terms of
$$
                 K=\operatorname{arctanh}(1/7)
                  =\sum_{j\ge0}\frac{7^{-(2j+1)}}{2j+1}
$$
with a geometric tail. Displayed decimals are rounded toward negative infinity, and both endpoints of every interval give the same printed value.

| $N$ | Starts with $\tau=N-1$ | $1-Q_{N-1}$ | $D_1(N)$ | $D_2(N)$ | $D_3(N)$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 5 | −0.507765 | −13.543731 | −68.020271 | −491.647521 |
| 16 | 50 | −0.152315 | −17.688267 | −174.698747 | −2564.605936 |
| 24 | 505 | −0.043897 | −17.747839 | −175.429717 | −2545.598710 |
| 32 | 5,014 | 0.151867 | −15.995379 | −77.345894 | 1594.833691 |
| 40 | 50,067 | 0.289201 | −13.924571 | 72.497888 | 9759.914527 |
| 48 | 500,106 | 0.282191 | −11.762075 | 262.332188 | 22293.483358 |

These changing signs illustrate the danger of extrapolating a short prefix. Equation (2) controls the asymptotic size of the compensation. It does not determine which half of the dichotomy occurs. One open target is an upper bound on $D_1(N)$ along infinitely many $N$. By (1) this would even imply sublinear time to 1 in the size of the starting integer.
