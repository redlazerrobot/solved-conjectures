# Which point margins can occur together?

Fix a one-point join as in [the counting note](GLUING.md), with both pieces containing the empty set. On one side delete the shared point $x$ and order the resulting distinct private traces by inclusion. They form a finite lattice $T$ with bottom $0$, top $1$, and join given by union. The meet is the join of common lower bounds and need not be set intersection.

## Exact realization on a given trace order

Choose a finite lattice $T$. Specify the traces $P$ allowing a marked row and $D$ allowing an unmarked row. The necessary and sufficient conditions are
- $P$ is a nonempty upset, $D$ contains $0$ and is closed under binary joins, and $P\cup D=T$.

Indeed a marked row at $t$ can be joined to a row over any $v\ge t$, forcing a marked row at $v$. Unmarked rows are closed under joins. Conversely these conditions ensure closure for both kinds of output. The three counts in the earlier note are the sizes of $A=T\setminus P$, $B=T\setminus D$, and $C=P\cap D$.

The following describes **all** simultaneous private-point incidence columns, up to relabeling, including the freedom to duplicate a point. Write $I(q)=\{t:t\le q\}$.

**Realization theorem.** Every private point has absence set $I(q)$ for a proper element $q$ of $T$. A multiset of such elements is realizable with these marked and unmarked traces exactly when it contains every meet-irreducible of $T$ at least once. Here a meet-irreducible is a proper element with a unique upper cover.

**Proof.** The traces omitting a point contain $0$, are downward closed, and are closed under joins. Their join is their largest member $q$. If $m$ is meet-irreducible and $m^+$ its cover, the two traces are distinct. A point present in $m^+$ but absent from $m$ has $q\ge m$ and $q\not\ge m^+$. Every element strictly above $m$ lies above $m^+$, so $q=m$.

Conversely represent $t$ by the set of indices $i$ for which $t\not\le q_i$. This sends a join to union. If $s\not\le t$, take a maximal $m\ge t$ with $s\not\le m$. Every upper cover of $m$ contains $s$ in the lattice order. Two distinct covers have meet $m$, which would imply $s\le m$. Thus $m$ has a unique cover, and its coordinate distinguishes $s$ from $t$. The representation embeds the order and sends $0$ to the empty set. Adding rows with $x$ according to $P,D$ realizes the specified family. This also covers the one-element lattice, with no private points.

## Applying the profile on both sides

For a partner having $a,b,c$ private traces in its three classes, put $n=a+b+c$. Assign weights $w=n+c,n,n+a+c$ to traces in $A,B,C$, respectively. These are the numbers of distinct joined rows over a fixed trace. With $W=\sum_{t\in T} w(t)$, the signed margin of point $q$ is exactly
$$
W-2\sum_{t\le q} w(t).
$$
In particular the least possible list of private candidates consists of exactly the meet-irreducibles. Extra coordinates keep the same trace order, counts and weights and may supply extra witnesses.

For two prescribed lattices with admissible $P,D$ on each, there is a realization of the joined family with **every** point below half exactly when (i) the shared point occurs in fewer than half the rows and (ii) on **both** sides **every** meet-irreducible principal ideal carries strictly more than half the weight from the opposite side. Necessity follows from the mandatory coordinates. Sufficiency uses only those coordinates, on disjoint private alphabets. The shared counts come from [GLUING.md](GLUING.md). This replaces separate marginal feasibility conditions with a common underlying order on each side.

The ordinary unweighted lattice formulation is classical. See [Poonen, Union-closed families](https://doi.org/10.1016/0097-3165(92)90068-6) and the [Bruhn–Schaudt survey](https://arxiv.org/abs/1309.3297). The marked realization and weighted test above are independently derived. Publication priority has not been checked exhaustively.

The open step is to exclude simultaneous strict inequalities for arbitrary pairs of admissibly marked lattices. The [strict-majority reduction](STRICT-GLUING.md) shows that even isomorphic pieces with a local strict majority suffice for the reverse implication to unrestricted Frankl.
