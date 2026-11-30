# Certifying all increasing row probabilities at once

Use the finite union-closed family $F$, ground $U$ and value $v(F)$ from [the product reduction](MONOTONE-ROW-WEIGHTS.md). For a probability vector $\lambda$ on **points** put $s(A)=\sum_{x\in A}\lambda_x$. Then
$$
v(F)=\max_\lambda\ \min_{\varnothing\ne I\text{ upper in }F}
\frac{1}{|I|}\sum_{A\in I}s(A).
$$
Indeed every increasing row probability is a convex combination of uniform laws on nonempty upper sets, by decomposition into its positive level sets. Conversely any such combination is increasing. Finite minimax applied to the matrix of point frequencies on those upper sets gives the formula. In particular one point distribution serving all upper sets at threshold $1/2$ is equivalent to $v(F)\ge1/2$. The product theorem makes the existence of such a certificate for every $F$ equivalent to unrestricted Frankl.

## A certificate on the cover graph

Fix $c$ and $\lambda$. Each row $A$ has balance $b(A)=s(A)-c$. Send nonnegative flow upwards along inclusion covers, with
$$
b(A)+\operatorname{out}(A)-\operatorname{in}(A)\ge0
$$
at every row. These conditions are feasible exactly when the average of $s$ is at least $c$ on every nonempty upper set. Necessity follows by summing over an upper set: no flow exits it. For sufficiency connect a source to each negative row with capacity $-b(A)$ and each positive row to a sink with capacity $b(A)$. Give all upward cover edges capacity greater than the total negative demand. A cut of less than that demand must have an upper set of rows on the source side. For such a cut the capacity is the demand plus the sum of balances on that upper set. By hypothesis every cut therefore allows all demand to flow. Saturating the source edges gives the claimed inequalities. Conversely any negative-sum upper set is a certificate of failure for the proposed weights.

This gives a linear program with one variable per ground point and per cover, and no need to enumerate upper sets or product families. Rational feasible weights and flows suffice for rational $c$. With weight concentrated at one point and $c=1/2$, the flow is equivalent, after scaling, to matching every row missing that point to a distinct superset containing it. With equal weights on two points, one matches rows missing both to distinct supersets containing both.

## An exact example where every single point fails

Take all unions of edges of the five-cycle, including the empty union. These are the empty set, five edges, five consecutive triples, five four-sets and the full set. Fix a vertex $y$. In the principal upper set above the edge on the two vertices outside $y$ and its two neighbors, the additional trace on the remaining three vertices can be any subset except $\{y\}$. The neighboring vertices can each be added by an incident edge, and $y$ can be added with either neighbor. Thus $y$ occurs in three of seven members. This defeats each one-point certificate in its own principal upper set.

Uniform weights on all five vertices actually certify $c=10/17$. To see this, average an arbitrary increasing row law over rotations. The expected cardinality stays the same. At each available cardinality all rows are in one orbit, and the resulting per-row probabilities are nondecreasing with cardinality since consecutive available levels have comparable representatives. Weighting the uniform row law by a nondecreasing function of cardinality cannot reduce its mean cardinality (the covariance of two increasing functions of one variable is nonnegative). The original uniform mean cardinality is $50/17$. This proves the certificate; the uniform row law attains it since every point occurs ten times. Equal weights on the two endpoints of any edge already certify the half threshold: union with that edge injects rows missing both into rows containing both within every upper set.

This example refutes the demand for one predetermined point. The general support obstruction is developed separately. The optimization and flow duality used above are standard; no priority claim is made for the application.
