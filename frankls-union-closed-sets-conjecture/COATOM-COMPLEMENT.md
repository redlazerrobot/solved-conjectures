# Counterexample to Proposition 3.4(b)

Let $I$ denote the intersection of all maximal proper members. Part (b) of [Pfaltz, Proposition 3.4, p. 8](https://www.cs.virginia.edu/~jlp/25.Frankl.pdf) predicts an abundant point outside $I$ when at least as many members avoid $I$ as contain all of $I$, and some member meets $I$ partially. The following construction satisfies the strict inequality in that hypothesis and makes every point outside $I$ infrequent.

## From a member made of infrequent points

Take a finite union-closed family $P$ containing $\varnothing$ and a nonempty member $E$ all of whose points occur strictly below half frequency. Assume the universe also contains a point outside $E$. Examples of such $P,E$ were known before this work. Denote the frequency proportions of points in $E$ by $p_e$ and put $m=|P|$.

Take $r$ disjoint copies of $P$ and all $m^r$ unions of one member from each. Let $E^*$ be the union of the copies of $E$. Introduce two fresh points $s,t$, put $J=E^*\cup\{s\}$, and let $U$ be the enlarged universe. Adjoin $U$ and the $|J|$ sets $U\setminus\{j\}$ for $j\in J$. There are $H=r|E|+2$ additions. Every product member omits $s,t$ and lies strictly below $U\setminus\{s\}$. The added proper sets are therefore exactly the coatoms. Their intersection is $I=U\setminus J$.

Union closure follows from product closure and the fact that a union with a set missing just one point yields itself or $U$. Only the additions contain all of $I$, since $t\in I$. At least $2^r$ product members avoid $I$, by choosing either $\varnothing$ or $E$ in each copy. Any base member using a point outside $E^*$ meets $I$ partially. For sufficiently large $r$, $2^r>H$.

A copy of $e\in E$ occurs in $p_e m^r+H-1$ members. Since $p_e<1/2$ and $H$ grows only linearly, this is strictly below $(m^r+H)/2$ for all sufficiently large $r$. The only other outside point $s$ has frequency $H-1$, also below half. This refutes the outside-location claim whenever such a starting member is available.

## Concrete instance

Use the $k=3$ construction described by Bruhn and Schaudt after Poonen and adjoin the empty set. Let $E$ have three points, let $D$ have six, and assign two different points of $D$ to each point of $E$, partitioning $D$. The rows are as follows.

- Include $\varnothing$ and $E$.
- Include $D\cup S$ for every $S\subseteq E$.
- For each $i\in E$ and each of its two assigned points $j\in D$, include $D\setminus\{j\}$ joined with each of $\varnothing,\{i\},E$.

There are 28 distinct rows. Each point of $E$ occurs 13 times, and each point of $D$ occurs 23 times. The only members wholly inside $E$ are $\varnothing$ and $E$. The underlying example of a smallest nonempty member made of infrequent points is due to earlier authors. [Bruhn and Schaudt, pp. 14–15, immediately before §5](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.081/Henning/UCSurvey.pdf) · [Poonen, *Union-closed families*](https://www.sciencedirect.com/science/article/pii/0097316592900686)

Take four copies. There are $28^4+14=614{,}670$ members, including 14 additions. The counts are

| Quantity | Exact count |
| --- | ---: |
| Members avoiding $I$ | 16 |
| Members containing $I$ | 14 |
| Frequency of each of twelve outside points copied from $E$ | 285,389 |
| Frequency of the remaining outside point $s$ | 13 |
| Half the family size | 307,335 |
| Frequency of each inside point copied from $D$ | 504,910 |

The smallest nonempty member has size three. All thirteen points outside $I$ miss the abundance threshold. Abundant points occur inside $I$. Together with [the counterexample to part (a)](COATOMS.md), this invalidates both witness-location implications in this version of Proposition 3.4. Frankl’s original conjecture allows the witness to be anywhere.

The [Python check](check_coatom_complement.py) verifies all unions of the 28 base rows and directly enumerates all 614,670 final members to count the two intervals and every outside frequency. Closure of the final product follows from the preceding proof. The program does not iterate over pairs of final members. Priority has not been established for either audit construction.
