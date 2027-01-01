# How much information must the digits carry?

1 January 2027 · Working proof · [Finite tests](../checks/digit-tables.js) · [Log](../LOG.md)

Suppose some positive integer never reaches 1. Write integers as digit strings, split each string into a prefix and a continuation, and put the true reach-1 labels into a table. For a balanced split the rank of this table grows at least **linearly in the digit length over every field**. Even a real table of approximate scores, if bounded with a fixed gap between success and failure, must have rank at least logarithmic in the digit length.

There is a second obstruction if one outcome must give exactly zero and the other can be any nonzero field element. Even with no gap at all, fixed-dimensional digit matrices cannot do that job. This test is different from using the sign of an unrestricted real score. We give partial results for signs in §6.

These are consequences of a hypothetical counterexample. We do not know that the true table has even two different entries.

## 1. The finite table

Let $G(n)$ be 1 if the orbit reaches 1 and 0 otherwise. Let $m$ be the number of base-$q$ digits of the smallest failure, assuming there is one. Set $P\ge1$, $S\ge0$, $L=P+S$. Form
$$
                 H_{x,y}=G([xy]_q),
$$
where $x$ ranges over all canonical positive prefixes of lengths 1 through $P$, and $y$ over all words of lengths 0 through $S$, including words with initial zeros. Read from high digit to low, with $[xy]_q$ the value after concatenation. Set
$$
 a_q=\begin{cases}4&q=2,\\3&q=3,\\5&q\ge4,\end{cases}
 \qquad b_q=\lceil\log_q3\rceil .
$$
Then, over every field,
$$
 \operatorname{rank} H\ \ge\
 R:=\min\left\{P,\ S+1,\ L-m+2,\
              1+\left\lfloor\frac{L-b_q}{a_q}\right\rfloor\right\}.     \tag{1}
$$

For $R\ge1$, let a real matrix $Z$ of the same shape have entries in $[\gamma,B]$ at ones of $H$ and $[-B,-\gamma]$ at zeros, $0<\gamma\le B$. Then
$$
                  \operatorname{rank} Z\ge
                  \frac{\log R}{\log(1+B/\gamma)}.                    \tag{2}
$$
Both bounds hold for arbitrary factorizations of the table. A row representation of the form $uA_x$ and columns $A_y v$ give one such factorization in the dimension of the digit matrices. Here $A_x$ denotes the product in reading order. With $P=\lfloor L/2\rfloor$ and $L$ sufficiently large compared with $m$, $R$ is of order $L$. The dependence on $m$ matters. A cutoff before the first failure has an all-ones table.

To see (2), use (1) to pick at least $R$ distinct label rows. Corresponding score rows have maximum norm at most $B$ and pairwise distances at least $2\gamma$. Pack open balls of radius $\gamma$ in their span as in [Note 162 §5](162-digit-matrices.md). Comparing their total volume with a ball of radius $B+\gamma$ gives (2). More sharply, normalize each row by its maximum norm before packing. Its signed entries still have magnitude at least $\gamma/B$. The open balls of radius $\gamma/B$ are then disjoint in the annulus of radii $1\pm\gamma/B$. With $d=\operatorname{rank} Z$ this gives $R\le(1+B/\gamma)^d-(B/\gamma-1)^d$. For uniform error $\epsilon<1/2$ on 0 and 1, first subtract the constant $1/2$ at cost at most one in rank, then take $B=1/2+\epsilon$ and $\gamma=1/2-\epsilon$.

## 2. Starting a representation at the first digit

We need a small variant of [Note 162 §1](162-digit-matrices.md). Suppose rows of dimension $k$ are initialized separately for each nonzero first digit, updated by a fixed matrix per digit and read out by a fixed column. If they give the exact labels through length $l$ with both values present, then
$$
                            a_q k+b_q>l .                             \tag{3}
$$
We cannot assume the initial rows are images of a common row under their digit matrices.

Write $U(n)$ for the row reached at $n$, and $f(n)$ for its output. For a multiplier $c$ use the tuple of rows $U(cn+j)$ for $0\le j<c$. When appending digit $i$ to $n$, the new coordinate $j$ comes from the old coordinate $\lfloor(ci+j)/q\rfloor$ by appending digit $(ci+j)\bmod q$. The tuple is initialized directly at each nonzero leading digit. For $c=q$ only $U(n)$ is needed since $U(qn+j)=U(n)A_j$.

Thus each of the differences
$$
                     f(2n)-f(n),\qquad f(3n+2)-f(2n+1)
$$
has a linear test on tuples of total dimension at most $a_q k$. The rows through length $a_q k$ already span every reachable tuple by the increasing-span argument. If (3) fails, both differences vanish through that length by correctness, hence vanish everywhere. An extra initial coordinate now suffices to realize the whole representation in the ordinary form, by sending the initial basis row to the prescribed first row on each nonzero digit and never returning to that coordinate. The global invariant representation is constant by Note 162 §§2–4. This contradicts the two labels.

## 3. Deleting the boundary of the table

Write $r=\operatorname{rank} H$. Suppose $r<R$. Starting at $(p,s)=(P,S)$, if removing all prefixes of maximum length lowers the rank, remove them. Otherwise remove the longest continuations if that lowers rank. Repeat until neither deletion would lower it.

The entry for 1 and the empty continuation is always 1. At current rank $k$ at most $r-k$ deletions have occurred, so $p\ge k+1$, $s\ge k$ by $r<P,S+1$. Thus both trial deletions are available, $k\ge1$, and at the stopping point
$$
                      p+s\ge L-r+k\ge m .
$$

Let $h_x$ be the remaining row for $x$. Choose a basis from prefixes of length at most $p-1$, possible by the first rank equality. Define the digit action for $i$ on those basis rows by $h_x\mapsto h_{xi}$ and extend linearly. This action works on **every** row with $|x|\le p-1$. Indeed check a proposed relation after the action on columns $y$ of length at most $s-1$. Its validity there follows from the original relation on the columns $iy$. Restriction to these shorter columns is injective on the row span, by the second rank equality.

Use the one-digit rows as initial rows and the empty column for output. This computes all labels through length $p+s$. For the first $p$ digits the row updates are exact. For a further word of length at most $s$, applying the updates then reading the empty column is equivalent to evaluating at that continuation. This follows one letter at a time by linearity from the basis identity $(h_{xi})_y=(h_x)_{iy}$.

Both labels occur by $p+s\ge m$, so (3) gives
$$
                   L\le p+s+r-k<a_q k+b_q+r-k\le a_q r+b_q .
$$
This contradicts $r<R$ and proves (1).

## 4. When exactly zero designates one of the outcomes

Suppose a scalar $uA_x v$ on each canonical word $x$ is zero on one outcome and nonzero on the other. There is no bound on the nonzero values. **If both outcomes exist, this is impossible in finite dimension over any field, in any base.** In fact the same holds for any nonconstant two-coloring preserved by Collatz. By [Note 162 §2](162-digit-matrices.md), below each positive prefix, at every sufficiently large continuation length, both colors occur.

We first explain how to get arbitrarily long intervals of a prescribed color. Choose a positive target $a$ of that color prime to three by following an orbit through an odd departure.
 The elementary merging construction in Note 162 §3 gives, for each width at least two, a block starting at $r+2^t n$ with common shortcut endpoint $B+3^p n$. The count $p$ is positive since one starting value is odd and the final exponents agree. Every odd shortcut enters a unit class modulo 3, so $3\nmid B$. Choose arbitrarily large $e$ with $2^e a\equiv B\bmod3^p$, possible on a progression since 2 generates the units modulo $3^p$ (see [Note 106 §6](106-layer.md)). Set $n=(2^e a-B)/3^p$. All members reach $a$.

If $q$ is a power of two, take an interval of the zero color long enough to contain a complete prefix with all $s$-digit continuations for $s$ at least the matrix dimension. All shorter continuations also give zero since padding on the right with zeros is repeated doubling. The span of the vectors $A_y v$ for $|y|\le s$ already contains all $A_y v$, by stabilization of increasing spans. The entire prefix therefore has zero output forever, a contradiction.

If $q$ is not a power of two, the block construction works **under any prescribed leading digits**. Its initial integer has the form $C2^e+D$ with fixed $C>0,D$ and $e$ varying on a progression. Since $\log_q2$ is irrational, the fractional parts of $\log_q C+e\log_q 2$ enter the interior of any specified leading-digit interval infinitely often. Choose a smaller open interval with closure in the interior. For large $e$ the fixed additive terms for the whole block leave those leading digits unchanged.

Here zero padding need not preserve color. Instead choose a word $w$ of minimum matrix rank over all words, including the empty word. Write $M=A_w$, $E_s=\operatorname{span}\{A_y v:|y|=s\}$. For every word $z$, $M A_z$ maps the image of $M$ bijectively onto itself since $M A_z M$ has the same rank as $M$. Consequently $\dim M E_s$ is eventually constant at its maximum. Indeed if that maximum is attained at $s_0$, then for every $z$,
$$
              M E_{s_0+|w|+|z|}\supset M A_z M E_{s_0}
$$
has at least the same dimension. In particular for all sufficiently large $s$, uniformly in the intervening word $y$,
$$
                       M A_y E_s=M E_{s+|y|}.                        \tag{4}
$$
Inclusion holds by concatenation. For the reverse dimension bound use $E_s\supset M E_{s-|w|}$ and the bijection above.

Now prescribe the prefix consisting of digit 1 followed by $w$. Inside it find a zero-color interval of length $2q^s$ far enough out to contain an aligned block with prefix $1wy$ and all $s$-digit continuations, for some $y$. Thus $uA_1 M A_y E_s=0$. By (4) **every** continuation of length $s+|y|$ after $1w$ has zero output. This contradicts the two colors present at every sufficiently large length under that fixed prefix.

The minimum-rank idea is related to [paper 66](https://rstation.ai/problems/collatz/papers/66) on finite automata. Here the images are vector spaces over a field, and (4) uses continuations of an exact length.

## 5. Allowing new matrices at each cutoff

For the zero test in §4 the dimension must still tend to infinity if both outcomes exist, even allowing different fields. Otherwise pass to arbitrarily large cutoffs with a common dimension and the same outcome designated by zero. Regard all entries as variables in one polynomial ring over the integers. Each word gives a polynomial output. Let $I$ be the ideal generated by all outputs required to vanish, and $D$ the multiplicative set of finite products of outputs required to be nonzero, including 1.

Then $I\cap D$ is empty. A membership relation uses just finitely many words and would fail on a sufficiently large finite solution. Localize the quotient by $I$ at $D$. This is a nonzero ring, so taking a quotient by a maximal ideal gives a field. In that field the variable images satisfy **all** the requirements simultaneously, contradicting §4.

A rank estimate for the true labels alone would not give this conclusion. For example on binary words let $j$ count ones minus zeros. The value $4^{-|x|}j^2$ has a three-dimensional representation by updating the scaled row $(1,j,j^2)$ using $j\mapsto j\pm1$. Yet the indicator that this value is zero gives identity matrices of arbitrary size on prefixes $1^i$ and continuations $0^k$. This example lacks Collatz invariance.

## 6. What can be said for signs?

Suppose in binary the sign of a strictly nonzero real score $u A_x v$ gives a Collatz-invariant label $f$. Write $x_n$ for the row after the canonical digits of $n$. We can rule out nonconstant labels whenever **either** digit matrix $A$ satisfies
$$
              c_j A^{l_j}\longrightarrow I,\qquad
                  l_j\to\infty,\quad c_j>0 .                        \tag{5}
$$
For example a positive scalar multiple of a finite-order matrix satisfies (5). If two scores agree in sign after inserting all sufficiently long powers at the same location in each expression, (5) lets us remove those powers. Multiply both scores by $c_j$ and take the limit, using strictness of both limiting signs.

**Digit 0.** Put $T(2b)=b$, $T(2b+1)=3b+2$. Starting at 3 gives $3,5,8,4,2,1$, with two odd steps. Starting at 1 gives $1,2,1,2,1$, also with two odd steps. Consequently for $k\ge5$,
$$
 T^5(2^k n+3)=9\cdot 2^{k-5}n+1=T^4(2^{k-1}n+1).
$$
The signs of $x_n A_0^{k-2}A_1^2v$ and $x_n A_0^{k-2}A_1v$ agree. Remove the zeros using (5) to obtain $f(4n+3)=f(2n+1)$ for $n\ge1$. Together with $f(4n+1)=f(3n+1)$, even reduction and $f(3)=f(1)$, this reduces every input greater than 1 to a smaller input.

**Digit 1.** For every odd $n$, $f(4n+1)=f(3n+1)=f(n)$. Append $l\ge1$ ones to any positive input, making it odd. The scores $x_n A_1^l A_0 A_1 v$ and $x_n A_1^l v$ agree in sign. Remove the ones via (5). Hence $f(3n+1)=f(4n+1)=f(n)$ for all positive $n$. Now
$$
          f(n)=f(4n)=f(12n+1)=f(9n+1)=f(3n).
$$
Thus inputs $3n$ and $3n+1$ reduce to $n$ for $n\ge1$, and $3n+2$ reduces to $2n+1$. This again gives constancy.

Condition (5) need not hold, even for invertible matrices. We do not know whether the sign alone can encode a nonconstant invariant labeling in general.

## 7. Finite checks

Run **node collatz/checks/digit-tables.js**. The first test uses synthetic binary labels, including examples with a changed value at the first or last integer. It implements §3 over the field of two elements. Depending on the shape of the table, it prioritizes one deletion or the other when both lower the rank. Thirty reconstructions, including five prefix deletions and five continuation deletions, agreed on all 102,370 word checks within the remaining lengths. Removed boundary lengths are excluded from the reconstruction claim.

The second test enumerates the 256 ordered pairs of binary $2\times2$ matrices over the same field, each with all three nonzero terminal columns. It computes the exact-length column spaces up to repetition and tracks products together with their lengths modulo the period. In all 768 cases identity (4) held on the eventual cycle, with 4,752 comparisons. The checks use no assumptions about the values of unverified Collatz labels.
