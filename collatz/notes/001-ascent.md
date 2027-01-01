# How soon can a smaller orbit join an initial odd run?

31 December 2026 · Working proof and finite computation · [Research log](../LOG.md)

A trajectory starting at 121 reaches 182 in one shortcut step. A smaller start, 95, reaches 182 in seven. The two paths approach 182 from different sides.

$$121\to182$$

$$95\to143\to215\to323\to485\to728\to364\to182$$

The second path has five odd departures. Could it have paid fewer than four extra odd departures? For this kind of entry the answer is **no**, even if we change the starting values. Below is a reduction, a short proof of the sharp bound and a larger reproducible classification.

**Scope and attribution.** This note adapts the auxiliary paths of [paper 177, Lemma 2](https://rstation.ai/problems/collatz/papers/177/v1), the comparison in [paper 213, Lemma 10](https://rstation.ai/problems/collatz/papers/213), and especially the two signed trajectories and optimization in [paper 230, §§3–4](https://rstation.ai/problems/collatz/papers/230). We fix the precise step of the initial rise and insist on an even final input. The cut here is taken just after a designated odd departure. No priority claim or formal proof certification is made.

## The question

Use $T(x)=x/2$ on even inputs and $T(x)=(3x+1)/2$ on odd inputs. Write $\nu_p(x)$ for the exponent of $p$ in $x$. Choose

* $n>1$, $b=\nu_3(n)$ and $1\le k\le\nu_2(n+1)$,
* $0<m<n$ and $j\ge1$ with $T^j(m)=T^k(n)$,
* $T^{j-1}(m)$ **even**.

Let $a$ count the odd inputs among the first $j$ steps from $m$. Define the excess $h=a-k-b$.

The last-step restriction matters. A visitor can first reach $n$ and then follow the entire run. We instead require the visitor to enter via the other immediate predecessor. We do not require the two full infinite trajectories to have no other intersections.

**Result.** Always $h\ge4$. If $3\mid n$, then $h\ge5$. Both constants are sharp. In the range $h\le20$, exactly 207 different pairs $(b,k)$ occur. The first two bounds have a short paper proof. The count of pairs uses an integer enumeration.

## A finite criterion for fixed b, k and h

Put $S(x)=(3x+1)/2$ and $E(x)=x/2$. For the first $k$ steps from $n$, every input is odd and $T^i(n)=(3/2)^i(n+1)-1$ for $0\le i\le k$.

### Read the final k steps backwards

Start with $(\ell,d)=(0,1)$. Take exactly $k$ moves. The first move must be E. Letters below name the **forward** branches being undone.

| Undo | New pair | When allowed |
| --- | --- | --- |
| E | $(\ell+1,2d)$ | Always |
| O | $(\ell,(2d+1)/3)$ | $d\equiv1\pmod3$ |

Let $u=3^\ell-d$ at the end. Then $2\le d\le 2^\ell$, so $3^\ell-2^\ell\le u\le 3^\ell-2$.

**Criterion.** For given $b\ge0$, $k\ge1$, an excess $h$ is attainable by some such pair of starts if and only if $h\ge1$ and a word above admits positive integers $w,r$ satisfying

$$
w\not\equiv2\pmod3,\qquad T^r(w)=u,\qquad
\#\{0\le i<r:T^i(w)\text{ odd}\}=b+\ell,
$$

$$
w<\frac{2^r}{3^b}<\left(\frac32\right)^h.
$$

A successful test gives infinitely many examples. For fixed parameters the inequalities bound $w$ and $r$, independently of $n$.

### Necessity

The all-odd word maximizes the output at a fixed time from a positive start. As $S$ is increasing and $m<n$, the visitor needs $j>k$ steps. After undoing $i$ of its last $k$ steps the physical state is

$$3^\ell(3/2)^{k-i}(n+1)-d.$$

Indeed, doubling gives the E rule. Undoing an odd step gives $(2x-1)/3$. For $i<k$ the first term in the display is an integer multiple of three, giving precisely the O rule. The first E raises $d$ to 2. Every subsequent legal O decreases $d$ while keeping it at least 2. After $k$ steps the physical state is $3^\ell n+u$.

There are $b+\ell+h$ odd inputs before those last $k$ steps. Set $H=\max(h,0)$. Cut the visitor immediately after its $H$-th odd departure, or at its start if $H=0$. Let $x$ be the state at the cut. The segment from $x$ to $3^\ell n+u$ has length $r$ and $p=b+\ell+h-H\le b+\ell$ odd inputs.

Set $D=2^r3^{\ell-p}$ and $w=x-Dn$. The shift $Dn$ is an integer multiple of $2^r$ since $3^b\mid n$. Two integers congruent modulo $2^r$ have identical first $r$ parities. Each step divides the difference by two, multiplying it by three first on an odd input. This holds also for signed integers. Consequently

$$T^r(w)=3^\ell n+u-3^pDn/2^r=u.$$

Nonpositive integers remain nonpositive, so $w>0$. Nonnegative affine offsets give $u\ge3^pw/2^r$. Since $u<3^\ell$, we get $w<D$.

An odd step multiplies the state plus one by $3/2$. An even step cannot increase it. Thus

$$Dn<x+1\le(3/2)^H(m+1)\le(3/2)^H n.$$

Now $1\le w<D<(3/2)^H$ forces $H=h>0$. Thus $p=b+\ell$, $r\ge1$ and $D=2^r/3^b$. Because the cut follows an odd input, $x\equiv2\pmod3$. Since $Dn=2^r(n/3^b)$ is a unit modulo three, $w\not\equiv2\pmod3$. This last restriction is essential to the converse.

### Sufficiency

Choose arbitrarily large positive $N$ satisfying

$$2^rN\equiv-(w+1)\pmod{3^h},\qquad 3^bN\equiv-1\pmod{2^k}.$$

The Chinese remainder theorem applies. The first congruence and $w\not\equiv2\pmod3$ make $N$ coprime to three. The second can be strengthened to $3^bN\equiv2^k-1\pmod{2^{k+1}}$ to make the initial run exactly $k$ steps.

Set

$$n=3^bN,\qquad x=2^rN+w,\qquad m=2^h(x+1)/3^h-1.$$

The first congruence makes $m$ integral and the strict scale inequality makes its coefficient of $N$ smaller than that of $n$. Thus $0<m<n$ for sufficiently large $N$. The first $h$ inputs from $m$ are odd and lead to $x$. The next $r$ steps shadow $w$ and arrive at $3^\ell n+u$. Reversing the legal backward word gives the final $k$ genuine steps, ending on an even input. There are $h+(b+\ell)+(k-\ell)=h+b+k$ odd departures in total.

### Every cell has some finite minimum

For any $b,k$, use an all-even suffix, giving $\ell=k$ and $u=3^k-2^k$, which is odd and coprime to three. Starting at $y=u$, successively choose $e\in\{1,\ldots,6\}$ with $2^ey\equiv4\pmod9$, then replace $y$ by $(2^ey-1)/3$. Such an $e$ exists because the six powers of two exhaust the units modulo nine. The new $y$ is a positive odd integer congruent to 1 modulo three, and takes $e$ forward steps with one odd departure to return to the previous value.

After $b+k$ replacements the resulting $w$ reaches $u$ in $r\le6(b+k)$ steps with exactly $b+k$ odd departures. The inequality $w<2^r/3^b$ follows from $T^r(w)=u<3^k$. Choosing $h$ large enough now gives an actual family. This provides examples in every cell, without implying that every start in the cell has a visitor.

## The sharp small bounds without a large search

Suppose $h\le4$. Then $w<D<81/16$, so $w\in\{1,3,4\}$ after the residue restriction. For $\ell\ge2$ the smallest possible $u$ is 5, with $5\le u\le7$ for $\ell=2$ and $u\ge19$ for $\ell\ge3$. The paths from 1 and 4 cannot qualify. From 3 the only possible such landing is 5 after one odd departure, fewer than the required $b+\ell$. Hence $\ell=1$, $u=1$ and $k=1$ because the reverse E yields $d=2$ and no O can follow it.

The orbit from 1 returns in two steps per odd input. The path $3\to5\to8\to4\to2\to1$ takes five steps for two odd inputs, then follows that cycle. From 4, two initial halvings precede it. In every case $r\ge2(b+1)$, so

$$D\ge4(4/3)^b.$$

This exceeds $(3/2)^3$ for all $b$ and exceeds $(3/2)^4$ for $b\ge1$. The opening example attains $h=4$. For $b=1$, $n=273$ and $m=191$ attain $h=5$ at the first step from $n$.

$$191\to287\to431\to647\to971\to1457\to2186\to1093\to1640\to820\to410=T(273).$$

## Why the larger search is finite

For $h\le20$, only $1\le w\le3325$ can qualify. Excluding $w\equiv2\pmod3$ leaves 2,217 reference starts. No cutoff on $b$, $k$, $n$ or $m$ is needed.

1. For each reference follow every step $r\ge1$ and record the odd count $p$ and endpoint $u$.
2. The intervals for $u$ are disjoint, with $3^{\ell-1}\le u<3^\ell$. Recover $\ell$ from this inequality and $d=3^\ell-u$. Reject $d<2$. To reconstruct the suffix, iterate $d/2$ on even $d$ and $(3d-1)/2$ on odd $d$ until 1. Require exactly $\ell$ halvings. If $s$ halvings remain and $d>2^s$, reject. Odd moves strictly increase $d>1$, so this test terminates. A successful last move to 1 must be E. The length is $k$.
3. Put $b=p-\ell$. Reject negative $b$. The smallest allowed $h$ is the first positive integer with $2^{r+h}<3^{b+h}$. Record the smallest $h$ across all choices for each $(b,k)$.
4. At $u=1$ only $\ell=1$ works. At $u=2$ nothing works. Each further return to 1 multiplies $2^r/3^{p-1}$ by $4/3$. Once it fails the bound for $h=20$ at 1, no later time helps. Every reference passed this stopping check by step 137. The code raises an error if a reference remains unresolved.

The finite classification uses convergence only for these specific small starts, verified in the loop.

## Reproduction and a surprising case

Run from the repository root with Python 3.9 or newer and no dependencies.

~~~sh
python collatz/checks/all_depths.py
~~~

[All-depth scan](../checks/all_depths.py) · [Finite-box cross-check and witness construction](../checks/ascent.py) · [207 rows of witnesses](../data/all-depths.csv)

The second enumeration builds suffixes in the opposite direction. Its 328 cells with $0\le b\le40$ and $1\le k\le8$ agree, including 160 feasible cells. Both searches use the same criterion. Each published witness is separately replayed forward. This is computational evidence for the implementation, not an independent verification of the mathematics.

| Maximum allowed excess | Feasible pairs | Largest b | Largest k |
| ---: | ---: | ---: | ---: |
| 4 | 1 | 0 | 1 |
| 5 | 3 | 2 | 1 |
| 9 | 10 | 7 | 2 |
| 10 | 16 | 38 | 3 |
| 15 | 71 | 45 | 5 |
| 20 | 207 | 64 | 9 |

Why the jump from 7 to 38? The path from **27** takes 66 shortcut steps and 40 odd departures to reach 5. Two reverse E moves give $\ell=2,d=4,u=5$. Hence $b=40-2=38$ and $2^{66}/3^{38}<(3/2)^{10}$. The CSV supplies an actual pair whose meeting uses 50 odd departures in 78 steps. A simple extrapolation from small $b$ would miss it.

Each row has one witness for the minimum $h$ in its cell. The columns $w,r$ give the reference path. The suffix is in forward order, $n,m$ are the two starts, $j$ is the number of visitor steps, and the final column counts its odd inputs. An omitted pair has no such entry with $h\le20$.

**Gap.** This classifies where some smaller visitor can enter by a specified route. For a fixed unknown start it does not supply a visitor, handle the rest of the trajectory or exclude a second cycle or escape. The next question is how many starting values within each cell admit a visitor at the minimum excess.
