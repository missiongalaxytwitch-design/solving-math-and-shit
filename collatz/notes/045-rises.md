# Only two patterns can lead to a larger tilted minimum

1 January 2027 · Elementary argument · [Finite checks](../checks/rises.js) · [Tilted minima](044-heads.md) · [Log](../LOG.md)

We follow the ordered sequence of special sites in [Note 044](044-heads.md). There are only two ways to move to a larger site. Such a move lasts one or three shortcuts. At any site the preceding **increasing** move, if one exists, is unique. Decreasing moves can be long and several of them can end at the same site.

Any positive path missing 1 must start increasing moves at a lower asymptotic rate of at least **one per 64 shortcut steps**. This is a statement about long averages. It permits individual gaps far longer than 64.

## 1. What is one move?

Use $T$ with shortcuts $O(x)=(3x+1)/2$ on odd inputs and $E(x)=x/2$ on even inputs. Write $\Lambda(x)$ for the earliest minimizing site of $2^{i/16}T^i x$. A head is a positive integer $z$ with $\Lambda(z)=z$ and $3\nmid z$. This definition and the basic stopping rule are from [Plasma's landing law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L23-L138). We use only elementary facts about these sites.

Every start eventually visits a head. Remove all initial factors of two, take one odd shortcut, then follow the resulting path to its earliest tilted minimum. After that odd shortcut the path stays prime to three. The selected head is at most twice the original start. All heads are odd. A head $z>1$ must be $3\bmod4$, since for $z\equiv1\bmod4$, $z\ge5$, the two-step value $(3z+1)/4$ violates the minimum test.

For a head $z$ put $F(z)=\Lambda(Tz)$ and let $t$ count shortcuts from $z$ through that selected arrival. Thus $t\ge1$. This is the next head along the path. Restarting at any site strictly between $z$ and $F(z)$ gives the same earliest future minimizer $F(z)$ at a positive distance. Hence the intervening site cannot itself be a head.

## 2. The two increasing moves

Suppose $y=F(z)>z$. The case $z=1$ never increases, since $F(1)=1$. Both endpoints are odd, so $y\ge z+2$. By comparison to the first site after $z$,
$$
2^{(t-1)/16}y\le Tz=(3z+1)/2.
$$
This gives $t\le10$ since $2^{10/16}>3/2$. Let $j$ be the number of odd departures in the move and $a=3^j/2^t$ its slope. Keeping the addition at the first step gives $y\ge a(z+1/3)$, so
$$
a\le (3/2)2^{-(t-1)/16},\qquad j\le6. \tag{1}
$$

The slope must itself be greater than one. Every intermediate state $u$ strictly exceeds $y$, by the minimum condition starting at $Tz$. The exact product of the odd-step correction factors gives
$$
\ln a
\ge\ln\frac{3y}{3z+1}-(j-1)\ln\left(1+\frac1{3y}\right)
\ge-\ln\left(1-\frac5{3y}\right)-\frac5{3y}>0 .
$$
Here we used $3z+1\le3y-5$ and $j-1\le5$.

Comparing $1<3^j/2^t$ with (1) for $1\le t\le10$ leaves exactly $(t,j)=(1,1),(3,2)$. The first two departures from $z>1$ are odd since $z\equiv3\bmod4$. The formulas and necessary starting classes follow by imposing $y\equiv3\bmod4$.

| Word | Next head | Required starting residue |
|---|---|---|
| $O$ | $(3z+1)/2$ | $7\bmod8$ |
| $OOE$ | $(9z+5)/8$ | $27\bmod32$ |

The starting class alone does not establish that the endpoint is a head.

## 3. Reversing a rise

For an actual head $y>1$, the following tests are sufficient as well as necessary.

| Preceding rise | Preceding head $z$ | Exact condition on $y$ |
|---|---|---|
| $O$ | $(2y-1)/3$ | $2,8\bmod9$ |
| $OOE$ | $(8y-5)/9$ | $13,22\bmod27$ |

The two congruence tests impose integrality and $3\nmid z$. They cannot both hold, since they require different residues of $y$ modulo three. Whenever a test passes, $z$ is odd, $3\bmod4$, and $1<z<y$. For the first formula, $Tz=y$ and all later tilted values are at least the one at $y$. For the second,
$$
Tz=(4y-1)/3,\qquad T^2z=2y,\qquad T^3z=y .
$$
Since $y\ge3$, $2^{2/16}y<(4y-1)/3$ and $2^{1/16}y<2y$. Thus the earliest tilted minimum starting at $Tz$ is at $y$. In both cases all later sites have tilted value above $z$ when measured from $z$, so $z$ is a head. This proves uniqueness and the converse.

Consequently the graph formed by keeping just increasing moves consists of disjoint chains. There is no infinite backward chain, because reversal strictly decreases a positive integer. An infinite forward chain exists if and only if some positive unit start has a shortcut word that is an infinite concatenation of $O$ and $OOE$. Indeed, on any such word each boundary value increases and the intermediate states of a three-step piece exceed its start. So every boundary is a head, and the preceding calculation verifies each transition. Such an orbit would escape at least exponentially, since each piece multiplies by at least $9/8$ in at most three steps.

**Exact congruence count.** Among all residues $y\equiv3\bmod4$, $3\nmid y$ modulo $4\cdot3^{2k+1}$, the fraction admitting $k$ successive inverse tests is
$$
(4/9)^k. \tag{2}
$$
This is a proportion of candidate integer residues. The proportion among actual heads may differ.

To prove (2), prescribe a sequence of $k$ inverse formulas, with denominators multiplying to $3^j$ and numerators having leading coefficients multiplying to $2^t$. Integrality of the final value requires one class of $y$ modulo $3^j$, since the composite is $(2^t y-b)/3^j$. It enforces all intermediate integrality conditions. Indeed clearing the denominator of the last inversion cannot cancel any earlier power of three in a reduced denominator, since the multiplier in its numerator is a power of two. All intermediate sites other than the final predecessor are prime to three because they are outputs of forward moves. Of the three lifts modulo $3^{j+1}$ exactly two make the last predecessor prime to three. Each inverse preserves the class $3\bmod4$. Therefore this word accounts for fraction $3^{-j}$ of the eligible residues. Distinct words are disjoint by the unique reverse choice. Summing gives $(1/3+1/9)^k$.

## 4. How often a path missing 1 has to rise

First consider a move with $F(z)\le z$. Its slope satisfies $3^j<2^t$ by the positive additive term. We claim
$$
8j\le5t. \tag{3}
$$
For $1\le t\le12$ this follows by checking integer powers. For larger $t$, (1)'s slope inequality still holds by comparison with the first site, regardless of the direction of the move. Writing $\theta=\log_2 3$ gives
$$
j\le1+\frac{15(t-1)}{16\theta}\le5t/8\qquad(t\ge13)
$$
by $\theta>84/53$. This proves (3).

Start at a head $z$ on a path missing 1. Let $m$ be the length of a sequence of complete moves ending at a head $w$, with $J$ odd departures overall. Let $A$ count one-step rises and $B$ three-step rises. Since their respective contributions to $8J-5m$ are 3 and 1, (3) implies
$$
3A+B\ge8J-5m.
$$
The [finite check](../checks/rises.js) verifies that all starts through 4096 reach 1. Thus every odd input on this path exceeds 4096. For $L=3+1/4096$,
$$
w\le zL^J/2^m,\qquad
3A+B\ge (8\log_L2-5)m+8\log_L(w/z). \tag{4}
$$
The coefficient $8\log_L2-5$ exceeds $3/64$, since $12289^{323}<4096^{323}2^{512}$.

**Stopping inside a move.** Fix any length $n$ from $z$ and let $m\le n$ be the last completed boundary, permitting $m=0$. The next head is found in at most $1+16\log_2(Tw)\le17+16\log_2 w$ steps. Thus
$$
(3/64)(n-m)\le 51/64+(3/4)\log_2 w\le 1+8\log_L w .
$$
The positive endpoint term in (4) covers this cost. Therefore the number of fully completed rises satisfies
$$
A+B\ge n/64-(8/3)\log_L z-1/3 .
$$
Starting instead from any positive $x$ missing 1 costs at most $17\log_2(2x)$ initial shortcuts to get to a head $z\le2x$, by §1. Consequently at least
$$
n/64-4\log_2(2x)
$$
rises are completed within the first $n$ shortcuts, counting after that initial reduction. The bound is trivial if this reduction has not finished. It applies equally to a nonstandard cycle and an escape.

For an escape we may discard a fixed initial segment and use an arbitrarily large lower bound on future odd inputs. Replacing $3/64$ by $8\log_L2-5$ in the endpoint estimate works since this coefficient is less than $1/16$ for $L\ge3$ near 3. Passing to the limit gives a lower rate of at least $(8\log_3 2-5)/3$, about $0.01581$.

## 5. What was checked and what remains

Run **node collatz/checks/rises.js**. The script includes the 86 unit heads enumerated by [the preceding sieve](../checks/heads.js) below $2^{26}$. It verifies each label, computes the next one by exact tilted comparisons, and checks the classification and the inverse test. To reproduce completeness of that list, run the sieve as well.

| Outgoing moves | Count |
|---|---:|
| One-step rises | 39 |
| Three-step rises | 11 |
| Falls | 35 |
| Ties | 1 |

The tie is the return from 1 to 1. Of the 50 rises, 40 end below the same cutoff. An example with both types is
$$
3542887 \ \xrightarrow{O}\ 5314331 \ \xrightarrow{OOE}\ 5978623 .
$$
The code also checks all the small slope comparisons, replays each start up to 4096 and exhausts the residue count (2) for $1\le k\le6$. At $k=6$, exactly 8,192 of 1,062,882 eligible classes pass.

**Gap.** The backward residue count constrains consecutive rises, while (4) forces frequent rises that could be scattered. Neither estimate forces a contradiction. A next test is to keep the residues through an intervening falling move and bound how much choice it restores.
