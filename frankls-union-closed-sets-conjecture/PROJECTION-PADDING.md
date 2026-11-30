# Controlling the other points in the projection construction

Use the notation and signed interval pairs of the [margin realization theorem](PROJECTION-MARGINS.md). A stronger construction controls which points outside the observed set can supply witnesses. It gives a reduction for the **unrestricted** conjecture.

**Theorem.** Fix nonempty $D$, a compatible integer margin table on all deletions $S\subsetneq D$, and an integer $L>0$.

1. There exists a realizing family in which exactly two points outside $D$ are abundant in every such projection. All other outside points have margin at most $-L$ in every such projection.
2. If Frankl has a counterexample, there exists a realizing family in which **every** outside point has margin at most $-L$ throughout. If $m_y(\varnothing)<0$ for all $y$, this family is itself a counterexample. One can ensure that erasing any single coordinate identifies two original rows.

In particular, if the conjecture is false, a counterexample exists with any prescribed positive number of points tied at margin $-1$ and everyone else below $-1$. For two or more such points, one can also arrange that deleting any nonempty proper subset of them makes **exactly one prescribed surviving point** abundant, with its identity chosen separately at each deletion. The construction changes the family size; no minimal-cardinality conclusion follows.

## Replacing selected fibers

Start with an auxiliary union-closed family $P$ containing the empty set. Over each auxiliary row $t\in P$ place the full cube on $D$: the actual rows are $t\cup B$, $B\subseteq D$. After deleting $S$ put $Q=2^{|D\setminus S|}$. Each auxiliary margin equals $Q$ times its original margin, and every designated margin is zero.

Replace a fixed number of bottom fibers by the single private row $B=\varnothing$, and replace other selected fibers by the Boolean intervals from the realization theorem. The designated margin starts at minus the number of bottom fibers replaced; the top or unchanged full cubes contribute zero. The parity construction and then the signed pairs realize any compatible table starting from this constant. Specifically, process proper subsets $U$ in increasing size and add a single interval free on $U$ if the parity at $U$ needs changing. Next correct each even residual by signed pairs. Thus the number $N$ of intervals depends only on the table and the number of modified bottom fibers. It can be chosen **before** choosing $P$.

When $b$ bottom fibers and $N$ interval fibers are replaced, at most $(N+b)Q$ rows disappear from any projection of the full product. The change in any outside point's signed margin has absolute value at most this number: each deleted row contributes $+1$ or $-1$. All fibers remain nonempty, including after deletion. The choices below guarantee union closure.

## Two persistent outside witnesses

Take the product of two disjoint copies of
$$
P_r=\{\varnothing\}\cup\{\{z\}\cup A:A\subseteq [r]\}.
$$
This unmodified product is the two-factor instance of [Das and Wu, Example 4.3](https://arxiv.org/abs/2412.03862). Here we replace selected fibers over it to control designated projections. Write $M=2^r+1$. In one copy the margin of $z$ is $2^r-1$ and every other point has margin $-1$. In the product each margin is multiplied by $M$.

Modify the two fibers over $(\varnothing,\varnothing)$ and $(\{z_1\},\varnothing)$ to have $B=\varnothing$ only. For the $N$ interval fibers use distinct $(\{z_1,i\},\varnothing)$, where $i$ is an ordinary point of the first copy. The only auxiliary rows strictly below one of these are the two just specified. Unions landing there from below leave the designated interval unchanged when one input has that auxiliary row, and two strictly lower inputs cannot generate it. The two bottom fibers are closed under their possible unions. Every other target fiber is full. Choose $r\ge\max(1,N)$ so large that $M>N+2+L$. The perturbation bound proves that the two markers are strictly abundant and every ordinary auxiliary point has margin at most $-L$ in every proper designated projection.

## No outside witness, conditional on a counterexample

Choose a counterexample $C$ with the empty set and with minimum possible ground size among such counterexamples; adding the empty set to a counterexample preserves failure. Let $c=|C|\ge2$. In $P=C^k$ on disjoint alphabets every coordinate has margin at most $-c^{k-1}$. There are at least $k$ atoms: put one fixed minimal nonempty member of $C$ in a single factor and the empty member in every other factor.

Modify only the bottom fiber to have $B=\varnothing$, and use $N$ distinct atom fibers for the prescribed intervals. Unions within an atom fiber preserve its interval, and the only smaller fiber is the bottom with empty designated part. All targets above the atoms are full. Choose $k\ge\max(3,N)$ large enough that $c^{k-1}>N+1+L$. The perturbation bound now makes **all** auxiliary coordinates strictly infrequent with the stated slack. After erasing all of $D$ the projection is exactly $C^k$.

Finally every coordinate of $C$ has two original rows differing only there: otherwise erasing it is injective and yields a counterexample on fewer points. A one-coordinate ground cannot carry a counterexample. In the product put nonempty rows in two factors other than the factor of such a pair. The resulting two contexts are neither bottom nor atoms and retain full fibers. Choosing the same designated part witnesses a collision upon erasure of the chosen auxiliary coordinate. Every designated coordinate likewise has a collision in a full fiber. Thus even excluding ground elements whose erasure is injective does not obstruct the realization.

## What the reduction leaves open

For any fixed compatible table with strictly negative initial margins, excluding counterexamples that realize just that table would settle Frankl. This follows in both directions from part 2. Conversely a proof that reasons only from how an arbitrary designated subset's witnesses change on erasure must also use a constraint that controls the auxiliary coordinates. Part 1 demonstrates that just two outside witnesses suffice for unconditional realization, irrespective of the number of designated points or deletions. Whether one outside witness suffices for arbitrary tables is not needed here. No publication priority is claimed.
