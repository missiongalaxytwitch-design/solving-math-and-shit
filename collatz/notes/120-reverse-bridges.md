# The order of the fixed-depth correction

1 January 2027 · Counting competing inverse paths · [Checks](../checks/reverse-bridges.js) · [Log](../LOG.md)

[Note 119](119-depth-bias.md) computes the limiting fraction $r_N$ left unresolved purely by keeping $N$ edges per start. A high path might still be resolved because some other start supplied its next edge. We count paths that defeat **every** such alternative. This closes the gap between the upper and lower orders in that note.

With $\theta=\log_2 3$, $p_*=1/\theta$, $H=H_2(p_*)$ the binary entropy and $\kappa=1-H$,
$$
          \boxed{\displaystyle r_N\asymp 2^{-\kappa N}N^{-3/2}.}        \tag{1}
$$
In fact a single date $N+O(1)$ witnesses the lower order, for any starting ternary state and every scaled start in $[1/2,1]$. No leading constant is claimed. This controls the correction in the limiting model. It does not say how much weight is due to actual failures.

## 1. What has to be forced

Use Note 119 (3). A scaled start $u\in[1/3,1]$ has density $w(u)/K$. Its multiplier at date $t$ is $R_t=3^{J_t}/2^t$ for independent fair parity bits with $J_t$ ones so far. The ternary state $Z_t$ modulo $3^{N-1}$ evolves by the associated shortcut affine map. At a target $z$, let $a_N(z)$ be the minimum of $2^\ell/3^j$ over all legal reverse words of length $\ell<N$ with $j$ odd inverses, including the empty word. A crossing means
$$
                  uR_t a_N(Z_t)>1 .
$$
The upper bound in (1) is [Note 119 §5](119-depth-bias.md). For the lower bound we force $uR_t\ge2^b$ and rule out every competing reverse word with $\theta j-\ell\ge b$, for a sufficiently large fixed positive integer $b$.

## 2. Many words with bounded correction

Read words **backwards from a target**. For a length $i$ prefix with $J_i$ odd inverses set
$$
              D_i=i-\theta J_i,\qquad
              \eta=p_*\log_2(p_* /(1-p_*)).
$$
Under independent bits with probability $p_*$ of a one this walk has mean zero. A specified length $m$ word with net displacement $v$ has probability $2^{-Hm-\eta v}$ under this centered law.

For the centered walk starting at $v\ge0$, the probability of staying nonnegative through $m$ steps and ending at a specified $w\ge0$ is at most
$$
               C(1+v)(1+w)(1+m)^{-3/2}.                              \tag{2}
$$
This is the sign and scale version of [Note 080 (4)](080-late.md), by survival on the first and reversed last thirds and a local binomial bound on the middle third.

Put $n=N+b$, $k=\lfloor n/\theta\rfloor$ and $d=n-\theta k\in(0,\theta)$. Call a length $n$ word with $k$ ones a bridge here if it stays nonnegative. Retain those with
$$
                      \sum_{i=1}^n 2^{-D_i}\le C_0 .                  \tag{3}
$$
For an absolute $C_0$ at least $c\,2^{Hn}(1+n)^{-3/2}$ bridges are retained. Indeed every word of this count has a cyclic rotation with nonnegative partial sums, by cutting at its minimum. Dividing the binomial count by $n$ and using Stirling gives the claimed lower order before (3).

At an intermediate date $i$ and height $v\ge0$, apply (2) to both portions. Converting centered probability to count multiplies by $2^{Hn+\eta d}$. The number of bridges through this height is at most
$$
       C\,2^{Hn}(1+v)^2(1+i)^{-3/2}(1+n-i)^{-3/2}.
$$
At fixed $i$ attainable heights are spaced by $\theta$. Multiply by $2^{-v}$ and sum the heights, then sum $i$ by splitting at $n/2$. This gives $O(2^{Hn}(1+n)^{-3/2})$ for the sum of the left side of (3) over all bridges. Markov's inequality proves the claim with $C_0$ independent of $b$.

## 3. What a competing word costs

A competitor has a first date $\ell<N$ with
$$
                    \theta j-\ell=b+\delta,\qquad 0\le\delta<\theta-1 .
$$
There is at most one such count $j$ for each $\ell$. Also $\theta j<N+b+\theta-2<n$, so $j\le k$. There are at most
$$
                   C(1+b)2^{H\ell-\eta b}(1+\ell)^{-3/2}              \tag{4}
$$
first-crossing words at that date. Start the walk at $b$, stop just before crossing zero, and use (2) for the bounded possible height before the final odd move. Convert the centered probability by the factor $2^{H\ell-\eta(b+\delta)}$.

Each such word fixes **one residue** of the target modulo $3^j$. Indeed a reverse word sends $z$ to $(2^\ell z-c)/3^j$ for an integer $c$. Integrality gives the residue and forces each earlier division to be integral since 2 is prime to 3. To match that residue, consider the retained bridge prefix ending at its $j$th odd inverse. Let its length be $s$, and $w=s-\theta j\ge0$ its height.

**Multiplicity bound.** For fixed $s,j$ and target residue there are at most $1+(C_0/3)2^w$ such prefixes. Take one positive representative $z$ of the residue. All these prefixes can be realized there, and tracing each backwards gives an integer
$$
       x=2^w\left(z-\frac13\sum_{\substack{i\le s\\i\ {\rm odd\ inverse}}}
                                               2^{-D_i}\right).
$$
This follows by iterating $z\mapsto 2z$ or $z\mapsto(2z-1)/3$. By (3) all inputs lie in an interval of length at most $(C_0/3)2^w$. No two prefixes give the same input because its forward itinerary is unique.

By (2) the number of possible suffixes of a fixed such prefix is bounded by
$$
          C(1+w)2^{H(n-s)+\eta(d-w)}(1+n-s)^{-3/2}.                   \tag{5}
$$
We may drop the correction budget on the suffix in this upper bound.

## 4. Summing all losses

Multiply (4), the multiplicity bound and (5) and divide by $2^{Hn}(1+n)^{-3/2}$. Put $m=s-\ell=b+\delta+w$. Up to an absolute factor the exponential term is bounded by
$$
          2^{-(H+\eta)b-(H+\eta-1)w}.
$$
Here $H+\eta=-\log_2(1-p_*)>1$. Group by integer $m\ge b$. Since $w=m-b+O(1)$, at each $m$ we may sum the date factors by
$$
 \sum_{\ell=0}^{n-m}
   \left(\frac{1+n}{(1+\ell)(1+n-m-\ell)}\right)^{3/2}
                 \ll (1+m)^{3/2}.
$$
Split at $(n-m)/2$ and use $(1+n)/(1+n-m)\le1+m$. Summing the geometric tail in $m-b$ including $1+w$ bounds the total relative loss by
$$
                 O\!\left((1+b)^{5/2} 2^{-(H+\eta)b}\right).
$$
Choose $b$ large enough that this is smaller than half the retained lower bound's constant. This single choice works for every $N$. We have removed any bridge that could match **any** first-crossing competitor.

To produce the forward path, first take $h=\lceil (b+\theta+1)/(\theta-1)\rceil$ odd steps, then read a surviving bridge in reverse order. At $t=h+n$,
$$
             \log_2(uR_t)\ge -1+h(\theta-1)-d>b
                    \qquad (u\ge1/2).
$$
For any initial ternary state, the resulting target reduces modulo $3^j$ to the residue of the bridge prefix through its $j$th odd inverse. This follows by composing the actual affine steps modulo $3^j$ with 2 inverted. Only $j\le N-1$ is needed to exclude shorter competitors. Thus $a_N(Z_t)>2^{-b}$. The sequence of bits witnesses a crossing regardless of the other incoming paths.

The probability of the constructed words is at least $c\,2^{-h-n}2^{Hn}(1+n)^{-3/2}$. Since $b,h$ are fixed and the scaled interval $[1/2,1]$ has positive mass, this proves (1).

## 5. Checks and interpretation

Run [reverse-bridges.js](../checks/reverse-bridges.js). It enumerates all bridges at the stated parameters, applies (3) with the exploratory cutoff $C_0=6$, and removes competitors using exact ternary residues. For $N\le12$ it separately searches the actual inverse tree at each distinct retained residue. It checks the prefix multiplicity bound throughout.

| $N$ | $b$ | Bridges | Retained | Surviving all competitors |
|---:|---:|---:|---:|---:|
| 8 | 1 | 30 | 30 | 29 |
| 12 | 1 | 113 | 85 | 81 |
| 16 | 1 | 2,652 | 1,710 | 1,609 |
| 20 | 1 | 11,433 | 4,187 | 3,868 |
| 20 | 2 | 58,040 | 30,524 | 30,408 |
| 20 | 3 | 58,040 | 23,842 | 23,842 |

The proof chooses sufficiently large constants in order, first $C_0$ then $b$. The table does not certify that these small values suffice asymptotically. The question for Collatz is still whether there is a persistent contribution **in excess of** the correction from (1).
