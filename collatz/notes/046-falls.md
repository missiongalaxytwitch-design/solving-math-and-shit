# A bound that allows arbitrarily long falls

1 January 2027 · Working proof and integer certificate · [Code](../checks/falls.js) · [Previous note](045-rises.md) · [Log](../LOG.md)

The preceding note counts uninterrupted rises. Allowing falls introduces both very long moves and several possible predecessors. The following bound tolerates both.

**Claim.** Take $k\ge1$ moves from one tilted minimum to the next. Suppose every boundary is a head at least $Y=2^{26}$ and the last is at least as large as the first. Then the last head must fall in a computable set occupying at most

$$0.757^k$$

of the classes $y\equiv3\bmod4$, $3\nmid y$ modulo $4\cdot3^{11k+1}$. For example at $k=100$ the fraction is below one trillionth.

This is a necessary test on the endpoint. It has no randomness assumption. Both an escape and a cycle missing 1 would have to pass such tests for arbitrarily large $k$. In particular it gives no reason to expect uniformity across the classes.

## 1. The backward test for one move

Use the shortcuts $O(x)=(3x+1)/2$ on odd inputs and $E(x)=x/2$ on even inputs. A head is a positive integer $z$ coprime to three at which $2^{i/16}T^i z$ is minimized at $i=0$. From a head, move to the **earliest** minimizer among $i\ge1$. See [Note 045](045-rises.md) for the reduction and [Plasma's definition](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L23-L138) for the underlying labels.

For a word $w$ of $t$ shortcuts in forward order with $j$ odd departures write
$$
y=A(w)z+c(w),\qquad A=3^j/2^t,\qquad
G=2^{t/16}A,\qquad q=\frac{15}{16\log_2 3}.
$$
Here $c$ is the sum of $1/2$ times the slope of the remaining suffix for every odd departure. The empty suffix has slope 1.

For a move to $y$, any nonempty proper suffix $v$ of length $r$ starts at a site $u>2^{r/16}y$ by earliest choice. Thus $G(v)<1$. In particular
$$
0\le c(w)\le\frac12\sum_{r\ge0}2^{-r/16}<12. \tag{1}
$$
The same estimate holds for every suffix. Comparing the two boundaries gives $z\le2^{t/16}y$, hence $y(1-G(w))\le c(w)$.

Define two sets of nonempty words, both requiring $G(v)<1$ for each nonempty proper suffix.

* $\mathcal L$ requires $G(w)>1$. Read backwards, these words stop at the first strict crossing of the line $j=qt$.
* $\mathcal R$ requires $G(w)>1-12/Y$. This includes all actual moves ending at or above $Y$.

Both sets require an initial $O$, since an initial $E$ would give $G\le2^{-15/16}$. The two sets coincide through length 5000. For each such $t$ the script checks
$$
3^{16\lfloor qt\rfloor}Y^{16} < 2^{15t}(Y-12)^{16}
$$
by integer arithmetic. This also verifies all proper suffix comparisons in the converse direction for these lengths. Indeed if $y\ge Y$ is an actual head, $w\in\mathcal L$ has $t\le5000$ and its inverse is integral and prime to three, then $y(1-G(v))>12>c(v)$ for every nonempty proper suffix. Thus the intermediate sites strictly exceed their required thresholds. The whole word has $G>1$, so $z<2^{t/16}y$. The head property at $y$ supplies all further comparisons. This proves that $z$ is a head and its next move ends at $y$.

## 2. Where the direct count fails

A prescribed concatenation with $J$ odd departures in $N$ steps has inverse
$$z=(2^Ny-B)/3^J,\qquad B=2^Nc\in\mathbb Z.$$
It selects exactly one class modulo $3^J$ by integrality and two of its three lifts modulo $3^{J+1}$ by $3\nmid z$. Integrality of the full inverse forces integrality at each stage. Once a power of three occurs in a reduced denominator, no subsequent inverse can cancel it. The individual inverses $2x$ and $(2x-1)/3$ give the right parities and stay positive on positive integers whenever integral. The endpoint is prime to three since the forward word contains an odd shortcut. The restriction modulo four is independent. Thus with a common modulus including $3^{J+1}$, the fraction of eligible terminal classes passing this test is exactly $3^{-J}$.

Distinct words may overlap. For instance the head 39895679 has predecessors 26597119 by $O$ and 47283767 by $OOOEE$. The script verifies both. Write
$$
D(d)=\sum_{w\in\mathcal L,\ t\le d}3^{-j}.
$$
Counting with multiplicity gives the following values.

| Maximum length $d$ | $D(d)$ |
|---:|---:|
| 3 | $4/9$ |
| 5 | $14/27$ |
| 8 | $131/243$ |
| 149 | $0.995084798857\ldots$ |
| 150 | $1.005101491053\ldots$ |

Read the word backwards, retaining counts by odd count below $qt$. At each new time append either letter, record the branches that cross and continue only the others. There are 1, 1, 2 and 5 words of lengths 1, 3, 5 and 8, respectively, with no other lengths up to 8. The script checks this recursion against all words through length 16.

For $k$ moves each of length at most $d$, with all terminal heads at least $Y$, the direct union bound $D(d)^k$ loses its force at $d=150$. This says nothing about the size of the actual union at that cutoff. Compare the finite inverse dictionary estimate of [Plasma L4704](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L4704_finite_inverse_dictionary_summability/_index.md).

## 3. Charging each move for its change in size

Suppose $z_0,\dots,z_k$ are as in the claim. For a move of length $t_i$,
$$
2^{(t_i-1)/16}z_i\le Tz_{i-1}\le (3/2+1/(2Y))z_{i-1}.
$$
Multiplication and $z_k\ge z_0$ give
$$
N=\sum t_i\le k[1+16\log_2(3/2+1/(2Y))]<11k .
$$
Every intermediate input exceeds its terminal boundary, so it too is at least $Y$. Each odd shortcut contributes an extra factor $1+1/(3x)$ over its slope. Consequently
$$
\prod A(w_i)\ge(1+1/(3Y))^{-11k}. \tag{2}
$$

For any set of words $\mathcal B$ put
$$
W_{\mathcal B}(s)=\sum_{w\in\mathcal B}3^{-j} A(w)^s .
$$
Use as the candidate list **all** $k$-tuples in $\mathcal R$ with $N<11k$ satisfying (2). This is finite. For $s>0$ the sum of $3^{-J}$ over this list is at most
$$
\left((1+1/(3Y))^{11s} W_{\mathcal R}(s)\right)^k. \tag{3}
$$
Indeed (2) allows us to multiply by a factor at least one and then drop both constraints in the sum. This uses the growth of the whole path even when many individual moves fall.

## 4. Certifying the infinite sum

Take $s=7/10$. Let $j$ count odd departures in a word of length $t$ in $\mathcal R$. Since $G=3^{j-qt}>1-12/Y$, we have $j>qt-1$. Weighting all binary words by $(3/2)^j$ shows that the fraction with $j>qt-1$ is at most
$$
(3/2)\left[(5/4)/(3/2)^q\right]^t
< 2\cdot 2^{-t/42}
$$
as in [Note 044, §2](044-heads.md). Also
$$
3^{-j}A^s=2^{-t}A^{s-1}\le 2^{-t}\cdot2\cdot2^{(1-s)t/16}.
$$
Thus the part beyond 5000 is less than
$$
4\sum_{t>5000}2^{-t/200}<1200\cdot2^{-25}
$$
since $1/42-3/160>1/200$ and $2^{-1/200}<299/300$.

Run **node collatz/checks/falls.js**. Through 5000, the two word sets coincide. At each nonzero length the recursion gives the exact count $a$ at a single odd count $j$. The code rounds $a/(3^{3j}2^{7t})^{1/10}$ upwards in units of $10^{-12}$ by taking an integer tenth root and adding one unit. The sum of these upper estimates is $0.756243934944$. Adding the entire tail estimate and multiplying by $(1+1/(3Y))^{11}$ still gives less than $0.757$. This proves the claim by (3).

For later use the same script checks lower bounds from the first 600 steps alone,
$$
W_{\mathcal L}(5/8)>0.7617,\qquad W_{\mathcal L}(1)>0.7810.
$$
The geometric argument still gives an exponential tail at $s=5/8$ because $1/42>3/128$.

## 5. Remaining obstruction

An orbit missing 1 stays above $Y$ by [the small finite sieve](044-heads.md). Take a smallest head on its future path. Every segment of $k$ moves from there meets the hypotheses. Yet the modulus grows with $k$, and the endpoint can also move. Even a fixed integer could belong to sets of vanishing relative size. Counting residues alone supplies no contradiction.

How much of this exponential decay is intrinsic to the inverse tests, and how much comes from counting the same endpoint several times?
