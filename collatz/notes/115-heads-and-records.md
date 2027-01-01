# Comparing the delay in two ways of counting

1 January 2027 · Local bounds on the missing mass · [Checks](../checks/heads-and-records.js) · [Log](../LOG.md)

The first-hit sums in [Note 113](113-records.md) use records of a multiplier. The head distribution in [Note 108](108-slopes.md) uses actual heights. How far apart can their clocks be? We give an exact way to divide up the weight of each head. The amount assigned to a date far before that head decreases exponentially with the separation, uniformly relative to the head's own mass.

This controls a possible distortion in measuring long waits. **The waits themselves are still uncontrolled.** Failure to reach 1 is kept separate throughout.

## 1. Setup and conclusion

Write $T(2v)=v$, $T(2v+1)=3v+2$, $\tau$ for the first date at 1, $p$ for the density of success, $\theta=\log_2 3$, $\gamma=1-\theta/2$ and $K=\gamma\ln2$. Choose rational $0<b<a<\gamma$. Use
$$
 A_i=2^i3^{-J_i},\quad P_i(y)=A_i(y)T^i y/y,\quad
 D_i=\log_2 A_i-ai,\quad s(y)=\min\{i>0:D_i(y)>0\},
$$
where $J_i$ counts odd departures, and $s=\infty$ is allowed. Let $V_t(y)$ be the sum of $1/A_t(x)$ over $T^t x=y$ where $D_t(x)$ exceeds all earlier scores. Write $r(y)=\lim_t V_t(y)$. On success $s$ is finite. Set $C(y)=1-1/P_{s(y)}(y)$ there. Recall the increasing sum
$$
                  F_N=\frac1K\sum_{\tau(y)\le N}\frac{r(y)}y C(y)
                  \ \longrightarrow\ p .
$$

The earliest minimum of $2^{bi}T^i x$ chooses a site $Y_b(x)$ called a head. Let $H_b$ be the set of heads and $\mu_b$ their limiting law from Note 108. Write
$$
 m_b(d)=\sum_{\substack{u\in H_b\\\tau(u)=d}}\mu_b(u),\qquad
 R_b^+(N)=\sum_{N<d<\infty}m_b(d),\qquad
 \delta_a=1-H_2((1-a)/\theta).
$$
Here $H_2$ is binary entropy. All sums over $d$ below concern finite dates. For all sufficiently large $N$ we obtain
$$
\begin{aligned}
 (1-2^{-(a-b)N})R_b^+(N)
   &\le p-F_N\\
   &\le R_b^+(N)+O_{a,b}\left(
            \sum_{d=0}^N 2^{-b\delta_a(N-d)}m_b(d)\right).               \tag{1}
\end{aligned}
$$
In particular, for any $0\le l\le N$, the upper bound can be replaced by $R_b^+(N-l)+O_{a,b}(2^{-b\delta_a l})$. We will prove this last form directly to retain the leading coefficient 1. For $a=1/16$ replacing $F_N$ by the computable lower bound $p_N^-$ of [Note 114](114-precision.md) leaves the lower bound intact and adds an error $O_L((1+N)^{-L})$ for any $L>0$ on the upper side.

## 2. An exact split at each head

Set $c_v=1/(3(2^v-1))$ for a positive tilt $v$, and choose a constant
$$
                 H>c_a/(1-2^{b-a}).
$$
For $u\in H_b$ take the least integer $M\ge0$ with $2^{bM}u\ge H$. Define the strict arrivals
$$
 E_h(u)=\{y:T^h y=u,\ T^{h-j}y>2^{bj}u\ \ (1\le j\le h)\}.
$$
These are exactly the starts whose selected minimum is at $u$ at date $h$. For $h\ge M$ put
$$
 L_M(y,h)=
 \begin{cases}
  1-1/P_{s(y)}(y),&s(y)\le h-M,\\
  1,&s(y)>h-M .
 \end{cases}
$$
This uses only the first $h-M$ steps, even in case of failure. For $t\ge M$,
$$
 \boxed{\displaystyle
 \sum_{x\in E_t(u)}\frac1x
  =\sum_{h=M}^{t}\sum_{y\in E_h(u)}
                  \frac{V_{t-h}(y)}{y}L_M(y,h).}                      \tag{2}
$$

For one $x$ on the left, list all strict records of $D$ through date $t-M$, including date zero. At a record date $i$ give it the drop from $1/P_i(x)$ to the reciprocal product at the next listed record. At the last record give it all of $1/P_i(x)$. The sum is 1. Divide by $x$. With $h=t-i$ and $y=T^i x$ the contribution is exactly $L_M(y,h)/(A_i(x)y)$.

Conversely take $y\in E_h(u)$ and any strict record prefix of length $t-h$ ending at $y$. Since $h\ge M$, we have $y\ge H$. By [Note 106 (6)](106-layer.md), each site $j>0$ steps before this record in the prefix has size at least
$$
              2^{aj}(y-c_a)>2^{bj}y\ge2^{b(j+h)}u .
$$
So the joined path belongs to $E_t(u)$. This proves (2) without assuming that a record arriving at a small site automatically passes the height test. The offset $M$ avoids that issue.

## 3. Uniform tail of the split

For $h\ge M$ we claim
$$
       \sum_{y\in E_h(u)}\frac{L_M(y,h)}{y}
              \ll_{a,b} \frac{2^{-b\delta_a h}}u .                    \tag{3}
$$
Fix the ratio $W=A_h(y)$ in this sum. For $h>0$ it exceeds $2^{bh}$ and is at most $2^h$. By [Note 108 (5)](108-slopes.md), each $y$ is comparable to $Wu$ with constants depending only on $b$, and lies in an interval of length at most $c_b W$. Put
$$
               k=\max(0,\lfloor\log_2 W\rfloor-M)\le h-M .
$$
If $s(y)\le k$, then $L_M(y,h)\le c_a2^{ak}/y$ by Note 113 §2. These $O_b(W)$ candidates contribute at most $O_{a,b}(W^{a-1}/u^2)$. For the others $D_k(y)\le0$ so the first $k$ parity bits have at least $(1-a)k/\theta$ ones. In each block of $2^k$ starts this leaves at most $2^{(1-\delta_a)k}$ possibilities. Since $M$ is bounded in terms of the tilts, $2^k$ is comparable to $W$. Thus these candidates cost $O_{a,b}(W^{-\delta_a}/u)$. The first bound is also this small since $\delta_a<1-a$. Sum over $W$, whose distinct values are spaced by factors of at least 3. The case $h=0$ is immediate.

Uniform boundedness of $V$ and (3) now justify taking $t\to\infty$ in (2). By Note 108 (4),
$$
       \boxed{\displaystyle
       \mu_b(u)=\sum_{h\ge M}\sum_{y\in E_h(u)}
                   \frac{r(y)}{Ky}L_M(y,h).}                          \tag{4}
$$
For a unit $u$ the total at each $h$ is $O_{a,b}(2^{-b\delta_a h}\mu_b(u))$ since $\mu_b(u)\asymp_b1/u$. If $3\mid u$ only doublings can lead backward from it, so all terms are zero.

## 4. Where the clocks can disagree

If $u$ is successful, every $y\in E_h(u)$ has $\tau(y)=h+\tau(u)$ because earlier sites are strictly above $u$. Conversely every successful $y$ occurs in exactly one such group. Write $d=\tau(u)$.

First take $N$ sufficiently large that $N\ge d+M$ for every successful $u<H$. This requires only finitely many inequalities but gives no effective cutoff without information on these sites. If $d+h>N$, then $h\ge M$ for every head. We can therefore compare the contributions to $p-F_N$ directly to (4) using $C(y)\le L_M(y,h)$. Heads with $d>N$ cost at most $R_b^+(N)$. For $d\le N$, sum (3) over $h>N-d$ to get the upper bound in (1). Alternatively charge all $d>N-l$ by their full mass and use (3) only for $d\le N-l$. This proves the shifted bound.

For the lower bound we first prove that **every sufficiently large successful head** satisfies $s(u)>d$. If instead $s=s(u)\le d$, the departures up to $s$ are distinct, so [Note 114 §3](114-precision.md) gives
$$
         2^{(a-b)s}<P_s(u)\le2^{48}.
$$
The left inequality uses $D_s(u)>0$ and $T^s u\ge2^{-bs}u$. Thus $s<48/(a-b)$. For all these bounded dates the product tends uniformly to 1 as $u$ grows, since $T^j u\ge2^{-bj}u$ at every date $j$. This contradicts $P_s(u)>2^{a-b}$.

Increase $N$ if necessary so that $d>N$ forces $M=0$ and $s(u)>d$. The exceptional heads form a finite set and only their finite delays matter. For such a long wait take any $y\in E_h(u)$. If $s(y)\le h$ then $C(y)=L_0(y,h)$. Otherwise $D_h(y)\le0$, and additivity gives $D_{s(y)-h}(u)>0$. Hence $j=s(y)-h\ge s(u)>d$ and
$$
             P_{s(y)}(y)=P_h(y)P_j(u)> 2^{(a-b)j}.
$$
So $C(y)\ge(1-2^{-(a-b)N})L_0(y,h)$ in both cases. All these terms have $\tau(y)>N$. Sum (4) to obtain the lower bound.

**Consequence.** For any $q>0$, $p-p_N^-=O(N^{-q})$ if and only if $R_b^+(N)=O(N^{-q})$ at $a=1/16$. Use $l=\lfloor N/2\rfloor$ in one direction and (1) in the other. The replacement of $p$ by **1** here would additionally assert that no start fails. No such replacement is justified by a bound restricted to successful paths.

## 5. Finite tests

Run [heads-and-records.js](../checks/heads-and-records.js). The script uses $a=3/16$, $b=1/8$, $H=64$, checking the threshold with integer powers. It verifies the head condition through the first hit of 1, which suffices because at later dates the tilted height cannot be lower than at that hit. It builds both sides of (2) independently, using integer powers for every threshold and reciprocal bounds of spacing $10^{-28}$. All 217 comparisons for $M\le t\le28$ agreed. The final column is the fraction of the right side at $t=28$ assigned to $h=M$, rounded down.

| $u$ | $d$ | $M$ | Starts at $t=28$ | Fraction at $h=M$ |
|---:|---:|---:|---:|---:|
| 31 | 67 | 9 | 3,898 | 0.282146 |
| 47 | 66 | 4 | 2,935 | 0.420828 |
| 55 | 71 | 2 | 4,456 | 0.728952 |
| 71 | 65 | 0 | 2,035 | 0.998631 |
| 91 | 59 | 0 | 3,503 | 0.996841 |
| 95 | 67 | 0 | 3,611 | 0.997162 |
| 103 | 56 | 0 | 3,267 | 0.684262 |
| 107 | 64 | 0 | 1,882 | 0.999471 |

The proportions depend on the head even at the same offset. This checks the finite split. It does not measure the asymptotic tail of the first-hit times.
