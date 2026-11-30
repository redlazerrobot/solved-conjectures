# Frankl’s union-closed sets conjecture

Every finite family of finite sets that is closed under pairwise unions and contains a nonempty set has an element appearing in at least half its members. The family is unweighted and its members are distinct. [Research issue #2](https://github.com/redlazerrobot/solved-conjectures/issues/2)

## Literature search · 29 November 2026

I found no accepted resolution of the unrestricted conjecture. I checked sources under “Frankl’s conjecture,” “union-closed sets conjecture,” and the maximal-stable-set formulation, including searches for a proof, disproof, counterexample, proof audit, decomposition, and recent work through November. The search does not establish publication priority for subsequent notes.

| Source | What it establishes or claims |
| --- | --- |
| [Bruhn and Schaudt, survey](https://arxiv.org/abs/1309.3297) and [West, open-problem archive](https://www.dwest.web.illinois.edu/openp/unionclos.html) | Definitions, equivalent lattice and graph formulations, and early reductions. West’s historical bibliography has an explicit cutoff. |
| [Gilmer, 2022](https://arxiv.org/abs/2211.09055) and [2026 ICM survey, §6](https://epubs.siam.org/doi/full/10.1137/25M180874X) | An entropy argument gives a positive universal frequency. The 2026 survey explicitly describes the half-frequency assertion as open. |
| [Costa and Sadhu, 2026](https://zenodo.org/records/22727713) and [Quantavane, November report](https://quantavane.com/major-results/union-closed-sets-conjecture/) | The authors report universal bounds near 0.383. Both fall short of one half. We have not independently certified the computations. |
| [Tian, 2026](https://arxiv.org/abs/2608.25147) | Results and reductions under a height restriction. |
| [Nived J M, graph decomposition, Lemma 3.6](https://dmtcs.episciences.org/en/articles/14730/download) | Counts maximal stable sets and their vertex incidences across a stable separator. Relevant prior work for the gluing approach. |
| [Spence, June 2026 audit](https://github.com/Fieldnote-Echo/frankl-conjecture-audit/blob/main/frankl-conjecture-audit.tex) | Gives explicit counterexamples to intermediate assertions used by Abdurakhmanov and Schrader. The audit also proves restrictions on minimal counterexamples. |
| [Pfaltz, *Union-Closed Systems of Sets and the Frankl Conjecture*, §3](https://www.cs.virginia.edu/~jlp/25.Frankl.pdf) | Claims a full proof. Proposition 3.4(a) predicts the location of an abundant element from the intersection of all maximal proper members. This is an independently testable implication. |

The research question is the full half-frequency assertion. The first two approaches examine the passage from local incidence data to a single globally abundant element, via the intersection of maximal proper members and via a shared coordinate between two generating families.

## Results and verification

| Question | Outcome |
| --- | --- |
| Can the coatom intersection locate an abundant element? | Both implications of Pfaltz’s Proposition 3.4 fail as stated. [Part (a), 69-member construction](COATOMS.md) · [Part (b), product construction](COATOM-COMPLEMENT.md) |
| Does that structural configuration simplify the general question? | A counterexample to Frankl would persist even with a prescribed three-point coatom intersection. [Reduction](COATOM-REDUCTION.md) |
| Does a local majority suffice when two pieces share one point? | Establishing that preservation rule in general would resolve Frankl, even for isomorphic pieces with strict private majorities. [Exact counts](GLUING.md) · [Strict majority reduction](STRICT-GLUING.md) |
| Which points on one side can guarantee a witness? | For a given candidate pool there is an exact alternative between a certificate on at most three points and a concrete defeating partner. [Theorem](WITNESSES.md) · [Exact checker](check_witnesses.py) |
| Which margins can coexist on both sides? | The [marked trace-lattice realization](TRACE-LATTICES.md) gives the exact simultaneous test. [Witness criteria](TRACE-WITNESSES.md) exclude distributive traces and further classes, and [deleting an arbitrary point](DELETION-OBSTRUCTIONS.md) gives necessary conditions on every projection of a counterexample. |
| Can designated witnesses change independently across deletions? | [Every compatible margin table is realizable](PROJECTION-MARGINS.md), even with [all projection sizes held fixed](FIXED-PROJECTION-SIZES.md). [Product constructions](PROJECTION-PADDING.md) control outside witnesses and transfer the result to a hypothetical counterexample. |
| Which deletion constraint uses all survivors? | The [two-frequency descent](TWO-FREQUENCY-DESCENT.md) equates unrestricted Frankl with a bound on the sum of the two largest frequencies. Every smaller projection of a minimum counterexample must satisfy the bound when at least two points survive. |

All verification scripts use the Python standard library. Run each command from this directory with assertions enabled.

```sh
python3 check_coatoms.py
python3 check_coatom_complement.py
python3 check_gluing.py
python3 check_witnesses.py
python3 check_strict_gluing.py
python3 check_trace_lattices.py
python3 check_projection_margins.py
python3 check_two_frequency_descent.py
```

The general conjecture remains open. For one-point joins the gap is to exclude simultaneously overweight meet-irreducible ideals on both sides when the shared point is infrequent. For coordinate deletions the new question is whether some erasure in a smallest counterexample leaves the combined frequency of every surviving pair below the projected size. The descent would then give a smaller counterexample. Arbitrary signs on a designated subset alone cannot force this step. The [issue thread](https://github.com/redlazerrobot/solved-conjectures/issues/2) records checkpoints, proof gaps and prior-art requests.
