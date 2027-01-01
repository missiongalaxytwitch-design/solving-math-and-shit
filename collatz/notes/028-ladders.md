# Suffix minima and a 3-adic test for escape

1 January 2027 · Working proof · [Exact thresholds](../data/thresholds.csv) · [Checks](../checks/ladders.py) · [Log](../LOG.md)

**The test.** The least normalized height needed to reach rank 17 comes from the start 27. At rank 18 the minimizing start jumps to 4,255. We show how to compute each threshold in finite time. Proving that the thresholds grow without bound would rule out unbounded paths. A second positive cycle would still be a separate possibility.

Use the shortcut map $T(x)=x/2$ on even integers and $T(x)=(3x+1)/2$ on odd integers. An **escape** is a positive integer orbit tending to infinity. Any unbounded positive orbit escapes, since a repeated state makes the orbit eventually periodic.

We construct explicit open sets $E_R(K)$ of 3-adic integers. The index $R$ counts successive rises in the future minimum of the multiplicative part of a trajectory. An escape exists exactly when there is a fixed $K>1$ for which zero belongs to arbitrarily late sets. The sets shrink in measure, yet the set of points belonging infinitely often has the same positive dimension for every $K>1$, including values of $K$ for which zero is provably absent.

## 1. Parity words and the test

Read words in forward time, with letters $O,E$. For a word $W$ of length $n$ with odd positions $0\le i_1<\cdots<i_p<n$, define

$$
B_W=\sum_{r=1}^p 2^{i_r}3^{p-r},\qquad
A_W=\frac{3^p}{2^n},\qquad c_W=\frac{B_W}{2^n},\qquad C_W=\frac{B_W}{3^p}.
$$

Write $p(W)=p$. The affine map for the word is
$F_W(x)=A_W x+c_W=A_W(x+C_W)$, including when used as a formal map without parity restrictions. For the empty word $A=1$ and $c=C=0$. In particular,

$$
F_{UV}=F_V\circ F_U,\qquad C_{UV}=C_U+C_V/A_U. \tag{1}
$$

An integer $x$ follows $W$ exactly when $F_W(x)$ is integral. For the reverse implication, reduce $3^p x+B_W$ modulo 2. Its vanishing forces the correct first parity. Take the corresponding integer step and apply the same argument to the remaining word.

Define the following collection of nonempty words, called blocks here.

$$
\mathcal A=\{W:A_W>1,\quad A_V<1
  \text{ for every nonempty proper suffix }V\text{ of }W\}.
$$

Every block starts with $O$ and has $1<A_W\le3/2$. Every nonempty prefix of a block has gain greater than one, by dividing the full gain by the gain of the remaining suffix. The same prefix property holds for every concatenation of blocks. In reverse order the blocks form a prefix-free code. Indeed the reversed block first crosses above gain one at its final letter. No nonempty word has gain exactly one. Consequently concatenations decode uniquely from the right.

We use the 3-adic metric $|z-z'|_3=3^{-\nu_3(z-z')}$ for distinct points. A residue class modulo $3^p$ in $\mathbb Z_3$ is a ball of diameter and normalized Haar measure $3^{-p}$. The rational $c_W$ belongs to $\mathbb Z_3$ because its denominator is a power of two.

For a real $K>1$ and an integer $R\ge1$, let $\mathcal A^R$ consist of concatenations of exactly $R$ blocks. Set

$$
E_R(K)=\bigcup_{W\in\mathcal A^R}
\ \bigcup_{\substack{t\in\mathbb Z\\ c_W<t\le K A_W}}
       \left(t-c_W+3^{p(W)}\mathbb Z_3\right),
\qquad
E_\infty(K)=\bigcap_{r\ge1}\bigcup_{R\ge r} E_R(K). \tag{2}
$$

The inequalities on $t$ are ordinary real inequalities. Only the residue class uses the 3-adic interpretation. The sets $E_R(K)$ need not be treated as nested. Membership in $E_\infty(K)$ means membership for infinitely many $R$.

For example, $OOE$ is one block. Its proper nonempty suffixes have gains $1/2$ and $3/4$, and its full map is $(9x+5)/8$. For $K=4$, $t=4$ fits the real window. The center $4-5/8=27/8$ is zero modulo 9, as expected from $3\to5\to8\to4$. This shows why a single hit at zero is insufficient.

**Results.** With $\alpha=\log_3 2$, $\delta=1-\alpha$, $\beta=\log_2(3/2)$ and $h=H_2(\alpha)=-\alpha\log_2\alpha-\delta\log_2\delta$, we have the following statements.

1. An escape exists if and only if $0\in E_\infty(K)$ for some fixed $K>1$. One may restrict $K$ to integers at least two.
2. For every fixed $K>1$, the Haar measure of $E_R(K)$ is at most $K(3/4)^R$. The sum of the $h$-powers of the diameters in the displayed cover (2) is at most $Kq^R$, where $q=\delta+\alpha(2\delta)^\beta<0.9$.
3. For every fixed $K>1$,
   $$
   \mathcal H^h(E_\infty(K))=0,\qquad
   \dim_H E_\infty(K)=h=0.9499555\ldots. \tag{3}
   $$

Section 3 gives the finite calculation. Section 4 shows what happens to ordinary integers near zero as the rank increases.

## 2. Why an escape gives these blocks

Let $x_n=T^n(x_0)$, let $P_n$ count odd departures before date $n$ and put $G_n=3^{P_n}/2^n$. If the orbit escapes, it has distinct states. The elementary visit bound in [Note 025, Section 4](025-parity.md#4-a-bound-on-visits-to-an-interval) gives $O(D^{0.95})$ visits to any interval of $D$ integers. We use only its elementary argument, without the external estimate or the pair-count certificate in that note. Summing $O(2^{0.95j})2^{-j}$ over dyadic intervals gives $\sum_n 1/x_n<\infty$. Hence

$$
\frac{x_n}{G_n}
=x_0\prod_{\substack{0\le i<n\\ x_i\ \mathrm{odd}}}
       \left(1+\frac1{3x_i}\right)
=x_0+\sum_{\substack{0\le i<n\\ x_i\ \mathrm{odd}}}\frac1{3G_i}
$$

increases weakly to a finite limit. In particular $G_n\to\infty$.

Mark all dates $j$ such that $G_j<G_i$ for every $i>j$. Every tail has a unique minimum, since gains at distinct dates are unequal and tend to infinity. There are infinitely many marks. Each is also a strict future minimum of the actual states $x_i$, by monotonicity of $x_i/G_i$. We do not require the converse.

If $j<k$ are consecutive marks, $k$ minimizes the gain over all dates after $j$. Thus $G_k/G_j>1$ and $G_k/G_i<1$ for $j<i<k$. This is exactly the block condition. Restart at the first mark, calling its positive state $m$ and resetting initial gain to one. Let $W_R$ run from this mark through the next $R$ blocks. There is a fixed $K>1$ with

$$
m+C_{W_R}<K\qquad\text{for every }R, \tag{4}
$$

by convergence of the normalized states on the restarted trajectory. Take $t=F_{W_R}(m)$. Then $c_{W_R}<t<K A_{W_R}$ and $t-c_{W_R}=3^{p(W_R)}m/2^{|W_R|}$. This gives $0\in E_R(K)$ for every $R$.

Conversely, if $0\in E_R(K)$, choose $W,t$ as in (2). The congruence shows that

$$
m=\frac{2^{|W|}t-B_W}{3^{p(W)}}=\frac{t-c_W}{A_W}
$$

is an integer with $0<m<K$, since $C_W>0$. Integrality of $F_W(m)=t$ ensures that $m$ follows $W$. If this happens for arbitrarily large $R$ at fixed $K$, some fixed positive $m<K$ realizes such words of unbounded length. Every nonempty prefix of each has gain greater than one. Therefore all nonempty prefixes of the trajectory from $m$ have gain greater than one.

An eventually periodic positive trajectory cannot have this property. On a cycle the gain is strictly below one, since the cycle has an odd departure and its positive affine offset must be canceled in returning to the starting value. Repeating the cycle drives the cumulative gain to zero. Thus $m$ escapes. Enlarging $K$ only enlarges the sets, proving the assertion about integer $K$.

## 3. A finite test at every rank

A finite word is a concatenation of blocks if and only if every nonempty prefix has gain greater than one. The forward implication was proved in §1. For the converse mark the dates $0\le i<n$ with $G_i<G_j$ for all $i<j\le n$, and adjoin the endpoint $n$. The marks start at 0. Each next mark minimizes gain on the remaining nonempty tail, so the same argument as in §2 partitions the word into blocks.

Call the number of blocks the **rank** of the prefix. Each extra step can increase the rank by at most one. To update the list of marked gains, include the old endpoint, remove the final entries greater than the new gain, and append the new endpoint. This works because the marked gains are strictly increasing. An earlier unmarked date cannot become marked by extending the word.

For each $R\ge1$ define

$$
K_R=\min\{T^n(m)/G_n:\ m\ge1,\ \text{the prefix from }m
\text{ has rank }R\}.
$$

Here the rank condition includes the positive-gain requirement on every nonempty prefix. Thus $0\in E_R(K)$ exactly when $K_R\le K$. The minimum is attained and computable, as follows.

* The all-odd word of length $R$ from $2^R-1$ has rank $R$ and normalized endpoint $2^R-(2/3)^R$. Hence it suffices to use the trial cutoff $K=2^R$, or any smaller cutoff known to admit a hit.
* Test only odd $m<K$. Stop on reaching rank $R$, on the first prefix with $G_i\le1$, or when $x_i/G_i>K$. Once either inequality disqualifies a prefix, no extension can qualify. Once rank $R$ is reached, the normalized value cannot decrease.
* Before the first hit, every eligible prefix has rank at most $R-1$ and hence gain at most $(3/2)^{R-1}$. By the correction sum in §2, each odd departure through the hitting step adds at least $(2/3)^{R-1}/3$ to the normalized value. Up to and including the first rank-$R$ hit, a qualifying prefix of length $n$ with $p$ odd inputs must therefore have $p\le 3(K-1)(3/2)^{R-1}$ and $n<p\log_2 3$. This bounds the search even when there is no hit.

In particular each single question is finite although the block alphabet in (2) is infinite. The strict increase

$$
K_{R+1}\ge K_R+\tfrac13(2/3)^R
$$

follows by removing the last block of a minimizing word. The removed block starts with an odd step and its preceding gain is at most $(3/2)^R$. The displayed increments are summable, so this estimate alone cannot prove unbounded growth.

**Exact remaining question for escape.** There is no positive escape if and only if $K_R\to\infty$. Indeed a bounded sequence gives a fixed $K$ with hits at every level, while §2 gives a uniform bound on all $K_R$ from any escape. Nontrivial cycles would still have to be excluded separately.

## 4. A growing interval of integer shifts

An integer $z$ belongs to a ball in (2) precisely when
$m=(t-z-c_W)/A_W$ is integral. Then $F_W(m)=t-z$. Positivity of $m$ must be checked when $z>0$.

Each of the $R$ blocks starts with an odd departure. At those dates the preceding gain is strictly less than $A_W$, since each remaining block gains more than one. The offset sum in Section 2, or the formula for $B_W$, therefore gives

$$
K>C_W\ge \frac{R}{3A_W} \tag{5}
$$

whenever $t$ is allowed by (2).

**A one-sided strengthening.** For any fixed $K>1$, each of the following implies the other two.

* $0\in E_\infty(K)$.
* Some integer in $[-R^{20/19},R/(3K)]$ belongs to $E_R(K)$ for arbitrarily large $R$.
* Every integer in $[-R^{20/19},0]$ belongs to $E_R(K)$ for all sufficiently large $R$.

Write $h_0=17047/17945<0.95$. Use the elementary interval visit bound of [Note 027, §2](027-projection.md#2-numerical-inputs) with exponent $h_0$. Only the single-orbit estimate is needed. For any positive start, even one eventually cycling, the set of distinct values ever seen obeys this estimate. In the periodic case use the prefix up to but excluding the first repetition.

Suppose the second condition holds and extract $m$ as above. For $0\le z\le R/(3K)$, (5) gives $m>-1$. For negative $z$ we have $m>0$ directly. An integral start following $W$ is odd, so always $m\ge1$.

The $R+1$ states at block boundaries strictly increase because every block gains more than one and has nonnegative offset. All are at most the endpoint $y=t-z$. Consequently

$$R+1\ll y^{h_0},\qquad y\le K A_W+R^{20/19}.$$

Since $1/h_0>20/19$, it follows that $A_W\gg_K R^{1/h_0}$ and $|z|/A_W=o(1)$. Therefore $m+C_W=y/A_W\le K+o(1)$. As in §2, one bounded positive start recurs on a subsequence, escapes, has every nonempty prefix gain above one, and satisfies $\lim x_n/G_n\le K$. The last conclusion uses monotonicity of the normalized values. Using this start at its successive gain minima gives zero membership at every rank, including when the limit equals $K$.

For the converse take $0\in E_\infty(K)$. Section 2 gives such an escaping start $m$ with normalized limit at most $K$. Use its first $R$ complete blocks between successive gain minima. Their endpoint $y$ obeys $y\le K A_W$, so the same argument gives $A_W\gg_K R^{1/h_0}$. For $-R^{20/19}\le z\le0$ choose $t=y+z$. It satisfies $c_W<t$ for sufficiently large $R$ because $y-c_W=mA_W$. Also $t\le K A_W$ and $z$ is in the required residue class. This proves the third statement, which trivially implies the first.

If the cutoff exceeds the normalized limit by a fixed positive amount, there is room at the upper endpoint as well. In that case

$$[-R^{20/19},R^{20/19}]\cap\mathbb Z\ \subseteq\ E_R(K) \tag{6}$$

for every sufficiently large $R$. Thus for some fixed $K$ the full inclusion (6) is also equivalent to existence of an escape. The argument does not infer any of these integer hits from a measure estimate.

## 5. Two upper bounds for the cover

For one word the number of allowed $t$ is at most $K A_W$, since $c_W\ge0$. First weight each ball by its Haar measure. Its total contribution for this word is at most $K A_W 3^{-p(W)}=K2^{-|W|}$.

In a fair random word read in reverse time, the running gain has mean-one multiplicative increments, $3/2$ and $1/2$. It is a nonnegative martingale. The total probability of the reversed block code is the probability of ever crossing strictly above one. A first $O$ succeeds with probability $1/2$ before conditioning. Conditional on a first $E$, the gain starts at $1/2$ and has probability at most $1/2$ of subsequently crossing one. To see this, stop at the first crossing or a fixed time limit. The expected stopped gain is $1/2$ and dominates the probability of crossing by that time. Let the limit increase. Hence

$$
\sum_{W\in\mathcal A}2^{-|W|}\le\frac34,\qquad
\mu(E_R(K))\le K(3/4)^R.
$$

For the critical power of the diameter, assign probability $\alpha$ to $O$ independently at each step. Write $w(W)=\alpha^p\delta^{n-p}$ for a given word. The entropy definition and $\log_2 3=1/\alpha$ give the exact identity

$$
 A_W 3^{-hp}=w(W)(2\delta)^{\log_2 A_W}.
$$

The factor after $w(W)$ is below one on every block. On the one-letter block $O$ it equals $(2\delta)^\beta$. All other reversed blocks start with $E$ and have total probability at most $\delta$ by prefix-freeness. Consequently

$$
\sum_{W\in\mathcal A}A_W3^{-hp(W)}
\le\delta+\alpha(2\delta)^\beta=q.
$$

For a rational check, $3^{63}<2^{100}$ and $3^{50}>2^{79}$ give $\alpha>0.63$, $\beta>0.58$. Also $37^{29}50^{21}<42^{50}$ gives $0.74^{0.58}<0.84$. Thus $q<1-0.63(1-0.84)<0.9$.

The weights multiply under concatenation. Summing over $R$ blocks and then over allowed $t$ bounds the total $h$-power of the displayed diameters by $Kq^R$. Each diameter is at most $3^{-R}$. Covering $E_\infty(K)$ by all levels $R\ge r$ costs at most $Kq^r/(1-q)$, which tends to zero. This proves the zero-measure statement in (3) and the upper bound on dimension.

## 6. Many blocks with separated residues

We next construct lower bounds on dimension. Two details matter here. The offsets of different words can coincide modulo $3^p$, and the real window in (2) has a lower endpoint that grows with the word.

Put $\lambda=\log_2 3$. Choose arbitrarily large positive integers $n$ at which

$$
p=\lceil n/\lambda\rceil,\qquad e_n=p\lambda-n
$$

gives a new strict minimum of the positive discrepancies $e_d$ for $1\le d\le n$. Such $n$ exist since $1/\lambda$ is irrational and its integer multiples modulo one come arbitrarily close to one from below. For completeness, the pigeonhole principle gives a positive multiple with fractional part within any specified distance of zero or one. If the fractional part is a small positive $u$, multiplying that index by $\lfloor1/u\rfloor$ gives fractional part in $(1-u,1)$. We have $e_n\to0$ along these records and $p/n\to\alpha$. Take $n$ large enough that $0<p<n$ and $e_n<\beta$.

Consider any word of length $n$ with $p$ odd letters. Give $O$ the increment $\lambda-1$ and $E$ the increment $-1$, so the total is $e_n>0$. Rotate the word to start immediately after its least partial sum among dates $0,\ldots,n-1$. These sums are distinct, as no nonempty word has gain one. All nonempty partial sums of the rotated word are positive. Before wrapping this follows by minimality and the positive total, and after wrapping the total $e_n$ is added to a nonnegative difference of partial sums.

Every proper nonempty partial sum at date $d$ is then at least $e_d>e_n$. Subtracting it from the full sum gives a strictly negative suffix sum. The rotated word therefore belongs to $\mathcal A$. At most $n$ original words can have any given rotation as their output. There are at least $\binom np/n$ blocks of this size and odd count.

For each such block, the gain before any odd departure is at least one, so $0<C_W\le p/3$. At fixed $n,p$, equality of $c_W$ modulo $3^p$ is equivalent to $B_W$ being congruent modulo $3^p$, hence to $C_W$ differing by an integer. At most $1+p/3$ distinct values of $C_W$ lie in any such class. Moreover $B_W$ determines the word uniquely once $n,p$ are fixed. Its 2-adic valuation is $i_1$. Subtract $2^{i_1}3^{p-1}$, then recover $i_2$ from the valuation of the remainder, and continue until all odd dates are known.

Choose one block from each distinct class. This gives a finite alphabet $\mathcal F\subset\mathcal A$ of size $M$ with

$$
M\ge\frac{\binom np}{n(1+p/3)},\qquad
A_U=a=\frac{3^p}{2^n}>1\quad(U\in\mathcal F). \tag{7}
$$

The maps $F_U$ act on $\mathbb Z_3$ as similarities with ratio $3^{-p}$. Their images are the disjoint balls $c_U+3^p\mathbb Z_3$. In particular $M\ge2$ for all sufficiently large chosen $n$.

For a small check, $n=11$ is a record length with $p=7$. Among the $\binom{11}{7}=330$ choices of odd positions, requiring $3^{p(V)}<2^{|V|}$ on every nonempty proper suffix $V$ leaves 30 blocks. The 30 values of $B_W$ are distinct modulo $3^7$. The proof above allows collisions at other lengths.

## 7. A subset of the limsup for every fixed $K>1$

Fix $K>1$ and one of the finite alphabets in (7). We will exhibit a subset of $E_\infty(K)$ with dimension at least $\log M/(p\log 3)$. The construction uses a single 3-adic translation for all its infinite sequences.

**A common real window.** For words built from the blocks in $\mathcal F$ and the singleton $O$, set

$$
g=\min(a,3/2)>1,\qquad
C_*=\frac{\max_{U\in\mathcal F\cup\{O\}} C_U}{1-g^{-1}}.
$$

Repeated use of (1) bounds every such $C_W$ by $C_*$. Choose an integer $r\ge1$ so large that $\kappa=1+(2/3)^r C_*<K$. For any word $V$ built from these blocks,

$$
C_{O^r V}=1-(2/3)^r+(2/3)^r C_V\le\kappa. \tag{8}
$$

Here $O^r$ is a concatenation of $r$ singleton blocks. The estimate (8) concerns a prefix in forward time.

**Nested choices in reverse block order.** Form an infinite list $U_1,U_2,\ldots$ of whole blocks, starting at the terminal end and moving backwards. At stage $j$ append $m_j$ freely chosen members of $\mathcal F$ and then $r$ forced copies of the singleton $O$. The letters inside each $U_i$ remain in forward order. The forward word at the end of stage $j$ is

$$
W_j=U_{R_j}U_{R_j-1}\cdots U_1,\qquad
f_j=\sum_{i=1}^j m_i,\qquad R_j=f_j+rj.
$$

Thus $W_j$ starts with $O^r$. Its odd count and real gain are independent of the free choices,

$$
P_j=pf_j+rj,\qquad A_j=a^{f_j}(3/2)^{rj}.
$$

Starting with $P_0=0$, choose each $m_j\ge j$ large enough that

$$
(K-\kappa) A_j\ge 3^{P_{j-1}}. \tag{9}
$$

This is possible because $a>1$. Starting with $t_0=0$, choose an ordinary integer $t_j$ in $(\kappa A_j, K A_j]$ congruent to $t_{j-1}$ modulo $3^{P_{j-1}}$. Such an integer exists by (9), since every half-open interval of length at least the modulus meets each residue class. By (8) each $t_j$ works in (2) for **every** choice of the free blocks at that stage. The coherent integers $t_j$ converge in $\mathbb Z_3$ to a common point $t_*$ with $t_*\equiv t_j\bmod 3^{P_j}$.

For each infinite choice sequence, the balls

$$
F_{U_1}\circ\cdots\circ F_{U_\ell}(\mathbb Z_3)
$$

are nested and shrink to a point $y$, because each block has at least one odd letter. At $\ell=R_j$ the composition is exactly $F_{W_j}$ by (1). Thus $y\equiv c_{W_j}\bmod 3^{P_j}$, and

$$
t_*-y\in t_j-c_{W_j}+3^{P_j}\mathbb Z_3\subseteq E_{R_j}(K).
$$

The same point $t_*-y$ lies in infinitely many of the required sets. Reflection followed by translation is an isometry of $\mathbb Z_3$.

**Dimension of the constructed subset.** Give each free block equal probability $1/M$, independently, and give each forced block probability one. At a depth of $\ell$ whole blocks let $f$ be the number of free blocks and $u$ the number of forced ones. Each resulting ball has diameter $3^{-D_\ell}$ where $D_\ell=pf+u$, and mass $M^{-f}$. Distinct choices to that depth give disjoint balls by the first differing free block and the disjointness in Section 6.

We have $u=o(f)$ along all depths, including within stages. Indeed, during stage $j$ we have $u\le rj$ and $f\ge j(j-1)/2$. Successive $D_\ell$ increase by at most $p$. For any $0<s<\log M/(p\log 3)$ we therefore have $M^{-f}\le3^{-sD_\ell}$ for all sufficiently large $\ell$. A ball of diameter $3^{-d}$ with $D_\ell\le d<D_{\ell+1}$ meets at most one depth-$\ell$ ball, so its mass is at most $3^{sp}3^{-sd}$ at sufficiently small scales. Any nonempty set of a given positive diameter is contained in a ball of that diameter in this metric. Singletons have zero mass. Summing over an arbitrary sufficiently fine cover of our probability space gives a positive lower bound on its $s$-content. This proves the claimed lower bound on Hausdorff dimension.

Finally, $\log_2\binom np=nH_2(p/n)+O(\log n)$ by the usual binomial estimate, also obtained by taking the maximal term in the binomial distribution with parameter $p/n$. By (7) and $p/n\to1/\log_2 3$,

$$
\liminf_{n}\frac{\log M}{p\log 3}\ \ge\
\lim_n \frac{n H_2(p/n)-O(\log n)}{p\log_2 3}
=h
$$

along the chosen record lengths. This proves the matching lower bound in (3) for the original fixed $K$.

## 8. Exact computations and limits

```sh
python -B collatz/checks/ladders.py
```

The [script](../checks/ladders.py) first checks all nonempty words through length 14 for the equivalence between successful reverse decoding and positive gain on every nonempty prefix. There are 1,608 successfully decoded words and 154 single blocks. For $K=2,7,32$ it checks hits in the truncated residue covers against an independent forward calculation at the same word limit. The word limit matters. For $K=32$ the truncation gives hits only through rank 6, while the full test finds hits through rank 17.

The second calculation uses §3 with a trial rank cap of 64 and **no length truncation**. For $K=100000$ it never reaches the rank cap. It finds exactly the first 25 ranks. The [table](../data/thresholds.csv) gives the exact rational minima and witnesses. An independent calculation scanning suffix minima backwards agreed on all 25 rows.

| Rank | Minimizing start | Steps | Endpoint |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 2 |
| 5 | 27 | 7 | 161 |
| 17 | 27 | 45 | 4,616 |
| 18 | 4,255 | 49 | 3,405,068 |
| 21 | 4,591 | 33 | 4,076,810 |
| 25 | 77,671 | 39 | 785,412,368 |

The start 27 minimizes every rank from 5 through 17. The next rank requires a normalized cutoff above 4,255. These jumps give no proof of divergence. The computation shows $K_{25}\le100000<K_{26}$, with no claim that this is a record for testing Collatz trajectories.

For $1<K\le2$, zero cannot lie in $E_\infty(K)$ since the only possible positive start is 1. Nevertheless the lower bound in §7 gives dimension $h$ even in this range. Indeed the limsup meets every residue class modulo every fixed power of three. Use the word $O^R$, for which the allowed real interval has length $(K-1)(3/2)^R+1$. For arbitrarily large $R$ it offers every translation modulo the fixed power. Nest smaller such balls at successively higher ranks to obtain a point of the limsup inside the class. Small measure, large dimension and density can all coexist with the absence of **every ordinary integer** in the limsup, by §4.

**Context.** [Plasma L4721](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L4721_positive_potential_minimum/_index.md) treats minima of limiting normalized height. [L11810](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L11810_inverse_first_passage_mass/_index.md) uses inverse first-passage residue covers. [Paper 184, Theorem 4](https://rstation.ai/problems/collatz/papers/184) obtains the same entropy dimension for related inverse histories. Here the target includes an integer translation in a moving real interval. These are research manuscripts. The arguments above use the elementary visit estimate and supply the cover calculations directly. No claim of priority or formal verification is intended.

The outstanding question is to force $K_R$ above every fixed ceiling. Even a solution of that problem would address only the escape half of the classical conjecture.
