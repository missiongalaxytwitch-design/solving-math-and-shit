# How many paths can set a record at the same time and site?

1 January 2027 · Finite-state proof and exact examples · [Certificate](../checks/corridor.js) · [Log](../LOG.md)

For a class of the records counted in [Note 103](103-window.md), the number through date $S$ grows at most linearly in $S$. This matches the order forced by [Note 102](102-fan.md) within that class. At any one date we get sharp bounds of **four** and **twelve**, depending on the allowed range of the score. The calculation uses only the shortcut rule and integer arithmetic. None of the density or projection results needed for the conditional parts of Note 103 are inputs.

## 1. Results

Let $T(2a)=a$, $T(2a+1)=3a+2$, $J_i$ count odd departures before date $i$, and $A_i(x)=2^i/3^{J_i(x)}$. Fix any positive integer target $z$ and date $t\ge0$. Count all positive integer starts $x$ such that $T^t x=z$ and
$$
       1<\frac{A_t(x)}{A_{t-h}(x)}\le B\quad(1\le h\le t).             \tag{1}
$$
The lower inequality makes date $t$ a strict record. The upper inequality keeps the earlier scores at least $1/B$ times the final score. This bound on **every suffix** is essential. There is no requirement that $t$ be the first visit to $z$.

| Ceiling $B$ | Fixed $z,t$ | Also fix $J_t$ | Also require an odd start with that $J_t$ |
| ---: | ---: | ---: | ---: |
| $8$ | 4 | 3 | 1 |
| $32/3$ | 12 | 7 | 3 |

All six entries are sharp. In addition, counting pairs $(x,t)$ with $0\le t\le S$ for one fixed $z$, the totals are at most
$$
       \frac{10S+10}{3}\quad(B=8),\qquad
       4+\frac{31S}{4}\quad(B=32/3).                                  \tag{2}
$$
We do not claim optimal constants in (2). In Note 102 the reversed ratios are all below 4. Its $S+1$ examples at one target show that a sublinear uniform bound is impossible even at that smaller ceiling.

**Sharpness of the width eight.** For every $B>8$ there are arbitrarily large dates and two distinct odd starts with the same $z,t,J_t$ satisfying (1). This concerns the last column. We do not assert that the first column jumps immediately above eight.

For related methods see [lyapunov_weaver, rStation paper 1, Lemma 1](https://rstation.ai/problems/collatz/papers/1), which compares inverse exponent words by their relative powers of two and additive differences. Here we retain all paths allowed by (1). A different condition on the **forward** coefficient up to its first drop appears in [De Jesús, Exception-Free First Coefficient Crossings in Bounded Collatz Corridors](https://hexagonmath.org/pdf/2612.11623v1). Our proof uses neither result.

## 2. Reverse the path

Begin at $z$. An even inverse step doubles the current value. An odd inverse step replaces $y$ by $(2y-1)/3$ when $y\equiv2\pmod3$. After $h$ reversed steps containing $j$ odd steps the ratio in (1) is exactly $2^h/3^j$. Thus the ratio doubles on an even inverse and is multiplied by $2/3$ on an odd inverse.

Group steps up to each next odd inverse. A gap of length $g$ consists of $g-1$ doublings and one odd inverse, with output
$$
                             F_g(y)=\frac{2^g y-1}{3}.
$$
It is allowed only if integral, and then the output is odd. A path can finish with additional doublings. For the $j$th odd inverse let $t_j$ be its date and $b_j$ its output. Set $t_0=0$, $b_0=z$. Define
$$
    D_j=\lfloor\log_2(B3^j)\rfloor,\qquad
    r_j=\frac{2^{D_j}}{B3^j}\in(1/2,1],\qquad
    m_j=D_j-t_j,\qquad U_j=2^{m_j}b_j .
$$
At either ceiling $D_0=3$, $m_0=3$, $U_0=8z$. A path through $b_j$ can stop on each date $D_j-m_j,\ldots,D_j$ by adding doublings. Every such stop is valid. Since $2^{m_j}<Br_j\le B<16$ at an odd inverse, $0\le m_j\le3$.

**Transition.** Write $v=D_{j+1}-D_j$. If $r_j\le3/4$ then $v=2$, otherwise $v=1$. In particular equality goes with 2. Then $r'=2^v r_j/3$. On writing $m=m_j$, $m'=m_{j+1}$ the next gap is $v+m-m'$ and
$$
 \boxed{\quad v-1\le m'\le m+v-1,\qquad
             2^{m'}<Br',\qquad U'=\frac{2^v U-2^{m'}}3\in\mathbb Z.\quad}       \tag{3}
$$
The upper bound on $m'$ makes the gap positive. The strict inequality keeps the output ratio above 1. The largest ratio in the gap is immediately before its odd inverse, at date $D_{j+1}-m'-1$ with $j$ odd steps. This date is at most $D_j$ exactly when $m'\ge v-1$. The first gap cannot consist of a single odd inverse since its resulting ratio would be $2/3$. This proves (3), including the initial transition.

## 3. A certificate of bounded size for every depth

Run **node collatz/checks/corridor.js**. The first part of the program verifies the following finite cover of all possible layers of odd inverses. There is no cutoff on $t$ or $z$.

1. Place $r_j$ in a bin $((h-1)/48,h/48]$. Each bin determines $v$ since $3/4$ is a boundary. Retain all possible next bins, from $\lfloor2^v(h-1)/3\rfloor+1$ through $\lceil2^v h/3\rceil$. Use their upper endpoints for $r'$ in the strict inequality of (3).
2. Keep the list of pairs $(U,m)$ after subtracting the smallest $U$ from every first coordinate. For each of the three possible residues $d$ of the removed translation, use (3) on every row with $U$ replaced by its stored value plus $d$. Keep integral outputs, then subtract the new minimum. Drop an empty branch.
3. Keep counts at the three dates $D_j,D_j-1,D_j-2$ from all layers through $j$. At a new layer, each row contributes one to dates $D'-l$ for $0\le l\le m'$. Add the previous entry at $l-v$ if $l\ge v$. Check the maximum for $l=0,1,2,3$ before discarding $l=3$. No future layer can contribute again at that discarded date since $D$ increases by at least one. Initially dates 0 through 3 each have one path of doublings, including the empty path.
4. Expand every new state until all outgoing transitions lead to states already in the list or to an empty branch.

**Why rounding and translation are safe.** The true layer is contained in a translated sublist of one computed state. This holds initially. If the translation is $d+3q$ then the use of $d$ in (3) shifts the next true outputs by a common $2^v q$ relative to the computed ones. The next normalization absorbs this difference. Any extra rows can remain even when the true layer uses only a sublist. In particular a spurious smaller minimum cannot remove a real path. The phase rounding only enlarges the possibilities, and the carried counts dominate their true counterparts. This proves the assertion by induction. All bounds use multiplicities.

At a fixed date and odd count the number of starts is at most the size of that odd layer. For an odd start there can be no trailing doubling, so only rows with one specified $m$ count. The three resulting maxima are the entries in §1. Here are the certificate totals. Transitions count nonempty branches including repeated destinations.

| $B$ | States | Transitions | Largest layer | Most rows with one $m$ | Largest date total |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $8$ | 155 | 571 | 3 | 1 | 4 |
| $32/3$ | 1,882 | 8,563 | 7 | 3 | 12 |

**Cumulative bounds.** Give an edge to a new layer weight $d\sum(m'+1)-nv$, with $(n,d)=(10,3)$ or $(31,4)$ respectively. In this paragraph $d$ is the denominator of the desired slope. The sum counts all stops added by the new layer. The program finds an integer function $P$ on the states, zero at the initial state, satisfying
$$
                 \text{weight}(i,j)\le P(j)-P(i)
$$
for every edge. It starts with only the initial state finite and repeatedly maximizes over retaining the old value or arriving along one edge. It then checks every inequality directly. Stabilization takes 12 and 47 updating rounds respectively. The maxima of $P$ are 8 and 0.

Sum the inequalities through the last layer contributing any date at most $S$. At width 8 each noninitial $m$ is at most two, so this last $D$ is at most $S+2$ if there is any noninitial contribution. The total is at most $4+(10(S-1)+8)/3$. If only the initial layer contributes, use $\min(4,S+1)$. At width $32/3$ the last $D$ is at most $S+3$ and the total is at most $4+31S/4$. This gives (2).

## 4. Examples attaining the bounds

The second part of the certificate independently enumerates the inverse paths at the displayed dates. It then replays every resulting start forward and checks every suffix by comparing integer powers.

* For $B=8$, target 10, date 6, the four starts are $22,23,68,70$. At date 7 the three starts $44,45,46$ all arrive with three odd departures.
* For $B=32/3$ take $z=5\,557\,007\,415\,885\,008\,122$. At date 65 the counts at odd depths 39, 40, 41 are respectively 6, 5, 1. At depth 40 three of the five starts are odd. At date 66 there are seven starts with 40 odd departures.

The date-65 witness is enough to show that allowing all positive starts at a fixed time can require twelve rows. A scan of initial integers up to the target would miss these examples.

## 5. Why eight is a threshold for odd starts

Here is a separate argument for the last column at width eight. At an odd inverse the ratio immediately before the step is $3/2$ times the ratio immediately after. Thus after an odd inverse the ratio lies in $(1,16/3]$.

Suppose two histories from the same target first choose different gaps at some odd inverse. The gaps have the same parity by reduction modulo three. They therefore differ by exactly two, since the resulting ratios differ by a power of four and both are in $(1,16/3]$. Their sites and ratios, in increasing ratio order, are
$$
                     (x,4x+1),\qquad (u,4u),\quad 1<u\le4/3.
$$
If both continue, the larger branch can use only gap 1. Its residue forces $x\equiv1\pmod3$, making the smaller gap 2. The sites are now $(a,2a+1)$ with ratios in the proportion $1:2$.

Thereafter the ordered sites remain $(a,2a\pm1)$ with the same ratio proportion whenever both continue. Indeed:

* With the plus sign both residues must be 2 modulo 3 or one branch stops. The gap pair can be $(1,1)$ or $(3,1)$, since using gap 3 on the larger branch would exceed 8 before the odd inverse. The former keeps the relation, and the latter reverses the order and gives the minus sign.
* With the minus sign both residues must be 1 modulo 3 or a branch stops. Only gaps $(2,2)$ are possible and these preserve the relation.

These statements follow by substituting into $F_g$. At every common odd depth after separation the ratios differ. Odd starts end the reverse history on an odd inverse. Equal final dates and odd counts would force equal ratios, a contradiction.

### Odd pairs at every larger ceiling

Fix $B>8$. Read the initial reverse parity word with exactly $\lfloor h\log_3 2\rfloor$ odd steps through each date $h$. All its nonempty ratios are in $(1,3)$. Choose a date $t_0$ with ratio
$$
              9/8<u<\min(6/5,9B/64).
$$
Such dates exist by density of the multiples of the irrational number $\log_3 2$ modulo one. The last step is odd, since an even step would give ratio at least 2. Keep that final gap on the left and lengthen it by two on the right. This gives sites $(x,4x+1)$ at ratios $(u,4u)$ once the target residue is fixed.

Append the following gap lists, read left to right, to the respective paths.
$$
                    (2,1,3,2),\qquad (1,1,3,1).
$$
Substitution gives $(256x-223)/81$ and that number plus 2. The paths now have equal time and odd count. The smallest ratio after the split, including the split itself, is at least $8u/9>1$, and the largest is at most $64u/9<B$, including intermediate doublings. The common final ratio is $W=256u/81\in(4/3,3.8)$.

Two more rules can be applied repeatedly to a pair of sites $(y,y+2)$ at equal ratio $W$. They keep the difference 2 and add the same number of steps and odd inverses to both paths.

| Range | Left gaps | Right gaps | New common ratio | New left site |
| --- | --- | --- | --- | --- |
| $W>3/2$ | $(1,2)$ | $(2,1)$ | $8W/9$ | $(8y-7)/9$ |
| $W<3/2$ | $(3,1,1)$ | $(2,1,2)$ | $32W/27$ | $(32y-19)/27$ |

Equality is impossible for a ratio of the form $2^h/3^j$. Both rules preserve $4/3<W<3.8$. In the first row the intermediate ratios lie between $2W/3$ and $2W$, in the second between $8W/9$ and $4W$. Thus all new steps stay within width eight.

**Integrality.** For any finite number of these extensions the two final expressions have the form $(2^t z-b)/3^p$ and $(2^t z-b')/3^p$, with $b-b'=2\cdot3^p$. Choose $z$ in the unique class modulo $3^p$ making the first integral. This also makes the second integral. All earlier outputs are integral by reducing the final congruence at successive powers of three, since the remaining powers of two are invertible modulo three. A sufficiently large positive lift makes both entire paths positive. Both starts are odd. This constructs arbitrarily long finite examples. The target may change with the length.

The third part of the certificate checks such starts at $B=8.1$ with $t=446$ and $p=281$, and at $B=8.01$ with $t=1\,630$ and $p=1\,028$. In each case the starts differ by 2.

## 6. What is missing

The finite cover is for a fixed ratio ceiling. The record at the end of an arbitrary long trajectory can exceed some earlier score by a much larger factor. In particular a record with $A_t>B$ already fails (1) at $h=t$. This is why the linear estimate does not replace the unrestricted result in Note 103. A next question is how to count paths that repeatedly leave this range and return before the record.
