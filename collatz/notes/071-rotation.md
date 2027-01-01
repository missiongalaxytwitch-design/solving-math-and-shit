# Counting disagreements by a circle rotation

1 January 2027 · Working proof · [Checks](../checks/rotation.js) · [Log](../LOG.md)

Imagine coloring the integers with two colors, with equal colors required at both ends of each Collatz step. How often must two neighbors of the form $3b+1,3b+2$ disagree if both colors occur often? We give a local inequality. Counting *runs* of the rarer color lets us compare an irregular coloring with a regularly spaced grid.

## 1. A finite inequality

Use $T(2n)=n$, $T(2n+1)=3n+2$. Fix an integer $D\ge1$ and write
$$
        A_b=f(3b+1),\qquad C_b=f(3b+2),\qquad D\le b\le 6D
$$
for binary labels. Assume the four equalities
$$
 C_{2b}=A_b,\quad A_{2b+1}=C_b,\quad
 C_{3b}=A_{2b},\quad C_{3b+2}=C_{2b+1}                 \tag{1}
$$
for $b\ge D$ whenever both indices of the individual equality lie in range. These follow from two halving edges and the images of $6b+1,6b+5$ under the odd shortcut. Only these local equalities are used in §§1–4.

Let $E_b$ mean $A_b\ne C_b$. Let $K$ count the true $E_b$ in the **whole** range $[D,6D]$. Let $m$ be the smaller of the two color counts among the **second** entries $C_D,\ldots,C_{2D-1}$. For $m>0$ set $L=1+\lfloor\log_2 m\rfloor$ and $\theta=\log_2 3$.

**Theorem.** If $m>0$, for every reduced fraction $p/q$ with $q>0$ and $|q\theta-p|<1/q$,
$$
           \boxed{K\ \ge\ \min\left\{\frac{q}{312L},
                              \frac{m}{32q}\right\}.}             \tag{2}
$$

## 2. How many runs?

A boundary at $k$ means $C_{k-1}\ne C_k$. Begin with all such $k$ in $(D,2D]$. Following [Note 069 §3](069-annulus.md), try to triple each boundary index and then halve it until it returns to $(D,2D]$.

* If $E_k,E_{2k},E_{2k-1}$ are all false, (1) gives $C_{3k}=C_k$ and $C_{3k-1}=C_{k-1}$. For the latter use $b=k-1$ in the last equality. This step loses at most $3K$ initial indices.
* At a boundary $2D<j\le6D$, an odd index $j=2a+1$ requires $E_a$ or $E_j$. Otherwise $C_{j-1}=A_a=C_a=A_j=C_j$. At an even index $j=2a$ the boundary descends to $a$ unless $E_a$ or $E_{j-1}$ holds. Indeed $C_j=A_a$ and $A_{j-1}=C_{a-1}$. Each of the four tests, within its parity, can discard at most $K$ values of $j$.
* The two possible halving stages have $j=3k$ or $j=3k/2$. At most $8K$ more initial indices are lost. Call all discarded starting boundaries exceptions. There are at most $11K$.

The successful transitions $k\mapsto3k/2^h$, $h=1$ or $2$, are injective. Two different preimages would differ by a factor of two, impossible in this half-open band. Each transition strictly decreases $\nu_2(k)$, the exponent of two dividing $k$. Thus every boundary eventually reaches an exception. Since $m>0$ there is a boundary, so $K\ge1$.

There are at most $11KL$ boundaries with $\nu_2(k)<L$. Each reaches an exception in at most $L-1$ transitions, and at each distance an exception has at most one predecessor chain. Choose the less frequent color, breaking ties either way. Each interior run has two endpoints separated by at most $m<2^L$, so at least one endpoint has valuation below $L$. Different runs use different endpoints. There are at most two runs touching the ends of the list. Thus the number of runs is
$$
                       r\le11KL+2\le13KL.                    \tag{3}
$$

## 3. A nearly invariant coloring of a circle

Put $F(t)=C_{\lfloor t\rfloor}$ on $[D,6D)$. On $[D,2D)$ use the coordinate $x=\log_2(t/D)$ modulo 1. Adding $\theta$ on the circle corresponds to
$$
 R(t)=\begin{cases}3t/2 & t<4D/3,\\3t/4 & t\ge4D/3.\end{cases}
$$
We bound the ordinary length of the subset of $[D,2D)$ where $F(t)\ne F(R(t))$.

First compare with $F(3t)$. For $b=\lfloor t\rfloor$ the three thirds of the cell give the following tests. In each row equality holds if all the listed events are false.

| Index | Comparison with $C_b$ may fail only on |
| --- | --- |
| $3b$ | $E_{2b}, E_b$ |
| $3b+1$ | $E_{3b+1}, E_{4b+1}, E_b$ |
| $3b+2$ | $E_{2b+1}$ |

For the middle row use
$$
 C_{3b+1}=A_{3b+1}=C_{6b+2}=C_{4b+1}=A_{4b+1}=C_{2b}=A_b=C_b
$$
outside the listed exceptions. In each of the six tests the index is injective in $b$. The bad length is at most $6K/3=2K$.

Now compare $F(s)$ to $F(s/2)$ for $2D\le s<6D$. On cells with $\lfloor s\rfloor=2a$ a mismatch needs $E_a$, and on cells with $\lfloor s\rfloor=2a+1$ it needs $E_{2a+1}$. This costs length at most $2K$ in $s$. Take $s=3t$ on the whole interval, then $s=3t/2$ only for $t\ge4D/3$. The extra lengths in $t$ are at most $2K/3$ and $4K/3$. Total bad length is at most $4K$.

Let $S$ be the set of $x$ of the chosen minority color, with normalized circle measure $\alpha$. Write $\delta$ for the measure on which membership changes under one rotation. Since $dx=dt/(t\ln2)$,
$$
 \frac{m}{2D\ln2}\le\alpha\le\frac{m}{D\ln2}\le\frac{1}{2\ln2}<\frac34,
 \qquad \delta\le\frac{4K}{D\ln2}.                           \tag{4}
$$

## 4. Averaging over a grid

For every starting point $x$, the $q$ points $x+j\theta$ for $0\le j<q$ are within $1/q$ of the corresponding points $x+jp/q$ modulo 1. The latter form a regular grid. An interval of length $\ell$ can receive at most $q\ell+3$ hits, by extending it by $1/q$ on each side before counting grid points. Since $S$ is a union of $r$ intervals, there are at most $q\alpha+3r$ hits in $S$.

If $q\ge24r$, at least $q/8$ points miss $S$. Integrate over $x\in S$ and average over $j$. A change over $j$ steps costs measure at most $j\delta$ by rotation invariance of circle measure and the union bound. Thus
$$
                  \frac{\alpha}{8}\le\frac{q\delta}{2},
                 \qquad K\ge\frac{m}{32q}
$$
by (4). Otherwise $q<24r\le312KL$, proving (2).

## 5. From neighbor disagreements to tripling

Suppose additionally that $f$ agrees across all ordinary shortcut edges inside $[D/30000,2000000D]$. For **each** of the two ordered color pairs $(0,1),(1,0)$ there are at least
$$
                    K/1599864                                \tag{5}
$$
different $v\equiv5\bmod6$ in $(D/3000,400000D)$ with $(f(v),f(3v))$ that pair.

For each $E_b$ use the two directed routes between $3b+1$ and $3b+2$ in [Note 069 §2](069-annulus.md). On the route in the desired direction of color change, mark the first test $3v\to3v+1$ making that change. Recall that $f(3v+1)=f(v)$, so the test direction reads the ordered pair in reverse.

The second table contains $428+321=749$ test occurrences across all rows. For a given occurrence, one direction of the route uses it directly and the opposite direction uses a replacement from the first table, which has 2,135 test occurrences in total. Once we specify the occurrence and the direct or replacement choice, the output is strictly increasing in the original row parameter. For a replacement this follows by composing two increasing affine functions on the applicable subprogression. Hence one $v$ can be marked at most $749(1+2135)=1599864$ times for a fixed ordered pair. This proves (5).

## 6. Checks and limits

Run **node collatz/checks/rotation.js**. The script contracts exactly the edges (1) for $D=1,2,3,4$ and exhausts the 34,952 binary colorings up to complementation. It checks the boundary accounting, the mismatch length on the exact grid of thirds and (2) for eight rational approximations. For the indicator of ever visiting 5 it obtains the following counts.

| $D$ | $K$ | $m$ | Runs | Three times the mismatch length |
| ---: | ---: | ---: | ---: | ---: |
| 128 | 50 | 8 | 7 | 30 |
| 1,024 | 338 | 61 | 50 | 169 |
| 8,192 | 2,732 | 521 | 369 | 1,217 |

These are tests of the argument. The proof uses no random model of the colors. It gives a **necessary** pattern if two colors persist. It does not show that an orbit avoiding 1 exists or rule one out.
