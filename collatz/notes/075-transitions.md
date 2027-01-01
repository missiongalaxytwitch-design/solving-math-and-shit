# When raising a height cap creates disagreements

1 January 2027 · Conditional limit law and finite certificates · [Verifier](../checks/transitions.js) · [Log](../LOG.md)

In [Note 073](073-ceilings.md), doubling the height allowance removed many apparent failures. It also made 2,095 pairs disagree that had previously both failed. Is the second effect confined to small samples?

Under the research inputs in §2, it persists at positive frequency. Here is a joint formula for both peaks. The two early paths are coupled through the bits of one start. Treating them as independent would change the answer.

## 1. Statement

Use the shortcut $T(2n)=n$, $T(2n+1)=3n+2$. Define $P(x)$ as the highest **shortcut** value up to and including the first visit to 1. Take $P(x)=\infty$ if there is no such visit. A start succeeds at cap $h$ when $P(x)\le h$. Sample $v$ uniformly among
$$
                  Y<v\le25000Y,\qquad v\equiv5\pmod6 .
$$
Write $d$ for the natural density of starts reaching 1, not assumed to equal 1.

Construct two random variables as follows.

1. Choose $U$ uniformly on $[1,25000]$. Independently choose a random odd string of binary digits $V$ with low bit 1 and all higher bits independent and fair. In any computation through $l$ steps use the residue modulo $2^l$.
2. For $w=V$ or $3V$, let $q_j(w)$ count odd departures in the first $j$ shortcuts and set
$$
            G_j(w)=3^{q_j(w)}/2^j,\qquad
            M(w)=\sup_{j\ge0}G_j(w).
$$
   The same $V$ is used for both. Each individual parity process after its first odd departure has independent fair bits by the parity bijection. Thus each supremum is finite almost surely, since the mean subsequent log multiplier is negative.
3. Put $A=U M(V)$ and $B=3U M(3V)$.

**Conditional theorem.** As $Y\to\infty$, the distribution of $(P(v)/Y,P(3v)/Y)$ tends to
$$
                 d\,\operatorname{Law}(A,B)+(1-d)\delta_{(\infty,\infty)}.       \tag{1}
$$
For rectangles with upper endpoints finite the distribution function error tends to zero uniformly in both endpoints. The analogous assertion holds for each marginal. Thus one can use the law for cap comparisons even with thresholds depending on $Y$. There is no relative error estimate for rare events.

For example take $h=132000$. Count pairs where neither arm succeeds at $hY$, but exactly one succeeds at $2hY$. From (1) the fraction has limit
$$
   d\big(\Pr(h<A\le2h,\ B>2h)+\Pr(h<B\le2h,\ A>2h)\big).
$$
The first probability is at least $0.002648$ and the second at least $0.007183$ by §5. Their sum is at least **0.009831**. This is a lower bound on the coefficient multiplying $d$. If $d=1$ these new disagreements persist even though almost every pair eventually agrees.

## 2. Research inputs and scope

The limit argument uses the following manuscript results. We checked their statements and how they apply. We have not independently verified all of their proofs.

* The [Plasma manuscript on the landing law, lines 357–386](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L386) gives existence of $d$, with [positivity for nonempty invariant sets](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L796-L805).
* For every integer $z\ge1$, the number of starts $x\le X$ arriving at $z$ at some time $l$ with
$$
                   T^{l-j}x>2^{j/16}z\qquad(1\le j\le l)
$$
  is $O(X/z)$ with an absolute constant. See the [definition of strict arrivals](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L532-L545) and [the cutoff bound](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L937-L956).
* [Paper 374, Lemma 3](https://rstation.ai/problems/collatz/papers/374) gives synchronization with probability tending to one for a random binary input $w$ and $3^a w+b$, with fixed $a\ge0$ and integer $b$, starting the second odd count at $a$. We need $(a,b)=(1,0)$ and $(0,1)$.

Related work includes [Weaver's discussion of large capped components](https://rstation.ai/r/collatz/posts/111) for a single start and [paper 355](https://rstation.ai/problems/collatz/papers/355) on **permanent** disagreements. Formula (1) concerns height restrictions on two linked starts.

## 3. Late peaks on paths that reach 1

Here is the step allowing a fixed initial segment of the paths to determine the limit. For $x$ uniform in $[1,X]$ and $H\ge X$, let $t$ be the first time $T^t x>H$. Uniformly in $X,H$ and integers $L,R\ge1$,
$$
 \Pr\{L<t<\infty,\ T^i x>R\text{ for }0\le i\le t\}
               \ll \rho^L+R^{-\eta}                              \tag{2}
$$
for some absolute $0<\rho<1$ and $\eta>0$.

Take the earliest minimum of $2^{i/16}T^i x$ through time $t$. Let it occur at time $l$ and write $z=T^l x$ and $n=t-l$. Since $T^t x>H\ge x$ we have $n\ge1$. Also
$$
       R<z\le X2^{-l/16},\qquad T^j z\ge2^{-j/16}z\quad(0\le j\le n).
$$
The prefix is a strict arrival, so each possible $z$ costs probability at most $C/z$, already summed over prefix lengths.

Group $z$ in octaves $[2^k,2^{k+1})$. For $j\le k$ the affine formula in [Note 074 §3](074-shared.md) gives $T^j z\le2G_j(z)z$. The first $k$ parities are uniform over the whole octave. Thus we can bound the contribution of an octave by an absolute constant times the fraction of its integers satisfying any necessary suffix condition.

* If $n\ge k$, necessarily $G_k(z)\ge2^{-1-k/16}$. This requires at least $(15k/16-1)/\log_2 3$ odd departures. The fraction is $O(2^{-\eta k})$ by the binomial tail bound since $15/(16\log_2 3)>1/2$. Sum over $2^{k+1}>R$.
* If $n<k$, then $G_n(z)>H/2^{k+2}$. Markov's inequality applied to $\sqrt{G_n}$ bounds the fraction for each $n$ by $2(2^k/H)^{1/2}\lambda^n$, where $\lambda=(1+\sqrt3)/(2\sqrt2)<1$. If $n>L/2$, sum over those $n$ and $2^k\le X$. Otherwise $l>L/2$ forces $2^k\le X2^{-L/32}$, so sum over these octaves and all $n\ge1$. The two geometric sums give $O(\lambda^{L/2}+2^{-L/64})$.

This proves (2). Fix $R$. Among the finitely many starts at most $R$ that actually reach 1, all peaks are bounded by some finite number. For large $Y$ that number is less than $Y$. Thus an arm reaching 1 that first exceeds a cap $H\ge Y$ after $L$ steps cannot have visited $[1,R]$ before exceeding it. Apply (2) to the integers through $\min(75000Y,\lfloor H\rfloor)$, then restrict to either arm of our sample. This costs only a constant factor in counts divided by sample size. Let $Y$ tend to infinity, then $R$ tend to infinity. The limiting upper fraction of such late crossings is $O(\rho^L)$, uniformly in the cap. Caps below $Y$ are already exceeded at time zero.

This step gives no computable onset in $Y$. In particular it does not presume knowledge of which small integers reach 1.

## 4. The joint law

Let $f$ indicate reaching 1. The synchronization input implies $f(v)=f(3v)$ except on a vanishing fraction of the sample. For a fixed deadline $l$, the two odd counts including their starting offsets being equal makes the affine slopes equal. Thus synchronization by that deadline is determined by the input modulo $2^l$, and the resulting equality holds on every positive lift of a successful class. Our progression sees the uniform odd residues in the limit, with at most twice the full failure probability. Now let $l$ increase.

Likewise $f(x)=f(x+1)$ outside a set of density zero by using $(a,b)=(0,1)$ on all inputs. It follows that $f$ has density $d$ in **each** class of any fixed modulus. Indeed sums on adjacent classes differ by $o(Y)$ through height $Y$, and the average over classes is known. By subtracting counts at two endpoints this holds on any interval with fixed positive scaled length. Thus the joint law of $v/Y$, the low $L$ bits of $v$, and $f(v)$ converges to independent uniform position, uniform odd residue and Bernoulli label of mean $d$. Here $L$ is held fixed.

For starts reaching 1 replace each full peak by its maximum through $L$ shortcuts. No arm reaches 1 that early for $Y>2^L$. At fixed $L$ the additive parts of the affine branches divided by $Y$ tend uniformly to zero. The slopes give exactly the first $L$ steps in the definitions of $A,B$. For failing starts keep the value $\infty$. By the previous paragraph there is a single common label in the limit, independent of these truncated multipliers. Section 3 bounds the difference from the actual finite-cap probabilities for either successful arm by $O(\rho^L)$ in the limit superior. Let $L$ grow to prove (1).

The limiting finite distributions are continuous at every real threshold by the independent uniform position. Uniformity over thresholds also follows by taking a finite grid of small marginal masses and using monotonicity between grid points. The upper tails on the finite part are controlled by convergence of total success probabilities to $d$ for either arm and for joint success. This separates the mass at infinity. Alternatively, for any fixed $L$ the truncated distributions have this uniform convergence by the same grid argument, and the estimate in §3 is already uniform.

## 5. Integer lower bounds for the two probabilities

The remaining calculation concerns the binary model alone. It does not assume a numerical value of $d$. At depth $L$ use $D=2^L$ and integer thresholds $H=132000D$ and $K=2H$. Enumerate all $D/2$ odd residues. For the intended successful arm compute $p$ and $a$, its largest and final multipliers through $L$ multiplied by $D$, including the factor 3 if it is the triple. Write $p'$ for the other arm's largest scaled multiplier.

Use the open unit bins $(i,i+1)$ for integers
$$
        \max(1,\lceil H/p\rceil,\lceil K/p'\rceil)\le i
          <\min(25000,\lfloor K/p\rfloor).
$$
Within such a bin both arms already exceeded the first cap and the other arm has exceeded the second. The intended successful arm has stayed below the second cap so far. Conditional on the residue, its future relative multipliers form a nonnegative fair martingale starting at 1. Indeed multiplication by 3 permutes the lifts of the residue, and fresh parity bits of either individual arm are fair. The maximal inequality bounds its chance of ever exceeding the second cap by $a(i+1)/K$. We need no independence between the arms.

Sum the nonnegative integers $K-a(i+1)$ over the retained bins and residues, then divide by $(D/2)24999K$. This discards partial bins and other potential successes. At $L=20$ the denominator is $3628243236125933568000$. The numerators are $9609051919007017959$ and $26063387675913795375$ respectively.

Run **node collatz/checks/transitions.js**. The table rounds the resulting lower bounds down in parts per million.

| Depth | Only the original succeeds at the raised cap | Only the triple succeeds at the raised cap |
| ---: | ---: | ---: |
| 8 | 0 | 1,452 |
| 12 | 1,252 | 4,141 |
| 16 | 1,966 | 5,769 |
| 20 | 2,648 | 7,183 |

**Consequence and limit.** Since the two true labels disagree on a vanishing fraction, the new disagreements among pairs where both eventually succeed have limiting conditional frequency at least $0.009831$ under the inputs above. Most importantly, the mechanism is present even in the scenario where every start converges. Estimating the smaller population of permanent disagreements would require finer control than the vanishing absolute errors in (1).
