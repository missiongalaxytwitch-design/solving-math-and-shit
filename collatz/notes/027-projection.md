# Following both partners through several stretches

1 January 2027 · Working proof with integer checks · [Projection checks](../checks/projection.py) · [Parity certificate](../checks/parity.cs) · [Log](../LOG.md)

Pick a total $S$ and two Collatz paths. How many distinct values $x$ in a given interval on the first path have $S-x$ on the second? [Note 025](025-parity.md) followed both numbers through one stretch of steps. There was a loss whenever just one partner had few odd steps.

Here we follow **both partners repeatedly**. After one stretch their new sum can vary. We keep an interval of possible sums and use the fact that different pairs still have different first coordinates and different second coordinates. This lets us repeat the argument without multiplying the losses from the individual sums.

## 1. Bounds

Use the shortcut map $T$, halving evens and taking $(3x+1)/2$ on odds. Each of $\mathcal X,\mathcal Y$ may be the states of a finite or infinite trajectory with distinct states, or the union of all positive periodic states. The sets may coincide. Let $I$ be an interval of $D$ consecutive integers. For an integer $S$ put

$$R_I(S)=\#\{x\in I\cap\mathcal X:S-x\in\mathcal Y\}.$$

The table gives uniform bounds of the form $O(D^e)$.

| Input | Exponent in Note 025 | Exponent here |
|---|---:|---:|
| Elementary interval estimate with integer certificate | 0.9261 | **0.91584** |
| Assuming the visit estimate in Plasma L15440 | 0.90487 | **0.90437** |

The external assumption in the second row is discussed in [Note 025, §5](025-parity.md#5-applying-both-counts-to-orbit-pairs). Its full chain of dependencies has not been independently checked here.

**Near matches.** Suppose each coordinate ranges over its own interval of $D$ integers and all sums lie in a common interval of at most $\lceil D^{1/50}\rceil$ integers. For any selection with no repeated first coordinate and no repeated second coordinate, the number of pairs is $O(D^{0.92609})$ using the first row's inputs. We call such a selection a matching. The restriction is automatic for a single exact sum.

## 2. Numerical inputs

All logs are binary. Write $\lambda=\log 3$, $b=13/8$ and $\rho=3452463/10^6$. We use two bounds.

* Each allowed set meets any interval of $J$ consecutive integers in $O(J^h)$ states. For the elementary version use $h=17047/17945$. For the conditional version use $h=0.905947$.
* For integers $A$, $k\ge0$ and $d\ge0$,

$$
\sum_{y\bmod 2^d} b^{P_d(y)+P_d(A-3^ky)}\le 2\rho^d, \tag{1}
$$

where $P_d$ counts odd departures.

For the first bound use the elementary induction in [Note 025, §4](025-parity.md#4-a-bound-on-visits-to-an-interval) with cutoff $\eta=306/485$ instead of $0.6309$. It needs $\eta\lambda<1$ and $\log(2.71)-\eta\log(1.71)<h$. The [script](../checks/projection.py) checks both using integer powers. For the second bound the vector in [Note 025, §2](025-parity.md#2-counting-pairs-of-parity-words) handles **all** intercepts and powers of three from the outset. Its verified maximum ratio rounded upwards to six decimals is $\rho$, and its maximum entry is less than twice its minimum.

Use the rational upper bounds

$$
c=\frac{2593/1636}{1756/2507}>\frac{\lambda}{\log b},
\qquad L=\frac{3005}{1681}>\log\rho.
$$

In particular $c(L-1)<2$.

## 3. What is kept at each stage

Fix a row of the next table. We will rule out matchings of at least $D^e$ members for arbitrarily large $D$. Let $m=\lceil\log D\rceil$ and put $H=e/h$.

| Visit exponent $h$ | Initial sum exponent $w_0$ | Target $e$ | Rounds |
|---:|---:|---:|---:|
| $17047/17945$ | 0 | 0.91584 | 9 |
| $0.905947$ | 0 | 0.90437 | 5 |
| $17047/17945$ | 0.02 | 0.92609 | 8 |

Start with a matching of $\lceil D^e\rceil$ pairs, removing any excess. For exact sums both coordinates lie in intervals of length $D$, namely $I$ and $S-I$. At each stage we maintain a matching of size $2^{em+o(m)}$, with the following parameters.

1. The two coordinates lie in intervals of lengths at most $2^{sm+o(m)}$ and $2^{tm+o(m)}$, with $s\ge t$. The labels $s,t$ are upper bounds, bounded independently of $m$ at each fixed stage. They may depend on $m$.
2. The integer $x+3^k y$ ranges in an interval of length at most $2^{wm+o(m)}$, where $k$ is a nonnegative integer, $s-t=k\lambda/m$ and $w\le s-H+o(1)$.

Initially $s=t=1$, $k=0$ and $w=w_0$. Every row satisfies $w_0\le1-H$. At every stage the interval visit estimate and distinct coordinates require

$$s,t\ge H-o(1).\tag{2}$$

The proof uses only a fixed number of rounds. Concretely, we can allow errors $O(\sqrt m)$ in each log length and log cardinality below. Their constants may depend on the round. We lose polynomial factors in cardinality, and we keep each coordinate on its own trajectory, swapping the two when necessary.

## 4. One round of the argument

Take $d=\lfloor tm\rfloor$. Remove pairs using the last $d$ states of either finite trajectory, losing at most $2d$ pairs by matching. For every $0\le r\le d$, shifting both coordinates forward by $r$ steps now preserves distinctness on each side and membership in the corresponding sets. This also holds on the periodic set, where $T$ is a permutation.

**A lower bound along every prefix.** We can discard a negligible fraction to ensure, simultaneously for $0\le r\le d$,

$$
sm+\lambda P_r(x)-r\ge Hm-O(\sqrt m),\qquad
tm+\lambda P_r(y)-r\ge Hm-O(\sqrt m). \tag{3}
$$

For example, fix $r$ and $j=P_r(x)$. The affine formula in Note 025 puts all these images $T^r(x)$ in an interval of length at most

$$2^{sm+\lambda j-r+O(\sqrt m)}.$$

Indeed the initial length is multiplied by $3^j/2^r$ and the variation of offsets is at most $3^j$, absorbed since $r\le sm$. The images are distinct. If $sm+\lambda j-r<Hm-C\sqrt m$, the visit estimate bounds the number of such pairs by $2^{em-\Omega(\sqrt m)}$, with the saving made arbitrarily large on the $\sqrt m$ scale by choosing $C$ large enough. There are $O(m^2)$ classes to discard on each side. The matching before this discard has size at least $2^{em}/m^{O(1)}$, since each previous round only removed a vanishing fraction and selected one of polynomially many classes.

Next fix $p=P_d(x)$ and $q=P_d(y)$ by retaining a most frequent pair of counts. This costs at most a factor $(d+1)^2$.

**A joint upper bound.** For each possible integer $A=x+3^k y$, take $y$ as the free residue in (1). Its interval has at most $2^{O(\sqrt m)}$ representatives per residue modulo $2^d$. For each $y$ and $A$ there is at most one $x$. Hence

$$em\le wm+Ltm-(p+q)\log b+O(\sqrt m). \tag{4}$$

Set $u=T^d(x)$, $v=T^d(y)$ and define the new length exponents before reordering by

$$s'=s+\frac{\lambda p-d}{m},\qquad
t'=t+\frac{\lambda q-d}{m}.$$

The common-slope bound just used gives the required coordinate intervals. From (4),

$$s'+t'\le s-t+c(w+Lt-e)+o(1).\tag{5}$$

Rounding $d$ costs $O(1/m)$ here. The substitution of the upper bound $c$ is valid since $w+Lt-e$ is nonnegative up to $o(1)$ by (4).

**The new interval of sums.** Write $u=3^p2^{-d}x+E_x$, $v=3^q2^{-d}y+E_y$. Every odd departure at date $r<d$ in $x$ contributes

$$
2^{r-d}3^{p-P_r(x)-1}
$$

to $E_x$. By (3) the logarithm of this term is at most $(s'-H)m+O(\sqrt m)$. Summing over at most $d$ dates and using the corresponding estimate for $y$ gives

$$0\le E_x\le2^{(s'-H)m+O(\sqrt m)},\qquad
0\le E_y\le2^{(t'-H)m+O(\sqrt m)}.$$

Set $j=k+p-q$. We have the exact relation

$$
u+3^j v=\frac{3^p}{2^d}(x+3^k y)+E_x+3^jE_y.
$$

The first term varies by at most $2^{(s'-H)m+O(\sqrt m)}$ since $w\le s-H$ up to the allowed error. The two other terms satisfy that same bound because $j\lambda=(s'-t')m$. If $j\ge0$, keep the displayed orientation. If $j<0$, multiply by $3^{-j}$ and swap to $v+3^{-j}u$. The logarithmic width exponent then becomes at most $t'-H+O(1/\sqrt m)$. In either case the sums are integers after reordering. Rounding the interval to contain those integers costs only the allowed error, by (3) at $r=d$.

This restores both requirements in §3. In particular the new sums use one common interval. We do **not** select a single sum when passing to the next round.

## 5. Why the widths become impossible

Put $Z=s+t$. The initial $s=t=1$ and (5) give $Z_1\le c(w_0+L-e)+o(1)$. At every subsequent round use $w\le s-H+o(1)$ to get

$$
\begin{aligned}
Z_{\rm next}&\le (1+c)Z+(cL-2-c)t-c(H+e)+o(1)\\
&\le (1+c)Z-(2+2c-cL)H-ce+o(1).
\end{aligned}
$$

The second line follows from (2) and the negative coefficient of $t$. The affine upper bound has fixed point

$$Z_*=e+(2+2/c-L)H.$$

Whenever

$$e>\frac{c(L+w_0)}{1+c+(2+2/c-L)/h},\tag{6}$$

the first upper bound starts strictly below $Z_*$. Each further application multiplies its deficit from $Z_*$ by $1+c$ up to $o(1)$. Thus a fixed finite number of rounds gives $Z<2H$ by a fixed margin, contradicting (2).

In the table's order, the upper bounds fall below $2H$ by more than $0.026$, $0.0028$ and $0.039$ respectively before adding the vanishing error terms. This proves the stated bounds. For a single sum one can use any fixed exponent strictly above the right side of (6) with $w_0=0$, using the trivial visit bound for $e>h$. We make no big-O claim at equality.

## 6. Reproduction and limits

Use a fresh PowerShell 7 session at the repository root with Python 3.9 or later. Keep assertions enabled.

```powershell
Add-Type -Path ./collatz/checks/parity.cs -CompilerOptions '/optimize+'
[ParityCertificate]::Main()
python -B collatz/checks/projection.py
```

The first program checks all 8,388,608 vector entries. Verify that the reported ceiling of the maximum ratio times one million is **3452463** or lower. The earlier program's pass threshold by itself is slightly looser.

The second program checks these comparisons exactly.

$$
\begin{aligned}
3^{1636}&<2^{2593},&
13^{2507}&>2^{9277},\\
3452463^{1681}&<10^{6\cdot1681}2^{3005},&
271^{485\cdot37}&<171^{306\cdot37}100^{179\cdot37}2^{460\cdot37+27}.
\end{aligned}
$$

It verifies all three round counts and margins with rational arithmetic. It also checks the affine relation, prefix error bounds and simultaneous interval widths on 18,507 examples at depths 1 through 6, including 2,550 swaps. The displayed decimals are for readability.

The proof controls how many pairs two sets can supply to a small interval of totals. It provides no mechanism forcing an escape or cycle to supply that many pairs. A further question is whether one can use the distribution of the possible sums inside their interval to improve (4).
