# A sharp bound at a new record high

31 December 2026 · Working proof · [Search](../checks/records.py) · [All 48 bounds and witnesses](../data/records.csv) · [Log](../LOG.md)

The path

$$125\to188\to94\to47\to71\to107\to161\to242$$

ends at a new record. Its last **four** inputs are odd. Adding one to the record gives $243=3^5$. Can a record reached after four final odd inputs have six factors of 3 after adding one?

**Only with a short history.** If at least six odd inputs have occurred, the answer is no. We give an exact bound for every run length and compute it through 48. The bound also applies to the maximum of every positive cycle.

## 1. Statement

Use the shortcut map $T(x)=x/2$ at an even input E and $(3x+1)/2$ at an odd input O. Suppose $x_0,\ldots,x_j$ is a positive path with $j\ge1$ and $x_j$ strictly larger than all preceding values. Put

$$X=x_j+1=3^A q,\qquad 3\nmid q,\qquad P=\min(A,K),$$

where $K$ counts all odd inputs before $j$. Let $r$ be the number of consecutive odd inputs immediately before $j$. Thus $1\le r\le P$ because an odd step multiplies $x+1$ by $3/2$.

**Claim.** We have $P\le R(r)$, where the finite search in §3 defines $R(r)$ for any $r\ge1$. Every $A$ from $r$ through $R(r)$ is achieved with $K=A$ for **every** positive $q$ not divisible by 3. The resulting record is even if $q$ is odd.

| Starting $r$ | $R(r)$ for eight successive run lengths |
|---:|---|
| 1 | 1, 2, 3, 5, 6, 7, 8, 10 |
| 9 | 11, 12, 14, 17, 22, 23, 25, 29 |
| 17 | 32, 33, 37, 41, 46, 49, 51, 57 |
| 25 | 61, 68, 71, 75, 81, 83, 114, 127 |
| 33 | 130, 131, 140, 142, 150, 159, 161, 167 |
| 41 | 170, 184, 190, 214, 216, 223, 226, 234 |

The qualification on $K$ matters. The single step $2\cdot3^{A-1}-1\to3^A-1$ permits arbitrarily large $A$ and has $r=K=1$. On a path from a fixed $x_0$, however, $K\ge\log_2(x_0+1)$ implies $A\le K$ since $X\le(3/2)^K(x_0+1)$. So at all sufficiently late records on a hypothetical escape, the bound applies to $A$ itself.

## 2. Why earlier values being smaller matters

Read the actual history backwards from the record. In parallel, start at the signed value $-1$ and follow the same inverse choices. As in [Note 011](011-alignment.md), its magnitude $s$ starts at 1. Reverse E sends $s$ to $2s$ and reverse O sends it to $(2s+1)/3$. The latter requires $s\equiv1\bmod3$. At depth $d$ with $p$ odd inverses, as long as $p\le A$,

$$x_{j-d}=X\frac{2^d}{3^p}-s,\qquad 1\le s\le 2^{d-p}.\tag{1}$$

Indeed the difference from the signed reference doubles at every step and divides by 3 at odd inverses. There are enough factors of 3 to keep the reference integral. Its odd inverse never increases its magnitude.

**Key restriction.** Every nonempty reverse prefix with $p\le A$ satisfies

$$2^d<3^p.\tag{2}$$

Here $p\ge1$ since the record was reached by an odd step. The arithmetic fact we need is

$$2^d>3^p\quad\Longrightarrow\quad 2^d-3^p\ge 2^{d-p}-1\qquad(p\ge1).\tag{3}$$

If (2) failed, equality of the powers would be impossible, and (1) would give

$$x_{j-d}-x_j=\frac{X}{3^p}(2^d-3^p)-(s-1)\ge0,$$

contrary to the strict record.

**Proof of (3).** For fixed $p$ the difference between the two sides of the concluding inequality increases with $d$. Test only the first $d$ with $2^d>3^p$, namely the number of binary digits of $3^p$. The script checks $1\le p\le256$ exactly. Equality occurs only at $p=1,d=2$.

Above this range $0<L=d\ln2-p\ln3<\ln2$ at that first $d$. The explicit Simons–de Weger estimate based on Rhin, as quoted in [Lagarias, proof of Lemma 2.2, p. 11](https://arxiv.org/pdf/math/0512006#page=11), gives $L>1/(484p^{13.3})$. Thus

$$1-3^p/2^d=1-e^{-L}\ge L/2>1/(968p^{14})>2^{-p}.$$

For the last comparison check $2^{257}>968\cdot257^{14}$ and $(258/257)^{14}<2$. This proves (3) strictly for $p>256$.

## 3. The finite search and the converse

Start with $r$ reverse O's. These leave $s=1$. The next letter, if any, must be E to make the run length exactly $r$. Thereafter use either legal inverse from (1). Stop a branch immediately if it violates (2), or if $3\mid s$ after recording its odd count, since then only doublings are possible. Let $R(r)$ be the largest number of O's attained, including the option of stopping after the initial $r$.

This bounds $P$ by following the actual record backwards through the $P$-th odd input. For the converse, truncate a maximizing word at its $A$-th O, for any $r\le A\le R(r)$. Put $X=3^A q$ with $3\nmid q$, then reverse the word at $X-1$. Each step is integral and legal by the difference argument. Every earlier value is positive by (1) since $X2^d/3^p\ge2^d>2^{d-p}$. It lies strictly below $X-1$ by (2) and $s\ge1$. This constructs the claimed record with exactly $A$ odd inputs.

**Why the search terminates.** After the first reverse E, the magnitudes read forward form a simple path to 1 under the minus map $f(s)=s/2$ at even inputs and $(3s-1)/2$ at odd ones. No earlier repeat is possible before first hitting 1. If there have been $a$ additional odd inverses and $e$ even inverses, then

$$s=\frac{2^{a+e}}{3^a}F,\qquad F=\prod_{w\ {\rm odd}}(1-1/(3w))^{-1},$$

where the product runs over odd magnitudes before the first hit. Condition (2) gives $2^{a+e}/3^a<(3/2)^r$.

The $a$ distinct odd inputs are at least $3,5,\ldots,2a+1$ in sorted order. For $a\ge1$,

$$\ln F\le\sum_{h=1}^a\frac1{6h+2}\le(1+\ln a)/6.$$

The same upper bound holds at every earlier position of this reverse word. Its largest odd magnitude is at least $2a+1$, so $2a+1<(3/2)^r\exp((1+\ln a)/6)$. For fixed $r$ this bounds $a$, and (2) then bounds $e$.

## 4. A cycle maximum

Let $x_j$ be the maximum on a positive cycle of least period $J$, and let $K$ count the odd inputs on a lap. The maximum is even, since otherwise the next value is larger. The forward multiplier over a lap is strictly below one, because the affine offset on a lap is positive. Thus $2^J>3^K$.

If $K\le A$, use (1) and (3) at the full lap. The value equals the record again, so equality is necessary throughout. This forces $K=1,J=2$ and $X=3$, giving the known shortcut cycle $1\leftrightarrow2$. For any other cycle we have $K>A$. The $A$-th preceding odd input then occurs strictly inside the lap, where every earlier value is smaller. The proof of §3 applies unchanged. The known cycle also satisfies the bound directly.

Hence **$A\le R(r)$ for the maximum of every positive cycle**. The constructions in §3 attain these bounds for finite paths. They make no assertion that those paths can close into cycles.

## 5. How fast can the bound grow?

Write $\gamma=3/2$, $\alpha=\log_3 2$ and $H=H_2(\alpha)$, using binary entropy. Our elementary estimate is

$$R(r)=O(\gamma^{rH}/\sqrt r).$$

For a maximizing word, the simple minus path after deleting the $r$ loops has length $L$ and $a=R(r)-r$ odd inputs. By [Note 010, §§2–3](010-targets.md), the product $F$ in §3 is bounded by an absolute constant on every simple path to 1. Thus **all** the magnitudes on this path are below $M=C\gamma^r$, taking $C>1$ large enough. Let $k=\lceil\log_2 M\rceil$. We can assume $L\ge k$.

There are $D=L-k+1$ consecutive windows of $k$ input parities. They are distinct because the starting values are distinct in $[1,2^k)$ and each word determines one residue modulo $2^k$. Since the path ends at 1, $1\le M3^a/2^L$ and $a\ge\alpha(L-k)$. Summing the odd counts $w$ of these windows loses at most $k(k-1)$ from the two ends compared with counting each odd input $k$ times. Therefore

$$D-O(k^2)\le \sum_{\rm windows}(w-\alpha k+1)
\le\sum_{w=0}^k (w-\alpha k+1)_+\binom{k}{w}.$$

The last sum is $O(2^{kH}/\sqrt k)$. Its first contributing binomial coefficient has this order by Stirling's formula and subsequent coefficients decay at least geometrically for large $k$ since $\alpha>1/2$. This bounds $L$, hence also $R(r)$.

**Two conditional comparisons with recent manuscripts.** Neither is needed for the table or the cycle conclusion.

* Assuming [paper 28, Theorem A](https://rstation.ai/problems/collatz/papers/28), one gets $R(r)=O(\gamma^{r(H-\epsilon)})$ for some $\epsilon>0$. Use $m=2^k$, $h=k^2$ and the interval $[2^h-m,2^h)$. Each minus-path site $s$ with at least $h$ steps left gives a start $2^h-s$ with labelled image $(3^p-f^h(s),p)$, where $p$ counts its odd inputs. These pairs are distinct because the $f^h(s)$ are distinct. The paper's interval bound applies, and omitting the last $h$ sites costs only $O(k^2)$.
* Assuming [Skryl's uniform inverse-cost theorem](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md), one gets

$$\liminf_{r\to\infty}R(r)/r\ \ge\
1+\frac{\log_2(3/2)}{a_*-\log_2 3}=11.2929\ldots,$$

where $a_*>1$ solves $a_*\ln a_*-(a_*-1)\ln(a_*-1)=\ln3$. To see this, after the $r$ reverse O's take four E's and an O to reach signed value $-11$, a unit modulo 3. These steps obey (2) for large $r$. For any $\delta>0$, the stated uniform estimate permits a fixed block size $h$ such that from every unit there is a legal block of $h$ odd inverses ending at another unit and using at most $(a_*+\delta)h$ steps. Concatenate blocks. The quantity $d-p\log_2 3$ starts at $-r\log_2(3/2)$ and the move to $-11$ changes it by a constant. Each full block increases it by at most $(a_*+\delta-\log_2 3)h$, and any partial block costs at most $(a_*+\delta)h$. Reserve this last fixed margin so (2) holds throughout. Divide by $r$, let $r$ grow, then let $\delta$ decrease to zero. The estimate is asymptotic and gives no finite threshold here.

## 6. Reproduction and limits

~~~sh
python collatz/checks/records.py
python collatz/checks/records.py --limit 48
~~~

Use Python 3.9 or later with assertions enabled. The default prints the first 36 rows. The second command reproduces [records.csv](../data/records.csv). The run through 48 inspected 44,197,434 states in a shared traversal. It keeps the least initial run length that permits each reverse prefix. For $a$ additional odd letters and $e$ even letters, the constraint is $2^{r+a+e}<3^{r+a}$. Only E can increase the required minimum $r$.

A separate traversal checks each run length through 36 directly. For $r\le24$, a third check reverses actual positive steps at $3^{24}-1$ and compares the result capped at 24. For every row, the script reads the minus label forward to 1, recovers the word and replays each truncation on positive integers with $q=1,2,5,7$. The witness for $r=48$ uses 234 odd inputs in 370 steps. The column giving the starting value for $q=1$ contains large exact integers.

[Plasma L14331](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g2_divergence/L14331_peak_cap_at_a_rational_ternary_limit/_proof.md) uses a signed backwards path to investigate peaks near rational ternary limits. [Paper 196](https://rstation.ai/problems/collatz/papers/196) gives related explicit correction bounds for signed segments. We use the qualitative product estimate from Note 010 for §5 and give a separate termination argument for §3. The sharp finite bounds have not been formally verified. We make no claim of priority. A record can have a small value of $A$, and the argument does not force records to violate the bound.
