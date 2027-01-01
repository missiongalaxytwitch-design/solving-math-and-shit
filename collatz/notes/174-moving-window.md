# When the destination moves along its orbit

1 January 2027 · Elementary proof · [Exact comparisons](../checks/moving-window.py) · [Log](../LOG.md)

[Note 172](172-shifted-times.md) found that one clock shift makes any fixed finite list of narrow arrival counts agree for the $3x+1$ and $3x-1$ rules. What if the destination itself follows the rule we are testing?

For the usual rule, at most logarithmically many levels can register together. For the minus rule starting at 1, **every level in any finite range can register together**. The separation survives optimization over the starting date. It does not exclude another positive cycle of the plus rule.

## 1. The moving test

Use $T_\sigma(x)=x/2$ for even $x$ and $(3x+\sigma)/2$ for odd $x$, with $\sigma=+1$ or $-1$. Start at any positive $y$ prime to three. Write $y_t=T_\sigma^t y$ and let $m$ count the odd departures before $t$. For each $m\ge0$ take the **first** such time $t$. All levels exist because a positive integer cannot halve forever.

Choose an initial odd count $j\ge2$ and an integer date $N$. At level $m$, use the width-one arrival test of Note 172 with target $y_t$, odd count $h=j+m$ and date $n=N+t$. Require $n\ge\lceil h\log_2 3\rceil+2$ at every tested level. A hit means that some positive start $x$ prime to three first reaches $y_t$ in $n$ steps with $h$ odd departures, stays above $y_t$ until then, and satisfies
$$
                   0<\sigma(2^n y_t/3^h-x)<1 .
$$

Allow a different start at each hit. Let $F_\sigma(y,j,M)$ be the maximum number of hit levels from 0 through $M$ with a **common** $N$.

Writing $\log^* M$ for the number of iterated binary logarithms needed to get down to at most one, we obtain

$$
\begin{aligned}
 F_+(y,j,M)&=O_y(1+\log(M+1)) &&\text{uniformly in } j,\\
 F_+(y,j,M)&\asymp_{y,j} 1+\log^*(M+1)
                    &&\text{if the orbit is eventually periodic},\\
 F_-(1,j,M)&=M+1 .
\end{aligned}                                                       \tag{1}
$$

The middle line applies to any start reaching 1 and also to any start entering a hypothetical extra cycle.

## 2. A divisibility condition for two hits

Put $R_m=2^{t-m}y_t$. This value is unchanged during a run of halvings. Using either of the two possible coefficients from Note 172 §2 gives a choice $d\in\{0,1\}$ with

$$
 U=\frac{2^{N-j+d}R_m+\sigma}{3^{j+m}}\in\mathbb Z,\qquad
                  x=2^{j+m-d}U-\sigma,\qquad 3\nmid x .             \tag{2}
$$

The conditions are also sufficient. In particular we may ensure the unit condition by making $U$ divisible by three. For fixed $d$, exactly two lifts of the congruence modulo $3^{j+m}$ to modulus $3^{j+m+1}$ are allowed. This tests the same four clock classes throughout any halving run, provided the dates are sufficiently late.

If $r<s$ are hits with labels $d_r,d_s$, then
$$
               3^{j+r}\mid 2^{d_s}R_s-2^{d_r}R_r .                 \tag{3}
$$

For the plus rule each odd step at $v$ multiplies $R$ by $(3+1/v)/2\in(3/2,2]$. Thus $R_s\le 2^s y$. If $s\ge r+2$ the difference in (3) is strictly positive, even with the unfavorable labels. It follows that
$$
         3^{j+r}\le2^{s+1}y,\qquad
         s\ge(j+r)\log_2 3-\log_2(2y).                             \tag{4}
$$

Split the hit indices by parity to ensure this spacing. Beyond a fixed initial index depending only on $y$, successive indices in each list grow by at least a fixed factor greater than one. This gives the first line of (1).

For a nonrepeating path [Note 107 §2](107-density.md) gives $\sum_t1/y_t<\infty$. Multiplying the odd ratios now gives $R_s\ll_y(3/2)^s$. In this case (4) strengthens to

$$
                    s\ge\frac{\log 3}{\log(3/2)}(j+r)-O_y(1),
$$

with coefficient about $2.71$. This extra observation is unnecessary for (1).

## 3. The cycle case

Suppose the orbit enters a cycle containing $a$ odd and $e$ even departures per lap. Both are positive. A positive integer cannot remain odd forever under $T_+$, since an odd step multiplies the site plus one by $3/2$. After the transient, $R_{r+a}=2^e R_r$. Group the hits by level modulo $a$ and by label $d$. If $s=r+la$ is a later hit in the same group, (3) implies

$$
                2\cdot3^{j+r-1}\mid le .
$$

Here $R_r$ is prime to three and the order of 2 modulo $3^{j+r}$ is $2\cdot3^{j+r-1}$. Thus $s-r\ge (2a/e)3^{j+r-1}$. Each group has at most $O_{y,j}(1+\log^*(M+1))$ hits, since every sufficiently late index is at least two to the power of the preceding one.

For the lower bound start with any level $r_0$ on the cycle. Recursively take
$$
                   r_{i+1}=r_i+2a\,3^{j+r_i}.
$$
Now $R_{r_{i+1}}\equiv R_{r_i}\bmod 3^{j+r_i+1}$. For the last chosen level $r_k\le M$ choose $N$ arbitrarily late with
$$
                 2^{N-j}R_{r_k}\equiv-1\pmod{3^{j+r_k+1}} .
$$
This is possible because 2 generates the units. The same congruence holds at each earlier chosen level with its corresponding modulus. Equation (2) works with $d=0$ and $3\mid U$ throughout. The number of chosen levels has order at least $\log^*(M+1)$ up to constants and an additive constant. Indeed for large $r_i$ we have $r_{i+1}\le 2^{2^{r_i}}$, so each step adds at most two to the iterated logarithm. This proves the middle line of (1), absorbing the bounded range by the existence of a hit at level zero.

For the minus rule at 1 all sites equal 1 and $R_m=1$. Choose $N-j$ to be any sufficiently large multiple of $2\cdot3^{j+M}$. Then (2) works at every level with $d=0$ and $3\mid U$. This proves the last line.

## 4. A finite exact maximum

For each possible last hit, try all four allowed classes of $2^{N-j}$ from (2). Reducing that class to every earlier modulus determines every earlier hit. Each proposed class occurs for arbitrarily large $N$. Considering the actual last hit of a maximizing choice proves the search exact without enumerating the entire largest period.

Run **python collatz/checks/moving-window.py**. With $j=2$, $M=512$ the maxima include the following.

| Rule | Start | Maximum | One set of levels |
|---|---:|---:|---|
| Plus | 1 | 4 | 0, 1, 18, 19 |
| Plus | 5 | 5 | 0, 2, 3, 164, 165 |
| Plus | 41 | 4 | 0, 3, 63, 64 |
| Plus | 9,257 | 3 | 0, 97, 98 |
| Minus | 1 | 513 | All levels |

The check also compares 17,424 direct candidate trajectories with the congruence test and checks 5,442 separated hit pairs. An early test incorrectly used the order at the lifted modulus for two hits with the same label. The lift choices may differ. The correct common modulus is the one in (3), as used in the final program and proof.

A uniform bound on $F_+(y,j,M)$ independent of $M$ for even one fixed pair $y,j$ would disprove convergence for that $y$. A proof of growth faster than the cycle bound would do the same. The finite table establishes neither.
