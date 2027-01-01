# The two smallest block families at their density limits

1 January 2027 · Working proof and finite computation · [Checks](../checks/tiles.js) · [Setup](033-windows.md) · [Log](../LOG.md)

At two cutoffs from Note 033 the order of the block choices matters considerably. For $H=3$, an exceptionally dense sequence of ones must eventually consist of the pieces $10$ and $1100$. For $H=10$ there are three pieces, one of which uses a slightly early pair of blocks followed by a compensating delay. Every mixture of the indicated pieces passes the real inequalities. Whether any mixture can come from a positive integer forever remains open here.

We also give finite lower bounds on the integer coordinate for **all** paths under these two order constraints, including paths far from the density limit. The least positive candidates at lengths 50 and 80 exceed $2^{158}$ and $2^{198}$ respectively.

## 1. Definitions and results

Use the digit $\epsilon_i$ for the choice of $W_0$ or $W_1$ in [Note 033](033-windows.md). It is a block label, not an individual parity. After alignment and the initial step needed to obtain integer coordinates we require
$$
Qm_{i+1}=Am_i+J+\epsilon_i,\qquad
W(i)=\sum_{k\ge0} t^k \epsilon_{i+k}<L,\qquad t=Q/A .
$$
Here $m_i$ is integral and we work on a positive tail. In the table $x_i$ denotes the actual shortcut state at the block boundary and $c=L/A$.

| $H$ | $A$ | $Q$ | $J$ | $L$ | $c$ | $x_i$ |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 16 | 2 | $81/44$ | $3/44$ | $9m_i-1$ |
| 10 | 9 | 8 | 0 | $9/4$ | $1/4$ | $3m_i-7$ |

Let $A_n$ count ones in the first $n$ digits and $C_n$ count adjacent pairs $11$ entirely inside this prefix. For both rows the word $111$ is impossible by the budget. Define
$$
B_n=\begin{cases}
n-2A_n & (H=3),\\
n-5A_n-6C_n & (H=10).
\end{cases}
$$

**Symbolic classification.** The sequence $B_n$ is bounded below. It either tends to $+\infty$ or stays bounded. In the bounded case the digits eventually concatenate the following tiles, where $0^k$ means $k$ consecutive zeros.

| $H$ | Tiles of zero cost |
|---:|---|
| 3 | $10,\ 1100$ |
| 10 | $10^4,\ 11\,0^{14},\ 11\,0^{13}1\,0^5$ |

Conversely, any infinite concatenation from one row satisfies its budget at every digit, and $B_n$ stays bounded. This converse concerns the digits and the real inequalities only.

**Additional integer restrictions.** For an infinite positive integer realization,
$$
\begin{array}{ll}
H=3:& A_n,\quad n-2A_n+C_n,\quad n-4C_n\ \gg(\log n)^2,\\
H=10:& A_n,\quad n-5A_n,\quad n-16C_n\ \gg(\log n)^2 .
\end{array}
$$
Each expression obeys the stated lower bound. In the bounded case, for each tile type, at least order $(\log n)^2$ tiles in the prefix must be of other types. Thus even the exceptional case needs frequent changes away from each fixed tile.

## 2. The shorter list at $H=3$

The four words
$$
111,\qquad 11011,\qquad 110101,\qquad 1101001
$$
already reach or exceed the budget when read from their first position with zero continuation. Therefore a greedy reading of the sequence always takes one of
$$
0,\quad 10,\quad 1100,\quad 1101000.
$$
Indeed a pair of ones forces a zero. If the next letter is one, the remaining three zeros are forced in turn by the other exclusions. Every tile ends in a zero. The costs for $B_n$ of these four tiles are respectively $1,0,0,1$. A partial final tile contributes a bounded amount. This proves the dichotomy and the list of possible tails.

## 3. Why a third tile appears at $H=10$

If there are only finitely many ones then $B_n\to\infty$. Otherwise group the ones into maximal runs. A run is either a single or a double. At the start of run $j$ let $a_j$ be its position, $w_j$ its contribution before discounting, and $d_j$ its contribution to $5A_n+6C_n$.

| Run | $w_j$ | $d_j$ |
|---|---:|---:|
| 1 | $1$ | $5$ |
| 11 | $1+t$ | $16$ |

Fix a start $j$. For $k\ge1$ put $g_k=a_{j+k}-a_j$ and $s_k=d_j+\cdots+d_{j+k-1}$. We claim that **either** $g_k>s_k$ for some $1\le k\le10$, **or** we can read a zero-cost tile right now, ending just before the next unused run.

Assume $g_k\le s_k$ through $k=10$. The contribution of the next ten runs to $W(a_j)$ is at least
$$
\sum_{k=1}^{10} w_{j+k}t^{s_k}\ \ge\ T(d_j,10),\qquad
T(r,h)=\frac{20}{9} t^r(1-t^{5h}).
$$
Indeed $w_i\ge (20/9)(1-t^{d_i})$ in both cases, so the sum telescopes and each length is at least five. When a run arrives earlier we can add the excess from that term. The following cases all give a lower bound strictly greater than $9/4$. The accompanying script checks the rational comparisons.

| Case | Lower bound including the current run |
|---|---|
| Single, $g_1\le4$ | $1+T(5,10)+t^4-t^5$ |
| Double, $g_1\le14$ | $1+t+T(16,10)+t^{14}-t^{16}$ |
| Double, $g_1=15$, next double | $1+t+T(16,10)+t^{15}-t^{17}$ |
| Double, $g_1=15$, next single, $g_2\le20$ | $1+t+t^{15}+T(21,9)+t^{20}-t^{21}$ |

In the last row the first subsequent run is counted exactly, and we use the telescope on the remaining nine. Thus a single forces $g_1=5$. A double either has $g_1=16$, or is followed by a single with $g_1=15$ and $g_2=21$. These are exactly the three tiles.

Whenever some $g_k>s_k$ through $k=10$, take that group of $k$ runs, ending just before run $j+k$. It has positive integer cost $u=g_k-s_k$ and length at most $160+u\le161u$. Otherwise take the tile just proved possible. Repeat from the next unused run. A partial group can cost no less than $-160$ even if its length is extremely large. Initial zeros have positive cost. Therefore infinitely many exceptional groups force $B_n\to\infty$, and finitely many give a bounded tail made of the three tiles.

**Converse for both rows.** Starting with a budget $L$ at the right end of any listed zero-cost tile, read its bits backwards and replace the current bound $y$ by $\epsilon+t y$. Every intermediate bound is strictly less than $L$, as checked by integer arithmetic. Finite concatenations ending in a zero continuation thus satisfy the budget. Taking a limit gives at most $L$ everywhere, and applying the strict bound for the suffix of the current tile makes this strictly less than $L$. Since costs add at the boundaries and each tile has zero cost, $B_n$ stays bounded.

## 4. Adding the integer condition

Apply [Note 035, §5](035-filters.md#5-applications-to-the-shortcut-map) to the digit sequence. The constant filter 1 gives the lower bound on $A_n$. For any fixed length $d$, the filter $X^d-1$ gives $\gg(\log n)^2$ positions $i$ with $i+d<n$ and $\epsilon_i\ne\epsilon_{i+d}$.

If all but $k$ positions of a prefix are partitioned into copies of one fixed tile of length $d$, at most $(d+1)k$ such discrepancies are possible. In fact $[i,i+d]$ must meet an exceptional position, since a concatenation of complete copies is periodic. In the bounded case take all other tile types as exceptions, plus an initial and final bounded part. This proves the assertion about each tile type.

For $H=3$, in the order $0,10,1100,1101000$ the costs of $n-2A_n+C_n$ are $1,0,1,2$ and those of $n-4C_n$ are $1,2,0,3$. Each cost pays for all but one type up to a constant factor. Use $d=2,4$ respectively.

For $H=10$, consider $n-5A_n$ and $n-16C_n$. On whole groups these equal the original cost plus $6C_n$ and plus $5(A_n-2C_n)$ respectively, with counts taken in the group. The corrections are nonnegative since ones occur only in singles and doubles. The first expression has cost zero only on $10^4$ and the second only on $11\,0^{14}$. Each positive-cost exceptional group has length at most 161 times its original cost. An unfinished group of length $l$ has original cost at least $l-160$ and so is paid for up to an additive constant. There are no pairs crossing the group boundaries. Thus in each case the number of positions outside the zero-cost tile copies is bounded by a constant times the relevant expression plus a constant. Apply the filters at $d=5,16$.

These estimates leave mixtures at bounded $B_n$ possible. In particular the argument forcing a growing deficit from one fixed tile cannot be applied to an arbitrary mixture as though its tiles were identical.

## 5. Exact finite computation

We now drop any density assumption. For $N=2d$ require $N$ successive binary choices in the integer recurrence and the inequalities
$$
\frac1A\sum_{k=0}^{N-i-1}t^k\epsilon_{i+k}<c\qquad(0\le i<N).
$$
These truncated suffix tests are necessary for any infinite path because all omitted terms are nonnegative. We search over positive $m_0$.

| $H$ | $N$ | Admissible halves | Least positive $m_0$ |
|---:|---:|---:|---:|
| 3 | 50 | 2,131,995 | 577644786674678826918360216337630747508067668522 |
| 10 | 80 | 2,460,784 | 566919605781496225371655820221091403665485738292213870420423 |

**Both minimizers fail at the very next block.** Direct shortcut iteration reproduces all 50 and 80 labels. The required digit $-Am_N-J\bmod Q$ at the next position is 2 and 4 respectively. Only 0 and 1 are allowed. An infinite path must start strictly above the listed minimum in each row, at the point in the path where these coordinates apply.

**Why the search is exhaustive.** Put $M=Q^{2d}$ and $u=A^{-1}\bmod M$. The backward update $x\gets u(Qx-J-\epsilon)\bmod M$ recovers the preceding coordinate. For a word of length $2d$ its initial residue is independent of the final coordinate since $(Qu)^{2d}=0\bmod M$. Conversely that residue enforces each successive divisibility, by reducing modulo $Q$ and then dividing out $Q$ at each forward step.

Generate length-$d$ halves backwards from zero, testing each new suffix with zero continuation. If $x,y$ are their respective backward values, the full starting residue is
$$
x+(Qu)^d y\bmod M.
$$
Store the right contributions $(Qu)^d y\bmod M$ in sorted order. For each $x$, begin at the first right contribution at or above $(1-x)\bmod M$ and wrap around as necessary. This lists the **positive** representatives in increasing order, counting residue zero as $M$. Check the entire concatenation, including the suffixes that cross the split. Stop on passing or when the next value cannot improve the current best. No true minimizer is lost, since a valid full word passes both half tests and larger representatives have identical digits.

The cross-boundary check matters. For $H=10$ the least candidate from checking halves separately fails it. Scanning successors as needed took only 21 and 15 full tests respectively after the two sorts, excluding final rechecks.

## 6. Reproduction and open question

Run **node collatz/checks/tiles.js** with Node.js 18 or newer for the complete search. Use **node collatz/checks/tiles.js --small** to skip the two large sorts. The short version still compares the algorithm with direct word enumeration at every even length from 2 through 16 for both cutoffs, checks the exact symbolic inequalities, and replays the two minimizing starts through the shortcut map.

The remaining boundary question is whether any infinite mixture can obey all integer congruences simultaneously at a positive start. The short list of tiles and the bounds on how often they must vary are constraints on that question. The finite search does not rule out a larger starting state.
