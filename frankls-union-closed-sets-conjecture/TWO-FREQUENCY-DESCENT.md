# A descent using the two largest frequencies

Write $f_1\ge f_2$ for the two largest point frequencies of a union-closed family $G$ on at least two occurring points, and $m=|G|$.

**Descent.** If $f_1+f_2<m$, then $G$ contains a nontrivial union-closed subfamily violating Frankl. When $G$ itself has an abundant point, the subfamily is strictly smaller.

Choose a point $y$ of frequency $f_1$ and let $q=m-f_1$ be the number of rows avoiding it. If $f_1<q$ we already have a counterexample. Otherwise $1\le f_2<q\le f_1$, so $q\ge2$. Retain all $q$ rows avoiding $y$. Among the rows containing $y$, retain exactly $q-1$ forming an upset within that slice. Such an upset exists: take the $q-1$ largest by cardinality, breaking ties arbitrarily. The union of two retained rows avoiding $y$ stays in the avoiding slice. Any union involving a retained row containing $y$ belongs to the upset. Of the resulting $2q-1$ rows exactly $q-1$ contain $y$. Every other point occurs at most $f_2\le q-1$ times. At least one retained row contains $y$, and at least one original row was discarded. This proves the descent.

**Equivalence.** Unrestricted Frankl holds if and only if $f_1+f_2\ge m$ for every finite union-closed family on at least two occurring points. One direction is the contrapositive of the descent; in the other direction $2f_1\ge f_1+f_2$. One-point families satisfy Frankl directly. Equivalently there is a pair of distinct points contained together in at least as many rows as the number of rows omitting both: the difference is $f(y)+f(z)-m$.

## A simultaneous constraint from minimality

Let $F$ be a counterexample of smallest size among counterexamples containing the empty set. Any projection $G$ with strictly fewer rows and at least two occurring points has $f_1(G)+f_2(G)\ge |G|$. Otherwise the descent gives a smaller counterexample still containing the empty set. If the ground size of $F$ is minimized among these smallest examples, every nonempty coordinate deletion reduces the number of rows: injective erasure would preserve failure on fewer points. In particular, a proper projection with at least two survivors cannot have a sole abundant point occurring in exactly half of its rows.

There is an explicit inequality on the **original** data. For erasure of $x$, let $E_x$ be the rows $A$ missing $x$ with $A\cup\{x\}\in F$. These are the pairs that collapse. If the projection is smaller and at least two points survive, some distinct $y,z\ne x$ must satisfy
$$
|\{A\in E_x:y,z\notin A\}|-|\{A\in E_x:y,z\in A\}|
\;\ge\; |F|-f_F(y)-f_F(z)>0.
$$
Indeed the projected size is $|F|-|E_x|$. Each survivor's frequency drops by its number of occurrences in $E_x$; substitution into the two-frequency inequality gives the display. The right side is the *original* excess of rows omitting both over rows containing both. Thus the collapsed pairs must erase at least that whole excess for some pair of survivors. This is a necessary condition at every coordinate of a minimum-size, minimum-ground counterexample.

For any deletion of several coordinates, replace $E_x$ in the display by the multiset of projected traces, each repeated its original fiber size minus one. The same proof applies. These constraints address all surviving points together, while the [realization theorem](PROJECTION-MARGINS.md) explains the flexibility on a selected subset. The [conditional construction](PROJECTION-PADDING.md) can violate the two-frequency test in a projection with a sole half-frequency witness and all others strictly infrequent. Such a construction starts from a counterexample and enlarges it, exactly as the minimality argument requires.

## Remaining question and related work

To use this as a proof by descent, it would suffice to find a deletion in a smallest counterexample, with at least two survivors, for which **every pair** loses less than the excess displayed above. The family need not have any prescribed deletion profile that forces this. No proof of such a deletion or of the unrestricted two-frequency inequality is given here.

[Das and Wu, Theorem 1.4](https://arxiv.org/abs/2412.03862) gives a universal lower bound on the second frequency alone. Their Example 4.3 also supplies the unmodified two-factor family used for padding. [Spence](https://github.com/Fieldnote-Echo/frankl-conjecture-audit/blob/main/frankl-conjecture-audit.tex) studies how removing one or two members constrains a minimum counterexample. The upset restriction above was independently derived; novelty of the two-frequency equivalence has not been established.
