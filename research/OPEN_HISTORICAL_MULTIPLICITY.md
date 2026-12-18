# Open historical multiplicity

[Open histories](../docs/public/OPEN_HISTORIES.md) applies [Structural Sufficiency](../docs/public/OVERVIEW.md#structural-sufficiency) to the unity of a history. This report asks a narrower question. Which historical claims survive a specified loss of information?

## Scope and definitions

**DEF OH-D1 — historical organization.** A process, its records and the relations among the events they concern can play different roles in a historical inquiry. Treating a graph as a causal process requires grounds for its edges and their direction. A list supplies no clock. Recurrence, convergence and branching are possible features of particular models. This interpretive use introduces no sort, privileged boundary or existence axiom.

**DEF OH-D2 — comparison.** Let H be a supplied nonempty set of cases for one task, with jointly meaningful readouts rᵢ:H→Vᵢ. Include availability explicitly for partial tests. Write ≈ for equality of all these answers and q:H→E for the quotient onto E=H/≈. This derived L0 diagnostic is unique up to relabelling. L2 use requires the declared contextual tests or separate descent to the empirical quotient (Frozen Core §§3–8). H need not consist of complete histories.

**DEF OH-D3 — records.** Let m:H→M be a record and a:D→H a partial process, D⊆H. These are optional L1 data represented at L0. Empirical use requires domain and value descent. Preservation of r:H→V means that r restricted to D can be decoded from the later record m∘a. A decoder here is a mathematical function on the occupied image. Implementation needs separate grounds.

**DEF OH-D4 — individuality.** Inequality in E records a distinction for the specified tests. [Articulation](FACTORIZATION.md#af--what-articulation-names) concerns what a relation carries. Stability concerns named changes. Independent confirmation requires grounds for the formation and comparison of records, such as the non-importation conditions in [ICC2–5](INDEPENDENT_CONSTRAINT_CONVERGENCE.md). None is a universal condition for a difference to obtain. No human recognition, duration or number of channels is assumed.

## Determination and retention

**HEUR OH-H1 — historical unity under SS.** Substantive relations can distinguish histories and connect their parts. SS excludes a further unifying ground without content, even a necessary one. A free selector would make a different extra claim. Neither exclusion gives an absolute history count. Asserting one history or several requires grounds, while withholding uniqueness requires no proof of plurality. Openness imposes no completion, infinity or growth condition.

**PROP OH-P1 — determination.** Under OH-D2 a target F:H→Y factors uniquely through q iff ≈⊆ker F. If F factors through q it takes the same value throughout each fibre. Conversely the common value defines the factor on each class, uniquely since q is onto. For a partial target F:T→Y, T⊆H, apply the same argument with a fresh symbol outside Y for absence of a value. This requires both saturation of T and constancy on the included fibres. An unobserved answer must not be encoded as absence without grounds.

The identity test on two cases determines either value without selecting a case. A constant test leaves one class without determining the size of H. A unique answer, a unique class and a unique history are distinct claims.

**PROP OH-P2 — records and change.** Under OH-D2–3, m determines all rᵢ exactly when ker m⊆⋂ᵢ ker rᵢ. An exact record update exists iff D is saturated under ker m and m∘a is constant on each included fibre. Preservation of r holds iff ker(m∘a)⊆ker(r restricted to D). Apply OH-P1 to the individual readouts, the partial target m∘a and the restricted past target, respectively, replacing each observation by its map onto its image. A reset on two distinct records has an exact update but loses their contrast. None of the three tests certifies independent formation.

## Two failures of inference

**NO-GO OH-N1 — provenance.** Two equal outputs can arise by copying or from a common input. The map U retaining only the outputs identifies cases with different formation graphs. The choice of graph fails to factor through U by OH-P1. The same issue arises even when a missing value can be computed exactly.

**CM — the second reading.** Use the [parity constraint](../docs/public/MATHEMATICS.md#records-translation-composition-and-proof) x⊕y⊕p=0. In protocol A, x and y are inputs and p reports disagreement. In B, x and p are inputs and y is produced accordingly. Allow all binary input pairs. The sets of recorded triples coincide. Setting p to zero while keeping the other mechanisms fixed leaves all four pairs (x,y) possible in A and forces x=y in B. This intervention is part of the models. Conditioning on p=0 would give equality in both.

Retain only (x,p). Both protocols give y=x⊕p, even though only A compares two prior inputs. Add a case for each input pair in which the instructions in B were never executed. The value rule still works everywhere y was produced. But the domain of the question about the actual output now fails saturation. The computed bit cannot certify a past reading. Adding an independently warranted record of execution can restore saturation without establishing which protocol ran.

**NO-GO OH-N2 — counting representatives.** With only constant tests, one case and two copies give isomorphic profile images. Their raw counts differ. An operation that distinguishes multiplicity would change the comparison. Nothing licenses a count of worlds or observers from these representatives.

**CM — overlapping local results.** For allowed pairs 00, 01 and 10 the cases with first bit zero overlap those with second bit zero, with each group having an element outside the other. Leaf sets under two nodes of a rooted tree are nested if one node is ancestral to the other, disjoint otherwise. Hence no such tree represents both groups by one node each. Grouping cases by one bit and repeating labels for the other is possible. This obstruction concerns the requested representation and is compatible with a tree of complete records.

## Further countermodels

| Kill-test | Concrete model / removed condition | Verdict |
|---|---|---|
| SS forces plurality | One represented organization, one readout, identity process | No contradiction with Q/SS; multiplicity is not mandatory |
| SS forces absolute uniqueness | Two distinguished values, identity process and sufficient records; no selector | Formal discipline admits both; uniqueness needs an additional stated scope and premise |
| Failure of a uniqueness proof proves many worlds | Constant test on {0,1} | Underdetermination alone supplies no world ontology |
| Labels individuate | Duplicate each raw label while preserving all profiles | Same E; raw count is surplus (OH-N2) |
| Any static difference persists | r=m=id on {0,1}; a(0)=a(1)=0 | Exact update exists; retention fails |
| Sufficient static records update automatically | H={a,b,c}; m=(0,0,1); a maps a→a,b→c,c→c | Same input record has different output records |
| Values alone ensure partial descent | Same m; D={a}, a(a)=a | Domain unsaturated; update NOT DEFINED AT THIS QUOTIENT |
| A mathematical factor is a procedure | Identity target with constant available probe; diagnostic identity partition | No implemented separator or decoder is supplied |
| Agreement proves independent provenance | Two outputs copied from one channel | Agreement holds, non-importation certificate fails |
| Independent channels necessarily separate histories | H={00,01,10,11}; two separately implemented first-bit probes | Formation can be separate; joint record still loses the second bit |
| Local compatibility ensures joint history | Binary roles x,y,z with x=y, y=z, z≠x | Each pair constraint is satisfiable; their joint conjunction is empty, not a unique history |
| A finite ambiguity must later resolve | Two equal profiles, identity process and unchanged test grammar | Ambiguity remains indefinitely within the supplied grammar |
| Relational dependence supplies time | Directed cycle a→b→a | No strict order extending both arrows; acyclicity is additional, and even a partial order is not yet physical time |
| Readout correlation supplies causal history | OH-N1 | Distinct formation graphs have equal records |
| Uncertainty creates branches | Unread binary target with no represented record-producing process | Lack of knowledge adds no process or branch; a quantum physical case would require quantum premises |

## Audit and status

**HEUR — interpretation.** The Q-test concerns variation at fixed retained data. A missing causal link, boundary or selection rule needs new content relative to that account. The test cannot exclude real differences outside a repertoire, nor decide the SS argument about a necessarily connected ground. An empirical class supplies no bearer of identity. Historical orders and physical realization require their own justification.

**PROP — transport.** Bijections transporting record values, tests, process graphs and defined domains preserve OH-P1–2 and the counterexamples. They preserve equality of outputs, membership and inclusion of the relevant fibres. OH-N1 also requires transport of U and its extension domain. Changing carriers while preserving only the profile image need not preserve a process or an extension fibre. New probes preserve old distinctions only if the old answers remain recoverable with their meanings intact.

**CONJ OH-C1.** Independently formed, retained records used together may preserve a historical distinction under specified disturbances. [Four switches](../docs/public/EXAMPLES.md#independent-constraints-can-correct-an-answer) give a finite witness under a one-entry error bound. Establishing that bound and the routes of formation for a physical system remains empirical. One common fault can invalidate it.

**OPEN OH-O1.** Can a concrete historical inference with implemented retention, independent formation and interventions yield more than existing record, control and coordination results? This audit supplies no such theorem or physical prediction.

The dependency runs from the frozen descent criteria through CRS1, CMQ4/7, CI5–12 and ICC2–9 to these applications. The mathematics also applies to files and circuit traces. No new mathematical priority, change to scoped uniqueness results or derivation of time, SS, quantum theory or many worlds is claimed.

Run `python -B research/verification/open_histories_check.py` for finite witnesses and bounded checks. The [public discussion](../docs/public/OPEN_HISTORIES.md) gives physical comparisons and their limits.

## Machine-readable status

- CORE_CHANGE_PROPOSED: no
- BACKBONE_CHANGE_PROPOSED: no
- REGRESSION_REQUIRED: yes, for changed public payload and finite controls
- BLOCKERS: []
- CONFIDENCE: high for conditional algebra and explicit countermodels; philosophical SS and empirical historical individuation remain open
