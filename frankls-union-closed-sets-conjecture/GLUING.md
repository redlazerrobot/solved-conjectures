# Gluing along a shared element

For two finite union-closed families on ground sets meeting only in $x$, their join here is the family of all unions of one member from each side. Repeated outcomes count once. The following calculation concerns ordinary unweighted families. The general graph-counting background and a related sufficient condition with an additional frequency-one hypothesis are in [Nived J M, Lemma 3.6 and Proposition 3.8](https://dmtcs.episciences.org/en/articles/14730/download). See also [Bruhn, Charbit, Schaudt and Telle](https://arxiv.org/abs/1212.4175). No priority claim is made for these deductions.

## Counting the shared point

Delete $x$ from each member on side $i$ to get its private trace. A trace may permit only the absence of $x$, only the presence of $x$, or both. Denote the three counts by $a_i,b_i,c_i$ respectively and their sum by $n_i$. A pair of private traces specifies the private part of a joined member uniquely. It permits the presence of $x$ unless both traces force absence. It permits absence precisely when neither forces presence. Therefore the numbers of distinct members containing and omitting $x$, respectively, are
$$
n_1 n_2-a_1 a_2,\qquad (a_1+c_1)(a_2+c_2).
$$

For a given private trace on the first side, the numbers of joined members over it are as follows.

| First-side trace permits | Number of joined members |
| --- | ---: |
| Only absence | $n_2+c_2$ |
| Only presence | $n_2$ |
| Both | $n_2+a_2+c_2$ |

This counts repeated unions just once because each pair of traces contributes at most one member with each value of $x$. Summing the corresponding weights for traces containing a designated private point gives its frequency.

## Marking the largest member

Let $\mathcal A,\mathcal B$ be two union-closed families on disjoint ground sets, each containing the empty set and at least one nonempty set. Put $m=|\mathcal A|$, $n=|\mathcal B|$. Write $T_A,T_B$ for their largest members, which exist by union closure. Introduce one new point $x$ and form
$$
\mathcal A^+=\mathcal A\cup\{T_A\cup\{x\}\},\qquad
\mathcal B^+=\mathcal B\cup\{T_B\cup\{x\}\}.
$$
Each marked family is union-closed. In their join there are $mn$ members omitting $x$. A private pair can carry $x$ exactly when at least one trace is the largest member of its side. This yields $m+n-1$ members containing $x$. In particular $x$ occurs in less than half the join since $(m-1)(n-1)>0$.

**Exact transfer.** A private point is abundant in the join if and only if it is abundant in its original unmarked family.

For a point on the first side with original count $f$, exactly $nf$ unmarked pairs contain it. Among the marked pairs its count is $n+f-1$, by first counting those with first trace $T_A$ and then those with second trace $T_B$ and first trace different from $T_A$. Thus its signed abundance margin in the join is
$$
2\big((n+1)f+n-1\big)-(mn+m+n-1)=(n+1)(2f-m)+n-1.
$$
If $2f\ge m$, the margin is positive. Otherwise $2f-m\le-1$ and the margin is at most $-2$. The calculation on the other side is symmetric.

## Consequence for an induction on pieces

**Theorem.** Frankl’s conjecture is equivalent to the following assertion. Whenever two isomorphic marked pieces of the form above each have an abundant element, their join along $x$ has an abundant element.

The unrestricted conjecture immediately implies the assertion. Conversely, suppose a counterexample exists. Adjoining the empty set preserves failure, so choose a smallest counterexample $\mathcal A$ among families that contain the empty set. It has more than two members. Delete an inclusion-minimal nonempty member. This preserves closure, since that member cannot be the union of two retained members. The remaining family is nontrivial and contains the empty set. By minimality, some point has frequency at least $(m-1)/2$ there. Its original count $f$ satisfies $m-1\le 2f<m$, forcing $2f=m-1$.

In $\mathcal A^+$ this point occurs $f+1=(m+1)/2$ times. Both marked copies therefore have an abundant point. Exact transfer makes every private point infrequent in their join, and the preceding count also makes $x$ infrequent. This contradicts the asserted preservation rule.

The logical consequence applies even when the two inputs are isomorphic and their sole shared point occurs once in each. A proof that only assumes the two marked pieces satisfy Frankl would settle the full conjecture. Extra information on the private traces can make narrower gluing rules provable.

For a small check of the witness issue, take both original families to be $\{\varnothing,\{a\},\{a,b\}\}$ on separate alphabets. In a marked piece $b$ occurs twice in four members. In the join its count is six out of fourteen. The private point $a$ occurs ten times and the shared point five times. Thus an individually chosen witness can disappear at the join.

[Reproducible checks](check_gluing.py) compare direct set unions against the trace formulas and the abundance transfer.
