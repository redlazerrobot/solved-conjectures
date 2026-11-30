# Which points can witness abundance after every one-point join?

Fix a finite union-closed family $L$ containing $\varnothing$ and a point $x$ of its ground set. Designate a nonempty set $W$ of candidate points from that ground set. A partner $R$ contains $\varnothing$, has a member containing $x$, and has a ground set meeting that of $L$ only in $x$. The join consists of all distinct unions of one member from each family. We ask whether for **every** such partner **some** point of $W$ is abundant in the join. The choice of point may depend on the partner.

## The three columns

As in [the counting formulas](GLUING.md), a private trace is a member with $x$ deleted. Partition the traces of $L$ into classes $A,B,C$ according as $x$ is forbidden, required or optional. Write $a,b,c$ for their cardinalities and $n=a+b+c$. For a private point $y$ put
$$
d_y(E)=2|\{t\in E:y\in t\}|-|E|.
$$
For its row set $s=d_y(A),t=d_y(B),u=d_y(C)$. Form a matrix $M$ with one row per candidate.

| Candidate | Partner trace forbids $x$ | Partner trace requires $x$ | Partner trace permits both |
| --- | ---: | ---: | ---: |
| Private point $y$ | $s+t+2u$ | $s+t+u$ | $2s+t+2u$ |
| Shared point $x$ if selected | $b-a$ | $n$ | $b$ |

For a partner with trace counts $h=(a_R,b_R,c_R)$, $(Mh)_y$ is the number of joined members containing $y$ minus the number omitting it. This follows by fixing one private trace on the right. With $x$ forbidden there, each private trace on the left contributes its original multiplicity. With $x$ required on the right, each contributes once. With both values available on the right, the left contributes two outcomes except when $x$ is required on the left. For $x$ itself count the possible final states directly.

## Exact alternative

Exactly one of the following holds.

1. There are nonnegative rational weights on at most three candidates, summing to one, whose weighted row has all three entries nonnegative. For every partner some candidate is abundant.
2. There is a partner with nested private traces for which **all** candidates are strictly below half. Such a partner can be chosen with at most $72n^2$ private traces.

A point outside $W$ can be abundant in the second alternative. This test certifies precisely the requested pool of witnesses.

**Proof.** The normalized positive rational triples of sum one are dense in the probability simplex. Every such triple is realized up to positive scaling. Clear denominators to obtain positive integers $a_R,b_R,c_R$. Take a chain of $a_R+b_R+c_R$ distinct private traces starting with the empty trace. Forbid $x$ on the first $a_R$, require it on the next $b_R$, and allow both states on the last $c_R$. The empty set is present and the ground sets share $x$. To check closure, union two private traces and retain the larger. If either original row has $x$, the larger trace permits $x$. If both original rows omit it, the larger does too. Thus the claimed family exists. Any strict failure on the real simplex persists at a positive rational triple.

Finite minimax applied to the matrix $M$ gives
$$
\min_{h\in\Delta_3}\max_{y\in W}(Mh)_y
=\max_{\lambda\in\Delta_W}\min_{j=1,2,3}(\lambda^\top M)_j .
$$
Here $\Delta_3$ is the simplex on three trace types. If the value is nonnegative, choose an optimal basic solution on the right, introducing a scalar for the minimum. At a vertex with $k$ positive weights, their normalization and at most three binding column inequalities must determine those $k$ weights and the scalar. Hence $k\le3$. The system has integer coefficients, so a rational basic solution exists. A nonnegative weighted sum of signed margins forces at least one candidate margin to be nonnegative.

If the value is negative, the preceding realization gives a positive triple with all row products strictly negative. Scale it so its coordinates are at least 1 and all row products are at most $-1$. The resulting closed feasible polyhedron has a vertex, for example an extreme minimizer of the coordinate sum. Choose three independent tight constraints there. Their integer coefficients have magnitude at most $2n$, and their right hand sides have magnitude one. Scale the solution by the absolute determinant of this system. Cramer's rule gives positive integers, each bounded by $6(2n)^2$, since each numerator is a sum of six products involving two coefficients and a right hand side. This yields at most $72n^2$ traces, with every candidate still strictly infrequent. The two alternatives exclude each other by taking the weighted sum of the negative margins.

## When the winning point changes

Let the left family be the chain $\varnothing,\{u\},\{u,v\},\{u,v,x\},\{u,v,w,x\}$. Take $W=\{x,v\}$. The rows of $x,v$ are $(-1,4,1)$ and $(1,0,-1)$. Their sum is $(0,4,0)$, so this pair always supplies an abundant point. A right partner with counts $(2,0,1)$ makes only $v$ abundant among the pair. Counts $(1,0,2)$ make only $x$ abundant among the pair. Both examples use three nested private traces starting at the empty trace and allow both states on the final traces. Thus testing each point as a permanent witness would give an incorrect answer. This example also has an abundant point $u$ outside the designated pair.

The theorem gives a finite test for an arbitrary specified left family. It leaves open which families admit a certificate for their entire ground set, or how to produce a witness on the right when the left supplies none. The construction in [GLUING.md](GLUING.md) explains the connection to the unrestricted conjecture.

Weighted local certification has a substantial history, particularly [Poonen’s theorem](https://www.sciencedirect.com/science/article/pii/0097316592900686) and [Pulaj’s linear-programming treatment](https://doi.org/10.1090/mcom/3461). Here the allowed extensions are one-point joins, every strictly positive three-type profile is realizable, and the three columns suffice. This is an independent derivation with no priority claim.
