# Which route into 1 did a path take?

1 January 2027 · Exact bounds and a separate conditional branch test · [Integer checks](../checks/branches.js) · [Log](../LOG.md)

For $T(2a)=a,\ T(2a+1)=3a+2$, any start $x>8$ visiting 1 must pass through 8. Its predecessor there is **5 or 16**. Can we recover this choice from just the start and the first visit time? We obtain an explicit separation, assuming a published finite record. A weaker result about detecting the first visit uses only a small census included here.

## 1. Results

Write $J_t(x)$ for the number of odd departures before date $t$, and put
$$
   R_t(x)=\frac{2^t}{x3^{J_t(x)}},\qquad
   h(x)=\min\{t\ge0:R_t(x)\ge1\}
$$
with value infinity if the threshold is never reached. This changes the threshold of [Note 095](095-crossing.md) from 16 to 1. Write $\tau$ for first visit to 1.

**Local verification only.** For every successful start, $h=\tau$ and $1\le R_\tau<15/8$. Also an escape never crosses, while in the basin of a nontrivial cycle a crossing occurs only after a full lap. Thus $h<\infty$ characterizes eventual periodicity.

**With an external finite input.** Assume that every positive start below $2^{64}$ reaches 1 within 2,456 ordinary Collatz operations. These count an odd multiplication and the following halving separately, so this many shortcuts also suffice. Then for a successful $x>8$,
$$
 \begin{array}{ll}
   \text{via 16:}&1\le R_\tau< \dfrac{16}{15}\dfrac{128}{129},\\[4pt]
   \text{via 5:}&\dfrac{16}{15}\le R_\tau<1.31.
 \end{array}                                                       \tag{1}
$$
Consequently **the start and first arrival time determine the branch**, without needing the odd count as extra data. In fact $J_\tau=\lfloor\log_3(2^\tau/x)\rfloor$ since $1\le R_\tau<3$. This can be computed with integer comparisons.

For successful starts in the same octave $[X,2X)$ with the same $\tau$, the odd count must coincide. Otherwise the larger start divided by the smaller would be at least $3/1.31>2$. So $R_\tau$ decreases with the start in this group. If both routes occur for starts above 8, **every** start $y$ via 16 exceeds **every** start $x$ via 5 by
$$
                            y/x>129/128.                            \tag{2}
$$
In particular neighbors $x,x+1$ with $x\ge128$ and equal first arrival times cannot use opposite routes.

The external assumption also has a consequence for a hypothetical first crossing on a path missing 1. Its score must be less than $1.05$, and its next two departure parities starting at $h$ must be 11. Thus a first crossing at score at least $16/15$ from a start above 8 already certifies the route through 5. None of these implications forces a crossing, or rules out an additional cycle.

## 2. Sources and scope

* [Nikzad, Frinkle and Bagherzadeh, §§2–3](https://hexagonmath.org/pdf/2611.00033v1) give a general $4/3$ bound with external computational inputs. Our local $15/8$ estimate is weaker.
* We adapt the sliding minima and graded counts of [rStation paper 196](https://rstation.ai/problems/collatz/papers/196). That manuscript also gives a local factor-two result and a high logarithmic cost bound $0.050667$ at the $2^{64}$ floor. The calculation below uses a shift of $8/3$, a binary grid and direct counting in the intervals $[12\cdot 2^k,24\cdot 2^k)$. Its high bound is small enough for the strict gap in (1).
* The external premise for (1) is the [Roosendaal delay record](https://ericr.nl/wondrous/delrecs.html) as specified in [paper 196, “Finite input”](https://rstation.ai/problems/collatz/papers/196/v1). We use a weak inequality, which is sufficient here. We did not repeat the distributed computation behind this premise. A verification of eventual convergence without a time bound would not give this input.
* For the distinct problem of a **total** over possible nontrivial cycles, see [Faulconer, rStation paper 217](https://rstation.ai/problems/collatz/papers/217). We only need a bound on one finite segment at a time.

## 3. A bound for a list of high sites

Let $x_0,\dots,x_{n-1}$ be distinct consecutive shortcut departure sites, all at least $B=2^b$, and let $x_n$ be their successor, which need not meet the lower bound. Define the log correction
$$
 L=\sum_{\substack{i<n\\x_i\ {\rm odd}}}\ln(1+1/(3x_i)).
$$
We will prove with integer arithmetic
$$
        L<0.401\quad(b=20),\qquad L<0.039853\quad(b=64).              \tag{3}
$$
A bound rounded up to the last displayed digit below suffices, since the preceding estimates are strict. The departure convention allows an entire least-period lap, ending back at the first site.

**Choosing blocks.** At a possible block start $x$ with more than $H=500$ departures left, read the next $H$ parity bits. Run the auxiliary variable $V$ from 8 along these **same** bits, updating by $V/2$ on 0 and $3(V+1)/2$ on 1. Put
$$
   g_j=3^{J_j(x)}2^{-j},\qquad D_j=(V_j-8)/g_j,
             \qquad D=\min_{1\le j\le H}D_j .
$$
The variables $3T^j x$ and $V_j$ follow the same affine updates. Hence
$$
              3T^j x-8=g_j(3x-8+D_j).
$$
Take a block of length $j$ attaining the minimum. Its shifted log correction is at most
$$
     \ln\frac{3T^j x-8}{g_j(3x-8)}
               \le\frac{D_+}{3x-8},\qquad D_+=\max(D,0).
$$
Repeat greedily until at most $H$ departures remain. Changing back to the original log corrections telescopes. With $\Psi(y)=-\ln(1-8/(3y))$, the original sum over the chosen blocks equals the shifted sum plus $\Psi(\text{end})-\Psi(\text{start})$. Each block ends at a high departure site because we left at least one unused. The endpoint cost is therefore at most $8/(3B-8)$. The last $H$ or fewer departures cost at most $H/(3B)$.

An even start gives $D_+=0$. An odd one gives $D_+\le D_1=11/3$. Use $N_0=128$ levels. At level $h=0,\ldots,N_0-1$ run the auxiliary variable instead from
$$
                  8-\frac{11h}{3N_0}.
$$
The test is whether all of its next $H$ values are strictly above 8. This is equivalent to $D>(11/3)h/N_0$ because the change at time $j$ is multiplied by $g_j$. Thus $D_+$ is at most $11/(3N_0)$ times the number of passing levels. Testing only the first $k\le H$ values and rounding upwards can only increase that count.

## 4. Integer certificate

**Grid.** Use $r=512$. Index $i=ar+u$, $0\le u<r$, represents $8\cdot2^a(r+u)/r$. Index zero is discarded, and $32r$ and higher are represented by one absorbing infinity. After the mandatory first odd step, level $h$ has rounded index
$$
               \left\lceil\frac{11r(N_0-h)}{16N_0}\right\rceil .
$$
An even step subtracts $r$, discarding nonpositive results. For an odd step put $m'=r+u$ and
$$
      w=\left\lceil\frac{3m'+\lceil3r/2^{a+3}\rceil}{2}\right\rceil .
$$
Use $ar+w-r$ if $w<2r$, and $ar+\lceil w/2\rceil$ otherwise, with the infinity convention. These are ceiling operations in the current or next binary interval. Both updates are monotone in the represented value. In particular no genuinely passing prefix is discarded.

Sum multiplicities of surviving pairs (level, word) after $k$ bits to get $C_k$. The first row is 128. Both children of infinity stay at infinity. As a check $C_{60}=454005047123692156$.

**Charging starting sites.** Each odd block start in $[12\cdot 2^k,24\cdot 2^k)$ with a fixed word of length $k$ has form $x=t2^k+v$, $0<v<2^k$, with the same $v$ by the parity bijection. The first interval used has $k=b-4$, $16\le t<24$. Later intervals have $12\le t<24$. For $3\nmid x$ one residue class of $t$ modulo 3 is excluded. Since $1/t$ decreases, the largest upper bound after excluding one class is
$$
 c(f)=\sum_{\substack{f\le t<24\\t-f\not\equiv2\bmod3}}\frac1t,
                     \qquad f=16\text{ or }12 .
$$
Indeed in every full triple the smallest term is the third. Dropping those terms and keeping the incomplete final triple bounds every possible sum. Each surviving pair contributes at most $2^{-k}c(f)$ to the corresponding reciprocal sum. Distinctness is essential to avoid charging one starting integer twice. There is at most one odd site divisible by 3, since every odd step goes to a unit modulo 3 and units stay units. Charge that site separately by $1/B$.

Define
$$
 S_b=\frac1{N_0}\sum_{k=b-4}^{500}2^{-k}c(f_k)C_k,\qquad
 f_{b-4}=16,\quad f_k=12\ (k>b-4).
$$
For the omitted intervals $x\ge12\cdot2^{501}>2^{503}$. By the tail argument of [Note 095 §3](095-crossing.md), the distinct-site counts through $2^j$ are bounded by $4(29/15)^j$. The sum of reciprocals in the omitted range is thus at most $120(29/30)^{504}<0.000012$.

Together the estimates give
$$
 L < \frac8{3B-8}+\frac{500}{3B}
       +\frac{11}{9}\frac{3B}{3B-8}
            \left(S_b+0.000012+\frac1B\right).                       \tag{4}
$$
Here we used $1/(3x-8)\le(3B/(3B-8))/(3x)$. The following values are rounded upwards.

| $b$ | $S_b$ | Right side of (4) |
| ---: | ---: | ---: |
| 20 | 0.327840500479 | 0.400873 |
| 64 | 0.032594616162 | 0.039853 |

The certificate computes $S_b$ over the common denominator $128\cdot5354228880\cdot2^{500}$ and compares the tail and (4) by integer multiplication.

## 5. The low census and the gap

Run **node collatz/checks/branches.js**. For $1\le y<2^{20}$ the program checks arrival by first descent and stores the cumulative time, odd count and route. It records an encounter with 5 or 16 on the initial segment as well as on the cached tail. The two maxima of $R_{\tau(y)}(y)$ are as follows.

| Population | Maximizing start | Shortcuts | Odd departures | Bound or value |
| --- | ---: | ---: | ---: | ---: |
| All | 993 | 61 | 32 | $<1.254$ |
| Avoids 5 | 21 | 6 | 1 | $64/63$ |

At first visit to 1 the score equals the full product of corrections. On a successful path the departures before that visit are distinct. Apply (3) to the segment before first going below $2^{20}$ and use the first census bound on the remaining path. Thus $R_\tau<1.254\exp(0.401)<15/8$. For every earlier $t$, the score equals the partial product divided by $T^t x\ge2$, so $R_t<1$. At the first visit $R_\tau\ge1$. This proves $h=\tau$ including the initial value 1.

Any failure avoids the low census. While all departures through $t-1$ are distinct the score is at most $\exp(0.401)/2^{20}<1$ by (3). A first crossing on a failure therefore requires a previous repetition. Conversely every cycle eventually crosses by its positive log correction each lap.

**With the delay record**, stop first below $2^{64}$ and then below $2^{20}$. The first segment costs less than $0.039853$ by (3). The intervening portion contains at most 2,456 departures, all at least $2^{20}$. The combined log cost is thus bounded by
$$
                         A=0.039853+2456/(3\cdot2^{20}).
$$
For the final segment use the first census bound in general, or the second for paths avoiding 5. The code checks
$$
       1.254 e^A<1.31,\qquad
       (64/63)e^A < (16/15)(128/129)
$$
using $e^u\le1+u+u^2/(2(1-u/3))$ for $0\le u<3$, by the power series. A path through 5 pays at least $1+1/(3\cdot5)=16/15$ from that step alone. This proves (1).

Finally, on a hypothetical failing path the record keeps every site at least $2^{64}$. One lap has product below $\exp(0.039853)<1.05$ by (3). At a first crossing step back one lap. The score there was less than 1, proving $R_h<1.05$. Stepping back whole laps from $h+2$ to just before $h$, as in [Note 095 §2](095-crossing.md), also gives $R_{h+2}/R_h<1.05\exp(2/(3\cdot2^{64}))<4/3$. Two steps with at most one odd departure would have ratio at least $4/3$.

## 6. A sharp restriction when the dates differ

Still assuming the delay record, take two successful starts $x,y>8$ within a factor $129/128$ of each other. Suppose $x$ uses 5 and $y$ uses 16. Write $\Delta t=\tau(y)-\tau(x)$ and $\Delta j=J_{\tau(y)}(y)-J_{\tau(x)}(x)$. By (1),
$$
      1<\frac{R_{\tau(x)}(x)}{R_{\tau(y)}(y)}
           \frac{x}{y}=\frac{3^{\Delta j}}{2^{\Delta t}}
             <1.31\cdot129/128<4/3.                               \tag{5}
$$
For $\Delta t=-4,-3,-2,-1,0,1,2$, the smallest value of $3^j/2^{\Delta t}$ strictly greater than 1, over all integers $j$, is respectively
$$
                  16/9,\quad8/3,\quad4/3,\quad2,\quad3,\quad3/2,\quad9/4.
$$
So the path via 16 must reach 1 **at least five shortcuts earlier or at least three later**.

Both endpoints occur for neighboring starts. The check finds 67,725 opposite-route pairs among consecutive starts from 128 through $2^{20}-1$. It tests the gap on all of them. These two examples can also be verified directly without any external premise.

| Start via 5 | Start via 16 | Dates in that order | Odd counts | $\Delta t$ |
| ---: | ---: | --- | --- | ---: |
| 149 | 150 | 17 and 12 | 6 and 3 | $-5$ |
| 4,400 | 4,399 | 63 and 66 | 32 and 34 | $+3$ |

**Remaining problem.** Inequality (5) restricts edges whose two arrival dates are known to exist. It gives no direct bound on the number of edges where only one path reaches 1. A next question is whether the arithmetic restrictions on the time differences can be combined with counts that include unresolved paths.
