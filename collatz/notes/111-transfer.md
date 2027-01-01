# Recovering inverse-tree totals from a shorter forward search

1 January 2027 · A signed formula and a positive average · [Checks](../checks/transfer.js) · [Log](../LOG.md)

The first-arrival layers through date $N-1$ contain starts as large as $2^{N-1}$. Their weighted total can be estimated from a much shorter initial interval. One formula uses signed weights. A second uses **only positive weights on the interior of $[X,3X]$**, with an explicit centering term.

These estimates reduce the range needed in an asymptotic calculation. They do not bound the shortfall as the horizon grows. The implied constants have not been sized for numerical certification.

## 1. The signed formula

Use the shortcut $T(2v)=v,\ T(2v+1)=3v+2$, first date $\tau$ at 1, and $\tau=\infty$ on failure. Put $\theta=\log_2 3$, $\gamma=1-\theta/2$, $K=\gamma\ln 2$. Recall [Note 109](109-deficit.md):
$$
 Q_n=\frac1K\sum_{\tau(x)=n}\frac1x,\qquad
 D_\alpha(N)=\sum_{0\le n<N}\big((n+1)^\alpha-n^\alpha\big)(1-Q_n).
$$
Define
$$
 h(x)=\frac{3\mathbf1_{x\equiv2\bmod3}}{2x-1}-\frac1{2x},\qquad
 E_a(X)=\exp(-a(\ln\ln X)^2).
$$
For every fixed $\alpha>0$ and $0<a<1/(4\ln(1/\gamma))=0.158979\ldots$, uniformly for integer $N\ge1$ and real $X\ge3$,
$$
 \boxed{\quad K D_\alpha(N)+\min(2,N)^\alpha
    =\sum_{x\le X}h(x)\min(\tau(x)+1,N)^\alpha
                 +O_{\alpha,a}(N^\alpha E_a(X)).\quad}              \tag{1}
$$
The finite sum needs at most $N-1$ forward steps per start. For example, given any fixed $B>0$ we get additive $O(N^{-B})$ error by taking
$$
       X=\left\lceil\exp\big(\exp(C\sqrt{\ln N})\big)\right\rceil,
       \qquad aC^2>\alpha+B .
$$
Its bit length is $N^{o(1)}$. The number of starts is still superpolynomial in $N$. The order of limits matters and this bound does not license keeping $X$ fixed.

**Method and sources.** The signed weight is the difference between the incoming reciprocal sum at a site and the site's own reciprocal. The digit argument adapts [Plasma L15379 §§2–3](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_proof.md) with a variable block length, keeping the logarithmic entropy budget of [Note 106 §4](106-layer.md). Compare [the general residue lemma](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p07_machinery/ternary_digits.tex#L634-L654). We give the rate calculation for the one digit used here.

## 2. How much can the next ternary digit reveal?

On a fair $d$-bit parity word with $k$ ones write the affine output as $3^k x/2^d+U$, with $P=2^d U$ an integer. In ternary notation invert the powers of two. Write $[U]_j$ for the first $j$ low digits, $u_j$ for digit $j$ numbered from one and $\omega=\exp(2\pi i/3)$. Use the quantity
$$
 I(d,s)=\mathbb E\left|
             \mathbb E(\omega^{u_{k+s}}\mid k,[U]_{k+s-1})
                  \right|^2 .
$$
For fixed $\eta>0$,
$$
        \sum_{1\le s\le (1/\theta-1/2-\eta)d} I(d,s)
                                         \ll_\eta\ln(d+2).          \tag{2}
$$
Indeed Note 106's entropy calculation for the first $\ell=\lceil d/\theta\rceil$ positions bounds the sum of the squared conditional characters at those fixed positions by $O(\ln(d+2))$. It conditions on the count throughout. When $k\le(1/2+\eta)d$ the positions in (2) lie within those $\ell$. The exceptional probability is exponentially small by the fair binomial bound, costing at most that probability times $O(d)$.

Fix $\Lambda>1/\gamma$, $v=\lfloor d/\Lambda\rfloor$, $J=\lfloor\epsilon v\rfloor$, and $L=d-v-J$. Choose $\epsilon>0$ so small that
$$
             (1/\theta-1/2)L>(1/2+3\epsilon)v .
$$
This is possible since $(1/\theta-1/2)(1/\gamma-1)=1/2$. Split the word into lengths $v,j,L,J-j$ and average the bound below over $0\le j\le J$.

As in Note 106, condition on the four counts and on each block offset modulo 3 raised to the cumulative count through that block. These reveal the full count and the original low digits. The independent next block digits, translated and multiplied by units, give the next full digit. Increasing the conditioning increases the mean square. Thus we may bound by the expected product of the four squared conditional characters. Drop factors two and four. At first and second counts $k_1,k_2$, averaging the third factor gives $I(L,1+k_1+k_2)$.

If $k_1\le(1/2+\epsilon)v$, then $1+k_1+k_2\le(1/2+2\epsilon)v+1$, in range for (2) with some fixed $\eta>0$ at all large $d$. For each $h$, averaging the second block over lengths gives
$$
        \frac1{J+1}\sum_{j=0}^J 2^{-j}\binom jh\le\frac2{J+1}
$$
by the binomial series. Thus the averaged third factor is $O_\Lambda(\ln(v+2)/v)$ conditional on any such first block. The other first counts are exponentially rare. We obtain
$$
 I(d,1)\ll_\Lambda \frac{\ln(v+2)}v I(v,1)+\exp(-c_\Lambda v).
$$
For $q<1/(2\ln\Lambda)$ induction gives $I(d,1)\ll_{\Lambda,q}\exp(-q(\ln d)^2)$. Indeed, after division by the desired bound the first coefficient is $O((\ln d)d^{2q\ln\Lambda-1})=o(1)$ and the additive term is negligible. Take $\Lambda$ close to $1/\gamma$ from above and take square roots.

By the prediction step of Note 106, on an interval of $D$ consecutive positive integers, for any event $F$ determined by $(T^d x,J_d(x))$, where $J_d$ counts odd departures,
$$
 \left|\sum_{x\in F\ \mathrm{in\ the\ interval}}
                     (3\mathbf1_{x\equiv2\bmod3}-1)\right|
             \ll_a D\exp(-a(\ln d)^2)+2^d \qquad(d\ge2).              \tag{3}
$$
Here one complete parity block has normalized error $O(\sqrt{I(d,1)})$ plus an exponentially small error and a final partial block costs $O(2^d)$.

## 3. Simultaneous cancellation at every arrival time

On $[2^r,2^{r+1})$ take $d=\lfloor r/2\rfloor$. For large $r$ no start here can hit 1 by that date, since no step divides by more than two. Thus **any** test on $\tau$, including whether it is infinite, is determined by $T^d x$. Apply (3) on every subinterval, and use
$$
   h(x)=\frac{3\mathbf1_{x\equiv2\bmod3}-1}{2x}+O(x^{-2}).
$$
Partial summation bounds the absolute sum of $h$ on any set of dates in a subinterval by $O_{a'}(\exp(-a'(\ln d)^2)+2^{d-r})$ for any admissible $a'$. Choosing the dates on which the individual sums are positive, then the negative ones, bounds the sum of their absolute values as well.

Summing over octaves gives, with $\infty$ included in the date index,
$$
         \sum_n\left|\sum_{\substack{x>X\\\tau(x)=n}}h(x)\right|
                                   \ll_a E_a(X).                    \tag{4}
$$
All infinite sums within a date are taken in increasing order of the start. To justify the rate, take $a'>a$. The change from $\ln d$ to $\ln r$ costs $O(1)$ inside the square, and the sum over $r\ge\lfloor\log_2 X\rfloor$ costs at most a further $\exp(O(\ln\ln X))$ factor by integral comparison. Both losses are absorbed by the slack. The same bound holds for finite truncations of the tail, which justifies passage to the limit.

Over all starts $\sum h(x)=K$ since the positive term sums $1/u$ on odd $u\le(2X-1)/3$ and the subtraction is half the harmonic sum through $X$. At a finite date $j$,
$$
        \sum_{\tau(x)=j} h(x)=K(Q_{j+1}-Q_j)+\mathbf1_{j=1}.
$$
Indeed the even predecessor contributes $1/(2x)$ and the odd one, if integral, contributes $3/(2x-1)$. The predecessor 1 of 2 must be excluded when forming the first-visit layer. Consequently
$$
      \sum_{\tau(x)\ge n}h(x)=K(1-Q_n)+\mathbf1_{n\le1}.
$$
Multiply by $(n+1)^\alpha-n^\alpha$ and sum over $0\le n<N$. Truncation of the resulting sum at $X$ costs $O_a(N^\alpha E_a(X))$ by (4). This proves (1).

## 4. A positive average on a single interval

Here specialize to $\alpha=1$. Let $f(x)=\min(\tau(x),N)$, and use
$$
 W_X(x)=\frac{\max(0,\min(x-X,3X-x))}{x^2},\qquad
 M_X(N)=\frac{\sum_x W_X(x) f(x)}{\sum_x W_X(x)},\qquad
 C_*=\frac{\ln3+2+2\gamma_E}{2K},
$$
where $\gamma_E$ denotes Euler's constant. With $B_1(N)$ the truncated head moment of [Note 109](109-deficit.md) at any fixed rational tilt $0<b<\gamma$, we obtain
$$
 \begin{aligned}
 M_X(N)-\frac{\ln X}{K}-C_*
   &=D_1(N)-\frac{Z_X(N)}{2K}+O_a(N E_a(X)),\\
 Z_X(N)&=\sum_{\tau(x)\ge N}
      \frac{\min(1,X/x)+\min(1,3X/x)}x,\\
 0\le Z_X(N)&\ll_b
 \frac{(1+\ln X)(1+\ln X+B_1(N))}{N}.                               \tag{5}
 \end{aligned}
$$
In particular, for $X\to\infty$ and $N=\lceil(\ln X)^3\rceil$ the left side is
$$
                      D_1(N)+o(1+|D_1(N)|).
$$
This also holds with $X=\lceil\exp(\exp(C\sqrt{\ln N}))\rceil$ for $aC^2>1$. By Note 109, an upper bound for this centered positive-weight average along any unbounded sequence in either range would imply $\tau(x)=o(x)$ and hence Collatz. The subtracted term $Z_X$ need not be small at shorter deadlines.

**Derivation.** Write $A(R)=\sum_{x\le R} f(x)/x$, $G(R)=\sum_{x\le R,\ \tau(x)<N}1/x$ and $g(x)=\min(\tau(x)+1,N)$. Then $g=f+\mathbf1_{\tau<N}$. In the signed sum through $3R$ substitute $u=(2x-1)/3$ in its positive term. This runs over odd $u\le2R-1/3$, and $g(Tu)=f(u)$ except at 1, where the difference is $\min(2,N)$. The even part of $A(2R)$ equals $(A(R)+G(R))/2$. Thus (1) gives
$$
 2K D_1(N)=2A(2R)-A(R)-A(3R)-G(R)-G(3R)+O_a(N E_a(R)).
$$
For integral $R$ the change of odd endpoint to $2R$ is exact. For real $R$ it costs $O(N/R)$, absorbed in the error.

Average over $R\ge X$ with probability density $X/R^2$. The coefficient of $f(x)/x$ becomes
$$
          2\min(1,2X/x)-\min(1,X/x)-\min(1,3X/x)=x W_X(x).
$$
The two $G$ terms average to $2\ln X+\ln3+2+2\gamma_E-Z_X(N)+O(1/X)$ by the harmonic sum estimate. The weight sum is $2K+O(1/X)$ by integrating the two pieces. Normalizing costs $O(N/X)$ as $f\le N$.

For the upper bound on $Z_X$, the time to the physical tilted minimum is at most $(\log_2 x)/b$. The uniform empirical bound $O_b(1/y)$ for each head $y$ in Note 108 and the nonunit comparison of Note 109 (3) give
$$
       \frac1R\sum_{x\le R} f(x)\ll_b 1+\ln R+B_1(N)\quad(R\ge1).
$$
Use $\mathbf1_{\tau\ge N}\le f/N$ and sum over dyadic intervals through $3X$. Beyond $3X$ the extra factor is $4X/x$, giving a geometrically convergent tail. This proves (5). Finally $1+B_1(N)\ll 1+|D_1(N)|$ by Note 109 (2), giving the claimed asymptotics.

## 5. Checks and an apparent plateau

Run **node collatz/checks/transfer.js**. It compares the finite signed sum through $3X$ with the exact interval rearrangement before replacing it by an infinite sum. Separately it computes the actual inverse deficit through $N=48$. The signed column includes the subtraction of $\min(2,N)$ and division by $K$. The last column is $M_X(N)-(\ln X)/K-C_*$. All displayed decimal values are approximate.

| $X$ | $N$ | Inverse $D_1$ | Finite signed estimate | Centered positive mean |
| ---: | ---: | ---: | ---: | ---: |
| 1,024 | 48 | −11.762075 | −12.175530 | −24.754604 |
| 16,384 | 48 | −11.762075 | −11.758059 | −37.528926 |
| 262,144 | 48 | −11.762075 | −11.763435 | −54.239658 |
| 262,144 | 128 | — | −11.726352 | −14.996330 |
| 262,144 | 512 | — | −12.021813 | −12.092582 |
| 262,144 | 1,024 | — | −12.021813 | −12.092582 |

At fixed $N=48$, the positive average is capped far below its growing centering term as $X$ increases. At fixed $X=262144$, every one of the $786432$ starts through $3X$ reaches 1 within 319 shortcut steps. The last two equal readings in each forward column are therefore forced. They give no information on whether $D_1(N)$ stays bounded as $N$ goes to infinity. An effective small error for the uncomputed rows is not claimed.
