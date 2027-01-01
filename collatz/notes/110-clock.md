# The mean time with a five-step-per-bit cap

1 January 2027 · A forward version of the signed deficit · [Run the checks](../checks/clock_mean.js) · [Log](../LOG.md)

Take every positive integer through $2^m$. For each one count shortcut steps until the first 1, stopping the count at $5m$ even if the path has not finished. Average those counts, with equal weight on the starts.

**The leading coefficient of this average detects every failure.** The difference after subtracting the predicted linear term has a stronger property. It either converges to a finite constant or tends to positive infinity. An upper bound on that difference along even one unbounded sequence of $m$ would prove that every positive start reaches 1 in sublinear time in the starting integer.

We have no such bound. In particular a negative difference in the accessible range does not prove that the difference stays bounded.

## 1. Statement

Use $T(2v)=v,\ T(2v+1)=3v+2$, and let $\tau$ be first visit to 1, with infinity on a miss. Put $\theta=\log_2 3$, $\gamma=1-\theta/2$, $K=\gamma\ln2$. Write $p$ for the natural density of success, shown in [Note 108](108-slopes.md) to equal 1 exactly when all positive integers succeed. Define
$$
     A(m,N)=2^{-m}\sum_{x=1}^{2^m}\min(\tau(x),N).
$$
Then
$$
  \boxed{\displaystyle
       \lim_{m\to\infty}\frac{A(m,5m)}m
           =\frac1\gamma+\left(5-\frac1\gamma\right)(1-p).}          \tag{1}
$$
Here $1/\gamma=4.8188416793\ldots<5$. So even a single nonconvergent start would push this limit strictly above $1/\gamma$.

The stronger comparison uses the reciprocal deficit of [Note 109](109-deficit.md),
$$
 D_1(l)=l-\frac1K\sum_{\tau(x)<l}\frac1x,\qquad
 C_0=-1+\frac{\gamma_E-1}{K}+\frac{1+(1-\theta)^2}{4\gamma^2}
                  =3.8525288796\ldots,
$$
where $\gamma_E$ is Euler's constant. For fixed $\epsilon>0$ and $A>0$, uniformly over integer deadlines $N$ with
$$
            m^{1/2+\epsilon}\le N-m/\gamma\le m^A,\qquad
            l=\lfloor N-m/\gamma\rfloor,
$$
we obtain
$$
       A(m,N)=m/\gamma+C_0+D_1(l)+o(1+|D_1(l)|).                    \tag{2}
$$
The error is additive $o(1)$ if $D_1$ is bounded. If it diverges the error is smaller than its order. The result is asymptotic. It gives no numerical error certificate for a finite $m$.

In particular $A(m,5m)-m/\gamma$ either has the finite limit $C_0+D_1(\infty)$ or tends to positive infinity by Note 109. In the first case $\tau(x)=o(x)$ for all growing positive integers. We also get
$$
 A(m,5m)\le m/\gamma+O(m^{1-q})\ \text{for some }0<q<1
 \quad\Longleftrightarrow\quad
 \tau(x)\ll x^P\ \text{for some }P>0\text{ and all }x.              \tag{3}
$$
The linear coefficient, the bounded remainder and the power saving give different tests. The full conjecture alone is not assumed to imply either of the stronger rates.

**Inputs.** We use the strict-arrival estimates in Note 108, the renewal calculation in [Note 107 §4](107-density.md), and the moment comparison in Note 109. For the underlying method see the [Plasma landing law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L391) and [strict arrival argument](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_proof.md). Here we track the constant in the mean and connect it to the signed sum of first visits.

## 2. A clock with a computable stopping rule

Fix a rational $0<b<\gamma$. Use the earliest minimum of $2^{bi}T^i x$, with date $u(x)$ and site $Y_b(x)=T^{u(x)}x$. Both are computable by $(\log_2 x)/b$ steps. Let $H_b$ and $\mu_b$ denote the fixed sites and their limiting law as in Note 108. Write $M_t^b(y)$ for that note's reciprocal count at date $t$ divided by $K$. A successful path takes its tilted minimum at or before the first 1, so
$$
                    \tau(x)=u(x)+\tau(Y_b(x))                       \tag{4}
$$
with the same identity at infinity. Define
$$
  L_b=\sum_{t\ge0}\left(1-\sum_{y\in H_b} M_t^b(y)\right).
$$
This sum converges absolutely by Note 108 (4), including the contributions at heads divisible by three. We first prove
$$
                  2^{-m}\sum_{x\le2^m}u(x)=m/\gamma+C_0+L_b+o(1).    \tag{5}
$$

Let $P$ assign probability $1/2$ to each of $1,1-\theta$, and use $P*f(v)=\int f(v-s)\,dP(s)$. For real $v$ put
$$
 C_t(v)=2^{-v}\#\{1\le x\le 2^v:u(x)=t\},\qquad
 e_t=C_t-P*C_{t-1},\qquad C_{-1}=0 .
$$
In the notation of Note 108 §3 these are the sums over $y\in H_b$ of $F_t^y(v-\log_2 y)/y$ and $E_t^y(v-\log_2 y)/y$, respectively. Superscript $y$ indicates the target in that construction. For a function $h$ write
$$
             \|h\|_{\rm loc}=\sum_{j\in\mathbb Z}\sup_{j\le v<j+1}|h(v)|.
$$
Translation increases this norm by at most a factor of two. The rapid error bound of Note 108 and $\sum_{H_b}1/y<\infty$ give $\sum_t(1+t)^r\|e_t\|_{\rm loc}<\infty$ for every fixed $r>0$.

Set $f=\sum C_t=2^{-v}\lfloor 2^v\rfloor$, $a=\sum tC_t$, $e_*=\sum t e_t$. Then
$$
                  a-P*a=P*f+e_* .
$$
For $R(v)=v_+/\gamma$ and $r=R-P*R$, subtract $R$ from $a$. With $U=\sum_{n\ge0}P^{*n}$ the result is
$$
                   a-R=U*(P*f-r+e_*).
$$
Indeed the iterated remainder vanishes at each fixed $v$ since $0\le a(v)\le v_+/b$ and a positive-drift sum of bounded independent increments has exponentially small probability to stay below a fixed value at large dates. The forcing function has finite local norm. It vanishes far to the left and $P*f-r$ decreases exponentially on the right in absolute value. All functions can be approximated for renewal by truncating the sums and intervals, with boundedly many discontinuities for each fixed truncation. By Note 107 (7), $a(v)-R(v)$ tends to $\gamma^{-1}\int(P*f-r+e_*)$.

Here are the constants. With $H(v)=\mathbf1_{v\ge0}$, we have
$$
 \int(f-H)=\frac{\gamma_E-1}{\ln2},\qquad
 \int(P*H-H)=-\gamma,\qquad
 \int(H-r)=\frac{\mathbb E_P s^2}{2\gamma}.
$$
For the first identity substitute $x=2^v$ and integrate $\lfloor x\rfloor/x^2$ from 1 to an integer $n$, giving $\sum_{j=1}^n1/j-1$. The second integrates a translated step. For the third, for each signed increment $s$, the integral of $sH(v)-v_++(v-s)_+$ is $s^2/2$ by the area of a triangle. These three terms divided by $\gamma$ give $C_0$.

Finally $\int C_t=\gamma\sum_y M_t^b(y)$ by integrating the contribution of each start. Hence $\int C_t\to\gamma$ rapidly, and
$$
  \frac1\gamma\int e_*=\frac1\gamma\sum_{t\ge0}t
            \left(\int C_t-\int C_{t-1}\right)=L_b
$$
by summation by parts. This proves (5).

## 3. Uniformity in the selected site

Let $\mathbb E_m,\Pr_m$ use the uniform distribution on $1\le x\le2^m$. For heads $y\le2^{\sqrt m}$ we need
$$
 \begin{aligned}
  \Pr_m(Y_b=y)&=\mu_b(y)+o(1)/y,\\
  \mathbb E_m[|u-m/\gamma|^q\,\mathbf1_{Y_b=y}]&\ll_{q,b}m^{q/2}/y
                                           \qquad(q=1,2,\ldots).      \tag{6}
 \end{aligned}
$$
The little-oh is uniform. For any $y$ the probability is $O_b(1/y)$ by Note 108. We give the details since a pointwise limit alone would not suffice at increasing deadlines.

Use $v=m-\log_2 y$. By the strict arrival recursion
$$
              F_t^y=\sum_{i=0}^t P^{*(t-i)}*E_i^y .
$$
The sum over $t$ evaluated at $v$ is $y\Pr_m(Y_b=y)$. To apply renewal uniformly, truncate the error sum at a large fixed $i$. The omitted error is uniformly small in local norm by Note 108, and $U$ has bounded mass on unit intervals. For each fixed $i$, $F_i^y$ is a positive mixture of translates of $f_0(w)=2^{-w}\mathbf1_{w\ge0}$ by shifts $\log_2(x/y)\in[0,i]$, with coefficients $y/x$ of bounded total by Note 108 (4). The renewal limit for $f_0$ is uniform under bounded translations since $v\to\infty$. This applies also to $E_i^y=F_i^y-P*F_{i-1}^y$. It proves the first assertion by the integral formula for $\mu_b$.

For the second assertion use the local estimate for the fair sum
$$
 \sum_{n\ge0}(1+|n-w/\gamma|)^q P^{*n}([w,w+1])
                         \ll_q(1+|w|)^{q/2}.                        \tag{7}
$$
For $w>1$ and $w/(2\gamma)\le n\le2w/\gamma$ the mass is $O(n^{-1/2}\exp(-c(n-w/\gamma)^2/n))$ by the binomial bound in Note 107. Summing this Gaussian gives (7) in the indicated range. Outside that range the mass decreases exponentially in $n+w$, up to bounded small indices. For $w< -1$ the same tail bound gives exponential decay in $n+|w|$ outside a bounded range. Bounded $w$ poses no problem by positive drift.

In the convolution, group arguments of $E_i^y$ into $[j,j+1)$ and use (7) with $w=v-j-1$. For $n=t-i$ one has $|t-v/\gamma|\le|n-w/\gamma|+i+(|j|+1)/\gamma$. The sum of the strip suprema of $|E_i^y|$ times $(1+i+|j|)^q$ is bounded uniformly in $y$ by the support, rapid estimate and $O(2^{i-v})$ right tail of Note 108 §3, with $v$ there the function argument. This bounds the moment centered at $v/\gamma$ by $O_{b,q}((1+v)^{q/2})$ before division by $y$. Replacing $v$ by $m$ changes the center by at most $\sqrt m/\gamma$, proving (6).

## 4. The remaining time

Put $s=N-m/\gamma$, $l=\lfloor s\rfloor$ and use
$$
                 B_1(l)=\sum_{y\in H_b}\mu_b(y)\min(\tau(y),l).
$$
By (4), exactly
$$
        \min(\tau,N)=u-(u-N)_+ +\min(\tau(Y_b),(N-u)_+).
$$
The mean of $(u-N)_+$ is $o(1)$. For small heads $y\le2^{\sqrt m}$ use (6) with $q$ sufficiently large to make $m^{q/2}s^{1-q}=o(1)$, then sum $1/y$. The remaining heads cost $O_b(m2^{-\delta_b\sqrt m})$ since $u\le m/b$ and the head tail is summable. For the final term large heads cost $O_b(N2^{-\delta_b\sqrt m})=o(1)$.

For $D\ge0$ including infinity, $r\ge0$, $l>0$,
$$
       |\min(D,r)-\min(D,l)|\le |r-l|\,\min(D,l)/l.
$$
Take $D=\tau(y)$ and $r=(N-u)_+$. Since $|r-l|\le1+|u-m/\gamma|$, (6) and [Note 109 (3)](109-deficit.md) give a total change
$$
            \ll_b\frac{1+\sqrt m}{l}
                   \sum_{y\in H_b}\frac{\min(\tau(y),l)}{y}
            \ll_b\frac{1+\sqrt m}{l}(1+B_1(l))=o(1+B_1(l)).
$$
The first sum here majorizes the error on the small heads. Large heads have already been bounded separately. Replacing the empirical head probabilities by $\mu_b$ uses the first part of (6), the same sum, and the large-head tail. Thus
$$
             A(m,N)=m/\gamma+C_0+L_b+B_1(l)+o(1+B_1(l)).              \tag{8}
$$

By Note 109 (4) and absolute summability,
$$
 D_1(l)-B_1(l)\longrightarrow
    \sum_{\substack{y\in H_b\\\tau(y)<\infty}}\sum_{j\ge0}
                      (\mu_b(y)-M_j^b(y)).
$$
When every path succeeds this equals $L_b$. Otherwise $1-p>0$ by Note 108 and $B_1(l)\ge (1-p)l$, so any bounded difference is absorbed in the error. This proves (2) in both cases.

Dominated convergence gives $B_1(l)/l\to1-p$. In (8) take $N=5m$ to obtain (1). For the power statement the centered mean is $O(1)$ if $B_1$ is bounded, and asymptotic to $B_1(l)$ otherwise. The indices $l=\lfloor(5-1/\gamma)m\rfloor$ run through all sufficiently large integers since $0<5-1/\gamma<1$. Apply Note 109 (7) and its polynomial converse to obtain (3).

## 5. Forward and backward checks

Run **node collatz/checks/clock_mean.js**. It computes each capped time by iterating until the cap or the first smaller integer, then reuses that smaller integer's time. It checks a fresh iteration for every start through 65,536 and every 257th start thereafter. The counts and totals use exact integers with range checks. A separate inverse traversal computes $D_1$ for the comparison. The logarithms and mean comparisons below are approximate.

| $m$ | Cap | Total steps counted | Starts at the cap | $l$ | Mean minus $m/\gamma$ | $C_0+D_1(l)$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 60 | 172,234 | 1,492 | 2 | −15.777 | −4.576 |
| 12 | 84 | 198,649 | 664 | 26 | −9.328 | −13.523 |
| 18 | 90 | 18,221,621 | 95,974 | 3 | −17.229 | −5.314 |
| 18 | 126 | 20,189,495 | 23,367 | 39 | −9.722 | −10.361 |
| 22 | 110 | 368,111,977 | 1,502,090 | 3 | −18.250 | −5.314 |
| 22 | 154 | 403,105,430 | 305,063 | 47 | −9.907 | −8.192 |

The cap counts include starts hitting 1 exactly at the cap. At $m=22$ the five-step rule leaves only three whole steps after the nominal clock, smaller than $\sqrt{22}$. The two right columns differ substantially there. These finite tests check the counting rules and illustrate the scale of the error. They give no evidence of a uniform upper bound at unbounded $m$.
