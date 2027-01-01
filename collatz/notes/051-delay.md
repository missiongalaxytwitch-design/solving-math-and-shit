# First descent after a prescribed run of odd steps

1 January 2027 · Working proof using the Subspace Theorem · [Finite experiments](../checks/delay.js) · [Earlier question](048-windows.md) · [Log](../LOG.md)

Consider starts
$$y=2^h u-1,\qquad u\ \text{odd}.$$
The first $h$ shortcut steps are odd, with $T^h y=3^h u-1$. What happens next? If we let $u$ vary over an interval of exponentially many choices in $h$, the subsequent odd counts stay close to half the elapsed time up to the predicted time of descent to small numbers, apart from an exponentially small fraction of choices.

Two consequences are first-descent times and a way to prescribe a growing number of ternary digits in the finite test of [Note 048](048-windows.md). Neither consequence requires the inverse-path manuscript inputs of Notes 049–050.

## 1. Statements

Use the shortcut $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd inputs, continuing after visits to 1. Write
$$\theta=\log_2 3,\qquad d=1-\theta/2.$$
For fixed $\delta>0$ let $u$ range over odd integers in $[2^{\delta h},2^{\delta h+1})$. One may instead use any interval with both endpoints and length comparable to $2^{\delta h}$, with fixed comparison constants. Write $J_t$ for the number of odd inputs in $t$ shortcuts from $z=3^h u-1$.

**Parity estimate.** For every fixed $\epsilon>0$, except for a fraction $O(2^{-\sigma h})$ with some $\sigma>0$ depending on the parameters,
$$
\max_{0\le t\le(\theta+\delta)h/d}|J_t-t/2|\le\epsilon h. \tag{1}
$$
All time bounds on integers may be rounded down. No explicit onset is provided.

**First drops.** For $b\in\{1,15/16\}$ define
$$
\tau_b(y)=\inf\{n\ge1:2^{(1-b)n}T^n y<y\},
$$
taking infinity if necessary. With the same meaning of exponentially few exceptions for each fixed tolerance,
$$
\frac{\tau_b(y)}h\ \longrightarrow\ \frac{\theta}{2b-\theta}. \tag{2}
$$

| Event | Limiting time divided by $h$ |
|---|---:|
| First shortcut value below $y$ | 3.81884… |
| First ordinary Collatz value below $y$ | 6.22826… |
| First tilted value below $y$, using shortcuts | 5.46468… |

Here the ordinary map has the unhalved odd step $3x+1$. These constants multiply $h$, whereas the bit length of $y$ is $(1+\delta)h+O(1)$. Taking $\delta$ small is permitted before the limit. The statement is silent about a single fixed $u$ as $h$ grows.

## 2. A separation estimate

The input is the finite-place Subspace Theorem in the integer-vector form stated by [Corvaja and Zannier, p. 741](https://www.numdam.org/article/JTNB_2005__17_3_737_0.pdf#page=5). For each of finitely many rational places including infinity, choose two independent rational linear forms on pairs. For fixed $\nu>0$, the nonzero integer pairs for which the product of all these local absolute values is at most the maximum norm to the power $-\nu$ lie on finitely many proper rational subspaces. No primitivity assumption is needed.

For now fix $0<F<(\theta+\delta)/d$. Choose $0<r<\delta$ such that $\theta+r>dF$. Split the $u$ into progressions
$$u=u_0+3^\ell v,\qquad \ell=\lfloor rh/\theta\rfloor,$$
taking $0\le u_0<3^\ell$. Within each progression $v$ runs over one parity in an interval of length comparable to $2^{(\delta-r)h}$. Fix
$$0<\lambda<\min(1,\delta-r),\qquad m=\lfloor\lambda h\rfloor.$$
We will estimate the next $m$ letters without assuming independence of successive parts of a trajectory.

Fix $0<\gamma<\lambda$ and a sufficiently small $\eta>0$ with $6\eta<\gamma$ and $(\theta+6)\eta<\theta+r-dF$. At any $0\le t\le Fh$, keep inputs satisfying
$$|J_i-i/2|\le\eta h\quad(0\le i\le t). \tag{3}$$
For these inputs the affine formula gives
$$2^t T^t z=3^{h+J_t}u+B_u,\quad |B_u|\le2^{t+4\eta h} \tag{4}$$
for all sufficiently large $h$. Indeed a suffix of length $s$ has at most $s/2+2\eta h$ odd steps, hence slope at most $2^{-ds+2\theta\eta h}$. The error divided by $2^t$ comes from the initial $-1$ times the full slope and the additions of $1/2$ times the slopes of the remaining suffixes. Summing a geometric series proves (4) since $2\theta<4$.

**Claim.** In a given progression, fix $J_t=j$ and the next parity word of length $m$. Any two distinct retained values of $v$ differ by at least $2^{m-\gamma h}$ once $h$ is sufficiently large.

Suppose the separation fails. Put
$$
X=3^{h+j+\ell}(v-v'),\qquad Y=B_u-B_{u'}.
$$
The next $m$ parities determine $T^t z\bmod 2^m$ by the parity bijection of [Note 044, §2](044-heads.md). Thus $2^{t+m}\mid X+Y$. If $Y=0$ then $2^{t+m}\mid v-v'$, impossible. Otherwise use the forms $X,Y$ at infinity and at 3, and $X+Y,Y$ at 2. Their product is at most
$$
|v-v'|\cdot |Y|\cdot 2^{-t-m}
\le 2^{1+(4\eta-\gamma)h}.
$$
Here the absolute value at 3 cancels the factor $3^{h+j+\ell}$. The maximum norm of the pair is at most $2^{O(h)}$. Thus a fixed positive $\nu$ works in the Subspace Theorem for all sufficiently large $h$. Meanwhile
$$
|X/Y|\ge 2^{(\theta+r-dF-(\theta+4)\eta)h-O(1)}\longrightarrow\infty
$$
by $j\ge t/2-\eta h$. Finitely many lines cannot contain such pairs with $Y\ne0$. The contradiction is uniform in the time, the progression and the word because the forms and $\nu$ are fixed.

## 3. From separation to a typical path

Prove by induction on a bounded number of blocks that the discrepancy estimate holds up to each block boundary, with an exponentially small exceptional fraction **for each positive tolerance**. At time zero it is automatic. Suppose the current boundary is $t<Fh$. For target tolerance $\epsilon$ on the extended prefix, first choose $\gamma$ sufficiently small in terms of $\epsilon,\lambda$ and then $\eta<\epsilon/2$ satisfying §2. Apply the inductive hypothesis with this smaller tolerance $\eta$ through $t$.

In each progression, separation bounds the proportion of retained inputs out of the original progression with one specified next word by
$$
O((t+1)2^{-m+\gamma h}).
$$
Indeed for each of at most $t+1$ odd counts, divide the length of the $v$-interval by the required separation and add one. The added one is absorbed since $\delta-r>\lambda$.

Among all $2^m$ binary words the number having any prefix with absolute discrepancy above $\epsilon h/2$ is at most
$$
2^m\,2m\exp(-\epsilon^2 h^2/(2m)).
$$
For example, give each letter value $\pm1/2$ with equal weight. Its exponential moment is $\cosh(s/2)\le e^{s^2/8}$. Apply the exponential Markov inequality to each prefix and both signs and optimize $s$. Only this count of binary strings uses fair letters.

Multiplying the last two bounds gives an exponentially small proportion if $\gamma\ln2<\epsilon^2/(2\lambda)$. Summing over progressions with their original weights preserves the bound. The retained inputs outside this exceptional set satisfy the new tolerance throughout the next block, proving the induction. The number of blocks is bounded independently of $h$, including a possible last block extending past $Fh$. Tolerances can be chosen backwards through that finite number.

This proves (1) through $Fh$. For the stated endpoint choose $F$ slightly below $(\theta+\delta)/d$, apply the result with tolerance $\epsilon/2$ and use that discrepancy changes by at most $1/2$ per remaining step.

## 4. The two descent times

For $0\le t\le5h$, (1) and (4) give, outside exponentially few exceptions,
$$
\log_2 T^{h+t}y=(h+J_t)\theta+\log_2 u-t+o(1).
$$
Indeed $5d<\theta$ leaves an exponential margin over the additive term for any sufficiently small fixed tolerance. The identity $T^hy=3^hu-1$ accounts for the chosen initial run.

For either $b$ the log ratio in the first-drop test at that date is consequently
$$
(\theta-b)h-(b-\theta/2)t+\theta(J_t-t/2)+o(1).
$$
The first $h$ steps increase. Afterwards the displayed line without its error terms crosses zero strictly before $5h$ additional steps. Taking the discrepancy tolerance sufficiently small for any desired time tolerance gives positivity everywhere before the lower time bound and negativity at the upper time bound, proving (2). The number of ordinary steps through the shortcut drop is the shortcut count plus $h+J_t$. No intermediate unhalved odd step can cause an earlier drop. This gives the ordinary coefficient $1/2+(3/2)\theta/(2-\theta)$.

## 5. Prescribing more digits as the endpoints grow

Here is an application to [Note 047](047-strips.md). Fix
$$
0<c<\frac{\theta}{15/8-\theta},\qquad
\frac{c(15/8-\theta)}{\theta}<p<1 .
$$
There is a constant $\gamma_0>0$ such that for every sufficiently large $X$, for every $1\le k\le\gamma_0\log_2 X$ and **every** class in $U_k$, there are
$$
\gg_{c,p} X^{1-p}/3^{11k+1}
$$
distinct endpoints $y\in[X,2X)$ realizing the class with $k$ prescribed moves and a further window of $\lfloor c\log_2 y\rfloor$ shortcuts. The statement works for each compatible list from the symbolic test. The count grows as a positive power of $X$.

To prove it, set $h=\lfloor p\log_2 X\rfloor$ and use the odd $u$ for which $X\le2^hu-1<2X$. This is a family as in §1 with $\delta=(1-p)/p$. By (2) for $b=15/16$ and the strict choice of $p$, all but a fraction $O(2^{-\sigma h})$ survive the required window for some $\sigma>0$. Each ternary class modulo $M=3^{11k+1}$ gets a proportion comparable to $1/M$ **before** discarding exceptions, since the step between consecutive allowed endpoints is $2^{h+1}$, a unit modulo $M$. These endpoints already satisfy the binary condition $3\bmod4$. Choose
$$
11\theta\gamma_0<\min(1-p,\sigma p),\qquad 176\gamma_0<1.
$$
Even charging every exception to the same class leaves the claimed lower bound.

For uniformity in the list length, invert the compatible words as in Note 047. Their total length is less than $11k$. Every earlier value is at least $X/2^{11k}$ since a forward shortcut multiplies by at most two. Each proper nonempty suffix of a single move has tilted slope $G<1$ and length $l\le11k$. By taking sixteenth powers,
$$
1-G\ge(1-G^{16})/16\ge2^{-15l}/16.
$$
Multiplying by its terminal value gives at least $X2^{-176k}/16$, eventually larger than the affine bound 12 of [Note 046](046-falls.md). Thus the intermediate comparisons all hold by Note 046, §1. The whole moves and the ordinary boundary comparisons hold by their strict slope conditions. The observed future from $y$ supplies every remaining comparison. This establishes the claim simultaneously for the stated range of $k$.

## 6. Reproducible finite examples and scope

Run **node collatz/checks/delay.js**. These examples use the same 512 odd values $1025\le u<2048$ for each run length. They illustrate exact individual times. The proof of (1) requires a growing range of $u$, so no extrapolation from this fixed set is justified.

The time columns give the upper median, the 257th observation after sorting, treating a timeout as infinity. The cutoff is $11h$ shortcuts from the original start. All times count the initial run.

| $h$ | First shortcut drop | Ordinary step count | Tilted drop | No tilted drop by cutoff |
|---:|---:|---:|---:|---:|
| 32 | 116 | 189 | 159 | 11 |
| 64 | 240 | 391 | 340 | 4 |
| 128 | 482 | 786 | 684 | 0 |
| 256 | 969 | 1580 | 1377 | 0 |
| 512 | 1948 | 3177 | 2792 | 0 |

The script tests the drops by integer comparisons including sixteenth powers and brackets the two shortcut coefficients by powers of two and three. Those calculations give no effective bound for the Subspace Theorem step.

**Related work.** A close precedent is [Skryl's stride argument, §§1–3](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzStrideBound.md). It also considers starts $2^h u-1$, counts subsequent parity words on a progression of stride $3^h$, and uses finite-place separation to obtain a lower bound on odd counts. See also [the prescribed-residue result](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzUniformResidue.md) and [Plasma's large excursions](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p03_long_parity_words/excursions.tex#L19-L65). Here we give the two-sided counting argument directly for the first-drop and tilted-window applications. No priority claim is intended.

**Gap.** The upper time in §5 still falls below the $16\log_2 y$ sufficient to certify the entire future from size $y$. Also an exponentially small exceptional fraction can contain every member of a very sparse proposed counterexample family. There is no conclusion here about that family.
