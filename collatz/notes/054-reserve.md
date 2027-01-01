# Constructing many short inverse paths

1 January 2027 · Working proof · [Integer checks](../checks/reserve.js) · [Digit lemma](053-carry.md) · [Log](../LOG.md)

This fills the other two outside inputs used in [Note 049](049-reach.md) and [Note 050](050-abundance.md). Together with [Note 053](053-carry.md) it gives an argument within the notebook for the availability of arbitrarily large heads in every ternary unit class, reaching **any chosen head**. It also supplies the hypothesis of [Note 052](052-holes.md). These deductions concern inverse paths. They allow the starting integer to vary.

**Source and status.** We adapt [Skryl's inverse entropy argument, §§5–8](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md), which supplies the underlying theorem, and the [finite construction, §4](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFiniteSlope.md). Here both modes use the same list of compositions. A large extra gap in the second mode allows a public correction to one digit. The martingale argument in Note 053 controls how often this mode is needed. This is a mathematical write-up with finite tests. We have not formally verified the proof.

## 1. Target

Use the inverse step $I_e(x)=(2^ex-1)/3$ on ternary units, legal when the result is a ternary unit. The cost of a word is the sum of its positive labels. Put
$$
h(a)=a\ln a-(a-1)\ln(a-1),\qquad h(\kappa)=\ln3,\qquad\kappa>1.
$$
This root is unique by strict increase. For each $a>\kappa$ and $\eta>0$ we construct random legal words $W$ of arbitrarily large length $n$, coupled with a uniform root on the class 2 modulo 3, satisfying
$$
\mathbb E\,\mathrm{cost}(W)\le n(a+\eta),\qquad
H(W)\ge n(h(a)-\eta).\tag{1}
$$
Here entropy is in nats and the label cap may depend on $a,\eta$. Uniform on the root class means all higher trits are independent and uniform. This will prove input C. We will also derive input A, the existence of cheap words from every supplied root.

## 2. An experiment producing uniform digits

Fix a large $L$ and set
$$
A=\lfloor aL\rfloor,\qquad q=3^L,\qquad N=\binom{A-1}{L-1}>2q.
$$
Such $L$ exist since $(\ln N)/L\to h(a)$ by Stirling. A composition is specified by the cumulative sums $0<u_1<\dots<u_L=A$. There are $N$ choices.

Start with hidden state $Z_0=0$ and its conditional law $\Lambda_0$ given the public record, here a point mass. At time $j$ write $Z=Z_j,\Lambda=\Lambda_j$. Given the public record, choose mode $b\in\{0,2q\}$ independently of $Z$ with probabilities specified below. Draw a fresh uniform composition independently. Define
$$
B=\sum_{i=1}^L3^{i-1}2^{-b-u_i},\quad
C=(Z+B)\bmod q,\quad
Z_{j+1}=2^{A+b}(Z+B-C)/q . \tag{2}
$$
All these operations make sense in ternary integers since two is a unit. The public record receives $b,C$. Update $\Lambda$ by conditioning on that pair and taking the law of $Z_{j+1}$. In particular the composition remains hidden.

For the choice of mode first compute $p$, the law of $C$ if $b=0$ with $Z$ drawn from $\Lambda$. Choose the regular mode $b=0$ with probability
$$w=1/(q\max_i p_i).$$
In regular mode put $C'=C$. In reserve mode $b=2q$ draw $C'$ by fresh randomness using
$$
\Pr(C'=i\mid\text{previous record},\ b=2q)
=\frac{1/q-wp_i}{1-w}.
$$
Skip that mode if $w=1$. This law is nonnegative and sums to one. The new digit $C'$ is uniform given the public record **before** the current mode is selected. In reserve mode it is drawn independently of the composition, $C$ and the hidden state given that previous record and the mode. Publishing it does not change the posterior after $b,C$ are known.

## 3. Why reserve mode has vanishing average frequency

The measure $\Lambda_j$ evolves by a Markov rule on the compact space of probability measures on $\mathbb Z_3$ with weak convergence. Its transition operator takes continuous functions to continuous functions. Indeed the mode probabilities use only the first-digit probabilities and a maximum with denominator bounded away from zero. For fixed mode and composition the digit test uses a set both open and closed, and the update of $Z$ is continuous on it. For a positive-probability observation the normalized posterior therefore varies continuously. An observation tending to zero probability contributes a term bounded by a constant times that probability. Only $b,C$ are needed for this transition.

Take any stationary law of this measure process. Sampling a hidden state from the current measure gives a stationary pair $(\Lambda,Z)$ as in [Note 053](053-carry.md), by the definition of the conditional update. We verify the lemma there with $D=0$.

For $r$ blocks use local indices $0,\ldots,r-1$ and write
$$
s_0=0,\quad s_{j+1}=s_j+A+b_j,\quad
F=\sum_{j<r}q^j2^{-s_j}B_j,\quad
G=\sum_{j<r}q^j2^{-s_j}C_j.
$$
The summary is just the list of modes. Iteration of (2) gives
$$
Z_r=q^{-r}2^{s_r}(Z+F-G). \tag{3}
$$
Given $\Lambda$, the modes and compositions depend on the initial hidden state only through its first $r$ base-$q$ digits. Indeed the successive observations require at most that many, by (2). The extra $C'$ draws are irrelevant to the state update and the rule.

Given the modes, $Z\bmod q^r$ and $F\bmod q^r$, we know $G\bmod q^r$ by (3). This determines the uncorrected $C_j$ successively, because each leading coefficient $2^{-s_j}$ is a unit. Hence it determines $G$ exactly and $\Lambda_r$ as required by condition 2 of Note 053.

It remains to check the conditional entropy lower bound. Given $\Lambda$ and $Z\bmod q^r$, the compositions have joint entropy $r\ln N$ since they are fresh independent draws. Revealing the modes costs at most $r\ln2$. At fixed modes $F$ determines the compositions. In fact it is a sum of $rL$ terms of the form $3^{i-1}2^{-v_i}$ with strictly increasing exponents $v_i$. Its reduced denominator is exactly $2^{v_{rL}}$, since after clearing it the last numerator is odd and the earlier terms are even. Subtract that last term and repeat. Knowing the modes then recovers all the $u_i$.

Only $O(r)$ digits are needed at fixed $L$. Indeed $2^{s_r}F$ is a positive integer less than $q^r 2^{r(A+2q)}$. Choose a fixed integer $c$ with $q^{c-1}>2^{A+2q}$. Knowing the modes and $F\bmod q^{cr}$ suffices. After also revealing the first $r$ digits of $F$, the conditional entropy left in the high digits, averaged over these revelations at each fixed initial $\Lambda,Z\bmod q^r$, is at least
$$r(\ln N-\ln2-\ln q)>0.$$
This is exactly the chain rule bound (1) of Note 053, including its conditioning.

The lemma concludes that every stationary law of the measure process is supported on the uniform measure. By compactness and continuity, every weak limit of average laws from the initial point mass is stationary, by telescoping. The bounded continuous function $1-w$ vanishes at the uniform measure because adding independent noise preserves a uniform digit. Hence the expected number of reserve choices in the first $r$ blocks is $o(r)$ as $r\to\infty$ with $L$ fixed.

## 4. Converting the public corrections into legal labels

At each block there is a unique even $0\le d_j<2q$ such that
$$
D_j=(2^{-d_j}-1)/3\equiv C'_j-C_j\bmod q.
$$
Indeed 4 has order $3^L$ modulo $3^{L+1}$. Starting with $4-1=3$, cubing increases by one the exponent of three in the difference from 1, by factoring the difference of cubes. The inverse powers of 4 therefore run through every residue equal to 1 modulo 3. In regular mode $d_j=0$.

Consider the convergent ternary series
$$Y=\sum_{j\ge0}q^j2^{-s_j}(B_j+D_j).$$
For any $r$, by (3) with $Z=0$,
$$
Y\equiv \sum_{j<r}q^j2^{-s_j}(C_j+D_j)\pmod{q^r}.
$$
The right side is uniform modulo $q^r$. At date $j$ all previous summands are public, and the next digit is their carry plus the old unit $2^{-s_j}$ times $C'_j\bmod q$. Thus the digit is uniform given the past. It follows that $\rho=(1+3Y)/2$ is uniform on the class 2 modulo 3.

Denote the $i$th cumulative composition sum of block $j$ by $u_{j,i}$. Define the physical cumulative costs
$$
T_{1+jL}=1+s_j+d_j,\qquad
T_{1+jL+i}=1+s_j+b_j+u_{j,i}\quad(1\le i<L).
$$
They strictly increase. In regular mode $b_j=d_j=0$ and in reserve mode $d_j<b_j$. Also $u_{j,L-1}<A$. Successive gaps, starting from $T_0=0$, are positive and bounded by $A+2q$ for large $L$.

Expanding the series for $\rho$ gives
$$\rho=\sum_{i\ge1}3^{i-1}2^{-T_i}.$$
For the boundary term at $1+jL$, combine the final composition term of the preceding block with $D_j$ using $1+3D_j=2^{-d_j}$. At $j=0$ use the initial $1/2$ in place of that preceding term. The interior terms appear unchanged. Applying the inverse label $T_1$ deletes the first term and resets the remaining times by subtracting $T_1$. The remaining series starts with a unit modulo three. Repetition proves that every gap is legal.

Take $n=1+rL$ and let $W$ consist of the first $n$ gaps. Its total cost is $1+s_r+d_r$. Section 3 gives expected cost $rA+o(r)$ at fixed $L$. Also $W$ recovers all $r$ complete compositions because
$$
\left\lfloor\frac{T_{1+jL}-1-jA}{2q}\right\rfloor
=\#\{i<j:b_i=2q\}\qquad(0\le j\le r).
$$
Differences recover the modes, and then the interior times recover each composition. Thus $H(W)\ge r\ln N$. First choose $L$ large and then $r$ large. This proves (1).

## 5. From a random root to every root

For the uniform cost input A one explicit parameter check suffices:
$$
L=240,\qquad A=399,\qquad
\binom{398}{239}>2\cdot3^{240},\qquad 399/240<5/3.
$$
Use §4 with this fixed pair and large $r$. This gives a finite word of random cost with
$$
(\mathbb E\,\mathrm{cost}(W)+6)/(n+1)<5/3.
$$

Use the finite flow construction of [Note 049, §2](049-reach.md) with this random word instead of a deterministic choice. For clarity, keep $W$ jointly with the root modulo $3^{n+1}$ and give the root a new independent uniform tail. This preserves legality. Conditional on the residue and $W$, the endpoint is uniform on one unit class modulo three. Append a label at most six taking that law back to the initial uniform law on class 2, chosen by the endpoint modulo nine. Average the $n+1$ edge laws. Source and destination marginals coincide and all densities are locally constant. The average cost is strictly below $5/3$.

Mix in sufficiently little of the stationary edge law choosing uniformly among all legal labels through a fixed cap covering the labels and at least six. Its existence and positive density were proved in [Note 053, §4](053-carry.md). The resulting rule has positive transition probabilities on every legal label up to the cap, depends on finitely many trits, and still has stationary mean below $5/3$. By the same section, expected average cost from every root is below $5/3$ for all sufficiently large lengths, uniformly. Thus from every root there exists a word with at most that average cost. This is input A.

The construction order avoids circularity. Note 053 proves the stationary and carry lemmas directly. Sections 2–4 here use only the carry lemma. The flow step then uses the stationary lemma. Only afterwards are the conclusions of Notes 049, 050 and 052 invoked.

## 6. Exact checks and limits

Run **node collatz/checks/reserve.js**. The script verifies the strict inequalities for $(L,A)=(240,399)$ by integer arithmetic. Separately it uses $(L,A)=(2,4)$, two full blocks and a third for the last boundary. There are three possible interior positions per block. For every one of the 27 composition triples, imposing reserve mode throughout and enumerating all $9^3$ corrected digit strings gives each of the $3^5$ allowed roots modulo $3^6$ exactly three times. It checks all five inverse labels and recovers the two complete compositions. Together with mixed and regular examples the test covers 19,872 histories.

The small model tests identities only. It does not satisfy $N>2q$. The limit argument runs with the block size held fixed while the number of blocks grows. No effective threshold for the number needed is given.

**What this settles within the notebook.** The arguments above supply A and C, and Note 053 supplies B. Taking these proofs together removes the need to assume the outside statements in the earlier deductions. Independent review of the complete argument remains worthwhile. The conclusion is that a class can contain many genuine forward paths to **each** specified head. There is still no argument forcing the specified heads themselves to meet, which is the central obstacle to a resolution.
