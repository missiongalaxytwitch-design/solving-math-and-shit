# How many tilted minima can reach a specified one?

1 January 2027 · Conditional lower bound · [Checks](../checks/abundance.js) · [Reachability](049-reach.md) · [Log](../LOG.md)

**Follow-up.** The three inputs to this conditional deduction are derived in [Note 053](053-carry.md) and [Note 054](054-reserve.md).

Fix a ternary unit class $C$ modulo $3^m$. For a head $z$ write $N_C(X;z)$ for the number of heads $x\le X$ in $C$ whose forward shortcut orbit reaches $z$. Recall that a head is prime to three and satisfies $2^{t/16}T^t x\ge x$ at every time $t$.

**Conditional statement.** Use inputs A and B of [Note 049](049-reach.md) and the extra entropy input specified below. Define
$$
a_c=\frac{16\ln3}{15\ln2},\quad h(a)=a\ln a-(a-1)\ln(a-1),\quad
\beta_c=\frac{h(a_c)-\ln3}{a_c\ln2-\ln3}
=0.6113265982\ldots .
$$
For every fixed $0<\beta<\beta_c$,
$$
N_C(X;z)\gg_{C,\beta}(X/z)^\beta \tag{1}
$$
once $X/z$ is sufficiently large in terms of $C,\beta$. The constants are uniform in the chosen head $z$. In particular the estimate applies to the component reaching 1 and would apply separately to any proposed counterexample's component.

There are two parts. The inputs of Note 049 alone already give (1) with an unspecified positive exponent. The entropy input raises the range to the explicit threshold above. There is no assertion of optimality.

## 1. From many inverse lists to many heads

Use the legal inverse labels $I_e(u)=(2^eu-1)/3$ and the score $g(e)=\ln3-(15/16)e\ln2$ of Note 049. Cost means the sum of labels. Suppose there are a fixed length $B$, a number $\ln3/\ln2<b<a_c$ and a number $s>0$ such that **at every unit root** at least $\exp(Bs)$ different legal lists of $B$ labels have cost at most $Bb$. We prove (1) for
$$\beta\le s/(b\ln2-\ln3). \tag{2}$$

Concatenate $r$ such blocks from $z$. Every block raises the score by at least $d=B(\ln3-(15/16)b\ln2)>0$. The last score is within $Bg(1)$ of the running maximum, since no single increment exceeds $g(1)$ and block boundaries increase. Continue with good blocks only until the first new strict record. This requires at most $1+\lfloor Bg(1)/d\rfloor$ further blocks. At that point use [Note 049, §4](049-reach.md) to reach $C$ by a strict record of bounded length and cost, uniformly in the current root. The final score is a strict record for the whole list. Thus the endpoint is a head reaching $z$.

All added labels together have bounded number and cost, independent of $r,z$. At each inverse step the new integer is smaller than $2^e/3$ times the previous one. So for a fixed constant $K$ each endpoint satisfies
$$x\le K z\exp(rB(b\ln2-\ln3)).$$
A particular endpoint determines a unique inverse list at each fixed total number of labels. Indeed follow the odd sites forward, counting halvings until the next odd site. The total number of possible lengths is bounded independently of $r$. Thus the $\exp(rBs)$ or more original choices give at least a constant times that many distinct endpoints. Taking the largest $r$ permitted by the height bound proves (2), including for height thresholds between the resulting scales.

For a first application use a large $n$ supplied by input A. At each root there are two legal choices among the first six labels, since 2 generates the units modulo nine. Follow each by an $n$-word of cost at most $5n/3$. Then $B=n+1$, $b=(6+5n/3)/B<a_c$ for large $n$, and $s=\ln2/B$ work. This gives a positive exponent with only A and B.

## 2. The additional input and a stationary rule

Write $\kappa=1.641794\ldots$ for the unique solution $a>1$ of $h(a)=\ln3$. Fix $\kappa<a<a_c$. We use the following part of the random word construction from [Skryl, The exact inverse cost and entropy of Collatz paths, §§5–8](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md#8-passing-to-the-minimum-over-roots).

**Input C.** At an initial root uniform on the class 2 modulo 3 there are finite-cap random legal words $W$ of arbitrarily large length $n$ with
$$
\mathbb E\,\mathrm{cost}(W)/n\le a+\eta,\qquad H(W)/n\ge h(a)-\eta
$$
for any $\eta>0$. The cap may depend on the choices. Entropies here are in nats. In §8 of the source, take large even $L$, then large $r$ with $n=1+rL$. The displayed estimates there use $\ln N_L=Lh(a)+o(L)$ and mean cost per block approaching $\lfloor aL\rfloor$. We are using the random-word estimates themselves. This note does not independently verify the carry argument behind them.

As in [the source's transfer argument, §3](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzCarryTransfer.md#3-direct-transfer-of-a-random-word), retain $W$ jointly with the initial residue $R$ modulo $3^{n+1}$, and resample the remaining root digits uniformly and independently. Legality persists. Since $R$ has at most $3^n$ choices,
$$
H(W\mid R)\ge H(W)-n\ln3 .
$$
Append one label of cost at most six to restore the starting law and average the $n+1$ edge laws as in [Note 049, §2](049-reach.md). The conditional entropy of the label given the current unit in this averaged law is at least $H(W\mid R)/(n+1)$. Indeed choose the time uniformly, then condition additionally on time, initial state and preceding labels. This can only reduce the entropy. Summing the first $n$ conditional entropies gives $H(W\mid R)$ by the chain rule and independence of the resampled tail.

The stationary edge law so obtained has locally constant densities. Mix in an arbitrarily small fraction of a stationary law positive on all legal edges within the cap, enlarged to at least six. Mean cost and conditional entropy vary continuously on this fixed finite partition. Given $\epsilon>0$, by choosing $\eta$ small, $n$ large and the mixture small, the resulting rule has stationary mean cost at most $a+\epsilon$ and stationary conditional entropy at least
$$s_0=h(a)-\ln3-\epsilon.$$

## 3. Counting from each individual root

Let $p(e\mid u)$ be the transition probabilities of that rule. The cost $e$ and information $-\ln p(e\mid u)$ are bounded on legal transitions. Their conditional means at the current unit are locally constant. By input B, choose a fixed subblock size $l$ so that from **every** starting unit the expected averages over $l$ steps are within $\epsilon$ of the respective stationary means.

Run $m$ such subblocks, $B=ml$. For either observable subtract the conditional expected sum at the start of each subblock from its actual sum. The resulting differences are bounded by a constant times $l$ and have zero conditional mean, hence are pairwise orthogonal. The variance of their sum is $O(ml^2)$. By Chebyshev's inequality, uniformly over initial units, for large $m$ there is probability at least $1/2$ that
$$
\mathrm{cost}\le B(a+3\epsilon),\qquad
-\ln\Pr(\text{realized word}\mid\text{initial unit})\ge B(s_0-2\epsilon).
$$
For the second identity the chosen labels and initial unit determine the full path, so the word probability is the product of transition probabilities. There must therefore be at least $\exp(B(s_0-3\epsilon))$ such words for sufficiently large $B$.

Apply §1 with $b=a+3\epsilon<a_c$ and $s=h(a)-\ln3-4\epsilon>0$. For any desired $\beta<\beta_c$, choose $a$ close enough to $a_c$ from below and then $\epsilon$ sufficiently small that (2) holds. This proves (1).

## 4. Adding a prescribed binary prefix

A fixed parity word of length $t$ with $j$ odd steps prescribes one binary residue modulo $2^t$. Assume every nonempty prefix of length $r$ with $i$ odd steps satisfies
$$3^{16i}>2^{15r}.$$
The lower bound (1) still holds if the heads must start with that word. The constants can now depend on the word.

Indeed for the full word write $2^t y=3^j x+D$. For a desired initial unit class $x\equiv v\bmod3^m$, ask for a terminal head $y$ reaching $z$ with
$$
y\equiv (3^jv+D)2^{-t}\bmod3^{m+j}.
$$
For a nonempty word this is a unit since it begins with an odd step and $D$ is a unit modulo three, by the last odd contribution. The integer inverse has the required class and follows the word by [Note 046, §2](046-falls.md). All comparisons through $y$ hold by the prefix condition. Those afterwards follow from $y$ being a head. Taking $y\le 3^jX/2^t$ guarantees $x\le X$ and the affine map is injective. The empty word imposes no restriction.

Conversely a negative tilted log slope on any prescribed prefix bounds $x$ absolutely by its fixed affine addition and the head comparison. There is no equality at positive length. Thus the prefix test exactly distinguishes the binary classes admitting arbitrarily large examples under these hypotheses.

## 5. What the computation checks

Run **node collatz/checks/abundance.js**. The integer interval calculation encloses $\beta_c$ strictly between 0.6113265982 and 0.6113265983. Each logarithm uses the first 80 terms of $2\operatorname{atanh}((p-q)/(p+q))$ for $\ln(p/q)$, with argument at most $1/2$, unit rounding errors at scale $10^{-20}$ and a geometric tail. We use $a_c\ln2-\ln3=\ln3/15$.

The other calculation takes the 54 actual heads from Note 049, reconstructs the inverse list from 1 for each, and compares $3^{16j}/2^{15t}$ exactly after $j$ labels of total cost $t$. For 44 of them the last score is a strict record. The other ten, including 16497899, still pass the genuine head comparisons when the additions are retained. Thus the construction counts a sufficient family. These examples do not verify the asymptotic estimate.

**Limit.** No rate uniform in the ternary precision $m$ is supplied here. A fixed residue constraint leaves many convergent examples, but the bound may deteriorate rapidly as the number of prescribed digits grows.
