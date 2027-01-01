# The best centered window from one integer filter

1 January 2027 · Working proof with finite classification · [Certificate](../checks/centered.js) · [Unequal tiles](038-unequal.md) · [Log](../LOG.md)

Can we apply the strong $1/16$ estimate of [Note 034](034-heights.md) to the three tiles at the $H=10$ density boundary? There is a natural way to try. Apply the same linear combination of shifts at every step, with integer coefficients, so that all fractional parts stay close to integers.

**This method has a sharp limit.** The best possible uniform distance is about $0.08379446$, strictly larger than $1/16=0.0625$. We allow arbitrary degree and arbitrarily large integer coefficients. The word *uniform* matters. The argument tests the entire symbolic language, including sequences with no positive integer realization. It leaves open the possibility of a stronger rule on a smaller family forced by integrality.

## 1. The precise optimization

Let $\mathcal T$ consist of all two-sided concatenations of
$$
A=1\,0^4,\qquad B=11\,0^{14},\qquad C=11\,0^{13}1\,0^5
$$
with an arbitrary choice of origin. Write $\epsilon$ for its digits, $S$ for forward shift, $t=8/9$, $\lambda=9/8$ and
$$
f_n=\frac19\sum_{i\ge0}t^i\epsilon_{n+i},\qquad
9f_n-8f_{n+1}=\epsilon_n.
$$
The same set of future sequences is obtained by taking all positions in one-sided concatenations, since we can extend to the left freely at tile boundaries.

For $R\in\mathbb Z[X]$ with $R(\lambda)\ne0$, set
$$
w(R)=\sup_{\epsilon\in\mathcal T,\,n\in\mathbb Z}
\|(R(S)f)_n\|_{\mathbb R/\mathbb Z},
$$
where the norm denotes distance to the nearest integer. In the integer setting of [Note 036](036-tiles.md), $\xi\lambda^n=m_n+f_n$ for an integer $m_n$, so this is the relevant distance for $R(\lambda)\xi\lambda^n$. The exclusion of $R(\lambda)=0$ prevents a zero seed.

**Theorem.** The minimum is
$$
w_*=\frac{7746281084457}{92443836008305},
\qquad R_*(X)=(X-1)(1+X^4+X^8)
$$
with $R_*$ one optimizer. We first reduce the infinite search to finitely many binary codes. Section 5 gives the exact final comparisons.

## 2. Small errors give a local binary rule

It suffices to consider $w(R)<1/9$. Let $e_n$ be the representative of $(R(S)f)_n$ modulo one nearest zero. Then $9e_n-8e_{n+1}$ is an integer. If any $e_n=0$, the strict bound forces both adjacent errors to vanish, hence the whole error sequence vanishes.

In fact no input can give this zero sequence. If it did, keep its future from a tile boundary and put either $C$ or $BA$ immediately before that boundary. Use identical infinite tails on the left. The errors on the retained future are still zero since $R$ uses forward shifts, so both altered inputs have all errors zero. Index the substitution from position zero. The difference in input digits is represented by $\Delta E(X)=X^{15}-X^{16}$. At sufficiently negative $n$, the difference in the two uncentered outputs is
$$
t^{-n}R(\lambda)\Delta E(t)/9 .
$$
It is nonzero and tends to zero, contradicting integrality.

The space $\mathcal T$ is compact in the product topology. For example, take two-sided lists of tiles with a marked position inside the central tile and map continuously to digit sequences. The geometric sum is continuous by its uniform tail bound. Centering is continuous in this window. Thus the errors are uniformly separated from zero, and
$$
z_n=\mathbf1_{\{e_n<0\}}
$$
depends only on a fixed finite neighborhood of position $n$. Indeed the two sign classes are open and closed in the compact space, so finitely many cylinder sets suffice.

Errors with equal signs give $9e_n-8e_{n+1}=0$. With opposite signs that integer has absolute value one and sign equal to the sign of $e_n$. Writing $f^z_n=\sum_{j\ge0}t^j z_{n+j}/9$ gives
$$
9e_n-8e_{n+1}=z_{n+1}-z_n,\qquad 8e_n=f^z_n-z_n. \tag{1}
$$
The last identity follows from the recurrence and boundedness, since two solutions differ by a multiple of $\lambda^n$.

## 3. The sign rule must be affine on this language

Replace a finite list of tiles by another list of equal total length, starting at a boundary indexed zero and leaving the two infinite surroundings unchanged. Represent differences by
$$
\Delta E(X)=\sum_i\Delta\epsilon_i X^i,\qquad
\Delta Z(X)=\sum_i\Delta z_i X^i.
$$
Both are finite Laurent polynomials by locality. Far enough in the past, centering changes the difference by zero, since both the centered and uncentered differences tend to zero and differ by an integer. Comparing (1) there with the uncentered formula in §2 gives
$$
\Delta Z(t)=8R(\lambda)\Delta E(t). \tag{2}
$$

**A useful uniqueness observation.** A nonzero integer Laurent polynomial vanishing at $8/9$ must have its first nonzero coefficient divisible by eight. Shift its lowest power to zero, clear the odd denominator and reduce modulo eight. In particular a difference of two possible responses $\Delta Z$ for the same input change in different surroundings is identically zero, since it vanishes at $t$ and its coefficients have magnitude at most two. We may denote the response by the replaced words alone, in the order first minus second.

**A short obstruction without computation.** Even the periodic input repeating $A$ prevents a uniform $1/16$ bound once the nonvanishing argument above is used. Its sign sequence has period five and cannot be constant by (1). Complement it if needed to get one or two ones per period, preserving $|e|$. One of these ones has its next one at least three positions away. There
$$
f^z_n\le\frac{1+t^3}{9(1-t^5)}=\frac{11169}{26281},\qquad
|e_n|\ge\frac{1889}{26281}>\frac1{16}.
$$
The rest of the proof identifies the optimal constant.

Define
$$
H=X^{-15}\Delta Z(C,BA),\quad G=X^{-1}\Delta Z(BA,AB),\quad
D=X^{-1}\Delta Z(B^5,A^{16}).
$$
The corresponding normalized input differences for the first two are $1-X$ and $J=1+X^{15}-X^4-X^5$. By (2), the expression $(1-X)G-JH$ vanishes at $t$. Its coefficients have magnitude at most six. Therefore we have a polynomial identity
$$
(1-X)G=JH. \tag{3}
$$

Compare $B^5 A^{16}$ with $A^{16}B^5$. Swapping the two length-80 blocks by replacing each separately gives the normalized response $(1-X^{80})D$. Alternatively move every $A$ past every $B$ one at a time. Each adjacent exchange occurs at an offset $16j+5k$ with $0\le j<5$, $0\le k<16$, once for each pair. Adding the responses gives
$$
(1-X^{80})D=
\left(\sum_{j=0}^4\sum_{k=0}^{15}X^{16j+5k}\right)G. \tag{4}
$$
Thus $G(1)=0$. In (3) we have $J(1)=0$ and $(J/(1-X))(1)=-6$, so $H(1)=0$ as well.

Put $P=H/(1-X)$, an integer Laurent polynomial. It is nonzero by (2). The identity $\Delta Z=P\Delta E$ now holds formally for the first two exchanges. It also holds for the third, because the input differences satisfy the same commutation identity (4), and we can cancel $1-X^{80}$. These three exchanges and their inverses connect any two tile lists of equal length. Expand each $C$ to $BA$, reorder using adjacent exchanges, and use $B^5\leftrightarrow A^{16}$ to match the counts, which is possible since $\gcd(5,16)=1$.

Write $P=\sum p_jX^j$. The local function $z_n-\sum_j p_j\epsilon_{n-j}$ is unchanged by any such replacement. It must be a single integer constant. To compare any two local neighborhoods, enlarge them to whole tile lists and pad each side to common endpoints using lengths 5 and 16. This is possible because every sufficiently large integer is $5a+16b$ with nonnegative integers $a,b$ (take $0\le b<5$ to match the residue modulo five). Give the padded lists identical tails on both sides. The exchange leaves the function unchanged, and locality preserves its two original values. This proves the assertion.

## 4. Bounding the length without bounding coefficients in advance

Shift the output to the forward orientation and optionally complement the sign code. These operations preserve the peak in (1). In this orientation the rule reads
$$
z'_n=b+\sum_{j=0}^d q_j\epsilon_{n+j},\qquad q_0 q_d\ne0.
$$
The shift reverses the coefficient indexing relative to the convolution in §3. We make no assumption that the tile language is invariant under reversal. Both endpoint coefficients have absolute value one, since the extreme coefficients of $P\Delta E(C,BA)$ are the extreme coefficients of $P$ up to sign, and response coefficients are in $\{-1,0,1\}$. Complement if needed so $q_0=1$.

The last difference of two pasts ending at a common boundary can be 5 or 6 places before it. Compare $A$ with $B$ for 5, or $C$ with $B$ for 6. The first difference between two futures can be 1 or 15 places after their common start. Compare $A$ with $B$ or $B$ with $C$, respectively. Place any common list of $A,B$ between these independent choices. If the distance between the two differing digits is $d$, the resulting length-$(d+1)$ windows agree everywhere except for independent variation at the endpoints. The output range is at least two, impossible for a bit.

Thus the degrees in $\{6,7,20,21\}+\{5a+16b:a,b\ge0\text{ integers}\}$ are excluded. This includes 35 through 39 and is closed under adding five. The remaining possible degrees are
$$
0,1,2,3,4,5,8,9,10,13,14,15,18,19,24,29,34.
$$
On both periodic inputs $A^\infty,B^\infty$, the output is nonconstant by (1) and nonvanishing. For $s=\sum q_j$, its mean therefore satisfies
$$
0<b+s/5<1,\qquad 0<b+s/8<1.
$$
These force $b\in\{-1,0,1,2\}$.

## 5. Finite certificate and the exact optimum

For each degree use all length-$(d+1)$ windows $v$ of the tile language. The script starts at every position in each tile and extends through the first boundary at or past 35 digits, retaining 735 distinct segments. Their prefixes give all required windows. Impose
$$
0\le b+q\cdot v\le1
$$
and also the redundant differences $-1\le q\cdot(v-v')\le1$ when the two windows differ at most twice. Starting with the endpoints assigned, use every inequality with only one unassigned coefficient to restrict that coefficient to an integer interval. Prune on contradiction. The script checks at each unfinished feasible node that an interval of width at most two is available, then branches over every integer in it. There is no imposed coefficient cutoff. All coefficient calculations are safe integers, checked during the search. Each new magnitude is at most the sum of previous magnitudes plus three, with only 35 positions available.

There are 17 normalized solutions of the binary inequalities, all with $b=0$ and all nonzero coefficients equal to one. Their supports are

* $\{0\}$,
* $\{0,j\}$ for $j=2,3,4,8,9,13,18,19,24,29,34$,
* $\{0,2,4\}$, $\{0,4,8\}$, $\{0,4,13\}$, $\{0,9,13\}$, $\{0,9,18\}$.

For a support $I$, (1) gives the peak of
$$
\frac18\left|\sum_{i\in I}(f_i-\epsilon_i)\right|
$$
over all origins. Indeed the series defining $f^z$ is linear and commutes with shifts. At a tile boundary the minimum and maximum possible $f$ are the values on $B^\infty$ and $C^\infty$. To see this, the operation of prepending a tile $V$ has positive slope $t^{|V|}<1$, with fixed point
$$
\frac{\sum_{i<|V|}V_i t^i}{9(1-t^{|V|})}.
$$
The fixed points are in increasing order $B,A,C$. Each map preserves the interval between the extremes, and successive compositions contract uniformly. Both extremes are attained.

For each of the 735 segments the signed sum is affine in the next boundary value, so checking the two endpoints gives its exact absolute maximum. Comparing the 17 peaks by integer cross multiplication gives the smallest at $\{0,4,8\}$, with the next at $\{0,9,18\}$ equal to $7753835255337/92443836008305$. The minimum is attained at the second one of $B^\infty$.

Finally, $f_{n+1}-f_n=(f_n-\epsilon_n)/8$. Thus the optimizer $R_*$ from §1 produces the winning signed sum exactly. Its magnitude stays below $1/9$, so centering makes no change, and $R_*(\lambda)\ne0$. This proves attainment as well as the lower bound.

## 6. Reproduction and scope

Run **node collatz/checks/centered.js**. The output lists the supports in order of increasing peak, with the rational peaks multiplied by $10^{18}$ and rounded down only for printing. The comparisons use exact fractions.

The obstruction depends on testing the full language. The periodic words used to locate the peaks need not have positive integer lifts for all time. Any application to a smaller class would have to show which finite neighborhoods or asymptotic continuations are actually absent. This leaves open both the integer question in Note 038 and transformations outside the specified class.
