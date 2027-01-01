# How far can a fixed set of digit matrices go?

1 January 2027 · Working proof · [Finite-field checker](../checks/digit-matrices.js) · [Log](../LOG.md)

Can a fixed matrix for each digit read a number and return exactly 1 if its Collatz path reaches 1 and 0 otherwise? If such matrices exist in any integer base, **the conjecture is true**. In fact there is a finite version, even if we change the matrices for each cutoff.

Fix a base $q\ge2$ and any field. Use a row $u$, a column $v$ and $d\times d$ matrices $A_0,\ldots,A_{q-1}$. On the canonical expansion of a positive integer, written here from low digit to high digit, set
$$
             f(n)=u A_{a_0} A_{a_1}\cdots A_{a_{s-1}}v,\qquad
             n=\sum_i a_i q^i,\quad a_{s-1}\ne0.
$$
Reading in the opposite order gives the same model by transposition.

**Finite statement.** If these outputs agree exactly with the reach-1 labels on $1\le n<q^L$ and both labels occur there, then
$$
                 \boxed{5d+\lceil\log_q 3\rceil>L.}                 \tag{1}
$$
In bases 2 and 3 the necessary inequalities sharpen to **$4d+2>L$ in binary** and **$3d+1>L$ in ternary**. If even one counterexample exists, the required dimension grows at least linearly in the number of digits for all large cutoffs. The entries, field and dimension can all depend on $L$.

The bound is for exact scalar output with the same digit matrices at each position. It says nothing directly about matrix inequalities, unrestricted sign tests, position-dependent matrices, or using a finite calculation inside an induction. Section 5 handles bounded scores with a fixed separation. A finite argument can address an infinite domain. Below, a dimension bound is precisely what lets finitely many identities propagate to every input.

**Background.** [Paper 64](https://rstation.ai/problems/collatz/papers/64) treats automatic saturated sets, including the binary equivalence with Collatz. [Paper 66, Theorem A](https://rstation.ai/problems/collatz/papers/66) treats every base and gives a stronger intersection result for automatic sets. We supply a short argument for the particular automatic obstruction we need. We combine it with the standard span test for weighted automata and reduction to finite fields. No novelty claim is made.

## 1. Two small identity tests

Call $f$ invariant if its value is unchanged by a Collatz step. This is equivalent to
$$
          f(2n)=f(n),\qquad f(3n+2)=f(2n+1)\qquad(n\ge1).            \tag{2}
$$
The first equality at 1 also covers the missing shortcut from 1 to 2. The extra halving after any odd step preserves the value by the first equality.

For $1\le a\le3$, $0\le b<a$, the function $f(an+b)$ has a representation of dimension $ad$. Keep a carry $c$ in $\{0,\ldots,a-1\}$, initially $b$. On input digit $i$ write
$$
             ai+c=q c'+j,\qquad 0\le j<q .
$$
The new carry is still below $a$. Transfer the row in block $c$ to block $c'$ by multiplying by $A_j$, adding contributions if necessary. After the last digit, read the remaining digits of $c'$ in order if positive, then apply $v$. This is a fixed final column on the direct sum. The produced expansion has no leading zeros since the highest input digit is positive.

The two differences in (2) therefore have dimensions at most $3d$ and $5d$ by direct sums. In dimension $D$, vanishing on all canonical words of lengths 1 through $D$ implies vanishing on every canonical word. Indeed the rows reached after at most $D-1$ arbitrary digits span every reachable row. Starting with one nonzero row, each strict increase adds at least one dimension, and a plateau gives a space invariant under every digit matrix. A zero initial row is immediate. Test these rows against each possible **nonzero last digit** followed by the final column.

Suppose now $5d+\lceil\log_q3\rceil\le L$. For every $1\le n<q^{5d}$ all arguments in (2) are below $3q^{5d}\le q^L$. Reach-1 labels satisfy both identities, so the two differences vanish on the required words. Consequently $f$ is invariant on all positive integers. The argument so far has imposed no Boolean restriction on larger inputs.

For $a=q$, $an+b$ simply appends a low digit $b$. Start the row at $u A_b$ and keep dimension $d$. In binary the second test therefore uses at most $3d+d=4d$, in ternary $d+2d=3d$. The first test already costs at most $3d$. Repeat the argument with $4d$ or $3d$ in place of $5d$ respectively to get the sharper bounds.

## 2. Why an invariant finite automaton has constant output

A finite automaton here reads from the high digit and gives an output attached to its final state. Assume its function on positive integers is invariant.

**Each output can be reached under any fixed leading digits at every sufficiently large length.** Pick a positive integer with that output. Along its path find a positive value $z$ prime to three by halving to an odd integer and taking an odd step. All doublings and all integral inverse shortcuts preserve the output.

For any $j\ge0$ we can take $j$ odd inverses with doublings, always retaining a unit modulo three. At a unit $w$ choose an arbitrarily large $g$ with $2^g w\equiv4\bmod9$ and go to $(2^g w-1)/3$. This is $g-1$ reverse doublings and one odd inverse. The powers of 2 run through the units modulo 9. The change in the fractional part of the binary logarithm is $-\log_2 3$ up to an arbitrarily small error on the circle, since
$$
 \log_2((2^g w-1)/3)=\log_2 w+g-\log_2 3+\log_2(1-1/(2^g w)).
$$

Fix the positive prefix $P$ in base $q$. By irrationality of $\log_2 3$, a finite set of these paths gives representatives whose binary logarithms modulo one have gaps smaller than $\log_2((P+1)/P)$. Indeed first take a finite piece of the irrational rotation with gaps less than half that width, then make the total error along that piece smaller than a quarter of the width. For every sufficiently large $s$ some representative can therefore be doubled into
$$
                         [Pq^s,(P+1)q^s).
$$
The logarithmic width is fixed, and only finitely many representatives are used, so no negative number of doublings is needed. This is the required prefix with exactly $s$ further digits.

**There are arbitrarily long constant intervals.** For any width, [Note 160 §1](160-steering.md) applied just to translates $u+i$ gives a block of positive starts whose paths meet. Choose a large positive lift. Invariance makes the output constant throughout. Only existence at each finite width is needed. In particular the full length bound of Note 160 is dispensable. An alternative elementary proof follows in §3.

If there are two outputs, take a representative positive prefix reaching each state reachable by a canonical nonempty word. There are finitely many such states. The first argument gives a **single** length $s$ such that from each state both outputs occur among the continuations of length $s$. But a constant interval of length $2q^s$ contains a complete aligned interval $[Pq^s,(P+1)q^s)$ with $P\ge1$. This contradicts the two outputs. Thus the function is constant in every base.

## 3. A direct construction of a constant interval

For completeness, one only needs the following two-row moves of [Note 160](160-steering.md). Begin with the finite list $u+i$, $0\le i<W$. After reading low bits of the variable and applying one shortcut per bit, each row has the form $3^p v+c$ in the unread variable $v$. To take a step substitute $v=2w+e$, $e=0$ or $1$. Either parity can be chosen on a given row since its slope is odd. The exponent increases by one exactly at an odd step.

Take two rows of different exponents. Fix a trial positive value of $v$ at which the sites differ. Follow its bits only while both parities agree. If they agreed through $l$ bits the original nonzero integer difference would be divisible by $2^l$, since equal parities multiply differences by $1/2$ or $3/2$. Thus differing parities occur at some finite stage. At this bit choose the smaller exponent's row odd and the other even. This decreases the gap by one. Repeat to equality of exponents.

With equal slopes let the sites be $X,X+a$, $a>0$. For even $a$ choose both even, halving $a$. For odd $a$ take $X$ even. The new pair has the form $Y,3Y+(3a+1)/2$. As long as the added constant is even choose $Y$ even, halving the constant. At the first odd constant $b$ choose the left site odd and the right site even. This restores equal slopes with difference $(b-1)/2\le(3a-1)/4<a$. Hence the rows merge in finitely many steps. An identity persists under every later bit choice. Repeating on the remaining finite list merges the whole block. Taking the unread variable large and positive completes the construction.

## 4. From arbitrary fields to finite states

Suppose the invariant representation were nonconstant. Pick two arguments with different outputs. Form the ring generated over the prime subring by the finitely many entries of the representation and the inverse of this one nonzero output difference. There is a homomorphism preserving 1 from this ring to a finite field. Applying it to the matrices preserves all invariant identities and the chosen difference stays nonzero. Over a finite field the row vectors take only finitely many values. By transposing to read high digits first, the representation is a finite automaton, contradicting §2.

Here are details of the ring fact. Among the generators take a maximal algebraically independent subset $t$ over the prime field. Write $A_0$ for $\mathbb Z[t]$ in characteristic zero or $\mathbb F_p[t]$ otherwise. The remaining generators are algebraic over its fraction field. Invert a single nonzero $D\in A_0$ clearing denominators of their monic equations. Over $A=A_0[1/D]$, the enlarged ring $B$ generated by them is a finite module, by reducing powers with those monic equations.

Map $A$ to a finite field so $D$ stays nonzero. In characteristic zero first choose a prime preserving some nonzero coefficient. Then evaluate $t$ in a sufficiently large finite extension, using the polynomial root bound one variable at a time. The image is a finite domain and hence a field. Let $\mathfrak m$ be the kernel. If $\mathfrak m B=B$, a column of module generators is fixed by a matrix with entries in $\mathfrak m$. The adjugate identity makes the determinant of the identity minus that matrix annihilate $B$, impossible since it is 1 modulo $\mathfrak m$ and $A$ embeds in $B$. Thus $B/\mathfrak m B$ is a nonzero finite ring. Take its quotient by a maximal ideal and restrict the resulting map to the original ring.

This proves constancy over any field. Together with §1 it proves (1). Conversely, universal convergence gives the one-dimensional representation with all entries equal to 1. The equivalence leaves open whether such a small representation exists for the actual labels.

## 5. What if the matrices only give a score?

Over the reals, even changing the matrices with the cutoff cannot keep dimension bounded if both labels exist and the score must remain bounded with a fixed gap at the decision threshold. Here we get divergence of the required dimension, without the linear rate of (1).

More precisely, suppose that for arbitrarily large $L$ there are representations of dimension at most $d$ whose outputs on $1\le n<q^L$ are in $[-B,-\gamma]$ on failures and $[\gamma,B]$ on successes, with $0<\gamma\le B$ fixed. Then all starts succeed. For example, absolute approximation to the Boolean labels with uniform error strictly below $1/2$ would suffice. Subtracting $1/2$ costs at most one extra dimension.

To see this, read from high to low. The residual label of a positive prefix is the function on all continuation words giving the true label after appending that word, including the empty continuation. If two labels occur, there must be infinitely many distinct residuals. Otherwise those residuals are states of a finite automaton. Appending a digit gives a well-defined transition, the first digit selects the initial residual and the empty continuation gives the output. This contradicts §2.

Pick $m$ distinct residuals and, for each pair, one finite word on which they differ. A sufficiently large available cutoff covers the entire finite table of those prefixes and suffixes. Its real score matrix has rank at most $d$ by factoring at the boundary between prefix and suffix. The rows have maximum norm at most $B$ and pairwise distances at least $2\gamma$ in that norm. In their span, the open balls of radius $\gamma$ around them are disjoint and lie inside the ball of radius $B+\gamma$ centered at zero. Comparing volumes in this span gives
$$
                    m\le (1+B/\gamma)^d .
$$
This contradicts the arbitrary choice of $m$.

This argument needs the ratio $B/\gamma$ bounded independently of the cutoff. It does not treat unrestricted sign tests with an arbitrarily small relative margin.

## 6. Reproduction

Run **node collatz/checks/digit-matrices.js**. It uses exact arithmetic modulo 7. It checks the four affine input rules on $1\le n\le64$, retains a basis of actual digit words to test the identities, replays any reported mismatch directly and separately explores the reachable finite automaton to check constancy. The two decisions must agree.

The sample includes all scalar digit assignments with both boundary vectors set to 1 in bases 2, 3 and 4, plus 96 deterministic examples per base in dimensions 2 through 4.

| Base | Representations | Constant | Longest first mismatch in input digits for (2) |
|---:|---:|---:|---:|
| 2 | 145 | 11 | 2 |
| 3 | 439 | 8 | 1 |
| 4 | 2,497 | 8 | 1 |
| 6 | 96 | 1 | 1 |
| 10 | 96 | 2 | 1 |

In each base an additional 11-dimensional example changes output from 0 to 1 at length 10. Its earliest violation of (2) has an eight-digit input $n$ in base 2 and a nine-digit input in the other bases. These are tests of the algorithm on known matrix products. They make no assumptions about unverified Collatz labels.
