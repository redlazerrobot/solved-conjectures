# From increasing row probabilities to ordinary union-closed families

Let $F$ be a finite union-closed family containing a nonempty member, on its actual ground $U$. Give its **member sets** probabilities $p(A)\ge0$ summing to one, subject only to $p(A)\le p(B)$ when $A\subseteq B$ in $F$. Write $r_x=\sum_{A\ni x}p(A)$.

**Theorem.** Frankl's unrestricted conjecture is equivalent to the assertion that every such probability distribution has some $r_x\ge1/2$. More quantitatively, for every $k\ge1$ there is a nonempty permutation-invariant upper set $H$ of the product poset $F^k$ such that its uniform probabilities $h_x$ of seeing $x$ in a specified factor satisfy
$$
\sum_{x\in U}(h_x-r_x)^2\le\frac1k\sum_{x\in U}r_x(1-r_x).
$$
The factors use disjoint alphabets. Every upper set in their product is itself an ordinary union-closed family: the coordinatewise union lies above either input. Every nonempty upper set contains the full top tuple. The value $h_x$ is independent of the specified factor.

**Proof.** Give a tuple $t=(A_1,\ldots,A_k)$ product probability $P(t)=\prod_i p(A_i)$. List its distinct positive values $0<v_1<\cdots<v_s$, and put $v_0=0$. Each $H_j=\{t:P(t)\ge v_j\}$ is a nonempty symmetric upper set. The product law is the mixture of the uniform laws on the $H_j$ with coefficients $c_j=(v_j-v_{j-1})|H_j|$. This follows by summing the increments for each tuple; in particular the coefficients sum to one.

Let $Z_x(t)$ be the proportion of factors containing $x$. Under the product law it has mean $r_x$ and variance $r_x(1-r_x)/k$. Under the uniform law of $H_j$ its mean is $h_{j,x}$ by symmetry. Jensen's inequality within each component gives
$$
\sum_j c_j\sum_x(h_{j,x}-r_x)^2
\le \sum_x\mathbb E_P[(Z_x-r_x)^2].
$$
At least one component satisfies the displayed bound of the theorem. This proof includes zero probabilities and constant weights.

If $\max_x r_x=1/2-\delta$ with $\delta>0$, take $k>|U|/(4\delta^2)$. The bound makes every coordinate in every factor of this $H_j$ strictly infrequent. Thus a weighted violation produces an unweighted counterexample with no auxiliary points beyond the disjoint copies. The converse uses uniform $p$.

## What a single finite optimization computes

For fixed $F$ let $v(F)$ be the minimum of $\max_x r_x$ over the indicated increasing probabilities. This is a linear program with one variable per row and one scalar for the maximum. Order inequalities need only be imposed on covers. Its value equals the infimum of the largest point frequency proportion over **all nonempty upper sets of all finite powers** $F^k$. Indeed the theorem gives the upper bound in the limit. In the opposite direction, under the uniform law on any such upper set the marginal probability of a particular factor row $A$ is increasing in $A$: replacing $A$ by a larger $B$ injects the corresponding slices. The maximum point frequency in that factor is therefore at least $v(F)$. No symmetry is needed for this direction.

The global open step is to prove $v(F)\ge1/2$ for every finite nontrivial $F$, or give one explicit feasible distribution with all $r_x<1/2$. A value proved for one $F$ covers its entire class of upper sets of powers. Failure of one proposed certificate or of one choice of witness does not imply a violation.

For comparison, [Poonen's theorem](https://doi.org/10.1016/0097-3165(92)90068-6) and [Pulaj's treatment](https://doi.org/10.1090/mcom/3461) concern coordinate weights certifying extensions of a fixed family. Here the primal variables are probabilities on the rows of $F$ and the construction uses upper sets inside its powers. The reduction is independently derived; no publication priority is asserted.
