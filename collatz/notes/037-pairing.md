# A second pairing at the half-density boundary

1 January 2027 · Working proof · [Exact comparisons](../checks/pairing.js) · [Density limits](036-tiles.md) · [Log](../LOG.md)

At $H=3$, [Note 036](036-tiles.md) reduces the case of bounded $n-2A_n$ to concatenations of $10$ and $1100$. A positive integer path beginning such a run cannot start small, even if it only has to maintain that structure for a finite time.

**Finite bound.** Suppose the first 121,601 labels in the integer coordinates of Note 036 agree with a prefix of a concatenation of $10$ and $1100$. Then the actual shortcut state at the beginning of this run exceeds $2^{9486}$. Each label specifies a four-step block. There is no estimate here on how long an orbit might take to reach the run.

## 1. Pairing at the boundary

Use $16m_{i+1}=27m_i+2+\epsilon_i$ and $x_i=9m_i-1$ with positive integer states. The first label is one. Discard it and group the remaining labels two at a time. Each boundary between tiles contributes $01$, and each longer tile has an internal $10$ between two boundaries. Hence $10$ pairs are never adjacent. Conversely, starting with a one, read each $01$ as ending one tile and starting the next. Between successive boundaries there is either nothing extra or a single $10$, giving precisely the two tiles. The first tile works the same way.

Set $n_i=m_{1+2i}$ and let $\eta_i=1$ for $10$, zero for $01$. Composing the two label steps gives
$$
256 n_{i+1}=729 n_i+102+11\eta_i,\qquad \eta_i\eta_{i+1}=0 .
$$
This holds for the available 60,800 pairs, with the product restriction wherever both indices exist.

Put $P=729$, $Q=256$, $B=P/Q$, $g=\log_2 B$, and
$$
s_i=99\eta_i-29,\qquad Y_i=46827 n_i+10417,\qquad h=\log_2(Y_0+770).
$$
Then $QY_{i+1}=PY_i+5203s_i$. Since $|s_i|\le70$ and $5203\cdot70=770(P-Q)$, iteration gives
$$
(Y_0-770)B^i\le Y_i\le (Y_0+770)B^i,\qquad Y_0\ge3\cdot770. \tag{1}
$$

## 2. Determinants with no adjacent ones

Consider a $k$ by $k$ matrix whose columns are contiguous segments of $s$, possibly with different starting indices. Each entry is $-29$ or $70$, so subtracting the first row from every other row proves that the determinant is divisible by $99^{k-1}$.

Put $v=29/70$. Working from the last row upwards, add $v$ times the preceding row to each row except the first. This preserves the determinant. For two successive bits $x,y$ in a column, the new entry divided by 99 is $y-v(1-x)$. Since $xy=0$, its square is
$$
v^2+(1-2v)y-v^2x\le v^2+v^2(y-x).
$$
Here $1-2v\le v^2$. Summing makes the differences telescope. The first entry after division by 99 has square at most $(70/99)^2<1/2$. Hence the new column has squared norm at most $99^2(kv^2+1/2)$ before division.

By Hadamard's inequality, using $(1+1/(2kv^2))^{k/2}\le\exp(1/(4v^2))<8$, the original determinant is bounded in absolute value by
$$
8(99v)^k k^{k/2}. \tag{2}
$$
If one column instead has arbitrary entries bounded by $V$ in magnitude, its transformed length is at most $2\sqrt k V$, giving the bound
$$
16(99v)^{k-1} k^{k/2} V. \tag{3}
$$
These estimates exploit the order of the choices. Simply bounding every entry by 70 loses the gain.

## 3. From determinants to the initial state

Use the proof of [Note 034, §3](034-heights.md#3-proof-of-the-test), adapted below for these new entries. Set
$$
M=6920,\qquad T=30400,\qquad w=1.27.
$$
We have $v<2^{-w}$, $1.509<g<1.51$, $\log_2 M<12.758$ and $\log_2 T<14.892$ by integer powers. Suppose $h\le9500$. Let $m$ be the largest index through $T$ with nonsingular leading square $S_m=(s_{i+j})_{0\le i,j<m}$. It exists since neither possible first entry vanishes. Use $E$ for the forward shift.

**Large orders.** If $m\ge M$, choose $m-1$ pivot columns of the matrix $(s_{i+j})$ with $m-1$ rows and $m+1$ columns starting at zero. The two cofactor relations span its kernel. At least one corresponding polynomial $K$ has $(K(E)Y)_0\ne0$. Indeed, otherwise the state row through $Y_m$ is in the row span, so $Y_i=(U(E)s)_i$ for $0\le i\le m$ and $\deg U\le m-2$. Substituting $s=(QE-P)Y/5203$ yields the annihilator $5203-(QX-P)U(X)$ on these states. It is nonzero at $B$, has degree at most $m-1$ and, by applying $QE-P$, annihilates $s$ at the first $m$ positions. This contradicts invertibility.

Divide the cofactor relation by $99^{m-2}$. The result is integral, and (2) applied to each minor of order $m-1$ gives
$$
\|K\|_1\le m\cdot8\cdot99\,v^{m-1}m^{m/2}
\le m\,m^{m/2}2^{11-wm},
$$
since $8\cdot99/v<2^{11}$. The nonzero $(K(E)Y)_0$ is divisible by $Q^{m-1}$, since the filtered recurrence is homogeneous on the first $m-1$ rows. Thus (1) yields
$$
h\ge 8(m-1)-gm-\log_2 m-\tfrac m2\log_2 m+wm-11
>m(7.76-\tfrac12\log_2 m)-35.
$$
The last expression is concave on $[M,T]$ and exceeds 9500 at both endpoints, a contradiction.

**Small orders.** If $m<M$, the monic order-$m$ recurrence obtained from $S_m$ holds on the first $T$ rows of $s$. The argument in Note 034 uses only that a first failure at $k<T$ makes $S_{k+1}$ nonsingular by column elimination. On clearing its denominator by $\det S_m$, the coefficient norm is at most $(m+1)70^m m^{m/2}$ by ordinary Hadamard. The recurrence holds on $Y$ too, since its first filtered value is divisible by $Q^T$ and has logarithmic size, if nonzero, bounded by
$$
9500+1.51M+13+M(7+12.758/2)<8T.
$$
Here $\log_2 70<7$ and $M+1<2^{13}$. The homogeneous equation then propagates zero.

Interpolate $Y_i=\sum_{j<m}c_j s_{i+j}$ on the first $m$ rows. By the shared monic recurrence this persists through $T-1$. Estimate each numerator by (3) with $V=(Y_0+770)B^m$ and the denominator below by $99^{m-1}$. Then
$$
(Y_0-770)B^{T-1}\le Y_{T-1}
\le70\sum_j |c_j|
\le70m\cdot16\,v^{m-1}m^{m/2}(Y_0+770)B^m.
$$
The ratio $(Y_0+770)/(Y_0-770)$ is at most two. Since $2\cdot70\cdot16/v<2^{13}$, we must have
$$
1.509(T-1-M)<13+\log_2 M+M(\tfrac12\log_2 M-w).
$$
The left side exceeds 35,429 and the right side is below 35,381. This excludes the last case.

**Return to the start.** We have proved $h>9500$. As $Y_0+770=46827n_0+11187<2^{16}n_0$, it follows that $n_0>2^{9484}$. But $n_0=m_1=(27m_0+3)/16<2m_0$ and $x_0=9m_0-1\ge8m_0$. Therefore $x_0>2^{9486}$.

## 4. Checks and limits

Run **node collatz/checks/pairing.js**. The script checks the paired recurrence, local transformation, numerical constants and both determinant cases with integer arithmetic. It also checks all 8,190 nonempty tile lists of length at most twelve using one additional label to complete the final boundary.

The bound applies at the start of a specified finite pattern. It leaves larger starts untouched. A path whose deficit tends to infinity need not have such a long pattern at all. The remaining issue is whether the paired recurrence admits a positive integer solution with no consecutive ones for all time.
