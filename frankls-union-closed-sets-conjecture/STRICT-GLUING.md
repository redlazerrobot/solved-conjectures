# Joining pieces with strict local majorities

The [largest-member construction](GLUING.md) yields pieces with a witness at the half-frequency threshold. Here the witness can have a **strict majority** in each of two isomorphic pieces. The conclusion is again an equivalence with unrestricted Frankl. The pieces have only one shared ground element. That element may appear in several members of each piece.

## An exactly countable family

Let $P$ be a finite union-closed family containing the empty set. Choose a point $y$ of positive frequency $f$ and put $m=|P|$, $p=f/m$. Introduce a fresh $x$. Retain every member $S$ of $P$ and also include $S\cup\{x\}$ whenever $y\in S$. The resulting family is union-closed, since a union with a marked member still contains $y$.

Take $k$ copies, with disjoint private ground sets and the same $x$, and form the family $J_k$ of all unions of one member from each copy. A tuple of private traces uniquely determines its unmarked row. It also has a marked row exactly when at least one private trace contains its copy of $y$. Thus
$$
|J_k|=2m^k-(m-f)^k,\qquad f_{J_k}(x)=m^k-(m-f)^k .
$$
If $0<p<1$ then $x$ is strictly below half. For each copy of $y$, every private tuple that contains it has both rows, giving
$$
f_{J_k}(y)=2f m^{k-1},\qquad
\frac{f_{J_k}(y)}{|J_k|}=\frac{2p}{2-(1-p)^k}.
$$
If $y$ has maximum frequency in $P$, it also maximizes frequency among all **private** points of $J_k$. Indeed each other point occurs in at most $fm^{k-1}$ private tuples, each giving at most two rows.

## Reduction

**Theorem.** Frankl’s conjecture is equivalent to the assertion that joining two isomorphic finite union-closed families along their sole shared point yields a family with an abundant point whenever both pieces have a private point of frequency strictly greater than half their own size. One can restrict these pieces to the families $J_k$ above, with a largest-frequency $y$ in the underlying $P$.

One implication is immediate. For the reverse, choose a smallest counterexample containing the empty set. As in [the deletion argument](GLUING.md), its size $m$ is odd and its largest frequency is $f=(m-1)/2$. Also $m\ge7$. To see this elementary bound, suppose every point occurs at most twice. Since every point is in the largest member, distinct nonempty proper members are disjoint. The union of any two such members must be the largest member, since a proper larger member would overlap each of them. There can be at most two nonempty proper members. Thus $m\le4$ under this assumption. An odd counterexample with $m\le4$ would have maximum frequency at most one, although any nonempty proper member shares a point with the largest member. Families of one or two members containing a nonempty member satisfy the conjecture directly. This also excludes $m=5$, where the maximum frequency would be two.

Write $q=1-p=(m+1)/(2m)$ and $d=2(1-2p)=2/m$. The displayed fraction exceeds one half exactly when $q^k>d$. Since $m\ge7$, $(m+1)^2>8m$ and $q^2>d$. Let $k$ be the largest integer with $q^k>d$. Then $k\ge2$, $q^{k+1}\le d$, and $q^{2k}<d$. A private copy of $y$ has a strict majority in each $J_k$. Joining two copies of $J_k$ along $x$ gives precisely $J_{2k}$, by associativity of union. There every private point has frequency strictly below half by maximality of $y$, and $x$ is also strictly below half. The preservation assertion would rule out the assumed counterexample.

This deduction gives a specific obstruction to induction. Knowing that both pieces have genuine majority witnesses still leaves the full problem. A successful induction needs information about the witnesses’ frequencies conditional on the shared point or another constraint on the pieces.

## Direct witness check

Use the seven-member chain of prefixes of a six-point set, including the empty prefix. Let $y$ be its fourth point, so that $f=3$. The designated point occurs 42 times among the 82 members of $J_2$, then 2,058 times among the 4,546 members of $J_4$. Its majority disappears when two copies of $J_2$ are joined. The first point of the chain remains abundant. This instantiates the witness calculation only. The reduction itself is conditional on a hypothetical counterexample.

[Reproduce the counts](check_strict_gluing.py). Background on graph decompositions with extra local hypotheses appears in [Nived J M, §3](https://dmtcs.episciences.org/en/articles/14730/download). No publication priority is asserted.
