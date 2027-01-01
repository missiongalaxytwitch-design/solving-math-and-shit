# A positive count and the cost of stopping at fixed depth

1 January 2027 · Finite upper bounds and a lower bound on the unresolved weight · [Checks](../checks/positive.js) · [Log](../LOG.md)

[Note 117](117-sinks.md) assigns positive and negative coefficients to vertices and combines them when paths meet. Here we use only positive starting weights. The three limiting quantities are unchanged. For this version we can prove that **every fixed depth leaves a positive score for all sufficiently large starting ranges**, whatever the ultimate outcomes of the paths.

One failed approach motivated the change. Showing that a high endpoint has only one way in at a prescribed date does not isolate the whole component. Other paths can join earlier or at different dates. In the signed calculation those additions can cancel the proposed lower bound. The lower bound below applies to the positive calculation only.

## 1. The positive test

Use the same graph as Note 117. From each start through $X$ keep the first $N$ edges of the shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Each vertex has at most one outgoing edge. Define
$$
 w_X(x)=\frac{\max(0,\min(3x-X,3X-3x))}{6x^2},
 \qquad L_X(f)=\sum_{x\le X}w_X(x)f(x).
$$
This is half the triangular weight of [Note 111 §4](111-transfer.md) at scale $X/3$. The total weight is $K+O(1/X)$, where $K=(\ln(4/3))/2$.

Maximize $L_X$ under each of the three systems of constraints in Note 117, obtaining $H^+,E^+,D^+$ respectively. For $H^+$ set $f=1$ on all starts whose component does not contain 1. For $E^+$ set it to 1 on all components ending at an unresolved sink. For $D^+$ use 1 at these sinks and multiply on the way back by $b(x)=3x/(3x+1)$ at odd departures and 1 at even ones. All other labels are zero. These choices are optimal by positivity.

Write $G$ for the corresponding signed optimum and $G^+$ for the new one. Let $m=\min(N,\lfloor\log_2 X\rfloor)$. Then for every fixed $A>0$
$$
 \boxed{\displaystyle |G^+(X,N)-G(X,N)|\ll_A(1+m)^{-A}.}              \tag{1}
$$
Consequently the limits of the three positive tests as $X,N\to\infty$ are the same $K(1-p),Ke,K\Lambda$ as before. These refer to the density of missing 1, density of escape and remaining reciprocal weight respectively. The comparison is uniform over the two cutoffs, although the constants in (1) are not sized for small numerical bounds.

There is also a one-sided estimate that does not need $N$ large. With $X\ge4^k$ and $\epsilon_k(r)$ of Note 117, the respective limit is at most
$$
                      G^+(X,N)+\epsilon_k(r)+3/X .                    \tag{2}
$$
The argument for (2) uses the true labels. The harder comparison (1) has to handle **all** allowed labels, including assignments which cannot extend to global solutions.

## 2. Passing from the signed sum to a positive average

Write $\beta=1$ for $H,E$ and $\beta=b$ for $D$. Suppose first that $0\le f\le1$ is defined everywhere, with $f(2x)=f(x)$. Allow $f(u)=\beta(u)f(Tu)$ to fail at a set $B$ of odd sites. Define
$$
 A_f(R)=\sum_{x\le R}\frac{f(x)}x,\qquad
 J_f(R)=\sum_{x\le R} c(x) f(x),
$$
where $c=h$ in the first two cases and $c=d$ in the third, as in Note 117. For $R\ge1$,
$$
 \left|J_f(3R)-A_f(2R)+\tfrac12 A_f(R)+\tfrac12 A_f(3R)\right|
     \le 1/R+\sum_{u\in B}1/u .                                      \tag{3}
$$
In the positive part of the coefficient, change variables to the odd predecessor $u=(2x-1)/3$. This gives $\beta(u) f(Tu)/u$ for odd $u\le2R-1/3$. Replacing it by $f(u)/u$ costs the sum over $B$. Moving the endpoint to $2R$ costs at most $1/R$. Subtract the even contribution $A_f(R)/2$ and the original negative term $A_f(3R)/2$.

Average (3) for $R\ge X/3$ with probability density $X/(3R^2)$. The three $A_f$ terms give exactly $L_X(f)$ by integrating each cutoff. Thus
$$
 \left|L_X(f)-\int_{X/3}^\infty J_f(3R)\frac{X\,dR}{3R^2}\right|
          \le 3/X+\sum_{u\in B}1/u .                                 \tag{4}
$$
For the true global labels $B$ is empty and each signed sum differs from its limit by at most $\epsilon_k(r)$ by Note 117. These labels are feasible on the graph, proving (2) for $X\ge4$. Taking $f=1$ in the unweighted identity, or integrating the two pieces of $w_X$, also yields the stated normalization (direct integration with a Riemann sum error gives $O(1/X)$).

## 3. Uniform comparison on the finite graph

Take any feasible graph labeling. Keep its values up to $X$. **Replace** values above $X$ by following the map until it first reaches $[1,X]$ and using the label there multiplied by the factors $\beta$ up to that hit. If it never enters, use zero. This extension is used only in the proof. No decision of future visits is needed for the graph algorithm.

Every equation above $X$ holds. Every even equation holds as well. A broken equation at $u\le X$ requires $T^i u>X$ for every $1\le i\le N$, since a return by that date gives the same value by the observed edges. In particular $u>X/2$ for $X\ge4$ and $T^m u>X$.

Write $\theta=\log_2 3$, $J_m$ for the first $m$ odd count, and $\kappa=1-H_2(1/\theta)$ with $H_2$ binary entropy. By subtracting $\lceil u/2^m\rceil 2^m$ and following the same parities from a nonpositive input we get $T^m u\le 3^{J_m}\lceil u/2^m\rceil$. Therefore $J_m>(m-1)/\theta$. Complete blocks of $2^m$ starts contain each parity word once. Cover the interval by at most $2X/2^m$ blocks. The fair binomial bound gives
$$
               |B|\ll X2^{-\kappa m},\qquad
               \sum_{u\in B}1/u\ll 2^{-\kappa m}.                    \tag{5}
$$

For large $m$ take $l=\lfloor\kappa m/2\rfloor$. On any interval within an octave above $X$, replace $f(x)$ by $f(T^l x)$. At most $2^l|B|$ starts can encounter $B$ before $l$, since each site has at most two predecessors. Elsewhere the change is at most $2^l/(3x)$ by the reciprocal product bound. The coefficient satisfies $|c(x)|\le 3/x$. Thus the exceptional cost is $O(2^{l-\kappa m})$ and the other replacement costs $O(2^l/X)$. The same ternary digit estimate and partial summation as in [Note 117 §2](117-sinks.md) bound the remaining signed sum by $O_A((1+l)^{-A}+2^{-l})$. In applying it one can choose the exponent in the digit bound as large as needed. Here $l$ is at most half the octave index.

It follows that $|J_f(3R)-J_f(X)|$ is at most a constant times $(1+\ln(3R/X))(1+m)^{-A}$ for $3R\ge X$. The logarithm has bounded mean under the averaging in (4). Equations (4) and (5) give the comparison for each feasible labeling, uniformly. Taking maxima proves (1). Bounded $m$ cause no problem since the signed octave estimates for fixed $l=1$ are bounded, with the first few sites absorbed into the constant.

## 4. A lower bound forced by the finite depth

Put $L=12N+48$. For every $N\ge1$ and $X\ge8\cdot2^L$,
$$
 \boxed{\displaystyle H^+(X,N)\ge E^+(X,N)\ge D^+(X,N)
                 \ge \frac1{2304}(2/3)^N .}                          \tag{6}
$$
The starting range here is a convenient sufficient condition. The weaker example below needs far fewer starts.

Every observed vertex $z$ has $z+1\le(3/2)^N(X+1)$ since $Tx+1\le(3/2)(x+1)$. Consider starts in $[X/2,3X/4]$ whose multiplier $3^{J_t}/2^t$ reaches $4(3/2)^N$ by $t\le L$. The actual height then exceeds the graph maximum. The graph path from this start must have ended at an unresolved sink by that time, even allowing every possible joining of observed paths. Indeed a path reaching a recorded cycle could never leave the graph. Up to this sink the discount product is at least $1-2^L/(3x)>1/2$. Each such start has $w_X(x)\ge1/(12X)$.

To count the qualifying words, first use independent bits with probability $3/4$ of an odd step. The binary logarithm of the multiplier has mean increment $3\theta/4-1>0.18$ and variance per step $3\theta^2/16<0.48$. The threshold in bits is at most $2+0.6N$. The mean at $L$ exceeds it by at least $1.56N+6.64$, whose square exceeds $0.96L$ for $N\ge1$. Chebyshev gives crossing probability at least $1/2$ by date $L$.

On any prefix ending at its first crossing the likelihood ratio of this biased law to the fair one is exactly the multiplier, less than $6(3/2)^N$ since a step grows it by at most $3/2$. The disjoint first crossings therefore have fair probability at least $(2/3)^N/12$. This is the same change of probabilities used for high excursions in [Note 074](074-shared.md). It counts parity words, without assuming independence on an individual orbit. At least $X/8$ starts in our interval are covered by disjoint complete blocks of $2^L$ starts. Multiplying the count, the minimum weight and the discount gives (6).

**Shorter witness.** In $[3X/4,5X/6]$, every $x\equiv -1\bmod 2^N$ makes $N$ successive odd moves. Its final value plus 1 equals $(3/2)^N(x+1)$, strictly above the largest possible value plus 1 at any date at most $N-1$. Hence there cannot be an observed outgoing edge at that vertex. This gives at least $X/(12\cdot 2^N)-1$ forced starts with no assumptions about the rest of the graph.

## 5. Reproduction

Run [positive.js](../checks/positive.js). It uses a separate path traversal from the coefficient transport in Note 117, evaluates both positive weights, checks the explicit all-odd witnesses and tests monotonicity as edges are added. Rounding uses an accumulated integer error bound. As in Note 117 it checks that only the known cycle is encountered in the sample, so the positive tests for mass of failure and of escape agree here.

| $X$ | $N$ | Open starts of positive weight | All-odd witnesses | $E^+$ | $D^+$ |
|---:|---:|---:|---:|---:|---:|
| 4,096 | 4 | 617 | 21 | 0.029112466 | 0.029089058 |
| 4,096 | 16 | 109 | 0 | 0.005182963 | 0.005177294 |
| 65,536 | 4 | 10,881 | 341 | 0.032638774 | 0.032635617 |
| 65,536 | 8 | 5,027 | 21 | 0.015036141 | 0.015033967 |
| 65,536 | 32 | 643 | 0 | 0.001896474 | 0.001896183 |

The table omits the source error in (2). It is not a density estimate with a useful numerical precision guarantee. Separately the script counts first-crossing words exactly, by date and odd count, for $N=1,2,4,8,16,32,64,128$. The fair crossing probability times $(3/2)^N$ ranges from 0.201246 to 0.208755 when rounded down to six decimals. These word counts test the change of probabilities without enumerating all starts at the much larger ranges of (6).

**Open step.** Fixed depth can never make the positive score tend to zero. For growing depth, a proof that the remaining weight vanishes would still have to control paths that rise high only after a long time. The short initial excursions in (6) supply a lower bound and cannot give that upper bound.
