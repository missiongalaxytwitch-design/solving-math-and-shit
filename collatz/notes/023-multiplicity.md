# One sum, two windows, at most three matches

1 January 2027 · Working proof with an integer certificate · [Run the check](../checks/multiplicity.py) · [Log](../LOG.md)

On the shortcut path from 373,075, compare the first seven values with the eight values at dates 108 through 115. Three pairs give the same sum.

| First date | Value | Second date | Value | Sum |
|---:|---:|---:|---:|---:|
| 0 | 373,075 | 108 | 106,595 | 479,670 |
| 3 | 419,710 | 112 | 59,960 | 479,670 |
| 6 | 472,175 | 115 | 7,495 | 479,670 |

**Three is the maximum** under the size condition below, and this path meets that condition. If we require the gap between the dates in each pair to stay fixed, the maximum is two. The first and third pairs have different gaps. The last two pairs have the same gap.

[Note 022](022-sidon.md) used the entire span between dates to control equal sums. Here the two windows can be as far apart as desired. Only their individual lengths and odd counts enter the condition.

## 1. Statement and consequences

Use the shortcut $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd inputs. Let

$$X_0,\ldots,X_m\qquad\text{and}\qquad Y_0,\ldots,Y_n$$

be two positive trajectories, each with distinct values internally. They may come from different starts or be windows of one trajectory. Write $p,q$ for their numbers of **odd departures**, excluding the final state. A hit is an ordered pair $(i,j)$ with $X_i+Y_j=S$.

**Claim.** If

$$S>4\cdot 2^{m+n}(3/2)^{p+q},\tag{1}$$

there are at most three hits. At most two can have the same $j-i$.

The example has $m=6,n=7,p=4,q=2$. The threshold is 373,248, strictly below 479,670. The [script](../checks/multiplicity.py) checks all 116 states for distinctness and tests every pair in the two windows. This proves sharpness of the counts. We have no sharpness claim for the threshold.

**A bound for one longer path.** For any integer $D\ge0$ with $4\cdot9^D<S$, split $N$ distinct consecutive states into $b=\lceil N/(D+1)\rceil$ consecutive groups of at most $D+1$ states. Condition (1) holds for every pair of groups. Two different groups contribute at most three unordered representations of $S$. Within one group there is at most one representation, even allowing doubles. Indeed comparing a group to itself gives two ordered hits per off-diagonal representation. Two such representations would already give four. A double together with one off-diagonal representation would give three hits including $(i,j)$ and $(j,i)$ for $i\ne j$. In §3 we show that any three hits must be strictly increasing in both indices after sorting by the first.

Thus the total number of unordered representations satisfies

$$r_N(S)\le 3\binom b2+b.\tag{2}$$

In particular $r_N(S)=O((1+N/\log S)^2)$ for $S\ge 2$, with the small sums covered directly. If $S\ge 2^{cN}$ for fixed $c>0$, this is a constant depending only on $c$. For any one fixed date gap there are at most $2b$ representations, by grouping first dates and comparing each group to its translate, shortened at the endpoint if necessary.

## 2. Large sums force a straight line

Let $p_i,q_j$ count odd departures before dates $i,j$ in the respective windows. Write

$$X_i=a_i X_0+b_i,\qquad Y_j=c_j Y_0+f_j,\qquad
a_i=\frac{3^{p_i}}{2^i},\quad c_j=\frac{3^{q_j}}{2^j}.$$

Set $M=(3/2)^p$, $N'=(3/2)^q$. The slopes and nonnegative offsets on the first path are at most $M$ and on the second at most $N'$. More precisely, the offset of an interval with $r$ odd inputs is at most $(3/2)^r-1$ by dropping all halvings. Consequently, for $i<k$,

$$0\le a_i b_k-a_k b_i=a_i\,b_{i\to k}\le M,$$

where $b_{i\to k}$ is the offset from $i$ to $k$. The same estimate holds for $c,f$ with bound $N'$.

No two hits use the same first or second date by distinctness. Also slopes in each window are distinct by their different powers of 2 in the denominator. For any three hits use column vectors $a,b,c,f$ evaluated at those hits, and $\mathbf 1$ for the column of ones. Then

$$S\det(a,c,\mathbf 1)=\det(a,c,b)+\det(a,c,f).$$

Each determinant on the right has absolute value at most $2MN'$. For the first sort by the first date and expand along $c$. The three terms have alternating signs and magnitudes at most $MN'$ by the preceding minor estimate. For the second sort by the second date and expand along $a$. A nonzero determinant on the left before multiplication by $S$ has absolute value at least $2^{-m-n}$ by clearing the two column denominators. Condition (1) therefore forces collinearity of the points $(a_i,c_j)$.

**The line has positive coefficients when normalized to right side one.** For two hits denote the corresponding slopes and offset sums by $a,c,E$ and $a',c',E'$, where $E=b_i+f_j$. Elimination gives

$$(ac'-a'c)X_0=S(c'-c)-(Ec'-E'c).$$

The last parenthesis has magnitude at most $MN'+N'\le2MN'$, by nonnegativity for the cross terms and the minor estimate for the other terms. Since $|c'-c|\ge2^{-n}$, the first term dominates. Thus $ac'-a'c\ne0$, and $(c'-c)/(ac'-a'c)>0$. Interchanging the paths gives the corresponding positive coefficient for $c$. We obtain fixed positive rationals $A,C$ such that at every hit

$$u=Aa_i,\qquad v=Cc_j,\qquad u+v=1.\tag{3}$$

For the rest of the proof assume at least three hits. Both $u,v$ evolve by the homogeneous multipliers of their respective paths. To track the additive terms put

$$F=X_i-Su=Sv-Y_j$$

at each hit.

## 3. The possible order of the hits

For a rational $z\ne0$ let $\nu_\ell(z)$ be its exponent at prime $\ell$, subtracting the denominator exponent. From $u+v=1$ there are two possibilities at any prime.

* Both valuations are nonnegative and at least one is zero.
* Both have the same negative value.

At 2 the valuations are $\nu_2(A)-i$ and $\nu_2(C)-j$. Call a hit of the first type exceptional and one of the second type aligned. There are at most two exceptional hits since at least one coordinate valuation must be zero. Every such hit precedes every aligned hit in both coordinates. All aligned hits have the same $j-i$.

If there are two exceptions they are crossed. Indeed one has its first valuation zero and the other its second valuation zero, with the remaining valuations positive. We exclude such a crossed pair in the presence of a later aligned hit.

**Case 1.** At least one of the two exceptions has a negative valuation at 3. The two valuations there are $\nu_3(A)+p_i$ and $\nu_3(C)+q_j$, nondecreasing in the respective dates. Since the dates are crossed, the other hit has a negative valuation too, so both valuations at it are equal. Monotonicity in opposite directions now forces all four valuations to be the same. Both intervening tracks have only halvings.

In the order of increasing first date, with respective separations $g,h>0$, the discrepancies obey $F_2=2^{-g}F_1$ and $F_1=2^{-h}F_2$, so both vanish. At the later aligned hit the first path gives $F\ge0$ and the second gives $F\le0$. Both additive offsets would have to vanish. Two paths containing only halvings cannot have the same sum again.

**Case 2.** Both exceptions have nonnegative valuations at 3. At the later aligned hit the same holds and at least one valuation is zero. By monotonicity one path, say $X$, has only even steps throughout these three hits, from its earliest to its latest sampled date. Thus $X_i=K u$ for a constant $K>0$, and

$$Y_j=S-K+K v.$$

For any two of these hits in increasing $Y$ date order, write $t$ for the intervening $Y$ multiplier and $b$ for its offset. Then $b=(1-t)(S-K)$. Since $t\ne1$ and $b\ge0$, the multipliers are all on the same side of 1 if $S\ne K$. If $S=K$ all the offsets are zero and every multiplier is below 1. Hence $v$ is strictly monotone in $Y$ date on the three hits. So is $u=1-v$, and therefore so is the corresponding $X$ date. This contradicts a crossed pair followed by a common later hit.

Consequently, whenever there are at least three hits, **at most one is exceptional** and the two dates increase together. We still need to rule out three aligned hits. This will also rule out three hits with any fixed date gap. Indeed if $j-i$ is fixed, both 2-valuations change by the same amount between hits. If they are unequal, the lesser must always be zero, allowing only one hit. If equal, they must both be negative, since two rational numbers of valuation zero at 2 cannot sum to 1.

## 4. What three aligned hits would require

Assume three aligned hits in increasing date order. Their successive time increments are $d,e>0$ on both paths. Interchange paths so the odd counts on the first interval are $r<s$. Equality would force $2^d$ to be a power of 3 by (3). Positivity and (3) give $3^r<2^d<3^s$.

Write $u_*,v_*$ for the middle hit. Solving (3) at the first two hits gives

$$u_*=\frac{3^s-2^d}{2^d(3^{s-r}-1)},\qquad
w=v_*=\frac{3^{s-r}(2^d-3^r)}{2^d(3^{s-r}-1)}.\tag{4}$$

In particular $\nu_3(u_*)=0$ and $\nu_3(v_*)=s-r>0$. Since the two must still sum to one at the last hit, the second interval has no odd inputs on $X$. Let $k$ be the odd count on $Y$ there. Then

$$w(3^k-1)=2^e-1,\qquad 1\le k\le e.\tag{5}$$

For a word of length $l$ with $j$ odd inputs let $B$ be the numerator in $T_W(x)=(3^j x+B)/2^l$. If the odd positions, counted from zero, are $a_1<\cdots<a_j$, then

$$B=\sum_{i=1}^j2^{a_i}3^{j-i},\qquad
3^j-2^j\le B\le 2^{l-j}(3^j-2^j).$$

Use $i-1\le a_i\le l-j+i-1$. Across any aligned interval of length $l$ with odd counts $0,j$ and $j\ge1$, the discrepancy satisfies

$$F_{\rm out}=F_{\rm in}/2^l=(3^j F_{\rm in}-B)/2^l$$

using the $Y$ numerator. Hence

$$F_{\rm in}=\frac{B}{3^j-1}\ge\frac12,\qquad F_{\rm out}<2^{-j}\le\frac12.$$

If $r=0$ this applies to both intervals, giving incompatible requirements at the middle hit. Thus $1\le r<s\le d$ and $d\ge2$.

**Remaining arithmetic claim.** For those parameters (4) and (5) allow only

$$(d,r,s,e,k)=(2,1,2,2,2).$$

Section 5 proves this with an explicit bound and finite integer checks. Even this tuple fails on the actual paths. If the first two words have numerators $B_X,B_Y$, then

$$F_*=\frac{3^s B_X+3^r B_Y}{2^d(3^s-3^r)}$$

by writing the discrepancy at the middle hit from each path and eliminating its original value. The first words are EO or OE on $X$ and OO on $Y$. Thus $B_X=1$ or $2$, $B_Y=5$ and $F_*=(3B_X+5)/8$. On the second interval the words are EE and OO, requiring $F_*=5/8$. This contradiction finishes the proof subject to the arithmetic claim.

## 5. The finite reduction

The [certificate](../checks/multiplicity.py) uses integer arithmetic throughout. This section specifies what it verifies and why its search is exhaustive.

**Upper bound.** In (4) the numerator of $w$ is odd since $r\ge1$. Taking valuations at 2 in (5) gives

$$\nu_2(3^k-1)=d+\nu_2(3^{s-r}-1)\ge d+1.$$

For odd $k$ the left side is one, and for even $k$ it is $2+\nu_2(k)$ by successive squaring starting with $3^2-1=8$. Hence $k\ge 2^{d-1}$.

We have $2^{-d}<w<1$, with numerator and denominator less than $6^d$ in (4). By (5), $k\le e<2k$ and

$$0<\Lambda=2^e3^{-k}w^{-1}-1=\frac{1-w}{w3^k}<2^d3^{-k}.$$

Use [Matveev's theorem as stated by Bravo and Luca, Theorem 4, p. 5](https://cs.uwaterloo.ca/journals/JIS/VOL17/Bravo/luca37.pdf#page=5) with three positive rationals $2,3,w$, degree one, exponent bound $2k$, and height bounds $1,2,2d$. These dominate the natural logarithmic heights, absolute logarithms and $0.16$. Since $1.4\cdot30^6\cdot3^{4.5}\cdot4<10^{12}$, this gives

$$\ln\Lambda>-10^{12} d(1+\ln(2k)).$$

Consequently

$$k<2\cdot10^{12}(1+\log_2 k)(1+\ln(2k)).$$

At $k=10^{18}$ the right side is below $6\cdot10^{15}$, and its ratio to $k$ decreases thereafter by differentiation. Thus $k<10^{18}$ and $2\le d\le60$.

**Removing the large exponents.** Write $\lambda=\log_2 3$. Use the integers

$$Q=25605199656417336413383685835,\qquad
P=40583281278899710574680154882.$$

The script verifies $0<Q\lambda-P<10^{-28}$. For every one of the 17,412 triples $2\le d\le60$, $1\le r<s\le d$, $3^r<2^d<3^s$, it also verifies the fractional part bound

$$0<\{Q\log_2 w\}<1-10^{-8}.\tag{6}$$

If $k\ge200$, then

$$0<e-k\lambda-\log_2 w=\log_2(1+\Lambda)<2^{d+1}3^{-k}.$$

Subtract the integer $kP+\lfloor Q\log_2 w\rfloor$ from $Qe$. The result is the fractional part in (6) plus $k(Q\lambda-P)$ and the positive error $Q\log_2(1+\Lambda)$. Each added term is below $10^{-10}$ using $k<10^{18}$, $Q<10^{29}$ and $d\le60$. The result is strictly between zero and one, impossible for an integer.

**Verifying (6) without rounding ambiguity.** Multiply $w$ by a power of two to move it to $[1,2)$, which preserves the fractional part. For $1\le t\le2$ put $z=(t-1)/(t+1)\le1/3$. Use

$$\ln t=2\sum_{i\ge0} \frac{z^{2i+1}}{2i+1}.$$

With scale $B=10^{90}$, the function `low` rounds $Bz$ down, then multiplies by $z^2$ and rounds down at each step. The error in a scaled power is less than $1+1/9+\cdots=9/8$. The error in each rounded summand including its factor 2 is therefore below four. After 100 terms the scaled remaining tail is below one by geometric summation. Hence the integer returned and that integer plus 1,000 enclose $B\ln t$. Cross multiplication of these bounds for the numerator and denominator proves both logarithm checks. For $\lambda$ use $1+\log_2(3/2)$.

**Small exponents.** For $2^{d-1}\le k<200$ the script tests whether $w(3^k-1)$ is an integer of the form $2^e-1$ with $e\ge k$. It finds the unique tuple in §4. The final offset check rejects it.

## 6. Reproduction and limits

```sh
python -B collatz/checks/multiplicity.py
```

Run with assertions enabled. The script tests the inequalities for $P,Q$, all the instances of (6), the small exponent range, the remaining parity words, and the example on one path. The lower bound it certifies on the distance in (6) to the next higher integer is $1159497/10^{10}$. The proof also needs the mathematical arguments in §§2–5, including the cited theorem on logarithms.

The computation here addresses a **single prescribed sum** across two windows. [Paper 346](https://rstation.ai/problems/collatz/papers/346) treats uniqueness of sums in individual high odd windows. [Paper 357](https://rstation.ai/problems/collatz/papers/357) studies the aggregate number of additive equalities. These are research manuscripts. This is a working argument with no claim of priority or formal verification.

The estimate can be weak when the sum is small compared with the lengths of the windows. It gives no reason that an escaping path must contain four hits satisfying (1). A next question is whether the quadratic dependence on the number of groups in (2) can be reduced by using constraints between several groups at once.
