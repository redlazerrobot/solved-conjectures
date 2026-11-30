# Which margins can coexist across coordinate deletions?

Let $D$ be a nonempty finite set of designated points. For $S\subsetneq D$ let $F_S=\{A\setminus S:A\in F\}$, counting repeated traces once. The signed margin of a surviving $y\in D\setminus S$ is $2f_{F_S}(y)-|F_S|$.

**Realization theorem.** An integer array $m_y(S)$ on these indices is realized by a single finite union-closed family containing the empty set, on $D$ and finitely many additional points, if and only if at each fixed $S$ the prescribed integers have a common parity. Every additional point can be made strictly abundant in every one of these projections.

Thus neither a directed cycle of changes from infrequent to abundant nor an arbitrary higher-order pattern of such changes among designated points entails a contradiction. The auxiliary points are essential to the scope of the result. The construction satisfies Frankl's conjecture.

## A family of distinct rows

Choose a finite list of Boolean intervals of subsets of $D$. Use one distinct additional point $h_i$ per list entry, and let $H$ be the set of these points. Always include two extra list entries equal to the full cube on $D$. Form the following rows:

- the empty set;
- $(H\setminus\{h_i\})\cup B$ for each $B$ in interval $i$;
- $H\cup B$ for every $B\subseteq D$.

Each interval is union-closed. A union of rows from distinct list entries carries all of $H$ and is present in the last group. The empty row causes no collision since $|H|\ge2$. After deleting any $S\subsetneq D$, entries remain distinct by their labels. An interval with free coordinates $U$ contributes exactly $2^{|U\setminus S|}$ rows. A surviving free coordinate contributes margin zero there, and a surviving fixed coordinate contributes that many rows with sign given by presence or absence.

Put $Q=2^{|D\setminus S|}\ge2$. The last group and the two full-cube entries give at least $1+3Q$ total rows including the empty row. Each $h_i$ is omitted only by the empty row and its own entry of size at most $Q$. Its margin is at least $Q-1>0$.

## Independent corrections to one surviving point

Fix $y$ and $U\subseteq D\setminus\{y\}$. Take two list entries, both free on $U$. In both fix $y$ present for a positive correction or absent for a negative correction. Fix all coordinates in $D\setminus(U\cup\{y\})$ absent in the first and present in the second. The two entries have different labels even if their intervals coincide. For every $S$ retaining $y$ their combined margin at $y$ is
$$
\pm2b_U(S),\qquad b_U(S)=2^{|U\setminus S|}.
$$
Every other surviving designated coordinate gets zero total margin, including after deletions of $y$.

On subsets $S$ of any finite set $E$, the $b_U$ for $U\subseteq E$ form an **integer basis** of all integer functions. Indeed on one coordinate the evaluation matrix (rows unremoved, removed; columns fixed, free) is $\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right)$ with determinant $-1$. On $E$ it is a tensor product of these matrices, hence has an integer inverse; the empty product has matrix $(1)$. Thus a finite list of pairs can add *any even function* to the margin of $y$, leaving every other point in $D$ unaffected.

## Choosing the parities

Necessity follows since all margins in $F_S$ equal $|F_S|$ modulo two. For sufficiency start with the empty row, top cube, and the two full-cube entries. The size of each proper projection is odd at this stage. A single further interval, free on $U$ and fixed absent elsewhere, changes the size modulo two exactly on deletions $S$ containing $U$. These indicator functions span all parity functions on proper subsets: visit $U$ in increasing order of size, adding its interval if the current parity at $U$ needs to change. Later entries do not change earlier parities. This specifies the list before assigning its labels.

The current margins now have the requested parity at every index. For each $y$, expand half the remaining difference as an integer linear combination of the $b_U$ on $D\setminus\{y\}$ and use the corresponding signed pairs. This gives every target entry exactly.

For example one may prescribe margin $-1$ for every point initially, and then independently assign $+1$ or $-1$ to each survivor after every nonempty proper deletion. Hence knowing every designated point is one occurrence short of becoming abundant and knowing all the projection signs on that designated ground gives no further compatibility beyond the theorem. A proof about all points must also control the coordinates that distinguish the interval copies, or use more information than these marginal observations.

This is an independent construction; publication priority has not been established. For other deletion methods see [Tian, on matching defects and height](https://arxiv.org/abs/2608.25147) and [Spence, on removing members of minimal families](https://github.com/Fieldnote-Echo/frankl-conjecture-audit/blob/main/frankl-conjecture-audit.tex). Here deletion erases named ground elements throughout the family.
