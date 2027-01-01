# Counting the contribution of each odd step

1 January 2027 · Positive series for the density of success · [Checks](../checks/charges.js) · [Log](../LOG.md)

In the shortcut Collatz map, replacing an odd step by multiplication by $3/2$ omits the extra $1/2$. Restoring it changes a reciprocal weight by a small positive amount. We track each of those amounts separately. **Their limiting sum over the successful tree is exactly the density of success.** A proof that this sum is 1 would settle the conjecture. We do not know that equality.

There are two different indices here. Increasing the number of steps counted at the end of a path adds nonnegative terms. Increasing the length of the entire path can move a finite total either way.

## 1. An unrestricted weight at a fixed target

Use $T(2v)=v$, $T(2v+1)=3v+2$, first visit time $\tau$ to 1 (infinite on failure), $\theta=\log_2 3$, $\gamma=1-\theta/2$ and $K=\gamma\ln 2$. Let $J_i(x)$ count odd departures before date $i$. Set
$$
 A_i(x)=2^i 3^{-J_i(x)},\qquad
 P_i(x)=\frac{A_i(x)T^i x}{x}
    =\prod_{s<i,\ T^s x\ {\rm odd}}\left(1+\frac{1}{3T^s x}\right).
$$
Define, including all repeat visits,
$$
 U_t(z)=\sum_{T^t x=z}1/A_t(x),\quad U(z)=\lim_{t\to\infty}U_t(z),
 \qquad g(z)=\frac{U(z)}{Kz}.
$$
We first justify this limit in shortcut time. Related work includes [Plasma L16092](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index.md) on fixed targets of the inverse gap chain, and the weighted first hits and component limits in [Valbuena's manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex). We use the estimates in [Notes 106](106-layer.md) and [108](108-slopes.md) below. No claim of priority or machine verification is intended.

Fix a rational $0<a<\gamma$. Put
$$
 D_i^a=\log_2 A_i-ai,\qquad \sigma_a(y)=\min\{i>0:D_i^a(y)>0\},
$$
with empty minimum infinity. Distinct dates have distinct scores by unique factorization. Let $V_n^a(y)$ denote the same sum as $U_n(y)$ restricted to $D_n^a>D_i^a$ for every $0\le i<n$. This is the strict reverse test in Note 106. Its §§4–6 give uniform boundedness and convergence to $r_a(y)$, with errors smaller than any inverse power of $n$. The proof there works for each such fixed $a$. A unit means $3\nmid y$. On units $r_a\asymp_a1$, elsewhere it is zero.

Cut at the unique maximum of $D^a$ through $t$, and call the remaining length $h$ and the cut site $y$. Additivity of scores gives
$$
 U_t(z)=\sum_{\substack{0\le h\le t,\ T^h y=z\\ h<\sigma_a(y)}}
             \frac{V_{t-h}^a(y)}{A_h(y)}.
$$
Conversely any displayed strict prefix and suffix have the indicated maximum at their join. Thus
$$
 \boxed{\displaystyle
 U(z)=\sum_{\substack{T^h y=z\\0\le h<\sigma_a(y)}}\frac{r_a(y)}{A_h(y)} .}       \tag{1}
$$

To justify passage to the limit, $1/A_h=z/(yP_h)\le z/y$. For each $y$ there is at most one hit unless $z$ is periodic. In that case the weights decay geometrically between successive hits since a lap multiplies $P$ by a factor strictly larger than 1. In fact that factor is at least $1+1/(3z)$ by the first odd departure after any initial halvings. Thus the total before multiplication by $V$ or $r$ is at most $(3z+1)z/y$ for each $y$.

In $z2^m\le y<z2^{m+1}$ with $m\ge1$, the cut forces $2^m\le A_h<2^{ah}$, so $h>m$. The first $m$ parities of $y$ have at least $(1-a)m/\theta$ ones. In each block of $2^m$ starts the parity lists run through all binary words exactly once. The binomial bound leaves at most $z2^{(1-\delta_a)m}$ candidates, with $\delta_a=1-H_2((1-a)/\theta)>0$ and $H_2$ binary entropy. This proves summability. The term $h=0$ gives $U(z)\gg_a1$ on units, while $U_t(z)=2^{-t}$ on nonunits.

## 2. A sum which only increases

Write $p$ for the natural density of starts reaching 1. [Note 108](108-slopes.md) proves its existence and $p=1$ if and only if every start succeeds. For $n\ge j\ge2$ put
$$
 S_{n,j}=\sum_{\tau(z)=j}\frac{U_{n-j}(z)}{Kz}
         =\frac1K\sum_{\tau(x)=n}\frac1{xP_{n-j}(x)} .
$$
A path reaching such a $z$ cannot already have visited the cycle $1,2$. This is why the second equality works starting at $j=2$. In particular $S_{n,n}=Q_n$ of [Note 109](109-deficit.md). By the product formula, for $3\le j\le n$,
$$
 S_{n,j}-S_{n,j-1}
   =\sum_{\substack{\tau(z)=j\\ z\ {\rm odd}}}
                      \frac{U_{n-j}(z)}{Kz(3z+1)}.                          \tag{2}
$$
Indeed the drop of $1/P_s$ at an odd site $z$ is $1/(P_s(3z+1))$. There is no drop at an even site.

Take $n\to\infty$ at fixed $j$. Each level has finitely many sites. For the initial term observe that the inverse recurrence gives
$$
 g(z)=g(2z)+\mathbf1_{z\equiv2\bmod 3}\frac{3u}{3u+1}g(u),
 \qquad u=(2z-1)/3
$$
where the last term is used only in the indicated residue. Thus $g(1)=g(2)$ and $g(4)=g(1)/4$. Since 4 is the sole site at level 2, (2) yields
$$
 S_j:=\lim_{n\to\infty} S_{n,j}
     =\sum_{\tau(z)=j}g(z)
     =\sum_{\substack{\tau(z)\le j\\z\ {\rm odd}}}\frac{g(z)}{3z+1}
     \le p .                                                             \tag{3}
$$
The inequality uses $S_{n,j}\le Q_n$ and $Q_n\to p$.

## 3. Why the sum accounts for all success

Fix rational $0<b<\gamma$. Write $y=Y_b(x)$ for the site at the earliest global minimum of $2^{bi}T^i x$, $H_b$ for the set of these sites and $\mu_b$ for their limiting law. Define
$$
 R_b^+(t)=\sum_{\substack{y\in H_b\\t<\tau(y)<\infty}}\mu_b(y).
$$
This tail counts only delay among successes. The following bounds hold for integers $0\le l\le j$:
$$
 \sum_{\substack{y\in H_b\\j<\tau(y)<\infty}}
       \frac{\mu_b(y)}{3y+1}
 \ \le\ p-S_j\ \le\
 R_b^+(j-l)+\frac{p\,2^{-bl}}{3(2^b-1)}.                                \tag{4}
$$

For $\tau(x)=n$ the minimum occurs at date $u=n-\tau(y)$. By Note 108 §§2–4, the masses $1/(Kx)$ on this layer, grouped by $y$, converge in the sum of absolute differences to $\mu_b$ restricted to successful heads. Thus we can estimate the difference $Q_n-S_{n,j}$ by considering $1-1/P_{n-j}$ for each group.

When $\tau(y)>j$, the odd departure at $y$ is included and alone ensures a loss of at least $1/(3y+1)$. When $\tau(y)\le j-l$, each departure at $i<n-j$ is at height greater than $2^{b(u-i)}y$, with $u-i\ge l+1$. Summing the losses bounded by $1/(3T^i x)$ gives at most $2^{-bl}/(3(2^b-1))$. In the remaining groups the loss is at most one. Passing to the limit proves (4).

With $l=\lfloor j/2\rfloor$ the upper bound tends to zero. Therefore
$$
 \boxed{\displaystyle p=\sum_{\substack{z\ {\rm odd}\\\tau(z)<\infty}}
                           \frac{g(z)}{3z+1}=\lim_{j\to\infty}S_j.}        \tag{5}
$$
No assumption on the fate of the other starts has gone into the sum.

## 4. Regroup by the place where the score peaked

Insert (1) into (5). For each successful $y$ every later site is successful, including both cycle sites. The resulting terms are nonnegative and can be summed in either order. An odd site $z=T^h y$ contributes
$$
 \frac{r_a(y)}{Ky}\frac{1}{P_h(y)(3z+1)}
   =\frac{r_a(y)}{Ky}\left(\frac1{P_h(y)}-\frac1{P_{h+1}(y)}\right).
$$
The first positive score $\sigma_a(y)$ is finite on success since each pair of steps after reaching 1 adds $2(\gamma-a)>0$ to the score. Telescoping gives a second identity
$$
 \boxed{\displaystyle
 Kp=\sum_{\tau(y)<\infty}\frac{r_a(y)}y C_a(y),\qquad
 C_a(y)=1-\frac1{P_{\sigma_a(y)}(y)}.}                                    \tag{6}
$$
In fact $\sigma_a(y)\le\gamma\tau(y)/(\gamma-a)+2$ by $D_\tau^a\ge-a\tau$ and the lap increment. At $y=1$ the score first becomes positive on completing the lap, and $C_a(1)=1/4$.

The advantage of (6) is that its coefficient limits come from the **strict** paths of Note 106, with uniform convergence estimates. In contrast, (3) uses unrestricted limits which can hide arbitrarily delayed visits. A remaining question is how rapidly truncating (6) by first visit time captures its total.

## 5. Finite checks and their limits

Run [charges.js](../checks/charges.js) with Node. It builds the first-hit tree, computes integer ancestor weights from the leaves back to each site, and encloses the reciprocal sums on a grid of spacing $10^{-28}$. For $K$ it uses 24 terms of $\operatorname{atanh}(1/7)$ with a geometric tail. It checks 903 adjacent differences in (2) through $n=44$, also comparing the total with the direct first-hit sum. Forward enumeration through $2^{18}$ checks every entry through $n=18$ independently.

| $n$ | Starts with $\tau=n$ | $S_{n,2}$ | $S_{n,6}$ | $S_{n,12}$ | $Q_n$ |
|---:|---:|---:|---:|---:|---:|
| 12 | 24 | 1.6463758 | 1.7473891 | 1.8577059 | 1.8577059 |
| 28 | 2,122 | 0.6494614 | 0.6885874 | 0.7391277 | 0.7567599 |
| 40 | 66,763 | 0.6164944 | 0.6531569 | 0.6977785 | 0.7135894 |
| 44 | 210,939 | 0.6349620 | 0.6729551 | 0.7178818 | 0.7338531 |

Entries are rounded down. Reading across each row gives an increasing sum. Reading down a column gives no such guarantee. The first row demonstrates why finite entries cannot be used directly as lower bounds for $p$.
