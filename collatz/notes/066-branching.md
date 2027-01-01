# A binary tree of distinct tripling failures

1 January 2027 · Working proof with finite certificate · [All paths and exact verifier](../checks/branching.js) · [Log](../LOG.md)

If a positive integer reaches 1 while its triple fails, we would like to force more examples with the **same orientation**. [Note 064](064-propagation.md) followed a single chain within one residue class. Here we get two children per parent and prove that **branches cannot merge**. Counting them gives an explicit power bound from any one witness. We have no example of a witness.

## 1. Result

Write $T$ for the shortcut map, which halves even inputs and sends odd inputs to $(3x+1)/2$. Write $G$ for eventual arrival at 1, and define
$$
 \mathcal W=\{u>0:u\equiv5\pmod6,\ G(u),\ \neg G(3u)\}.
$$
All starting numbers and witnesses are positive integers. [Note 060](060-tripling.md) shows that if Collatz fails then $\mathcal W$ is nonempty.

**Theorem.** There is an injective map
$$
 \Phi:\mathcal W\times\{0,1\}\longrightarrow\mathcal W,\qquad
                  2u\le\Phi(u,d)\le25000u. \tag{1}
$$
Given a witness $u$, for each $d$ the proof lists at most 20 possible values of $\Phi(u,d)$. It requires no convergence decisions to generate the list. Selecting the actual child uses the labels.

For every $u\in\mathcal W$ and every real $Y\ge u$,
$$
 \boxed{\displaystyle
 \#\big(\mathcal W\cap(Y,25000Y]\big)
       \ \ge\ \frac{1000}{2014}\left(\frac Yu\right)^{1/12}.} \tag{2}
$$
The claim also holds if $G$ is replaced throughout by **any** binary label invariant under $T$. A label with no witness satisfies the claim vacuously.

One consequence for a hypothetical least failure $N$ coprime to three follows from [Note 060 §4](060-tripling.md). A witness $u\le17N$ must then exist, so for every $Y\ge17N$ the right hand side with $u$ replaced by $17N$ is a lower bound. The descendants need not satisfy the extra sieve of [Note 061](061-sieve.md).

## 2. How to obtain two children

Put $x=3u$. Since $u$ is odd, $x+1=2T(u)$. Thus a witness is equivalent to
$$
          x\equiv15\pmod{18},\qquad G(x)=0,\qquad G(x+1)=1,
$$
where 0 means failure and 1 means success.

Use the two collections of paths in [branching.js](../checks/branching.js). Each independently partitions all positive $x\equiv15\bmod18$ into progressions $x=Mk+r$ with $k\ge0$. A row specifies $M,r$ and a word. The word gives a path from $x$ to $x+1$ up to factors of two. Each site has the form $z=ak+b$. After each operation, remove all powers of two common to $a,b$.

| Code | Action before removing powers of two | Guard |
| --- | --- | --- |
| **o** | $z\mapsto3z+1$ | $a$ even, $b$ odd |
| **A** through **Z** | $z\mapsto(2^jz-1)/3$ for letter position $j$ | $3\mid a$, $2^jb\equiv1\bmod3$ |
| **q** | $z\mapsto z+1$ | $18\mid a$, $b\equiv15\bmod18$ and $2x\le z\le25000x$ |

The first two operations preserve the label. The second gives a positive odd predecessor arriving at $z$ after $j$ shortcuts. Removing a factor of two also preserves the label. For **q** we assume no label relationship. The verifier checks both size inequalities separately on the coefficient of $k$ and on the constant. It checks that the final pair is $(M,r+1)$ with common powers of two removed.

If $u$ is a witness, the path in either collection must have a first transition from 0 to 1. It occurs at a **q**. If that input is $y$, take $\Phi(u,d)=y/3$ for collection $d$. The same identity $y+1=2T(y/3)$ proves this is a witness. A row with no **q** excludes its entire input progression from consideration.

For example take $x=216k+15$, so $u=72k+5$. One candidate in each of the following two lists would have to be a witness if $u$ were one.

| Collection | Candidates |
| --- | --- |
| 0 | $648k+47$, $1944k+143$, $2592k+191$, $1536k+113$ |
| 1 | $3072k+221$, $1296k+95$, $5832k+431$, $7776k+575$, $10368k+767$, $3072k+227$ |

## 3. Why no two children coincide

Across **both** collections there are 522 occurrences of **q**, each giving a full output progression $y=ak+b$. For any two different occurrences, the checked condition is
$$
                 \gcd(a,a')\nmid b-b'.
$$
It rules out equality for every pair of indices, even if the two parents come from different progressions. For the same occurrence, $a>0$ makes $k$ recoverable from $y$. That recovers the parent and the collection. This proves (1).

In a tree starting at a single witness, even nodes of different depths are distinct. A collision would trace backwards to identical parent edges until either the branches separate, contradicting injectivity, or the root equals a proper descendant, contradicting growth. Thus there are $2^k$ different nodes at depth $k$. The additional weights below improve the exponent obtained from the worst possible jump alone.

## 4. Weighting the jumps

Index $x=3u$ by $i\in\{0,\ldots,71\}$ when $x\equiv18i+15\bmod1296$. Let $h_i$ be the 72 positive integers in the verifier's **heights** array, ranging from 1000 to 2014. Give a witness weight
$$
                          w(u)=h_i u^{-1/12}.
$$
For each input index $i$ and collection $d$, the verifier computes an integer $B_{i,d}$ with the following property for **every** candidate $v=y/3$ from that collection whose index is $j$:
$$
                       B_{i,d}^{12}\, y\ \le\ h_j^{12}\,x.
$$
Here are the complete rules to check it.

1. For an input row $Mk+r$, allow every index $i$ with $\gcd(M,1296)\mid18i+15-r$.
2. For each **q** progression $ak+b$ in the row, allow every $j$ with $\gcd(a,1296)\mid18j+15-b$. Allowing the two indices independently only adds constraints.
3. Start a row bound at 2014. Decrease it as needed to satisfy both $B^{12}a\le h_j^{12} M$ and $B^{12}b\le h_j^{12}r$ for every such possibility. For an input index take the minimum over all allowed rows in the collection.

The minimum over all indices of $B_{i,0}+B_{i,1}-h_i$ is 3. Therefore
$$
                w(\Phi(u,0))+w(\Phi(u,1))\ge w(u).
$$
This is an integer check after taking twelfth powers, with no rounding of roots.

Stop each branch at the first witness above $Y$. This produces a finite tree since every step at least doubles the argument. Its leaves are distinct and at most $25000Y$. Their total weight is at least the root weight, which is at least $1000u^{-1/12}$. Each leaf has weight at most $2014Y^{-1/12}$. This proves (2).

The same argument works for **all** roots in an interval $[D,2D)$ simultaneously, provided $Y\ge2D$. None can descend from another by (1), so their trees are disjoint. In particular
$$
 \#\big(\mathcal W\cap(Y,25000Y]\big)
 \ \ge\ \frac{1000}{2014}\left(\frac Y{2D}\right)^{1/12}
                 \#\big(\mathcal W\cap[D,2D)\big).
$$

## 5. Reproduction and context

Run **node collatz/checks/branching.js**. The word checks use exact integer arithmetic. In addition, the script replays pairs of adjacent lifts starting at $k=0,1,2^{121}+11$. The identities on coefficients prove the infinite progressions.

| Collection | Period | Rows | Letters | Test occurrences | Most tests per row |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 3,888 | 26 | 730 | 132 | 10 |
| 1 | 23,328 | 78 | 2,418 | 390 | 20 |

The search started at modulus 216. We searched normalized affine pairs, rejecting tests that conflicted with previously accepted output progressions and splitting uncovered input classes into finer ones. A search from both ends supplied the last four rows. The weight table was found by iterating the sum of the two worst child contributions per residue and rescaling. Neither search nor floating-point arithmetic is needed for verification. The certificate checks all 135,981 pairs of output progressions.

**Related work.** [Weaver, paper 232 §§7–8](https://rstation.ai/problems/collatz/papers/232) uses replacements of tripling arrows and weights for sparse sufficient catalogues. [Plasma L15660](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_index.md) forces multiple disagreements around rescaled centers. [Paper 348](https://rstation.ai/problems/collatz/papers/348) gets nearly linear counts for a different directed test in a selected range from a single missed unit, using analytic estimates. [Paper 355](https://rstation.ai/problems/collatz/papers/355) studies much stronger asymptotic frequencies under its label hypotheses. The point of (2) is an explicit bound at **every** relative scale from an individual witness, with a finite certificate for the same oriented test. We make no priority claim.

**Open gap.** An infinite tree of this size occupies only a small part of the available integers. It is compatible with all bounds here. The next question is whether additional restrictions on labels along the tree give a conflicting upper bound.
