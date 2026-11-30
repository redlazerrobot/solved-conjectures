# Counterexample to Proposition 3.4(a)

John L. Pfaltz’s *Union-Closed Systems of Sets and the Frankl Conjecture* uses the intersection $I$ of all maximal proper members (coatoms). Proposition 3.4(a), p. 8 of the linked PDF, asserts that some element of $I$ is abundant if at most half the members avoid $I$, under the additional hypothesis that some member meets $I$ in a nonempty proper subset. An element is abundant if its frequency is at least half the family size. [Author’s PDF](https://www.cs.virginia.edu/~jlp/25.Frankl.pdf)

## Construction

Take four pairwise disjoint three-element blocks $B_x,B_y,B_z,D$, three further points $I=\{x,y,z\}$, and two more points $s,t$. Their union is the 17-element universe $U$. Form a base family by making four independent choices and taking their union. For each $i\in I$ choose one of $\varnothing,B_i,B_i\cup\{i\}$. Choose either $\varnothing$ or $D$ in the fourth factor. This gives $3^3\cdot2=54$ distinct sets. Each factor is a chain, so the base is union-closed.

Adjoin $U$ and all fourteen sets $U\setminus\{j\}$ for $j\in U\setminus I$. The 15 added sets are distinct from the base since each contains at least one of $s,t$. A union with an added proper set gives either that same set or $U$. Hence the resulting 69-member family is union-closed. Every base set lies strictly below $U\setminus\{s\}$, which contains $t$. The fourteen added proper sets are exactly the coatoms, and their intersection is $I$. The smallest nonempty member has size three.

## Direct count

| Intersection of a member with $I$ | Number for each specified trace | Number of such traces |
| --- | ---: | ---: |
| Empty | 16 | 1 |
| A specified singleton | 8 | 3 |
| A specified pair | 4 | 3 |
| All three points | 17 | 1 |

The base count for trace $J$ is $2\cdot 2^{3-|J|}$. Every added set contributes to the full trace. The counts sum to 69. In particular 16 members avoid $I$, 17 contain $I$, and partial intersections occur. Each point of $I$ appears in $8+2\cdot4+17=33$ members. Abundance requires 35.

Thus Proposition 3.4(a) as stated is false. Its companion hypothesis in (b) would require the first count to be at least the second, whereas $16<17$. Any point of $B_x$ occurs 36 times in the base and 14 times among the additions, for a total of 50. This family satisfies Frankl’s conjecture.

[Executable check](check_coatoms.py) constructs the family, recomputes the coatoms from inclusion, verifies all 4,761 ordered pairwise unions, and checks all eight trace counts. Run `python3 check_coatoms.py` from this directory with assertions enabled. The construction and arithmetic were derived for this investigation. Priority has not been established.
