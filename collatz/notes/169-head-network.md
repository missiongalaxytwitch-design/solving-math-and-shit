# Tripling comparisons still connect the heads after we forget their futures

1 January 2027 · Working proof · [Exact graph experiment](../checks/head-network.js) · [Log](../LOG.md)

[Note 168](168-tripling-series.md) gave a lower bound on disagreements forced by two different orbit labels. Here we test what part of an orbit that proof actually needs. The bound survives even if we assign the two colors freely at certain low points called heads. Two heads can be assigned opposite colors even when they both reach 1.

We also compress the comparison graph. Its number of vertices can be polynomial in the lower bit length of the window. Its edges still come from a very large enumeration. This gives a limitation on the proof and a smaller set of vertices on which to look for the missing upper bound.

## 1. The finite graph

Use $T(2x)=x$, $T(2x+1)=3x+2$. Define $\Lambda(x)$ as the site at the **earliest** minimum of
$$
                    2^t (T^t x)^{16},\qquad t=0,1,\ldots .
$$
This is computable. Once $2^t$ reaches the best score so far, no strict improvement remains. Call $h$ a head if $\Lambda(h)=h$ and a unit head if also $3\nmid h$. This note keeps the nonunits in the auxiliary set of heads. See [Note 044](044-heads.md) for the tilt and the counting bound.

The earliest minimizer is the first head visited. Restarting at that date proves it is a head. Any earlier head would prevent a strict improvement over that earlier date, contradicting the choice of earliest minimum. We can therefore use the map that stops at the first head once the heads have been identified. Computing the head set itself uses the ordinary dynamics.

Fix **any two distinct unit heads** $r,s$. For a large integer $k$ set
$$
                 R=k^{43},\qquad I_k=2^{190k}.
$$
Use as vertices all unit heads at most $R$. For $k\le i\le I_k$, take each $v$ with
$$
             2^i\le v<2^{i+1},\qquad v\equiv5\pmod6 .
$$
Add a directed edge from $\Lambda(v)$ to $\Lambda(3v)$ of capacity
$$
                  w_i=\frac1{2^i\lceil\sqrt i\rceil}
$$
if both endpoints are vertices and they differ. Parallel edges add. These are rational weights. They are within constant factors of the weights of Note 168.

**Claim.** For all sufficiently large $k$ every directed cut from $r$ to $s$ has capacity at least $c(r,s)>0$, uniformly in $k$. The same holds in reverse. Equivalently one can route this much flow between the two fixed heads in either direction, considered separately.

There is **no requirement** that colors on the two sides of the cut agree along the ordinary paths *from* the heads. We could even make every head absorbing after identifying the first one on each path. The comparison graph and the conclusion would be unchanged.

We use the argument of [Note 076 §3](076-representatives.md) with a moving threshold, proving the required estimates here from Notes 044, 106, 161 and 167. We need no formula for a limiting two-path distribution.

## 2. A bound before truncating the endpoints

Take any cut with $r$ in the source side and $s$ outside. Give its vertices colors 1 and 0 accordingly. Give nonunit heads at most $R$ color 0. Write $J_D(x)$ for the first head at most $D$ ever visited from $x$, with a separate value $\partial$ if absent. Define $f(x)$ as the color of $J_R(x)$, with $f=0$ at $\partial$. It is enough that this function exists. No decision about infinite avoidance is needed to construct the finite graph in §1.

We have $f(Tx)=f(x)$ at every $x>R$. We also have
$$
              \Lambda(x)\le D\ \Longrightarrow\ J_D(x)=\Lambda(x).
                                                               \tag{1}
$$

**Both colors have mass bounded below independently of the cut.** For $h=r$ or $s$, take a fixed $y=2^a h>64$ so large that
$$
    y-C>2^{a/16}h,\qquad C=1/(3(2^{1/16}-1)).
$$
Use the strict inverse supply of [Note 106 §§5,7](106-layer.md) with parameter $1/16$ at the unit $y$. Along each supplied path the site $x_l$ at reverse distance $l>0$ from $y$ satisfies
$$
               x_l\ge W_l(y-C)>2^{(l+a)/16}h ,
$$
where $W_l=2^l/3^{j_l}$ and $j_l$ counts the odd inverse steps. The halving segment from $y$ to $h$ also satisfies strict comparison with the eventual score at $h$, since $2^d h>2^{d/16}h$ at distance $d>0$. From $h$ onward the score cannot improve. Thus these starts have $\Lambda=h$, so they carry its color by (1). There are $\gg_h X$ of them in $(X/2,X]$ for every large $X$.

**Apply the finite-window argument.** Use the proof of Note 168 §§2–5,7 with these lower masses. Its invariance requirements hold above $R$ for large $k$. In detail, its lowest starting profile has height at least $4k$. The independent draws in the cell estimate require only fixed shifts up to $2^{b^{3/4}+1}+1$ at height $b\ge4k$, followed for at most $b/3$ steps. For the mean equation the visited heights stay above $b-b^{3/4}/2$ before the deviation stop, and the residue delay is at most half the current height. The endpoint and rotation comparisons also use at most half that height in steps, up to rounding. Each step at worst halves a site. The directed routes have sites at least $2^{2k}/30000$. All these lower limits exceed $R$ eventually. This is why only the supply argument above needs to look at particular low inputs.

It follows, with the rational weights in §1, that
$$
        \sum_{i=k}^{I_k}w_i\#
        \{v\text{ eligible in octave } i:f(v)=1,\ f(3v)=0\}
                    \ge c_0(r,s)>0.                               \tag{2}
$$
We still need to remove terms whose first head on either arm exceeds $R$. Their ordinary frequency alone would give too weak a bound after summing over this many octaves.

## 3. Large heads among pairs still apart

Write $X=2^i$, take $v$ uniform on **all** integers of $[X,2X)$, and let $D$ denote $f(v)\ne f(3v)$. We prove uniformly for $k\le i\le I_k$ and either $e=1,3$,
$$
      \Pr(D,\ \Lambda(ev)>R)
           \ll i^{-1/2}R^{-1/42}+i^{-2}.                         \tag{3}
$$
Dropping the eligibility condition is harmless in an upper bound.

**Unconditional tail.** Uniformly in $Z$ and $A\ge1$,
$$
          \#\{x\le Z:\Lambda(x)>A\}\ll Z A^{-1/42}.              \tag{4}
$$
Indeed if $\Lambda(x)=h$ at date $t$, the site $l$ steps before $h$ is strictly above $2^{l/16}h$ for $0<l\le t$ and at most $W_l h$ by the inverse affine formula. This places the path in the strict tree of Note 106. For $h\ge64$ its §7 upper bound gives $O(Z/h)$ starts. This upper bound holds also at nonunits, where the inverse tree consists only of doublings. Summing the reciprocal tail from Note 044 §2 gives (4), enlarging the constant for small $A$.

**Spend a short initial segment.** Let $\delta>0$ be the constant from [Note 161 §2 (3)](161-land-blocks.md), decreased to at most $1/10$. Choose a fixed $0<\epsilon<\delta/10$ and put $t=\lfloor\epsilon i\rfloor$, $n=\lfloor i/3\rfloor$, $S=i^{100}$. Both arms stay above $S\ge R$ for the first $t$ steps. In a fixed residue of $v$ modulo $2^t$, write $v=2^t u+a$ with $0\le a<2^t$. The two sites at date $t$ are
$$
            T^t(ev)=3^{p_e}u+T^t(ea),\qquad
             p_e=[e=3]+\#\{\text{odd departures from } ea
                                      \text{ through }t\text{ steps}\}.
$$
Here $T(0)=0$ in computing offsets. If the two exponents and offsets agree, the sites have merged for the entire residue and $D$ is impossible. By the adjusted meeting estimate of [Note 167 §1 (2)](167-scale-ladder.md) the fraction of residues still distinct in this sense is $O(i^{-1/2})$. Indeed equal sites with equal adjusted counts on a residue give the same affine formula, and the low bits are uniform.

**Control each remaining residue separately.** For one arm the sites are exactly one residue modulo $3^{p_e}$ in an interval of length
$$
                L=3^{p_e}2^{i-t},\qquad [L+c,2L+c),\qquad
                c=T^t(ea)\le 3\cdot2^{2t}.
$$
Here $p_e\le t+1\le\delta n$ for large $i$, and $c\le L$. On this interval take the event
$$
                E=\{J_S=\partial\ \text{or}\ J_S>R\},
$$
where the inequality refers only to actual heads. Its full-interval mean is $O(R^{-1/42})$ by (1) and (4) through $3L$. All starts in the interval stay above $S$ for $n$ steps, so the event is determined by the site after $n$ steps. The progression estimate of Note 161 applies directly. The mean in the specified residue is at most
$$
        O(R^{-1/42}) + O(n^{-2}+3^{p_e}2^n/L)
                       \ll R^{-1/42}+i^{-2}.
$$
The last quotient is $2^{n+t-i}$. There is no factor for the number of possible heads because we test one event after the delay.

If $R<\Lambda(ev)\le S$, (1) puts the site at date $t$ in $E$ since there was no earlier visit through $t$. Multiply the last estimate by the $O(i^{-1/2})$ fraction of residues still distinct. The omitted possibility $\Lambda(ev)>S$ has unconditional probability $O(S^{-1/42})=O(i^{-2})$ by injectivity of $v\mapsto ev$ and (4). This proves (3).

## 4. The cost of deleting all large endpoints

By (3) the total lost from (2) is at most
$$
 C\sum_{i=k}^{I_k}\left(\frac{R^{-1/42}}i+\frac1{i^{5/2}}\right)
        \ll kR^{-1/42}+k^{-3/2}=O(k^{-1/42}).
$$
This tends to zero. In fact any fixed power strictly above 42 in the choice of $R$ works, enlarging the power in $S$ if necessary.

On retained terms both heads are units. The first arm starts at a unit and remains one. The second starts at the odd multiple $3v>R$, then becomes a unit on the first step. By (1) the two labels in (2) are exactly the chosen vertex colors. Every remaining term contributes to the outward capacity of this cut. For large $k$ the capacity is at least $c_0(r,s)/2$. Exchange $r$ and $s$ for the other direction. The flow assertion follows as in Note 168 §8.

## 5. What has to happen after the heads

There is a direct way to add back the missing information. On the graph in §1 identify heads connected by ordinary shortcut paths inside $[1,R]$, allowing ordinary edges in either direction. Let $C_k$ be the total capacity leaving the resulting class of 1. If any orbit misses 1, then
$$
                         \liminf_{k\to\infty} C_k>0 .             \tag{5}
$$
Indeed take a failed start, remove all factors of two, take one odd shortcut and apply $\Lambda$. This gives a fixed unit head $s$ also missing 1. No ordinary connection can put $s$ in the class of 1, because adjacent vertices along each ordinary edge have the same eventual outcome. Apply the cut bound with $r=1$.

Consequently proving $\liminf C_k=0$ would suffice for Collatz. This argument gives **no converse for this particular sequence of caps**. Even if every head eventually reaches 1, its route could leave the finite graph. And the main theorem already holds for every assignment of colors to the heads, so it supplies no reason to prefer the actual outcome labels.

## 6. Small graph with known outcomes

Run **node collatz/checks/head-network.js**. This uses the separate test parameters $R=2^{20}$ and $20\le i\le23$. It follows all tested starts to 1 or to a cached suffix already known to reach 1. On the way back it compares each site's score with the best later score, using bit lengths and integer sixteenth powers. The first minimizer can be computed without first proving arrival at 1. The script also uses that direct method on 738 sampled arm evaluations including both arms of every retained nonloop, and separately on the three vertices.

| $i$ | Eligible $v$ | Removed by head cutoff | Loops | Other retained edges |
|---:|---:|---:|---:|---:|
| 20 | 174,763 | 2 | 174,758 | 3 |
| 21 | 349,525 | 5 | 349,514 | 6 |
| 22 | 699,051 | 19 | 699,022 | 10 |
| 23 | 1,398,101 | 41 | 1,398,032 | 28 |

The three unit heads are 1, 704623 and 837799. Here are the capacities in common units of $1/41943040$, after removing loops. Each row is the source.

| From / to | 1 | 704623 | 837799 |
|---:|---:|---:|---:|
| 1 | 0 | 40 | 23 |
| 704623 | 29 | 0 | 0 |
| 837799 | 4 | 0 | 0 |

Between 704623 and 837799 there is no direct edge. Through 1 we can send 23 units in one direction and 4 in reverse. The script checks all six ordered pairs against both possible separating cuts for each. In this example every head reaches 1, so the three vertices would merge if the full future were used. These small counts test the definitions and the distinction between the two graphs. They give no numerical threshold for the theorem.
