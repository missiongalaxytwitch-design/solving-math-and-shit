# Lower bounds for the first state of a long two-block run

1 January 2027 · Working proof with integer certificate · [Run the calculations](../checks/heights.js) · [Two-block reductions](033-windows.md) · [Log](../LOG.md)

A binary choice at every block can still impose a very large minimum on the starting integer. For the two words at $H=7$ in Note 033, a run of $2^{37}$ consecutive blocks must start above $2^{2^{31}}$. The starting state in this assertion is the state **where the run begins**. An orbit might reach that state much later than its original start.

There is also a separate application to the centered $9/8$ problem. Write $\|y\|$ for the distance from $y$ to the nearest integer. We obtain

$$
x>0,\quad \|x(9/8)^n\|\le1/16\quad(n\ge0)
\quad\Longrightarrow\quad x>2^{3750000}. \tag{1}
$$

This sharpens the numerical estimate of [rStation paper 396, Theorem 1 and Remark 6.2](https://rstation.ai/problems/collatz/papers/396). The sign argument, pairing and leading Hankel method come from that manuscript, especially §§2–6. We supply the details used here. The changes are to exploit forbidden triples in the sign columns, to retain powers of two common to the determinants, to keep a smaller bound on growth while reaching the alignment, and to choose new matrix sizes. We do not claim priority over other work.

Both applications are finite lower bounds. Neither settles existence. In particular (1) concerns a different window from the two intervals in the $H=10$ row of Note 033.

## 1. A finite height test

Use binary logarithms throughout. Let $P>Q\ge2$ be coprime integers, $B=P/Q$, $D=\log_2 Q$ and $g=\log_2 B$. Suppose integers $Z_i$ satisfy
$$
PZ_i-QZ_{i+1}=C\sigma_i,\qquad \sigma_i\in\{-1,1\}
\quad(0\le i<2T),
$$
where $C$ is a fixed nonzero integer. Suppose also, for some $b>0$ and $Z_0\ge3b$,
$$
(Z_0-b) B^i\le Z_i\le (Z_0+b)B^i\qquad(0\le i\le2T). \tag{2}
$$
This holds by iteration for $b=|C|/(P-Q)$ whenever the initial inequality holds. Put $h=\log_2(Z_0+b)$.

Take $w=1$ in general. If no three consecutive signs are identical, we may use $w=1.27$. For $8\le M<T$ set
$$
F(y)=D(y-1)-gy-\log_2 y-\tfrac y2\log_2 y+wy-4 .
$$

**Test.** If a proposed bound $h_*$ satisfies
$$
\begin{aligned}
\min(F(M),F(T))&>h_*,\\
h_*+gM+\log_2(2M)+\tfrac M2\log_2 M&<DT,\\
g(T-1-M)&>5+\log_2 M+M(\tfrac12\log_2 M-w),
\end{aligned} \tag{3}
$$
then $h>h_*$.

Form the leading Hankel squares $S_j=(\sigma_{i+k})_{0\le i,k<j}$ and take the largest $1\le m\le T$ for which $S_m$ is invertible over the rationals. Such an order exists since $\sigma_0$ is a sign. Every sign square of order $j$ has determinant of absolute value at most $j^{j/2}$ by Hadamard's inequality. It is also divisible by $2^{j-1}$, by subtracting the first row from every other row.

Use the shift $E$ on finite sequences wherever the required indices exist. If an integer polynomial $K$ satisfies $(K(E)\sigma)_i=0$ for $0\le i<r$, then $Y_i=(K(E)Z)_i$ satisfies
$$
PY_i=QY_{i+1}\quad(0\le i<r),\qquad Q^r\mid Y_0. \tag{4}
$$
Thus $|Y_0|<Q^r$ implies $Y_i=0$ through $i=r$.

## 2. A determinant estimate from forbidden triples

We need two bounds for $k$-row squares in which every sign column is a **contiguous** segment of the same sign sequence. The starting indices can differ. If the sign sequence has no constant triple, write $\gamma=29/35$. Then

* a square of sign columns has determinant of magnitude at most $3\gamma^k k^{k/2}$,
* a square in which one such column is replaced by any column with entries bounded by $V$ in magnitude has determinant of magnitude at most $8\gamma^k k^{k/2} V$.

To see this, in increasing order of $i$ replace row $i$ by itself plus $4/7$ times the next row and $2/5$ times the row after that. Leave the last two rows unchanged. This preserves the determinant. For each allowed triple $(a_0,a_1,a_2)$ of consecutive signs,
$$
(35a_0+20a_1+14a_2)^2=841+420(a_0a_1-a_1a_2).
$$
Summing telescopes, so each sign column has squared length at most $(841k+1608)/1225$, including the two untouched entries. A replacement column has length at most $2\sqrt k V$. Apply Hadamard's inequality and use
$$
(1+1608/(841k))^{k/2}\le\exp(804/841)<3,\qquad 6/\gamma<8.
$$
The estimates also hold directly at $k=1$. The inequality $35^{100}>2^{27}29^{100}$ gives $\gamma<2^{-0.27}$.

## 3. Proof of the test

Assume $h\le h_*$. First suppose $M\le m\le T$. Use the rectangular sign matrix with rows $0\le i<m-1$ and columns $0\le j\le m$ at entries $\sigma_{i+j}$. Its rows are independent by $S_m$. Choose $m-1$ independent columns. Express each of the two remaining columns through them and clear the pivot determinant. The resulting two vectors span the kernel over the rationals, since their coordinates at the two free columns are independent. Every nonzero entry is up to sign a sign determinant of size $m-1$.

Divide both vectors by $2^{m-2}$ to retain integer entries. Each resulting coefficient polynomial $K$ has
$$
\|K\|_1\le m\,m^{m/2}2^{4-wm}.
$$
For $w=1$ this follows directly. For $w=1.27$ use §2 with $k=m-1$ and $3\cdot2^{0.27+2}<16$. Column selection preserves contiguity.

At least one of these polynomials satisfies $(K(E)Z)_0\ne0$. Otherwise the state row $(Z_0,\ldots,Z_m)$ lies in the row span. Then $Z_i=(U(E)\sigma)_i$ for $0\le i\le m$ for a rational polynomial $U$ of degree at most $m-2$. Substitution gives
$$
(J(E)Z)_i=0\quad(0\le i\le m),\qquad J(X)=C-(P-QX)U(X).
$$
Here $J(B)=C\ne0$ and $\deg J\le m-1$. Applying $P-QE$ shows $(J(E)\sigma)_i=0$ through $i=m-1$, contradicting invertibility of $S_m$.

Now (4) and (2) imply $Q^{m-1}\le\|K\|_1\,2^{h+gm}$, or $h\ge F(m)$. The function $F$ is concave for $y\ge 2$, so the first inequality of (3) excludes this range.

Now let $m<M$. Solve for a monic polynomial $G$ of degree $m$ such that $a_i=(G(E)\sigma)_i=0$ for $0\le i<m$. The coefficient matrix is $S_m$. In fact $a_i=0$ for $i<T$. Otherwise let $k<T$ be the first failure. In $S_{k+1}$, work from column $k$ down to column $m$. Replace column $j$ by the combination of the original columns $j-m,\ldots,j$ given by the coefficients of $G$ in ascending order. Monicity preserves the determinant and descending order keeps the input columns unchanged when needed. The new entries are $a_{i+j-m}$. The upper right rectangle vanishes, while the lower right square has zeros before its antidiagonal and $a_k\ne0$ along it. Together with the upper left $S_m$ this contradicts maximality.

By Cramer's rule, $K=(\det S_m)G$ is integral with $\|K\|_1\le(m+1)m^{m/2}$. The second inequality of (3) gives
$$
|(K(E)Z)_0|\le (m+1)m^{m/2}2^{h+gm}<Q^T.
$$
By (4) the same monic recurrence holds for $Z$ through equation $T-1$.

Solve $Z_i=\sum_{j<m}c_j\sigma_{i+j}$ for $0\le i<m$. This identity continues through $i=T-1$ by the common recurrence, since even the last shifted equation needed begins at most at $T-2$. In Cramer's rule the denominator has magnitude at least $2^{m-1}$. For the numerator use §2 with $V=2^{h+gm}$ when $w=1.27$ and ordinary Hadamard otherwise. Hence
$$
(Z_0-b)B^{T-1}\le Z_{T-1}\le\sum_j |c_j|
\le m\,m^{m/2}2^{4-wm}(Z_0+b)B^m.
$$
Since $(Z_0+b)/(Z_0-b)\le2$, this contradicts the last inequality of (3). To substitute $M$ for $m$ on the right after taking logarithms, bound $\log_2 m$ and $\tfrac12\log_2 m-w$ separately by their values at $M$. The latter upper bound is positive. This completes the test.

## 4. Six applications to the two words in Note 033

Let $x_i$ be the integer at the start of block $i$. For the indicated $H$, use the words $W_0,W_1$ of [Note 033, §2](033-windows.md#2-where-the-even-dates-can-move). In this section take $P=3^p$, $d=p+q$, $Q=2^d$, $R=P-Q$ and $b=P/3$. With $B_0$ the affine offset for $W_0$, the two choices give
$$
Qx_{i+1}=Px_i+B_0+b\epsilon_i,\qquad \epsilon_i\in\{0,1\}.
$$
Since $W_0$ starts with an odd step, $B_0\ge b$. Put $Z_i=2(Rx_i+B_0)+b$. Then $Z_0\ge3b$ and
$$
PZ_i-QZ_{i+1}=Rb(1-2\epsilon_i).
$$
No restrictions on the order of the two choices are needed.

**If the first $2^{u+1}$ blocks belong to this pair, then $x_0>2^{2^v}$.**

| $H$ | $p$ | $q$ | Lower bound on $g$ | $u$ | $v$ |
|---:|---:|---:|---:|---:|---:|
| 7 | 13 | 6 | 1.604 | 36 | 31 |
| 16 | 21 | 11 | 1.284 | 63 | 57 |
| 30 | 29 | 16 | 0.963 | 89 | 82 |
| 41 | 141 | 79 | 3.479 | 434 | 427 |
| 53 | 76 | 43 | 1.457 | 236 | 228 |
| 81 | 194 | 111 | 2.482 | 606 | 598 |

In each row apply (3) with $D=d$, $w=1$, $T=2^u$, $M=2^v$ and $h_*=2M$. The script bounds $g$ between the tabulated number and that number plus $0.001$ by raising to integer powers. It checks all three inequalities. Thus $h>2M$. The offset is a sum of terms at most $P2^j$ over positions $j<d$, so $B_0<PQ$. Consequently
$$
\log_2(2(R+B_0+b))<2d+p+4<M.
$$
It follows that $h=\log_2(2(Rx_0+B_0+b))<M+\log_2 x_0$, proving the assertion.

## 5. The centered window and two rounds of pairing

Suppose $x$ satisfies the hypothesis in (1). Write $r=9/8$ and $xr^n=a_n+e_n$ using nearest integers. Then
$$
c_n=8a_{n+1}-9a_n=9e_n-8e_{n+1}\in\{-1,0,1\}.
$$
If $a_n=0$ or $1$, reduction modulo eight forces $a_{n+1}=a_n$, contradicting growth. No error can be zero, since that would force all subsequent errors to vanish and $a_n$ to be divisible by arbitrarily high powers of eight.

Set $s_n=\operatorname{sgn}e_n$. Errors of the same sign give $|c_n|<1$, while opposite signs give nonzero $c_n$ of sign $s_n$. Thus $2c_n=s_n-s_{n+1}$. Put
$$
z_n=16a_n+s_n\ge31,\qquad u_n=8(z_n-16xr^n).
$$
Substitution yields
$$
9z_n-8z_{n+1}=s_n,\qquad u_{n+1}=r u_n-s_n,\qquad
s_n u_n=8(1-16|e_n|)\ge0 .
$$
The signs cannot end periodically. If a period of length $k$ repeated forever starting at $n$, then $9^k z_{n+jk}-8^k z_{n+(j+1)k}=J$ with fixed $|J|\le 9^k-8^k$. The integers $(9^k-8^k)z_{n+jk}-J$ would grow by the factor $r^k$ at every step. Coprimality would force the first of them to vanish, contradicting $z_n\ge31$.

At stage $d$ use $P=9^d$, $Q=8^d$, $B=P/Q$, sample $Z_i=z_{\tau+di}$ at some phase $\tau$, and maintain
$$
PZ_i-QZ_{i+1}=C\sigma_i,\quad 0<|C|\le P-Q,
\qquad U_{i+1}=B U_i-\sigma_i,\quad v_i=\sigma_i U_i\ge0 .
$$
Start with $d=1$, $\tau=0$, $C=1$, $\sigma_i=s_i$ and $U_i=u_i$.

At $d=1,2$ we have $B^2<2$. Let $l$ be the second index of the first sign change and $k$ the second index of the first equal pair starting at or after $l$. These exist by nonperiodicity. The segment $[0,l)$ is constant and $[l,k)$ alternating.

At a sign change, $v_{i+1}=1-Bv_i$, and on a repetition $v_{i+1}=Bv_i-1$. Hence $v_l\le1$ and $v_k\le B-1\le F_0=1/(B+1)$. Whenever $v_i\le F_0$, the signs must switch since $BF_0<1$. The next two steps then satisfy
$$
\sigma_i U_{i+2}=B^2 v_i-(B-1)\in[-F_0,F_0].
$$
Thus $v_{i+2}\le F_0$. Starting at $k$ we get opposite signs in every disjoint pair.

For the next stage take $d'=2d$, $\tau'=\tau+kd$, $\sigma'_i=\sigma_{k+2i}$, $Z'_i=Z_{k+2i}$ and $U'_i=U_{k+2i}/(B-1)$. Iterating twice gives the claimed equations with $B'=B^2$ and $C'=(P-Q)C$. The bound on $C'$ follows from $(P-Q)^2\le P^2-Q^2$. A periodic tail in the new signs would expand to a periodic tail in the old ones.

**Extra restriction.** At each new stage $v'_0\le1$ since $v_k\le B-1$. The interval $[0,1]$ persists by the two formulas for changes and repetitions since $B'<2$. For both $d'=2$ and $d'=4$ we have $(B')^2<B'+1$, checked at the larger base $6561/4096$. Three equal signs would then give
$$
v'_{i+2}=(B')^2v'_i-B'-1<0,
$$
an impossibility. This both shortens the constant segment at $d=2$ and permits $w=1.27$ at $d=4$.

## 6. The cost of reaching the paired signs

At either constant or alternating segment, reset the index so $\sigma_i=\sigma_0 e^i$ for $0\le i<N$ with $e=1$ or $-1$. Then
$$
Q^N((P-eQ)Z_N-C\sigma_0 e^N)=P^N((P-eQ)Z_0-C\sigma_0).
$$
The last bracket is nonzero since $Z_0>1$ and $|C|\le P-Q$. With $h=\log_2(Z_0+1)$, coprimality gives
$$
ND\le h+\log_2(P+Q)\le h+D+g+1.
$$
Also $Z_N+1\le B^N(Z_0+1)$ by the one-step equation. Thus the height after a segment satisfies
$$
h'\le(1+g/D)h+g(1+(g+1)/D)\le(317/300)h+1
$$
since $D=3d$ and $g<0.17d$ at $d=1,2$. On the third of the four segments we have the stronger $h'\le h+2g<h+1$, since the constant part at $d=2$ has at most two signs.

Initially $z_0+1\le16x+2$ with $x>1$, so $h<\log_2 x+5$. If $x\le2^{3750000}$, applying the four estimates in order gives a height below $4430000$ at $d=4$.

At this stage apply (3) with $b=1$, $D=12$, $w=1.27$ and
$$
M=2135000,\qquad T=31200000,\qquad h_*=4430000.
$$
The checks use $0.6795<g<0.68$, $\log_2 M<21.03$ and $\log_2 T<24.896$. Even with these roundings, $F(M)>4430080$ and $F(T)>4430350$. All three inequalities hold, forcing a height **above** $4430000$. This contradiction proves (1).

## 7. What (1) says about odd starts

Take an odd start $\nu_0$ whose successive **pairs** of odd-return exponents are always $(1,2)$ or $(2,1)$. The exponent is the number of factors of two removed after $3n+1$. At pair boundaries write
$$
8\nu_{j+1}=9\nu_j+5+2\epsilon_j,\qquad
v_j=(\nu_j+5)/2,\qquad 8v_{j+1}=9v_j+\epsilon_j,
$$
where $\epsilon_j=1$ denotes $(2,1)$. The first equality follows by composing the two odd returns. As in [paper 396](https://rstation.ai/problems/collatz/papers/396), define
$$
f_j=\sum_{k\ge0}\epsilon_{j+k}8^k/9^{k+1},\qquad x=(v_0+f_0)/8.
$$
Then $0\le f_j\le1$, $xr^j=(v_j+f_j)/8$, and $v_j\equiv-\epsilon_j\bmod8$. Thus the distance in (1) equals $f_j/8$ on a zero and $(1-f_j)/8$ on a one. **If all those distances are at most $1/16$**, then
$$
2^{3750000}<x\le(\nu_0+7)/16,\qquad \nu_0>2^{3750003}.
$$

For comparison, [rStation paper 410, Theorem 5](https://rstation.ai/problems/collatz/papers/410) reports $\nu_0>2^{2449605}$ for the slightly wider bound $59561/951345$. Our larger exponent above requires the narrower window. We treat both cited papers as research manuscripts.

The $H=10$ restriction of Note 033 instead gives $f_j<1/4$ in its own integer coordinates. At a one this would put the corresponding distance **above** $3/32$. The centered estimate cannot simply be applied to that problem. The finite test of §4 also gives no conclusion for $H=3,10$ with the six parameter choices used there.

## Reproduction

Run **node collatz/checks/heights.js** with Node.js 18 or newer. It uses exact integer comparisons to check the dimensions, growth bounds, sign identity and accumulated cost. There is no construction of a matrix with millions of rows. The script certifies the inequalities used in the argument. The proof of the implications is mathematical and has not been formalized.
