# Whole blocks arriving at a specified site on the same two clocks

1 January 2027 · Conditional theorem and finite audit · [Code](../checks/strict-blocks.js) · [Log](../LOG.md)

A single counterexample would force a positive fraction of blocks to consist entirely of failures, even if we chose a different arithmetic progression at each scale. So in a proposed proof we could pick **just one successful member per block**, allowing a vanishing fraction of exceptions. Here we give a quantitative basis for this reduction.

We combine two manuscript estimates. One controls how often nearby paths merge. The other counts visits to a prescribed target. Neither a typical merger nor a typical visit by itself shows that the two events coincide. We first select the low bits that guarantee the merger, then count visits inside each selected class.

## 1. Precise statement

The shortcut $T$ halves an even input and sends an odd one to $(3x+1)/2$. Write $J_H(x)$ for the number of odd departures in $H$ shortcuts. A **strict visit** to $z$ at $H$ means
$$
              T^H x=z,\qquad T^i x>2^{(H-i)/16}z\quad(0\le i<H).
$$
In particular this is a first visit. If $J_H=N$ it occurs after exactly $H+N$ ordinary steps.

Let $X=2^m$, take a positive integer $z$ prime to three and set
$$
 L=\log_2(X/z),\qquad \theta=\log_2 3,\quad \gamma=1-\theta/2.
$$
Let $L\to\infty$. Both the target and the progression may vary. Fix $C,B>0$. For positive integers $q,D$ and an integer $c$ take
$$
          q,D\le 2^{C\sqrt L},\qquad 0\le c<q,\qquad
          x_t=qt+c\quad(X\le t<2X).
$$
Partition the parameters $t$ into consecutive blocks of $D$ beginning at $X$, discarding any incomplete last block.

For integers $H,N\ge0$ in the following range set $A=\log_2(qX/z)$ and require
$$
      |H-2N|\le B\sqrt L,\qquad
      \tfrac12\le H-\theta N-A\le\tfrac34.                        \tag{1}
$$
These are two prescribed counts and an interior location condition. Let $b_z(H,N)$ be the fraction of full blocks whose members **all** make a strict visit to $z$ at $H$ with odd count $N$.

**Conditional theorem.** Uniformly under these conditions,
$$
                  b_z(H,N)\asymp_{B,C}\frac{1}{z\sqrt L}.            \tag{2}
$$
There are order $\sqrt L$ admissible pairs. A block cannot realize two of them because a strict visit is a first visit. Thus
$$
                  \sum_{(H,N)\text{ in (1)}} b_z(H,N)
                          \asymp_{B,C} 1/z.                         \tag{3}
$$
Here $\asymp$ means upper and lower bounds by positive constant multiples for sufficiently large $L$. No numerical onset is asserted. In particular $z=1$ is allowed, as are targets whose eventual fate is unknown.

## 2. A test with one witness per block

Fix $X=2^m$, $D=2^{\lfloor\sqrt m\rfloor}$. For each $1\le q\le D$, $0\le c<q$ use the blocks above. Count a block as covered if **some** $x_t$ in it visits 1 within $32m$ shortcuts. Write $V_m$ for the largest covered fraction over the progressions. Under the inputs below,
$$
    \boxed{\quad\text{Collatz holds}\quad\Longleftrightarrow\quad
                         \limsup_m V_m=1.\quad}                     \tag{4}
$$

If Collatz fails, there is a fixed failing $z$ prime to three. Remove powers of two from any failure and take an odd shortcut. For large $m$, (3) with $C=2,B=1$ forces a fraction at least $c_0/z$ of blocks to be wholly in the basin of this failure, for **every** choice of progression here. No member can reach 1 even with unlimited time. The constant $c_0$ is independent of the choice of fixed failure, though the starting scale can depend on it.

If Collatz holds, take $q=1$. The fraction of starts missing the deadline goes to zero by [Note 085 §6](085-switch.md) at switch time zero. Specifically, the representative at the earliest minimum of $2^i(T^i x)^{16}$ is reached by $\lceil16\log_2 x\rceil$ steps. The fraction above any fixed representative cutoff $R$ is $O(R^{-1/42})$ by [Note 076 §3](076-representatives.md). All remaining representatives have bounded time to 1 for fixed $R$ under the conjecture. First increase $m$, then $R$. An uncovered block costs $D$ missed deadlines, proving (4).

This reduces the number of successful witnesses required to at most $2^{m-\lfloor\sqrt m\rfloor}$. It does not give a way to find them. Choosing the progression after looking at the data is allowed. Choosing a different progression for each block is outside the argument.

## 3. Select classes of starting bits

We use [rStation paper 374, Theorems 1–2 and (23)](https://rstation.ai/problems/collatz/papers/374) and the linked Plasma estimates as hypotheses. We have not independently verified their full proof chains. In particular, we use the **averaged** error in paper 374 before fixing any individual class. The synchronization statement there is not a first-visit theorem.

Write $q=2^e d$ with $d$ odd. The first $e$ parities are the same for all $x_t$. If they contain $a$ odd departures, then
$$
            T^e x_t=Q_0 t+c_0,\qquad Q_0=3^a d
$$
with an integer $c_0$. This follows by applying the two affine branches successively. In particular $Q_0$ is odd and $\log_2 Q_0=O_C(\sqrt L)$.

Set $n=\lfloor\lambda L\rfloor$ for a sufficiently small fixed $\lambda>0$ chosen below. For a sliding list of parameters $t,\ldots,t+2D-1$, the transformed values are contained in the consecutive interval of $2D Q_0$ sites beginning at $T^e x_t$. Require **all** sites in that interval to have the same value and same odd count after $n$ more steps. The requirement depends only on $t\bmod 2^n$. Indeed the parities depend on these bits, and equal counts give equal slopes in the unread bits. The initial residue of the transformed interval is uniform as $t$ runs through the residue classes, since $Q_0$ is odd.

A positive fraction of classes satisfy the requirement, uniformly for large $L$. To see this, put $k=\lfloor\log_2(2D Q_0)\rfloor=O_C(\sqrt L)$. If $k\to\infty$, paper 374 bounds the probability of incomplete synchronization by
$$
                     \operatorname{erf}(64k/\sqrt n)+o(1).
$$
The argument is bounded in terms of $C,\lambda$, so this stays below one by a fixed amount, possibly very small. If $k$ stays bounded, Theorem 1 makes the probability of incomplete synchronization tend to zero. These cases give the uniform assertion by subsequences.

Let $j=e+n$ and $i=J_j(x_t)$. Under the uniform residue, $i-a$ is binomial with parameters $n,1/2$ by the parity bijection. Choose the balance constant large enough that discarding classes outside $|2i-j|\le C_1\sqrt L$ removes at most half the guaranteed fraction. This uses $|2a-e|\le e=O_C(\sqrt L)$. It requires no independence. There remain $\gg_C 2^n$ classes, with $\lambda$ fixed absolutely.

## 4. Count visits in the selected classes

For each retained residue $t_0\bmod 2^n$, the original starts occupy one class
$$
                x\equiv qt_0+c\pmod{2^j d}.
$$
All integers in this class are of the required form with parameter congruent to $t_0$. From (1),
$$
       N=L/(2-\theta)+O_{B,C}(\sqrt L),\qquad H=2N+O_B(\sqrt L).
$$
In particular $H<6L$ eventually. Use [Plasma T4](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L71-L100) with the [small-modulus corollary](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L268-L280), which allows arbitrary odd $d$. This last qualification is important because the prime factors of $q$ may change.

Here are the size checks. Take $\epsilon=1/2$ in T4. The modulus has binary logarithm $n+\log_2 q=\lambda L+O_C(\sqrt L)$ while $H-\theta N=L+O_C(\sqrt L)$. The auxiliary modulus in the corollary is $Q=3^i d$. It has binary logarithm at most $\theta\lambda L+O_C(\sqrt L)$ and the available exponent before multiplication by the corollary's constant $\delta_4>0$ is
$$
           H-j-\theta(N-i)\ge(1-\lambda)L-O_C(\sqrt L).
$$
Thus take $0<\lambda<1/4$ with $\theta\lambda<\delta_4(1-\lambda)$. Both balance conditions hold by (1) and §3 because $N\asymp L$.

Taking the width $1/4$, T4 supplies at least a constant times
$$
              \frac{2^H}{3^N2^jd\sqrt N}
                 \asymp \frac{X}{z\,2^n\sqrt L}
$$
strict visits with the prescribed clocks in this class. The supplied starts satisfy
$$
 \frac{3\sqrt2}{4}qX
       \le (z-1/4)2^H/3^N <x< z 2^H/3^N
       \le 2^{3/4}qX.
$$
The first constant is greater than 1 and the last is less than 2. The whole sliding list therefore stays inside the parameter interval for large $L$.

By §3 every member has the same state and odd count at time $j$, so the suffix agrees, including its strict inequalities. For $s<j$ every member has value at least $qX/2^j\ge z2^{L-n}$. This exceeds $2^{H/16}z$ for large $L$. Thus the entire list has strict visits with the same two clocks. Summing the disjoint anchor classes gives $\gg_{B,C} X/(z\sqrt L)$ good slides.

Each slide of length $2D$ contains a complete aligned block of length $D$. Any such block is contained in at most $D+1$ slides. Dividing by the number $\lfloor X/D\rfloor$ of blocks gives the lower half of (2).

## 5. Upper bound and summation

It suffices to count individual strict arrivals from the progression. After the common $e$ steps, every such start gives a distinct strict arrival in one class modulo $Q_0$ with remaining length $\ell=H-e$ and odd count $h=N-a$. Both are of order $L$ and $h=\ell/2+O_{B,C}(\sqrt L)$.

Use the [weighted strict rows](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L525-L565) of the same manuscript. Each start has weight $3^h2^{-\ell}$, and the offset interval $[0,8]$ contains every strict arrival. The unrestricted row at this count has weight $O(\ell^{-1/2})$. Indeed [the convolution estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L735-L756) with intermediate length $\lfloor\ell/2\rfloor$ bounds it by the uniformly bounded total mass of that intermediate row times the largest binomial probability for the remaining steps, plus $O(\ell^{-2})$.

By [the odd modulus estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L605-L625), the weight in our class is $O(1/(Q_0\sqrt\ell))$. Its hypotheses hold since $\log_2 Q_0=O_C(\sqrt L)$, $h/\ell\to1/2<15/(16\theta)$ and we may take the error parameter to be 2. Undoing the weight gives at most a constant times
$$
     \frac{2^\ell}{3^h Q_0\sqrt\ell}
       =\frac{2^H}{3^Nq\sqrt\ell}
       \asymp\frac{X}{z\sqrt L}
$$
individual starts. Each aligned block uses $D$ of them. This gives the upper half of (2).

Finally, take integers $N$ with $|A-(2-\theta)N|\le B\sqrt L/2$. For those with $\{A+\theta N\}\in[1/4,1/2]$, take $H=\lceil A+\theta N\rceil$. Both inequalities in (1) hold for sufficiently large $L$. Irrational rotation gives a bounded gap between these hits uniformly in the initial phase. Indeed a finite prefix of the multiples of $\theta$ is a sufficiently fine net on the circle, and translating preserves that property. Thus there are $\gg_B\sqrt L$ pairs. Conversely (1) confines $N$ to an interval of length $O_B(\sqrt L)$ and gives at most one $H$ for each $N$. This proves (3).

## 6. Integer checks and limitations

Run **node collatz/checks/strict-blocks.js**. The script scans tilted records with integer powers, checks a sample by reading backwards from the first visit, and compares two ways of counting aligned blocks. The phase check uses fourth powers, with no floating-point comparison of logarithms.

For $m=15$ and $D=8$ there are 4,096 blocks per progression. The two target columns require strict visits and matching clocks within each block. The clocks may differ between blocks. The phase columns additionally impose the second condition in (1). No central-window filter is applied in this table.

| $q$ | $c$ | All visit 1 together | Also in phase | All visit 5 together | Also in phase |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 82 | 14 | 54 | 10 |
| 3 | 1 | 3 | 0 | 1 | 0 |
| 4 | 3 | 6 | 4 | 3 | 1 |
| 5 | 2 | 9 | 3 | 7 | 1 |

All 32,768 individual starts in each row reached 1 within $32m$ steps. At $m=9,D=8$ none of the four progressions had even one full block with a joint strict visit to 1. These small samples cannot test the unspecified asymptotic onset.

**Open issue.** The lower bound supplies blocks of successes and would also supply blocks of failures. To apply (4) we need to put a successful member into almost every block of one progression at arbitrarily large scales. We do not know how to do that.
