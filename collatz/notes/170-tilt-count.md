# A second count after the first parity word

1 January 2027 · Working proof using Note 155 · [Exact checks](../checks/tilt-count.py) · [Log](../LOG.md)

An integer can pass a test for slow descent through its first several steps and then fall immediately. We count how many different starting words can reach the same endpoint and make the endpoint pass a further test. Repeating this comparison gives bounds for the whole positive half-line. The calculation uses a finite number of inequalities that each hold at arbitrary input length.

There are two applications. We can shrink the graph of [Note 169](169-head-network.md). We can also bound a single sum over **every odd level at once** in the smaller-visitor test for escape, without a growth hypothesis on the component.

## 1. Results

Use $T(2v)=v$, $T(2v+1)=3v+2$ and base-two logarithms, with $\theta=\log 3$. For fixed $a>0$ let
$$
      D_a(x)=\min_{t\ge0} 2^{at}T^t x,\qquad
      \Lambda_a(x)=T^{t_*}x
$$
where $t_*$ is the earliest minimizer. The minimum is attained because all sites are positive. We call $x$ a head for $a$ when $D_a(x)=x$. The original heads in [Note 044](044-heads.md) use $a=1/16$.

For each row below,
$$
 \boxed{\displaystyle
  \#\{x\le X:D_a(x)=x\}\ll X^d,\qquad
       \sum_{x\ge1}\frac{D_a(x)^p}{x^2}<\infty\quad (0<p<2-d).}       \tag{1}
$$

| $a$ | $d$ | One admissible $p$ |
|---|---:|---:|
| $1/16$ | 0.97181 | 1.0281 |
| $1/64$ | 0.95570 | 1.0442 |
| 0.03462 | 0.96249 | 1.0375 |

The count includes multiples of three. At $a=1/16$ the earlier estimate $O(X^{1-1/42})$ used only one initial parity word. At $a=0.03462$ we will use the moment to control the smallest representatives of the different levels of a hypothetical escape. In particular, with the definitions in §5, its visitor probabilities satisfy
$$
               \sum_{R\ge1} M_R^{1.0375} p_R < \infty.             \tag{2}
$$
The old comparison $p_R\ll\sum_{r(x)=R}W(x)^{-2}$ alone would give this argument for exponents less than 1 by replacing $M_R$ with $W(x)$. The extra power uses the forward descent test.

**Status.** The main input is the weighted inverse-word estimate of [Note 155 (2)](155-entropy-split.md), which develops the argument of [Plasma L14301](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index.md). The graph and escape applications have additional inputs stated below. The calculations check constants and finite identities. They do not verify the asymptotic input or establish Collatz.

## 2. Multiplicities at a fixed endpoint

Write $J_m(x)$ for the number of odd departures in $m$ steps. Set
$$
       N_{m,j}(y)=\#\{1\le x\le 2^m:J_m(x)=j,\ T^m x=y\}.
$$
For each such start, $1\le y\le3^j$. Indeed after $i$ steps an upper bound is $2^{m-i}3^{J_i(x)}$. Before the final step the bound is even, so an odd input is at least one below it. This proves the induction including the extra 1 in the odd rule.

For $q>1$, $z>1$, $\lambda=1-1/q$, take
$$
 f>\max\left\{q^{-1}\log(1+z^q),\
                         \log(1+z3^{-\lambda})\right\}.
$$
Uniformly in $0\le j\le m$,
$$
                  \|N_{m,j}\|_{\ell^q}\ll_{q,z,f}2^{fm}z^{-j} .       \tag{3}
$$
The norm uses counting measure. A reversed parity word with $j$ odd steps can be used on just one residue modulo $3^j$. In $1,\ldots,3^j$ that residue occurs once. For any word and endpoint there is at most one start. This is why the residue estimate controls the integer multiplicities here.

For the detailed reduction fix a large block length $L$. Partition the reverse word into these blocks and possibly a shorter final block. Fix the odd count $k$ separately on each block of length $e$, giving each word there weight $z^k$. For this count pattern Note 155 (2), after taking the $q$th root, gives an upper bound of $2^{o(m)}$ times the product of the factors
$$
       z^k \max\left\{\binom ek^{1/q},\
                                   3^{-\lambda k}\binom ek\right\}.
$$
The first alternative is at most $(1+z^q)^{e/q}$ and the second at most $(1+z3^{-\lambda})^e$ by the binomial theorem. Sum the norms by the triangle inequality over at most $(L+1)^{m/L+1}$ count patterns of total $j$. First choose $L$ so that the rate $\log(L+1)/L$ fits within half the strict slack in $f$. Then keep $L$ fixed as $m$ grows, as required for the uniform error of Note 155. This bounds the norm of $z^jN_{m,j}$ and proves (3).

## 3. Iterating the count

For real $l$ and integer $m\ge0$ put
$$
         U(m,l)=\#\{1\le x\le2^m:D_a(x)\ge2^l\}.
$$
Begin with $U(m,l)\le2^{Am-Bl}$ for $A=1,B=0$. Suppose we have such a bound up to a fixed constant, with $A\ge1$ and $B\ge0$. For $y=T^m x$ and $j=J_m(x)$ a counted start has
$$
       2^l\le D_a(x)\le 2^{am}D_a(y)\le 2^{am}3^j.
$$
So $j\ge(l-am)/\theta$. At this $j$ at most $U(\lceil\theta j\rceil,l-am)$ distinct positive endpoints qualify. Hölder's inequality with (3) yields
$$
 U(m,l)\ll 2^{fm-\lambda B(l-am)}
       \sum_{\substack{0\le j\le m\\ j\ge (l-am)/\theta}}
                  2^{-j(\log z-\lambda\theta A)} .                 \tag{4}
$$
Rounding up the height costs a bounded factor.

If $g=\log z/\theta>\lambda A$, this is a decreasing geometric sum. Using $(l-am)/\theta$ as the lower endpoint is valid even if it is negative, since this only increases the bound. The new estimate is
$$
         U(m,l)\ll 2^{A'm-B'l},\qquad
         B'=g-\lambda(A-B),\qquad A'=f+aB'.                       \tag{5}
$$
The constants may change each time. We use only six iterations. In terms of $d_j=A_j-B_j$ this is
$$
             d_0=1,\qquad d_{j+1}=f-(1-a)(g-\lambda d_j).
$$

| $a$ | $q$ | $z$ | $f$ | Upper bound on $d_6$ |
|---|---|---:|---:|---:|
| $1/16$ | $5/4$ | 1.651 | 1.217434 | 0.971792914 |
| $1/64$ | $8/7$ | 1.619 | 1.269803 | 0.955689049 |
| 0.03462 | $7/6$ | 1.626 | 1.256906 | 0.962472952 |

Every row has $f>1$, $f+ag<1.35$, $1>g>1.35\lambda$ and $0<a<1$. These give $1\le A_j<1.35$, $0\le B_j<1$ by induction, so every geometric estimate is valid.

In the octave $2^{m-1}<x\le2^m$ heads satisfy $D_a(x)>2^{m-1}$. Equation (5) bounds their count by $O(2^{d_6m})$. For the moment take $1<p<2-d$, where $d$ is the slightly larger exponent of §1. Group by $2^l\le D_a(x)<2^{l+1}$, with integer $0\le l\le m$. This octave contributes at most
$$
        C_p 2^{(A_6-2)m}\sum_{l=0}^m 2^{(p-B_6)l}
                   \ll_p 2^{(p+d_6-2)m}.
$$
This is summable. Smaller positive powers follow by $D_a(x)\ge1$. This proves (1).

## 4. Fewer vertices in the tripling graph

In Note 169 keep the original definition of a head and replace the vertex cutoff $k^{43}$ by **$k^{36}$**. The claim about routing between every fixed pair of distinct unit heads still holds.

Here are the changes. Summing reciprocal head weights over octaves starting at $Y$ now gives $O(Y^{-\eta})$, $\eta=1-0.97181=0.02819$. The strict-arrival upper bound from [Note 106 §7](106-layer.md) gives the same exponent for the proportion of starts with $\Lambda_a(x)>Y$ as in Note 169 (4). Keep the auxiliary threshold $S=i^{100}$. Its omitted probability is $O(i^{-100\eta})=O(i^{-2})$. The residue and meeting estimates are unchanged. The lost capacity with cutoff $R=k^{36}$ is
$$
                   O(kR^{-\eta}+k^{-3/2})=o(1)
$$
since $36\eta>1$.

There is a variant using **different heads**. Set $a=1/64$ and take cutoff $k^{23}$, since $23(1-0.95570)>1$. Note 106 supplies the same strict-arrival upper and lower estimates with this parameter. In Note 169 §2 choose the fixed lift $y=2^h u$ so that $y-1/(3(2^a-1))>2^{ah}u$ for each fixed endpoint $u$. Thus the required two colors again have mass bounded below. The argument after the supply step uses only that defects of the first marked visit lie below the polynomial cutoff. It applies unchanged. This variant concerns any two fixed unit heads for the new tilt. The large enumeration of edges remains in both variants.

## 5. A bound across all levels of one escape

Suppose there is an escaping component, meaning a class of paths which meet each other and never repeat. Use
$$
       W(x)=x\prod_{v\ \mathrm{odd\ departure\ from}\ x}
                       \left(1+\frac1{3v}\right).
$$
By [Note 107 §2](107-density.md), $x\le W(x)\ll x$ on these paths. Also
$$
                W(T^t x)=3^{J_t(x)}2^{-t} W(x).
$$
Fix the anchor $b$ minimizing $(W(b),b)$ lexicographically. The level $r(x)$ is the number of odd departures from $x$ to a meeting with $b$ minus the number from $b$ to that meeting. Nonrepetition makes the difference independent of the meeting. Let
$$
             M_R=\min_{\substack{x\ \mathrm{odd}\\r(x)=R}}W(x).
$$
These minima exist. The forward path supplies arbitrarily low levels at odd units, and there are odd unit predecessors of every odd unit. Bounded $W$ permits only finitely many integers.

In the visitor test of [Note 131 §§1–2](131-offsets.md), $p_R$ is the supremum over $t\ge0$ of the relative density, among $n\equiv b\bmod 2^t3^R$, that a smaller positive start ever visits $T^t n$. We use its upper bound
$$
               p_R\le W(b)^2
                  \sum_{\substack{x\ \mathrm{odd}\\r(x)=R}}W(x)^{-2}.
                                                                  \tag{6}
$$
To connect (6) to (1), we claim for $a=0.03462$ that
$$
               M_{r(x)}\ll D_a(x)\qquad(x\text{ odd}).             \tag{7}
$$

Take the minimizing date $t$ for $x$, put $y=T^t x$ and $j=J_t(x)$. At $t=0$ use $M_{r(x)}\le W(x)\ll x$. Otherwise $y$ is odd, since the next halving would improve an even minimizer. It is a unit since $x$ starts odd. The positive additions in the affine formula give
$$
        2^{at}3^j2^{-t}x\le 2^{at}y\le x,\qquad
        \theta j\le(1-a)t.                                       \tag{8}
$$

We use the uniform inverse-cost result in [Note 146 §2](146-visitor-rates.md), developed from [Skryl's inverse entropy work](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md) in [Notes 053](053-carry.md) and [054](054-reserve.md). From any odd unit one can take $j$ inverse labels $u\mapsto (2^e u-1)/3$ of total cost at most $Kj+O(1)$ as long as $K>\kappa$, where
$$
           \kappa\log\kappa-(\kappa-1)\log(\kappa-1)=\theta .
$$
The bounded remainder comes from concatenating a fixed block of mean cost below $K$ and using unit steps of cost at most six for unused positions. The script verifies
$$
                   \kappa < K=1.6418 < \theta/(1-a).
$$
Starting at $y$, such a reverse path ends at an odd $w$ of level $r(x)$ because it restores exactly $j$ odd departures. Its cost can be less than the time originally spent. Using (8),
$$
      M_{r(x)}\le W(w)\ll 2^{(K-\theta)j}W(y)
                     \ll 2^{at}y=D_a(x).
$$
This proves (7).

Multiply (6) by $M_R^{1.0375}$ and sum. Each odd site appears at most once. By (7) and $W(x)\ge x$ the sum is at most a fixed multiple of
$$
                  W(b)^2\sum_{x\ge1}D_a(x)^{1.0375}/x^2,
$$
which is finite by (1). Hence (2) holds. It gives in particular $p_R=o(M_R^{-1.0375})$, while retaining the stronger summability assertion. This is compatible with the lower bound of order $M_R^{-2}$ from the smallest site in Note 131 (3). The weights have not forced a contradiction.

## 6. Reproduction

Run **python collatz/checks/tilt-count.py** with assertions enabled. The script encloses logarithms by summing 32 terms of the odd-power series for $\ln x$ at $(x-1)/(x+1)$ with a geometric remainder bound. Rational powers use outward bounds checked by integer powers. It checks (3)'s strict parameter inequalities, all six recursions and the two comparisons with $K$.

For each $1\le m\le14$ it also builds the entire table of pairs $(j,y)$ from forward starts and from the reverse-word residue formula independently. It compares the multiplicities and checks $D_a(x)\le 2^{am}D_a(y)\le 2^{am}3^j$ using integer powers for $a=1/16,1/64$. All 32,766 words and 65,532 comparisons passed.

| Steps | Occupied pairs | Largest multiplicity |
|---:|---:|---:|
| 6 | 38 | 4 |
| 10 | 438 | 10 |
| 14 | 5,425 | 29 |

The constant in (3) and the onset for the reduced graphs have not been estimated. The tests involve actual integer paths and do not simulate an escaping component.
