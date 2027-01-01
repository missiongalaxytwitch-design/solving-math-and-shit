# A seventh-root lower bound from partially available paths

1 January 2027 · Working proof with integer certificate · [Verifier](../checks/weights.js) · [Log](../LOG.md)

[Note 066](066-branching.md) built two replacement paths at every input. Requiring each extra path to work on every residue class is expensive. Instead, we add a path only where we can use it and keep track of which residues its children can occupy. This improves the exponent from $1/12$ to $1/7$ at the same upper scale factor. The two bounds have different constants, so both remain useful.

## 1. Statement

Let $T$ halve even inputs and send odd inputs to $(3x+1)/2$. Let $G(n)$ mean the orbit reaches 1, and let
$$
 \mathcal W=\{u>0:u\equiv5\pmod6,\ G(u),\ \neg G(3u)\}.
$$
For every witness $u\in\mathcal W$ and integer $Y\ge u$,
$$
 \boxed{\displaystyle
 \#\big(\mathcal W\cap(Y,25000Y]\big)\ \ge\
       \frac{36508}{100000}\left(\frac Yu\right)^{1/7}.} \tag{1}
$$
This works equally for any binary label invariant under $T$. It does not show that any witness exists. If Collatz fails and $N$ is the least failed start coprime to three, use the bound $u\le17N$ from [Note 060](060-tripling.md) to replace $u$ by $17N$ when $Y\ge17N$.

For the unconditional finite graph of [Note 067](067-routing.md), the lower bounds on test-disjoint routes from 1 to 5 and from 5 to 1 improve respectively to
$$
                       (Y/89)^{1/7},\qquad (Y/113)^{1/7},
                  \qquad Y\ge113. \tag{2}
$$
Here the edge from 5 to 8 is deleted. We keep the same height cap $132000Y$ and the same test interval. This forces the corresponding lower bounds for actual differences on visiting 5. It still allows all trajectories to reach 1.

## 2. Adding paths

As before use $x=3u$ and compare $x$ to $x+1=2T(u)$. A row is an input progression $x=mk+r$ and a path from $x$ to $x+1$ encoded by the operations of [Note 066 §2](066-branching.md). A test occurrence in that row is a directed comparison $y\to y+1$ with $y=ak+b=3v$. A row applies whenever its input progression contains $x$.

Keep the original 104 rows and add 311 more. Every test on all 415 paths obeys
$$
                       7x\le6y,\qquad y\le25000x,\qquad y\equiv15\bmod18.
$$
The 1,593 output progressions are pairwise disjoint. The verifier checks $\gcd(a,a')\nmid b-b'$ for all 1,268,028 pairs. Each occurrence also maps its own progression injectively. Hence different parent and occurrence pairs can never produce the same argument. The new lower growth factor $7/6$ still rules out cycles.

If the input is a witness, **each applicable row** contains a first change of label from 0 to 1. This supplies one child witness per applicable row. A row without tests excludes its whole progression from the witness set. When counting routes instead, a test-free path can be used any number of times. There are 27 such rows.

## 3. Keeping one more ternary digit

Let $P=69984$ and let $S=100000$ be an integer scale for weights. We track the $3888$ residues $n=18i+15$ of $x$ modulo $P$. The common period of the input rows divides $23328=P/3$. Retaining an extra digit lets us make stronger deductions about the children after divisions by three.

For a row applying at residue $n$, write $x=n+Pt$. The set of possible child residues for one test is exactly
$$
 y\equiv b+a(n-r)/m\pmod{\gcd(P,aP/m)}
$$
within the residues modulo $P$. This follows by substituting $k=(n-r)/m+(P/m)t$. It uses the known parent residue, rather than just the child's unrestricted progression.

For each test compute the largest integer $c$ with
$$
                  c^7a\le S^7m,\qquad c^7b\le S^7r.
$$
Then $c/S\le (u/v)^{1/7}$. The script computes $c$ by binary search with integer seventh powers.

Start all $h_i$ at $S$. Given a vector $h$ and one applicable word $p$, let $L_{i,p}$ be the minimum of $c h_j$ over all its test occurrences and allowed child indices $j$. Use $S^2$ for a word with no tests. Update all entries simultaneously by
$$
     h_i'=\min\left(S,\left\lfloor
                 \frac{1}{S}\sum_{p\ {\rm applicable\ at}\ i} L_{i,p}
                \right\rfloor\right).
$$
The update is monotone on nonnegative integer vectors, and the first update is at most the initial vector, so the sequence decreases weakly until stationary. The [verifier](../checks/weights.js) gets 59 changes before equality. At equality
$$
      \min_i h_i=36508,\qquad\max_i h_i=100000,\qquad
      \sum_i h_i=365244363,\qquad h_{14}=h_{18}=100000.
$$
The last two indices correspond to $x=267,339$. The finite calculation establishes positivity of the minimum.

## 4. Counting and routing

Give a witness of index $i$ weight $h_i u^{-1/7}$. For any child chosen from row $p$, its weight obeys
$$
          h_j v^{-1/7}\ge(c/S)h_j u^{-1/7}
                 \ge (L_{i,p}/S)u^{-1/7}.
$$
Adding over applicable rows gives at least the parent weight by the stationary inequality. Stop at the first argument above $Y$ on each branch. This happens at finite depth by growth of at least $7/6$. All leaves are distinct by injectivity and growth, lie at most at $25000Y$, and have individual weight at most $S Y^{-1/7}$. Their total weight is at least $36508u^{-1/7}$, proving (1).

For (2) use the same recursion for the number of routes as in [Note 067 §1](067-routing.md), taking the minimum within each word and summing over words. At a node of argument $u$ and index $i$ the resulting number is at least
$$
                    \frac{h_i}{S}(Y/u)^{1/7}.
$$
At a terminal test this is at most 1. The stationary inequality proves the induction step, including test-free paths. The script verifies that every ordinary odd edge has odd source at least 13 and every vertex in a replacement lies between $x/17$ and $44000x$. Thus the height bound and deleted edge condition still hold.

The two control trees remain disjoint. Two jumps from 89 already exceed 113 since $89(7/6)^2>113$, and the script excludes any direct test at 113 from 89. Attach the ordinary prefixes of Note 067. The two root weights equal $S$, proving (2).

The finite-height implication in [Note 067 §3](067-routing.md) likewise holds with the lower bound
$$
                    \frac{36508}{100000}\left(\frac{Y}{34B}\right)^{1/7}.
$$
As there, this requires $Y\ge34B$ and $H\ge132000Y$, and counts violations for the label of reaching 1 without exceeding $H$.

## 5. Verification and limitations

Run **node collatz/checks/weights.js**. It imports [branching.js](../checks/branching.js), then independently evaluates all 10,699 letters on adjacent lifts. Positivity, parity, integrality and bounds use the constant term and the difference of the two lifts. All progression intersections, discounts, updates and the final equality are checked using exact integers.

The extra paths were found by searching from both endpoints, excluding previous output progressions. We tried additional searches on residue classes with low weights and removed paths unnecessary for the inequalities. The certificate does not require reproducing the search.

This estimate is a necessary consequence of a hypothetical failure, with no matching upper bound. The result for visiting 5 is a specific warning against treating a growing disagreement count as a contradiction by itself.
