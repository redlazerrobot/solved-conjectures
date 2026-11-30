# What a coatom intersection can force

Let $I$ be the intersection of the maximal proper members of a union-closed family. Write $N_0$ for the number of members disjoint from $I$ and $N_1$ for the number containing all of $I$. The [explicit example](COATOMS.md) shows that $N_0<N_1$ can hold while every point of $I$ occurs in fewer than half the members. This section explains the scope of that obstruction.

**Theorem.** If Frankl’s conjecture admits a counterexample, it admits one with all the following properties.

- The coatoms are exactly the sets $U\setminus\{j\}$ with $j\in U\setminus I$.
- There are three elements in $I$, and every one of the eight intersections with $I$ occurs.
- $N_0<N_1<|\mathcal F|/2$.
- The smallest nonempty member has size at least three.

Consequently a proof of abundance somewhere in every family meeting these conditions would imply the unrestricted conjecture. The requirement that the abundant point lie in $I$ already fails for the 69-member example. We make no claim of priority for the reduction.

## Construction

Start with any counterexample $\mathcal C$ with $m$ members and maximum element frequency proportion $p$. Then $m\ge2$ and $0<p<1/2$. Add the empty set if needed and take $m,p$ for the resulting counterexample. Replace each point by a disjoint block of three copies, all included together. This preserves $m$ and the frequency proportions.

Take the product of $r\ge3$ disjoint copies of this family, using all unions of one member from each copy. It has $M=m^r$ members on a ground set $V$ of size linear in $r$. In each of the first three factors mark one copy of a point of frequency $pm$. Let $I$ be the three marked points. Independent choices give $M(1-p)^3$ members avoiding $I$ and $Mp^3$ containing $I$. Every old point occurs at most $pM$ times, and every trace on $I$ occurs.

Write
$$
u=(1-p)^3-p^3=(1-2p)(1-p+p^2),\qquad v=1-2p.
$$
The interval $(u,v)$ has positive width $p(1-p)(1-2p)$. Choose $r$ large and an integer $H$ strictly between $uM$ and $vM$, with $H\ge |V|$. This is possible because $u>0$, $M$ grows exponentially, and $|V|$ grows linearly. Introduce $H-|V|+2$ fresh points and let $U$ be the enlarged ground set. There are at least two fresh points. Adjoin $U$ and every $U\setminus\{j\}$ with $j\in U\setminus I$. There are exactly $1+|U|-3=H$ additions.

## Verification

Each added member contains a fresh point, so all additions are new. Joining any member with an added coatom yields either that coatom or $U$. The product members omit all fresh points and therefore lie strictly below a coatom missing just one fresh point. This proves union closure and identifies the coatoms and their intersection exactly.

Every old coordinate occurs at most $pM+H$ times. Since $H<(1-2p)M$, this is strictly less than $(M+H)/2$. Each fresh point occurs at most $H<(M+H)/2$ times as well. Thus the construction preserves a strict violation at every point. The base avoids singletons and doubletons by construction, and the added sets have size at least three.

All $H$ new members contain $I$. Thus $N_1=Mp^3+H>M(1-p)^3=N_0$ by the lower bound on $H$. Every marked point is below half-frequency, so $N_1<(M+H)/2$. This completes the implication. Its converse follows by inclusion in the class of all union-closed families.

For comparison, if $I=\{a,b\}$, then $f(a)+f(b)-|\mathcal F|=N_1-N_0$. Two individually infrequent points force $N_1<N_0$. For a singleton the same conclusion follows directly from its frequency. This explains the three marked points in the construction.

The original location claim and the preceding cases in its argument are in [Pfaltz, Proposition 3.4 and preceding paragraph](https://www.cs.virginia.edu/~jlp/25.Frankl.pdf). Generic reductions and equivalent formulations appear in [Poonen](https://www.sciencedirect.com/science/article/pii/0097316592900686) and [Bruhn and Schaudt](https://arxiv.org/abs/1309.3297).
