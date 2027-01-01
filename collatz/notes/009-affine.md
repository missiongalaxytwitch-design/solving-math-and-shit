# How often could an escaping orbit come close to products of small primes?

31 December 2026 · Working argument · [Finite checks](../checks/marks.py) · [Constant checks](../checks/mark_constants.py) · [Research log](../LOG.md)

Suppose a positive Collatz orbit escaped to infinity. Could it spend most of its time at numbers one less than a product of powers of 2 and 3? What if we permit a different small adjustment at every step, and allow a small leftover factor?

Our bound on the upper frequency is **$\log_3(3/2)=0.369070\ldots$** under the size conditions below. This limits what certain searches for a counterexample could find. It leaves open the existence of both escaping orbits and nontrivial cycles.

## 1. Statement

Use the shortcut $x_{i+1}=T(x_i)$, halving even inputs and taking odd inputs to $(3x_i+1)/2$. Count the inputs $x_0,\ldots,x_{N-1}$. All logarithms without a base are natural. Put

$$X_i=x_i+1,\qquad Y_i=\ln X_i,\qquad g=\ln(3/2).$$

Fix a finite set $S$ of primes containing 2 and 3. Write $q_S(y)$ for what remains of a positive integer $y$ after removing **all** factors from $S$. For example $q_{\{2,3\}}(360)=5$.

Choose any function $f(x)\ge1$ satisfying $\ln f(x)=o(\ln x)$ as $x\to\infty$. A constant or any fixed power of $\ln(x+1)$ with a floor of 1 will do. Mark each site $x$ for which there exist integers $a,b$ satisfying

$$1\le a\le f(x),\qquad |b|\le f(x),\qquad ax+b>0,\qquad q_S(ax+b)\le f(x).$$

The witnesses may change from site to site. Count a site once regardless of how many witnesses it admits. Write $M$ for the number of marks and $U$ for the number of **unmarked** odd inputs with odd output. We call these unmarked rises.

**Claim.** On every escaping positive orbit,

$$M\ln2\le gU+o(N).$$

In particular $U\le N-M$ gives

$$\limsup_{N\to\infty} M/N\le\frac{g}{\ln3}.$$

The same claim applies to one lap of a hypothetical sequence of positive cycles whose minimum tends to infinity. Use the cyclic successor to count rises. It does not assert a frequency bound on the known small cycle.

For $S=\{2,3\}$ we also obtain an explicit, very weak positive power in place of the subpower hypothesis. With $f(x)=(x+1)^{10^{-20}}$, the upper frequency on an escape is below **37%**. The relevant thresholds are enormous.

**Relation to earlier work.** [Paper 455, §1](https://rstation.ai/problems/collatz/papers/455) uses the cofactor of $x+1$ after removing 2 and 3. [Paper 460](https://rstation.ai/problems/collatz/papers/460) and [Plasma L13772](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_index.md) obtain the same numerical constant in rise or long-run bounds. Plasma has related results on [changes in displacement](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index.md) and [affine tests on nearby states](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index.md). Our focus is an explicit finite inequality across arbitrary numbers of marks, including changes of the affine expression and exact equalities. We make no claim of priority or formal verification.

## 2. Exact matches and the finite inequality

Choose one witness at each mark. At a marked date $i$ write

$$F_i=a_i x_i+b_i,\qquad z_i=F_i/a_i,\qquad q_i=q_S(F_i),\qquad h_i=1+\ln(a_i+|b_i|)+\ln q_i.$$

For consecutive marks $i<j$, let $J=j-i$ and let $A$ count the odd departures from $i$ through $j-1$. Join them when

$$z_j=3^A 2^{-J}z_i.$$

This equality says the two adjusted values account exactly for the multiplicative part of the Collatz steps. Form chains of consecutive joined marks, including singletons. There can be unmarked sites between joined marks.

For a cycle include the closing gap. If there are marks, some gap is unjoined, since otherwise multiplication around a lap gives $2^N=3^{A_{\rm lap}}$. Cut the list at any unjoined gap, retaining that gap in the estimates below.

For each chain write $l,r$ for the first and last dates in forward order, unwrapping the cycle if needed. Sum over all chains and define

$$K=\#\text{chains},\qquad D=\sum(r-l),\qquad W=\sum Y_l,\qquad H=\sum(h_l+h_r).$$

A singleton contributes twice to $H$. Take $Y_*=Y_0$ for a prefix, and $Y_*=0$ for a cycle. Use

$$m=|S|+1,\qquad C=2^{6m+20}\prod_{p\in S}\max(1,\ln p),\qquad P=Y_*+gU+H.$$

**Finite bound.** If $M>0$ then

$$M\ln2\le Y_*+gU+3H+12CH\ln\left(e+24C+2(N+P)/H\right). \tag{1}$$

Here $e$ is the base of the natural logarithm. For $M=0$ no estimate is needed.

Within a chain the multiplicative equalities telescope. If $A$ counts its odd departures then

$$2^{r-l}F_r a_l=3^A F_l a_r.$$

Thus $2^{r-l}$ divides $F_l a_r$. Since $F_l\le (a_l+|b_l|)X_l$, we obtain

$$D\ln2\le W+H,\qquad M\le D+K,\qquad 2K\le H. \tag{2}$$

This is the first part of the argument. Long chains require large **initial** values. We now bound the size of these initial values using only the travel between chains.

## 3. A low point between chains

Consider an unjoined gap $i\to j$. Let $h=h_i+h_j$, $T_0=J+Y_i+Y_j$ and $V=\min_{i\le k\le j}X_k$. We prove

$$\ln V\le6Ch\ln(e+T_0/h). \tag{3}$$

The proof uses a lower bound for a nonzero linear combination of logarithms. The precise external input is [Matveev, *Izvestiya Mathematics* 64 (2000), Corollary 2.3 and (1.3)](https://www.mathnet.ru/links/11696330cc866d273c92c771a63da235/im314_eng.pdf). See also [Ziegler, Lemma 2](https://doi.org/10.1007/s40590-022-00450-7). [Plasma L13743, §2](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_proof.md) uses this normalization for pairs of run starts.

The quantity

$$\Lambda=\ln(z_j/z_i)+J\ln2-A\ln3$$

is nonzero by construction. Express it in the logarithms of the primes of $S$ and one last rational number

$$\alpha_m=\frac{q_j a_i}{q_i a_j}.$$

The coefficient of $\ln p$ is $v_p(F_j)-v_p(F_i)+J\mathbf 1_{p=2}-A\mathbf 1_{p=3}$. The final coefficient is 1. Assign heights $A_p=\max(1,\ln p)$ and $A_m=h$. Both numerator and denominator of $\alpha_m$ are at most $e^h$ and $|\ln\alpha_m|\le h$. These heights meet the degree-one hypotheses of the corollary. It allows dependence and the last base may be 1.

For the normalized parameter $B=\max(1,\max_k |b'_k|A_k/A_m)$ with $b'_k$ these coefficients, we have $B\le3(1+T_0/h)$. Indeed the valuation contribution after multiplication by $A_p$ is at most $(Y_i+Y_j+h)/\ln2$, and the time contribution at most $J\ln3$. The corollary gives

$$-\ln|\Lambda|\le Ch\ln(eB)\le4Ch\ln(e+T_0/h).$$

The denominator $A_m=h$ in $B$ matters. Replacing $B$ by the largest raw coefficient would cost extra logarithmic growth that the general subpower hypothesis need not absorb.

If $V\le4e^h$ then (3) already holds. Otherwise $x_k\ge V/2$ on the gap and $|b_k|/(a_k x_k)\le1/2$ at its two endpoints. Comparing $\ln z_k$ with $\ln x_k$ there costs at most $4e^h/V$ at each end. For the actual trajectory, each odd step contributes the logarithmic correction $\ln(1+1/(3x_k))$ and an even step contributes zero. Thus

$$0<|\Lambda|\le(J+8e^h)/V.$$

Together with the lower bound this gives (3). For the constants, $\ln(J+8e^h)\le h+\ln(8+J)\le 5h\ln(e+T_0/h)$ and $C\ge3$.

## 4. Summing the gaps

Starting at a point attaining $V$, follow the trajectory to the next chain start. In $X=x+1$ coordinates, each O multiplies by $3/2$, each E decreases the value, and the pair OE sends $X$ to $3X/4+1/2\le X$. Pair off every O immediately followed by E within this segment. Every remaining O is a rise except possibly the last step. Only the first endpoint of the gap could be a marked rise. Hence growth in $\ln X$ from the minimum is bounded by $g$ times the number of unmarked rises there plus $2g$.

For the first chain of a prefix, start instead at time zero and use $Y_*$ as the initial cost. The contributing intervals have disjoint step sets, so

$$W\le Y_*+g(U+2K)+\sum_{\rm gaps}\ln V.$$

Also $\sum h\le H$ and $\sum T_0\le N+2W+gD\le 2N+2W$, since each last height is at most its first height plus $g(r-l)$. Concavity of $\ln$ with weights $h/H$ gives

$$W\le P+6CH\ln(e+(2N+2W)/H). \tag{4}$$

One may fill the unused weight with argument $e$. This step allows any number of marks.

Set $u=(W-P)_+/H$ and $B_0=e+2(N+P)/H$. Then $u\le6C\ln(B_0+2u)$. Since

$$\ln(B_0+2u)\le\ln(B_0+24C)+u/(12C),$$

we get $W\le P+12CH\ln(B_0+24C)$. Now (2) gives (1).

**Refinement for large common factors.** The same proof permits a smaller $H$. Start with the endpoint sum of $1+\ln(a_i+|b_i|)$, counting twice at singletons. For each unjoined gap add only the logarithmic height of the reduced ratio $q_j/q_i$, meaning the logarithm of its larger reduced numerator or denominator. Use the corresponding two endpoint costs plus that gap cost as $h$ in (3). For the prime coefficients use $\ln F_i\le Y_i+\ln(a_i+|b_i|)$ as before. The last base still has logarithmic height at most $h$. A common factor of the two cofactors is free in this version.

## 5. Passing to a single escaping trajectory

For the original endpoint sum, $h_i\le1+\ln2+2\ln f(x_i)=o(Y_i)$ along an escape. Each site can occur at most twice in that sum. Also the sum of all first and last heights is at most $2W+gN$. Removing finitely many initial dates costs a bounded amount. Therefore $H=o(W+N)$.

By (4), $W\le Y_*+gU+o(W+N)$ since $t\ln(e+2/t)\to0$ as $t\downarrow0$. In particular $W=O(N)$ and $H=o(N)$. Equation (2) proves $M\ln 2\le gU+o(N)$. If marks stop altogether the result is immediate. On cycles of increasing minimum, the small ratio $h_i/Y_i$ holds uniformly, and $Y_*=0$.

There is also a bound restricted to odd inputs. If $O$ counts odd inputs and $M_o$ marked odd inputs, then $U\le O-M_o$ and $M_o\le M$. Moreover $O$ is at least a constant multiple of $N$ eventually, because $X_N\le X_0(3/2)^{2O-N}$ and $X_N\ge2$. On a cycle the same argument gives $2O\ge N$. Thus the upper proportion among odd inputs alone is also at most $g/\ln3$.

**An exception to the need for chains.** If each chosen $b_i/a_i$ has reduced denominator with the same positive 2-adic valuation, no two witnesses can be joined. Indeed a joining word would carry the formal input $-b_i/a_i$ to $-b_j/a_j$. Each branch raises the power of 2 in such a denominator by exactly one. Here (4) bounds the sum of the log heights of **all** marks by $gU+o(N)$. Since their heights tend to infinity on an escape, their frequency is zero. This applies simultaneously, for example, to $2x+b$ with any allowed odd $b$.

## 6. Explicit power example

Take $S=\{2,3\}$ and $\eta=10^{-20}$. Use $f(x)=(x+1)^\eta$ and work on a segment with every $Y_i\ge10^{21}$ at marked sites. On an escape we can discard a fixed initial segment to ensure this. Then $C<2^{39}$, $h_i\le3\eta Y_i$ and

$$H\le3\eta(2W+N).$$

Write $L=N+Y_*$. If $H\ge100\eta L$, then

$$\frac WH\ge\frac12\left(\frac1{3\eta}-\frac1{100\eta}\right),\qquad
\frac WH\le\frac1{100\eta}+1+12C\cdot50,$$

a contradiction. The second bound uses §4 and the fact that $\ln(e+24C+2(N+P)/H)<50$ in this range.

Thus $H<100\eta L$. Use $N+P\le 2L+H$. For fixed $L$, the function $H\ln(e+24C+2+4L/H)$ increases with $H>0$, and the logarithm is below 50 at $H=100\eta L$. Substituting the upper bound for $H$ in (1) gives

$$M\ln2\le Y_*+gU+0.0004L.$$

Hence the upper frequency on an escape is at most $(g+0.0004)/\ln3<0.37$. This is a deliberately conservative theoretical example. The size condition puts it far beyond routine computation.

## 7. Reproduction and limitations

~~~sh
python collatz/checks/marks.py
python collatz/checks/mark_constants.py
~~~

Python 3.9 or newer with assertions enabled, standard library only. The first program checks the exact joins by two methods, the divisibility at each chain, and the recovery estimate before applying Matveev. The second checks numerical inequalities by rational arithmetic and bounds the tails of logarithm series.

On the 70-step shortcut path from 27 to 1, the test with $S=\{2,3,5\}$ and $a,|b|,q\le3$ marks **51 sites** in 19 chains with total span 35. This is well above 37% on a short, converging path. The finite inequality includes endpoint and height terms. The limiting percentage does not apply to this example.

The 1,000 prefix tests deliberately vary the witness order. They include 27,472 marked sites counted with multiplicity and 12,923 joins. The script also checks 18 cases on the known cycle, and five prescribed runs starting at $2^t-1$ with $t$ up to 256. These checks exercise the identities. They do not establish the imported theorem or the asymptotic claims.

**What remains.** The bound allows most orbit values to have a large factor outside the prescribed primes. We would need a separate reason that an escaping path must violate the restriction, or an argument for the remaining sites. Nor does the cycle estimate exclude an individual cycle. The next question is how often the more restrictive targets from [Note 008](008-individual.md) could occur even within this allowance.
