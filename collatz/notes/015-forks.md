# How many different ternary endings must one path visit?

31 December 2026 · Working proof · [Exact checks](../checks/forks.py) · [Record comparison](014-peaks.md) · [Log](../LOG.md)

Suppose a positive Collatz path escapes. Can all its late values have just a handful of endings in base 3?

**At least $k+1$ different endings of length $k$ must occur infinitely often, for every $k\ge1$.** In fact we can force them in a finite window. This counts all shortcut states. Counting only strict record highs is harder. We give a lower bound for them when the gaps are bounded, and a restriction on returns even without a gap bound.

For example, start with a positive number below 65,536 not divisible by 3. If the first 17 states are distinct, they already have 17 different endings of length 16 in base 3. In general the window may be longer than the number of endings forced.

## 1. Finite statement

Use the shortcut $T(x)=x/2$ at E and $(3x+1)/2$ at O. Let $x_0,\ldots,x_n$ be distinct positive states of this map, with $3\nmid x_0$. Then every state is a unit modulo 3. Fix $k\ge1$.

If $n\ge\max(k,\log_2(x_0+1))$, then

$$\#\{x_i\bmod 3^k:0\le i\le n\}\ge k+1.\tag{1}$$

We will allow a more general sampling rule. Mark dates including 0 and $n$. Each gap is between 1 and $D$ steps. Its **label** is the entire chronological word of departure parities from one mark up to the next. Assume the distinct labels are prefix-free, meaning none is a proper initial portion of another. Marking every date uses $D=1$. Let $r$ count distinct residues of marked values modulo $3^k$. We prove

$$n\ge k,\qquad D(r+1)\le k+1
\quad\Longrightarrow\quad
n<\log_2(x_0+1)+(\log_2 3)(Dr-k).\tag{2}$$

Since $D(r+1)\le k+1$ implies $Dr\le k$, (1) follows by taking $D=1$. On any escaping path a first odd step occurs, after which all states are units. Apply (1) at arbitrarily late starting dates. There are only finitely many residues at a fixed depth, so at least $k+1$ must recur infinitely often.

## 2. Two ways back to the same vertex

Build a directed graph on the $r$ marked residues. Each observed transition gives one labelled edge. Collapse duplicate edges of the same label and origin. For a word $W$ of length $l$ with $p$ odd inputs, write

$$2^l T_W(x)=3^p x+B_W,\qquad B_W=\sum_{j=1}^p 2^{a_j}3^{p-j},$$

where $a_j$ are the zero-based odd positions. This affine rule is defined for any input as a rational expression. Modulo $3^k$ its denominator is invertible, so the label and origin determine the endpoint. Concatenations of edges preserve this modular identity, even if the concatenation has never occurred on the actual orbit.

Suppose a strongly connected component has two distinct edges from a vertex $v$ to vertices inside the component. Fix shortest paths back to $v$ by choosing one distance-decreasing edge at every other vertex. Follow the two edges and their chosen paths back. Denote the two initial paths through the first common vertex by $A,B$, and the common return portion by $C$, which can be empty. Use the same symbols for their concatenated parity words.

The two paths use at most $r+1$ edges in total when the shared part is counted once. Now compare

$$ACB\quad\text{and}\quad BCA.$$

Both go from $v$ to the common vertex. They are distinct by the prefix-free property at the two departures. They have identical length $l\le D(r+1)$ and identical odd count $p$. Their offsets therefore agree modulo $3^k$ but differ as integers, since for fixed $l,p$ the offset determines the starting class modulo $2^l$ and hence the word.

Writing $e=l-p$, the smallest and largest offsets occur with all O's first and all O's last, respectively. Both letters occur as the words differ. Thus

$$3^k\le |B_{ACB}-B_{BCA}|\le(2^e-1)(3^p-2^p)<3^{l-1},\tag{3}$$

using $2^e-1\le3^{e-1}$ for $e\ge1$ by induction. So $l\ge k+2$. Under the hypotheses of (2) this is impossible. Each component containing a cycle must therefore be a single directed cycle, with just one internal edge per vertex.

For an infinite path with bounded gaps and prefix-free labels, the graph on the infinitely recurring edges is strongly connected after discarding a finite prefix. It cannot be one cycle. Otherwise the parity sequence would eventually repeat periodically and two states one period apart would agree modulo every power of 2, hence be equal. This proves $D(r+1)\ge k+2$ for the number $r$ of recurring marked residues directly. The finite bound needs one more step because a finite path can move from one cycle to another.

## 3. Two separate cycles cannot both fit

Suppose two distinct cyclic components are visited in order. Take their simple cycles $A,B$ and a connecting path $C$ from the exit vertex on $A$ to the first vertex on $B$, with no repeated interior vertex and no interior vertex on either cycle. Start each cycle at that connection. These three words have total length $l\le D(r+1)\le k+1$, because a connecting path with $j$ interior vertices uses $j+1$ edges.

Both cycles have an O. An all-E cycle of length $d\le Dr\le k$ at a unit would require $3^k\mid 2^d-1$, impossible.

Use the coordinate $X=x+1$. A word acts by $X\mapsto (S X+V)/U$ with $S=3^p,\ U=2^d$ for a word of length $d$. The elementary updates are $X\mapsto 3X/2$ at O and $X\mapsto(X+1)/2$ at E. Denote the triples $(S,U,V)$ of $A,B,C$ by $(a,x,v),(b,y,z),(s,u,f)$ respectively. Here $x,y$ denote powers of two. At the two connecting vertices with shifted residues $X,Y$ the cycles and path give

$$(x-a)X\equiv v,\qquad (y-b)Y\equiv z,\qquad uY\equiv sX+f\pmod{3^k}.$$

Eliminating $X,Y$ shows $3^k\mid\Delta$, where

$$\Delta=(sv+f(x-a))(y-b)-uz(x-a).$$

**Nonzero.** If $\Delta=0$, the rational point $v/(x-a)$ fixed by $A$ is carried by $C$ to the rational point $z/(y-b)$ fixed by $B$. Both denominators are odd. For a shifted rational of odd denominator, exactly one of the O and E rules keeps the denominator odd after reduction. Choosing the other makes it even, and every subsequent step increases its power of 2. Hence any word taking such a rational to another of odd denominator is forced letter by letter. The first labels on $A$ and $C$ are different and prefix-free. They cannot both start at the same such rational. This proves nonvanishing.

**Small.** In the following estimates only, divide each triple by $3^d$ for the corresponding word length $d$. The expression for $\Delta$ is linear in each triple separately, so this divides it by $3^l$.

For a nonempty word the normalized entries satisfy $0<S\le1$, $0<U\le2/3$, $0\le V\le1/3$. For the last inequality, appending O preserves normalized $V$. Appending E changes it to $(V+U)/3$, which is at most $1/3$ after the first step, and the first E itself gives $1/3$.

* For an all-O cycle the normalized $V$ vanishes and $|U-S|<1$.
* For a mixed cycle $|U-S|<1/3$. Both entries are at most $1/3$ at length at least three. At length two they are $4/9$ and $1/3$.
* For $C$ either $s=1,f=0$, or $s\le1/3,f\le1/3$.

It follows that $2v+|x-a|<1$ and $2z+|y-b|<1$ for the two cycles. For the connecting word, $|sv+f(x-a)|\le1/3$ in either case. Therefore the normalized absolute value of the determinant satisfies

$$|\Delta|/3^l\le(|y-b|+2z)/3<1/3,$$

where the left side uses the original integer determinant and the right side the normalized entries.

Thus in the original integers $0<|\Delta|<3^{l-1}\le3^k$, a contradiction. At most one cyclic component occurs in the entire sampled path.

## 4. Time spent on the single possible cycle

There must be a repeated marked residue, since otherwise $n\le D(r-1)<k$. Write $h$ for the time to the cycle, $L$ for the time in it counting only its internal edges, $b$ for time after it including the exit edge, and $d$ for one full lap in steps. Then

$$n=h+L+b,\qquad L\ge d,\qquad h+d+b\le Dr.$$

Indeed the vertices outside the cycle occur only once, and a repeat requires a full lap. The states $x_h$ and $x_{h+d}$ are distinct, congruent modulo $3^k$, and followed by the same $L-d$ parity letters because all internal labels on the cycle are forced. Those letters imply congruence modulo $2^{L-d}$. Therefore

$$3^k 2^{L-d}\le|x_{h+d}-x_h|<(3/2)^{h+d}(x_0+1).$$

The strict upper bound uses the growth bound on $x+1$ at every step. Taking binary logarithms gives

$$n<\log_2(x_0+1)+(\log_2 3)(h+d-k)+b
\le\log_2(x_0+1)+(\log_2 3)(Dr-k).$$

This proves (2). The extra factor $3^k$ in the separation of the two states cancels the length cost of the possible lap when $Dr\le k$.

## 5. What if we only mark strict record highs?

Let $y$ be a strict record and mark the next strict record after it. For fixed $D$, once $y\ge3^D$ any such gap of length at most $D$ is a word whose multiplier first exceeds one at its final step. In fact every nonempty proper prefix must have multiplier below one since the offset is nonnegative. The final multiplier cannot be below one by the exception bound in [Note 014, §1](014-peaks.md): with $p\le D$ odd inputs a subunit multiplier into a record gives a final height less than $3^p$. Equality of the multiplier to one is impossible. Thus these gap words are prefix-free.

If a hypothetical escape eventually has all its record gaps at most $D$, its number $r_k$ of infinitely recurring record residues satisfies

$$D(r_k+1)\ge k+2.$$

There is also a bound by odd counts. For the finite set of words $w$ crossing the multiplier threshold for the first time in at most $D$ steps put

$$m_D=\max p_w,\qquad C_D=\max \frac{B_w}{3^{p_w}-2^{d_w}}.$$

Here $m_D\le1+\lfloor(D-1)\log_3 2\rfloor$ by testing just before the last O. For any nonempty concatenation $W$ of these words,

$$0<B_W/3^{p_W}\le C_D(1-2^{d_W}/3^{p_W})<C_D.$$

This telescopes since $B_{uv}/3^{p_{uv}}=B_u/3^{p_u}+(2^{d_u}/3^{p_u})B_v/3^{p_v}$. The two walks in §2 have at most $m_D(r_k+1)$ odd inputs. Using the new bound on their offset difference yields

$$k<m_D(r_k+1)+\log_3 C_D.$$

For example, through five steps the only possible words are O and EOO. This gives $m_5=2,C_5=10$ and so $k<2(r_k+1)+\log_3 10$.

**Without any gap bound**, fix $k$ and consider two different parity words $U,V$ observed between consecutive visits to a single residue in the sequence of strict records. There may be other records in between, all in different classes from the chosen one. Take the starting records of both visits at least $3^{k+1}$. Then

$$|U|+|V|\ge k+2.\tag{4}$$

Otherwise all their constituent gaps have length at most $k+1$, so their record labels are prefix-free. Neither return word can be a proper prefix of the other. If it were, the labels would parse identically through the shorter return, and the modular transition would force an earlier return inside the longer one. Now $UV$ and $VU$ both preserve the chosen residue and are distinct. Applying (3) proves (4).

In particular each class has at most one first-return word shorter than $(k+2)/2$ at these late records. Among $N$ consecutive shortcut steps after this threshold with records using $r$ classes, there are at most $2Nr/(k+2)+r$ departures from records for which this short return fails or is unfinished in the window. Indeed successive gaps for each class are disjoint in time and only its last departure can remain unfinished.

**How often must a long gap appear?** Suppose $D(r_k+1)\le k+1$ for the number of recurring record residues at some fixed depth. Number the highs $y_0,y_1,\ldots$, including the initial value. For all sufficiently late $j$, a run of $m$ successive gaps of length at most $D$ starting at $y_j$ has

$$m\le k+\log_2(y_j+1)\le k+\log_2(y_0+1)+j\log_2(3/2).$$

For the first inequality use (2) if the total duration reaches $k$, and otherwise $m<k$. All late records use only recurring classes. For the second, each record comes from a value at most the previous high, so $y_{j+1}+1\le(3/2)(y_j+1)$.

Thus gaps longer than $D$ occur infinitely often. Their successive starting indices $b_i$ obey $b_{i+1}\le(\log_2 3)b_i+O(1)$ by starting a run at $b_i+1$. Iterating this affine upper bound shows that the first $R$ gaps include at least

$$\frac{\ln R}{\ln(\log_2 3)}-O(1)$$

gaps longer than $D$. The constant can depend on the path, $k$ and $D$. If $\liminf r_k/k=0$, the result applies separately for every fixed $D$. In particular this holds for a finite 3-adic record limit set, since each recurring class contains a subsequential limit. The frequency bound still allows the fraction of long gaps to tend to zero.

## 6. A sharp obstruction to a purely modular argument

At depth $k$ consider the residue $-1$. The O rule fixes it. An E followed by $k$ O's also returns there. In shifted coordinates the value starts at zero, goes to $1/2$, then takes the values $3^j/2^{j+1}$ for $1\le j\le k$. Together these give exactly $k+1$ distinct residues by their different valuations.

More generally run the formal letters $O^{n_1}E O^{n_2}E\cdots$ with $n_i$ increasing to infinity, applying the affine residue rules. At each fixed depth, each sufficiently late O run first returns to $-1$ and then stays there until the next E. Exactly $k+1$ residues recur. This shows the bound for infinite paths is sharp for formal nonperiodic letters under the modular rules. No positive starting integer realizing these letters has been exhibited. The distinction is essential.

## 7. Reproduction and references

```sh
python -B collatz/checks/forks.py
```

With assertions enabled, the [script](../checks/forks.py) checks the offset extrema on 65,534 nonempty words through length 15 and the bridge bound on 638,664 triples of total length at most 13. For bridges with differing first bits it checks nonvanishing directly. It also tests (1) on 532,682 eligible pairs of a start through 50,000 and a depth through 16, checks the formal construction through depth 80 and computes $m_D,C_D$ through $D=16$.

The parity congruence used in §4 also appears in [Plasma L15202](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_index.md). Compare [paper 173](https://rstation.ai/problems/collatz/papers/173) on parity-factor complexity, [paper 235](https://rstation.ai/problems/collatz/papers/235) on branching and return loops, and [paper 150](https://rstation.ai/problems/collatz/papers/150) on ternary occupation. We count distinct ternary **values**, including a finite window bound, and make no claim of priority. The proofs above use no conjectural growth assumption on an escape.
