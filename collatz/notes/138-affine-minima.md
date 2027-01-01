# A seven-fifteenths bound at the 71-bit verification limit

1 January 2027 · Computer-assisted argument · [Checker](../checks/affine-minima.js) · [Log](../LOG.md)

The search left unfinished in [the log for Note 136](../LOG.md) can be replaced by a shorter calculation. One number carried along the path, the additive part of its affine formula, controls every prefix. This removes the need to store earlier minima or to bound the run lengths in advance.

**External input.** Assume all positive integers through $F=2^{71}$ reach 1, using [Bařina, 2025, §6](https://doi.org/10.1007/s11227-025-07337-0) below $F$ and direct halving at $F$. We have not repeated that verification. The finite implication from the two elementary restrictions in §1 is independent of its source.

Take a hypothetical extra cycle. Let $h$ count shortcut steps, $k$ odd departures and $m$ local minima in a least period. The original length is $h+k$. We get
$$
                    0<F(h\ln2-k\ln3)<\frac7{15}m.                   \tag{1}
$$
This replaces $1/2$ in [Note 135](135-minima.md). It raises the unrounded minimum-count bound at fixed positive log gap by a factor of $15/14$. The same coefficient occurs in [Hercher, Corollary 19](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf) at the specific smaller floor $695\cdot2^{60}$. A new computation is needed for the different floor. The [2026 correction](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/corrigendum.pdf) concerns his Theorem 21, which is not used here. We make no priority claim.

| Ordinary length strictly below | Earlier minimum count | Revised minimum count |
|---:|---:|---:|
| 29,912,458,879,543 | 311,339,846 | 333,578,406 |
| 2,364,675,509,923,947 | 6,298,594 | 6,748,493 |
| 12,365,695,336,011,467 | 2,083,072 | 2,231,863 |
| 14,865,950,292,533,347 | 1,029,192 | 1,102,705 |
| 208,258,883,542,064,791 | 230,671 | 247,148 |
| 1,027,678,594,896,051,548 | 8,469 | 9,074 |
| 11,994,955,633,044,199,489 | 717 | 768 |

The calculation gives necessary conditions on cycles. Even very many turns could occur in a sufficiently long cycle, and it remains possible that some path never repeats.

## 1. Which paths are being counted?

Use $T(x)=x/2$ at even $x$, $(3x+1)/2$ at odd $x$. Start at an odd local minimum $x$. One complete run here consists of $d\ge1$ successive odd steps followed by $b\ge1$ successive even steps to the next odd minimum $y$. Set
$$
          g=3^d/2^{d+b},\qquad y=gx+g-2^{-b},\qquad
          W=\frac F x\big(1-(2/3)^d\big).
$$
Every minimum exceeds $F$. Use the following two constraints on the whole basin, as justified in [Note 135 §1](135-minima.md).

* If $b\ge2$, then $x>2F+1$. The start $(x-1)/2$ joins the orbit at a quarter of the peak.
* If $b$ is even, then $y>3F/2$. The odd predecessor $(2y-1)/3$ is integral and exceeds $F$.

Define the exact log contribution and threshold by
$$
            L_i=F\ln\frac{x_{i+1}}{g_i x_i}
                =F\ln(1+W_i/F),\qquad
            \theta=\frac7{15}-\frac1F .
$$
Then $0<L_i<W_i<1$ and $W_i-L_i\le1/(2F)$. The tiny extra margin lets the search bound both means. A cycle with mean $L_i\ge\theta$ can be rotated to make every prefix of its infinite repetition have $\sum_{i<j} L_i\ge j\theta$. Start after a lowest partial sum of $L_i-\theta$ in one period. This handles equality as well.

## 2. Two bounds using one additive term

After $j$ complete runs, write the affine formula as
$$
                    x_j=G_j x_0+R_j,\quad G_0=1,\quad R_0=0 .
$$
The additive term updates by $R\mapsto (3R+1)/2$ on an odd step and $R\mapsto R/2$ on an even step. At a nonempty prefix the necessary condition becomes
$$
         j\theta\le F\ln\frac{x_j}{x_j-R_j}
                  <\frac{F R_j}{x_j-R_j}.
$$
Consequently, with $H_j=1+F/(j\theta)$, we have
$$
       x_j < H_j R_j\quad(j\ge1),\qquad
       x_j < H_{j+1}(R_j+1)\quad(j\ge0).                            \tag{2}
$$
The second bound needs one further complete run. For any such run,
$$
   gx_j<x_{j+1}<H_{j+1}R_{j+1}
            =H_{j+1}\big(g(R_j+1)-2^{-b}\big).
$$
This proves the bound without knowing either run length. In particular $F<x_0<H_1$.

Both bounds become weaker when $R_j$ or $H_j$ increases. The code rounds $H_j$ up to an integer and tracks an upper bound on $R$ in units of $2^{-55}$. At each step it rounds that upper bound **up** to the next grid point if needed. When converting a resulting inclusive upper limit on $x$ to an integer, rounding down is safe. These operations may keep additional cases. They cannot remove an eligible case.

## 3. How the checker covers all integers in a progression

At a run boundary, the possible current values are represented by $z+2Pt\le X$ for integers $t\ge0$, with $z,P$ positive odd. Here $P$ is three to the cumulative odd count. Start with $z=F+1$, $P=1$, $X=\lceil H_1\rceil$. At each boundary intersect $X$ with the second bound in (2) before exploring the next run.

1. The first odd step maps the progression onto a progression of odd stride $3P$ starting at $(3z+1)/2$. For any progression of odd stride $p$, the odd and even subsequences each have stride $2p$, with first terms given by the current first term or that term plus $p$. The code handles both choices. Another odd step from the odd subsequence triples the odd stride again. The even subsequence begins a descent.
2. Each halving of an even subsequence restores the odd stride $p$. After $b$ halvings, the odd slice supplies precisely the candidate next minima before imposing the bounds. Its first eligible term is raised by a multiple of $2p$ to respect the lower cuts. Its upper limit is intersected with the first bound in (2). Each nonempty result is sent to the next boundary. A further halving uses the even slice.
3. The upper range endpoints follow the increasing affine maps with downward integer rounding. The lower endpoint marked **low** starts from $2F+1$ and follows the same maps. It is a lower bound for paths with initial minimum above $2F+1$, so we use it only at $b\ge2$ or when deciding whether another halving is possible. Using the weaker inclusive lower bound is safe. At even $b$ the extra cut $y>3F/2$ also applies.
4. Each starting interval is finite. An integer beginning a run has $d$ equal to the number of factors of two in $x+1$, so the odd loop terminates. The descent terminates by halving. If either the height upper bound or the first bound in (2) has dropped to $F$ during a descent, it stays at most $F$ on further halvings. The depth guard **throws** if the search reaches 64 complete runs. No depth is accepted or pruned by assuming the guard will hold.

The state carries the additive correction for the prescribed word, so distinct histories must be processed separately even if their current progressions overlap.

## 4. Results and a finite-segment consequence

Run **node collatz/checks/affine-minima.js**. The program first reproduces the $1/2$ threshold from Note 135 with the new bounds, visiting 1,237,216 nodes. At $\theta=7/15-1/F$ it visits 37,038,720 nodes including the root and cases that fail the second cap on entry. The counts by number of completed runs are

~~~text
1 865 28407 113522 552559 1669579 3835250 6628730 8390845
7827319 5169857 2252361 480990 79925 7989 495 24 2
~~~

Neither node at depth 17 expanded. A separate implementation splitting by the integer factors of $x+1$ and using additional predecessor cuts through 12 odd steps exhausted its search at $7/15$ in 21,518,405 visits. The linked checker suffices on its own and omits those additional cuts. A review checked the rotation and both inequalities. This is a computer-assisted argument without formal verification.

Thus **within every 18 consecutive complete runs** satisfying the stated restrictions, some nonempty prefix has mean $L_i<\theta$. Otherwise, at every depth through 17 the required next run would exist, contradicting exhaustion. This proves (1) by rotation and summing the logarithms around the period. It also gives mean $W_i<7/15$ on a cycle. In particular the sum of the reciprocals of the odd cycle sites is below $7m/(5F)$ since the odd sites in one rise are at least $x(3/2)^i$ for $0\le i<d$.

The prefix conclusion holds even without closure. For any such segment of $s$ complete runs,
$$
                 \sum_{i<s} W_i <\frac7{15}s+\frac{11}{4}.           \tag{3}
$$
Repeatedly remove a prefix with mean below $7/15$ while at least 18 runs remain. On the last at most 17 runs, group terms by [Note 137 §2](137-local-barrier.md). Each complete group has mean at most $97/162$. Stop when at most two terms remain. One costs less than 1, and two cost less than $5/3$ by the two-term estimate for $b=1$ or by the $1/2$ bound on the first for $b\ge2$. The excess is at most $15(97/162)+5/3-17(7/15)<11/4$.

## 5. Reproducing the length cutoffs

The [52 revised rows](../data/affine-minima.csv) use the same adjacent fractions as [Note 135 §6](135-minima.md). For $ad-bc=1$, $a\ln2-b\ln3>0>c\ln2-d\ln3$, either $h+k<a+b+c+d$ or $k<b+d$ implies
$$
        m>\frac{15F}{7}(h\ln2-k\ln3)
                       \ge \frac{15F}{7}(a\ln2-b\ln3).
$$
The code certifies each integer floor using two-sided logarithm bounds. An independent arithmetic check used $\ln2=\ln(4/3)+\ln(3/2)$ and $\ln3=\ln(4/3)+2\ln(3/2)$ with 90 decimal digits of fixed-point precision. All 52 rounded conclusions agreed.

These results use a fixed value of $F$. They do not give a uniform coefficient for arbitrary growing verification ranges. For periods beyond the table, the positive gap in (1) can be small enough to permit very few minima by this argument alone.
