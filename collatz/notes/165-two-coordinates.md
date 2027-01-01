# Two real coordinates cannot distinguish Collatz components by strict signs

1 January 2027 · Working proof · [Arithmetic checks](../checks/two-coordinates.js) · [Log](../LOG.md)

Write $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. A coloring $f$ of the positive integers takes values in $\{-1,+1\}$ and satisfies $f(T(n))=f(n)$. For a binary word $w$ let $A_w$ be the product of its digit matrices in reading order, with $A_\varnothing=I$. Write $[n]$ for the canonical binary expansion, most significant digit first, and define the row $x_n=uA_{[n]}$.

**Claim.** If $u,v,A_0,A_1$ are fixed real data in dimension at most two and
$$
x_n v\ne 0,\qquad f(n)=\operatorname{sgn}(x_n v)
$$
for all positive $n$, then $f$ is constant. We assume no uniform positive lower bound on the absolute scores. Thus a fixed pair of real two-dimensional binary digit matrices deciding the reach-1 label by strict sign would imply Collatz. The existence of such matrices is open.

## 1. Two inputs and some arithmetic

Assume $f$ is nonconstant. We use the following elementary facts about such a coloring proved in [Note 162 §§2–3](162-digit-matrices.md). Only the existence of a block at each width is needed.

- There are arbitrarily long consecutive intervals of a single color.
- Below each fixed canonical prefix, both colors occur among the extensions of every sufficiently large exact length.

For any $h$, an interval of length $2^{h+1}$ contains a full aligned block $[2^h m,2^h(m+1)-1]$ with $m\ge1$. Since appending zeros preserves the color, we can find a prefix below which **every** suffix of length at most $h$ gives one color. In particular no finite-state machine can compute $f$. Choose one canonical representative for every reachable state after the initial digit and take the maximum of their mixing thresholds in the second fact.

The following identities hold for all $n\ge1$.
$$
f(2n)=f(n),\quad f(2n+1)=f(3n+2),\quad f(4n+1)=f(3n+1).
$$
The last follows from two steps of $T$. Two special cases will matter.
$$
\begin{aligned}
f(4n+1)&=f(n) &&(n\ \text{odd}),\\
f(4n+3)&=f(2n+1) &&(8\mid n).
\end{aligned} \tag{1}
$$
For the first, apply odd invariance and remove a factor of two. For the second, write $n=8m$. The two paths are
$$
\begin{aligned}
32m+3&\to48m+5\to72m+8\to36m+4\to18m+2\to9m+1,\\
16m+1&\to24m+2\to12m+1\to18m+2\to9m+1.
\end{aligned}
$$

The special words also appear in [Note 163 §6](163-digit-tables.md). We include their implications here to handle the boundary cases of the two-dimensional argument.

**Three sufficient conditions.** Each of the following, by itself, forces constancy.

1. The second equality in (1) holds for all positive $n$. Use strong induction, reducing $4n+3$ to $2n+1$, $4n+1$ to $3n+1$, and evens by halving. The base $3$ follows the displayed first path at $m=0$.
2. $f(3n)=f(n)$ for all positive $n$. Only $n\equiv3\pmod4$ requires a new reduction. For such $n$ we have $T^2 n=(9n+5)/4$, so
   $$
   f(n)=f(9n+5)=f(6n+3)=f(2n+1).
   $$
   Here $T(6n+3)=9n+5$. If $n\equiv1\pmod3$, reduce $2n+1$ to $(2n+1)/3<n$. If $n\equiv0\pmod3$, reduce $n$ to $n/3$. If $n\equiv2\pmod3$, use $T((2n-1)/3)=n$ to reduce $n$ to $(2n-1)/3$.
3. The first equality in (1) holds for all positive $n$. Then $f(3n+1)=f(n)$ without a parity restriction, whence
   $$
   f(3n)=f(9n+1)=f(12n+1)=f(4n)=f(n).
   $$
   Apply condition 2.

In **any** dimension, suppose a digit $i$ has powers with $c_j A_i^{k_j}\to I$ for some positive $c_j$ and $k_j\to\infty$. For $i=0$, apply the second equality in (1) to $2^{k_j}n$. The signs of $x_n c_j A_0^{k_j} A_1^2 v$ and $x_n c_j A_0^{k_j} A_1 v$ agree for large $j$. Their limits are nonzero by hypothesis, so condition 1 holds. For $i=1$, apply the first equality in (1) to the odd prefix $[n]1^{k_j}$. Taking limits gives condition 3. In particular neither digit matrix can have square equal to a positive scalar times $I$.

## 2. Rank and invariant cones

No word product has rank zero, since a canonical prefix followed by that word would have score zero. A rank-one word $w$ would put every row after $w$ on the same line. Take arbitrarily deep one-color trees and first append $w$ within each. Every resulting row is a nonzero multiple of the fixed row $x_1 A_w$. Thus the fixed prefix $[1]w$ has one-color levels of unbounded depth, contradicting the second input. This also rules out dimension one, by taking $w$ empty there. Both digit matrices in dimension two are therefore invertible.

First suppose the two matrices have no common real invariant line for their right action on rows. Consider the closed convex cone
$$
K=\{z\in\mathbb R^{1\times 2}: z A_w v\ge0\ \text{for every finite word } w\}.
$$
It is invariant under both digit maps. It contains no line. Indeed the annihilator of the columns $A_w v$ is an invariant row subspace, and it cannot be the whole plane because $v\ne0$. By the hypothesis on invariant lines it is zero.

Take a sequence of one-color trees of increasing depth, pass to a subsequence of common sign $\sigma$, and normalize their initial rows to Euclidean norm one, multiplying by $\sigma$. Some subsequence tends to a unit row $r$. Every fixed continuation gives nonnegative score at $r$, so $r\in K$. The orbit $r A_w$ spans the plane, since its span is invariant. Thus $K$ has interior.

Every nonzero $r A_w$ lies on the boundary of $K$. It is the limit of the corresponding signed and scaled rows after $w$, each outside $K$ since each corresponding prefix admits both signs among its descendants. Invertibility ensures that none of the limiting rows vanish. A closed pointed convex cone with interior in the plane has exactly two boundary rays. Both occur in the orbit since it spans the plane. Each digit sends these rays into the same two rays and permutes them by invertibility. At least one digit interchanges them, since otherwise both rays span common invariant lines. In a basis along the rays, that digit has positive off-diagonal entries and zero diagonal, so its square is a positive scalar multiple of $I$. Section 1 gives the contradiction.

## 3. A common invariant line

Choose row coordinates in which the common invariant line is $y=0$. If $x_1$ lies on it, all subsequent rows stay there and the sign is computed by a finite machine tracking the sign of a scalar. Otherwise all reachable rows have $y\ne0$ by invertibility. If the score functional vanishes on the line, its sign depends only on the sign of $y$ and again a finite machine suffices.

In the remaining case take the first coordinate to be the score functional itself. Write a row as $(yt,y)$ and set $p=\operatorname{sgn}(y)$. Each digit acts by
$$
t\mapsto F_i(t)=a_i t+b_i,\qquad p\mapsto\epsilon_i p,
\qquad a_i\ne0,\quad\epsilon_i\in\{-1,+1\}.
$$
Indeed the second coordinate is multiplied by a fixed nonzero scalar, and the first is a linear combination of the two. At every reachable state $(t_n,p_n)$ we have $t_n\ne0$ and $f(n)=p_n\operatorname{sgn}(t_n)$.

Write $\alpha=a_0,\ \beta=a_1$. The cases $\alpha=-1$ and $(\alpha,b_0)=(1,0)$ give a projective involution, so $A_0^2$ is a positive scalar multiple of $I$. If $\alpha=1$ and $b_0\ne0$, then $F_0^{2k}(t)$ eventually has sign $\operatorname{sgn}(b_0)$ at each $t$. Appending $2k$ zeros preserves both $p_n$ and $f(n)$, making $f(n)=p_n\operatorname{sgn}(b_0)$ finite-state.

### 3.1. Expansion by zero, $|\alpha|>1$

Let $q=b_0/(1-\alpha)$, so $F_0^k(t)=q+\alpha^k(t-q)$. If every reachable $t_n=q$, the sign is finite-state. Otherwise there are reachable coordinates of arbitrarily large magnitude, and appending a one shows this also holds among odd prefixes since $\beta\ne0$.

For large $|t|$, the ratio of output signs after appending digit $i$ to the sign before appending it is $\epsilon_i\operatorname{sgn}(a_i)$. Zero preserves the sign, so $\epsilon_0\operatorname{sgn}(\alpha)=1$. At large odd prefixes, appending $01$ preserves the sign by (1), and the intermediate coordinate $F_0(t)$ also has large magnitude. Hence $\epsilon_1\operatorname{sgn}(\beta)=1$.

For each $n$ with $t_n\ne q$ the coordinate after $k-1$ zeros tends to infinity in absolute value. Appending one then preserves the sign for every sufficiently large $k$. In other words,
$$
f(2^k n+1)=f(n) \quad\text{for all sufficiently large }k. \tag{2}
$$
If $t_n=q$, then $q\ne0$ and zero invariance forces $\epsilon_0=1$. Strip the trailing zeros of $[n]$ to reach its odd part. Since $F_0$ is bijective and fixes $q$, the odd part has the same $(t,p)$ state as $n$. Appending $01$ there preserves the sign by (1), and its first zero fixes the entire state. Thus (2) holds here as well.

For every $k\ge1$ the arithmetic gives
$$
f(2^{k+2} n+1)=f(2^k\cdot3n+1).
$$
Apply (2) at $n$ and $3n$ to obtain $f(n)=f(3n)$. Section 1 concludes the case.

### 3.2. Contraction by zero, $0<|\alpha|<1$

If $q=b_0/(1-\alpha)\ne0$, appending an even number of zeros tending to infinity gives $f(n)=p_n\operatorname{sgn}(q)$, again finite-state. Thus $b_0=0$ and $F_0(t)=\alpha t$. We must have $d=b_1\ne0$, since otherwise both maps are scalar multiplications and the two signs of $p,t$ suffice as finite state.

At any odd prefix one can repeatedly append $01$, preserving its color and oddness. The corresponding affine map is
$$
G(t)=F_1(F_0(t))=\alpha\beta t+d.
$$
If $|\alpha\beta|<1$, its even iterates tend to the nonzero fixed point $d/(1-\alpha\beta)$, while the orientation $p$ is unchanged by an even number of blocks. Every odd prefix therefore has sign equal to its $p$ times the same fixed sign. This gives a finite machine on all prefixes by tracking $p$ and the value of $p$ at the most recent one, since trailing zeros preserve color.

It remains to consider $|\alpha\beta|\ge1$, including equality. Here $|\beta|\ge1/|\alpha|>1$. If both slopes are positive, $\epsilon_0=1$ by zero invariance. At prefixes with a long run of trailing zeros the coordinates tend to zero. Their next one and next two ones have coordinates tending to $d$ and $(\beta+1)d$, which have the same nonzero sign. The second identity in (1) gives $\epsilon_1=1$. Some reachable coordinate has the sign of $d$, by taking sufficiently many zeros and then a one. Both maps preserve this half-line, and both preserve $p$, contradicting the availability of both colors below that prefix.

Suppose at least one slope is negative. We show that the closure $S$ of reachable coordinates is all of $\mathbb R$. It contains $0$ by contraction and is forward invariant under both maps by continuity.

Choose positive even $k_j,m_j\to\infty$ with $\alpha^{k_j}\beta^{m_j}\to1$. To see this, put $\rho=-\log|\alpha|/\log|\beta|>0$. For rational $\rho$ use even multiples of its denominator and numerator. This includes $|\alpha\beta|=1$, where $k_j=m_j=2j$ works. Otherwise, among $0,\rho,\ldots,N\rho$ modulo one, two lie in the same one of $N$ equal intervals. The index difference $h$ gives $|h\rho-l|<1/N$ for some integer $l$. Irrationality forces $h$ and hence $l$ to tend to infinity as $N$ grows. Double both indices to obtain the required even pairs.

For each $t\in S$ we have
$$
F_0^{k_j}\bigl(F_1^{m_j}(t)\bigr)
=\alpha^{k_j}\beta^{m_j}t
+\alpha^{k_j}d\,\frac{\beta^{m_j}-1}{\beta-1}
\longrightarrow t+D,\qquad D=\frac{d}{\beta-1}\ne0.
$$
Thus $S$ is closed under translation by $D$ and contains $lD$ for every integer $l\ge0$. Applying even powers of $F_0$ gives grids with mesh $|\alpha|^{2r}|D|$ tending to zero, so $S$ contains the full closed half-line in the direction of $D$. If $\alpha<0$, applying $F_0$ supplies the other half-line. Otherwise $\beta<0$, and $F_1$ supplies a half-line pointing the other way with endpoint $d$. Applying even powers of $F_0$ sends the endpoint to zero, giving the rest by closure.

Now the coordinates at multiples of eight are also dense, by applying $F_0^3$ to the reachable coordinates. The second identity of (1) requires
$$
\operatorname{sgn}(\beta t+d)
=\epsilon_1\operatorname{sgn}\bigl(\beta^2t+(\beta+1)d\bigr)
$$
on this dense set. The two affine functions have distinct roots, separated by $|d|/\beta^2>0$. Crossing one root alone flips exactly one sign, so the equality fails on an open interval. This contradiction exhausts the cases.

The conclusion concerns a single fixed representation in canonical binary, with nonzero scores. It leaves unrestricted higher dimensions and dimension-two data that may vary with a finite cutoff open.

## 4. Finite checks

Run **node collatz/checks/two-coordinates.js**. It verifies the arithmetic reductions on 65,536 inputs and checks the threshold locations and the exact translation formula on 504 affine examples. The finite tests only check those identities. The argument about arbitrarily long words uses the proofs above.
