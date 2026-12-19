# Mathematics, abstraction and structural necessity

Every formal statement below is standard mathematics, used through results already in this repository; no new theorem is introduced. [Sources and reading locations](BIBLIOGRAPHY.md#mathematics-abstraction-and-applicability) identify the cited texts, whose authors are not proponents of SS.

## Main claim

Mathematics results from abstracting away the local specifics of content. This lets universal relations and constraints be identified. Mathematical structures, mathematical constraints and mathematical activity have different roles. They do not form independent ontological domains.

- A **constraint** is a substantive restriction on how relations can combine. It is realized in relations and does not require prior mathematical articulation.
- A **structure** is an articulated organization of relations: a definition, a presentation or an axiom system together with what it excludes.
- **Activity** covers constructing, recording, translating, composing and proving. It changes what can be articulated, used and accessed.

Under SS neither abstract objects nor necessity-makers have determinacy beyond this content, even if necessarily connected to it. A consequence is necessary relative to an organization when it holds in every admitted case. The exclusion of a further ground comes from SS itself. The mathematics below does not prove it.

## Constraints present before articulation

Three Ising spins on a triangle with pairwise antiferromagnetic couplings cannot satisfy all three couplings at once. Twenty-three counters cannot be split into two equal piles. A cycle of agreement constraints containing an odd number of “differ” links has no consistent assignment. These restrictions hold for the specified organization whether or not anyone writes them down. The [finite example](EXAMPLES.md#independent-constraints-can-correct-an-answer) a=b, b=c, c≠a is the smallest instance. The existing [coordination check](../../research/verification/coordination_check.py) runs such cycles with 3 to 7 nodes and checks that every proper subset of the constraints is satisfiable.

Whether a particular physical system realizes such a relation is a separate empirical question. A diagram of a triangle does not show that three magnets are coupled antiferromagnetically. The [modal application](MODALITY.md#what-gives-modality-positive-content) makes the same distinction between a supplied relation and evidence that a device implements it.

## Abstraction and universality

**Can we combine conditions after forgetting which case met each one?** Let f:X→Y describe cases in X, possibly treating several alike. For C⊆X, a description belongs to f(C) if *some* case with that description satisfies C. For any C,D⊆X we have

f(C ∩ D) ⊆ f(C) ∩ f(D).

On the left a single case satisfies both conditions. On the right the cases can differ. If f keeps only the date of an experiment, two lamps can each have lit on Tuesday without ever lighting together.

**Exact criterion.** The record f determines whether C holds exactly when the inclusion is an equality for **every** D⊆X. Suppose f determines C. For y in both images, take a case in D described by y. Some case described by y satisfies C, so this one does too. Conversely take D to be the complement of C. Equality forces their images to be disjoint, so cases with the same description agree on C. The proof ranges over subsets. A test for the complement need never be available.

This is the [saturation criterion](../../research/COORDINATION.md#prop-co1--exact-relational-empirical-descent-standard-t04) C=f⁻¹(f(C)) in another form. On the occupied image the abstract condition is uniquely f(C). Apply this test to the set of cases giving each answer and we obtain factorization. For a partial question, include whether it applies. A condition can be universal across the differences one abstraction removes and fail to survive a coarser one. Applying a preserved constraint to a new case requires grounds for the correspondence.

Dedekind's definition of the natural numbers (1888, §73) is the classic instance. It sets aside the special character of the elements, keeps their distinguishability, and attends only to the relations established by the ordering map. Dedekind calls the result a free creation of the human mind. SS accepts the abstraction but not that further description: the retained relations are not created by being abstracted. Physical universality classes are a scientific instance of the same pattern. Microscopically different systems share critical exponents because the renormalization-group analysis shows those exponents to be independent of the removed details, near the relevant fixed point (Wilson 1983). The universality stops where the analysis stops: away from criticality, the details matter again.

## Records, translation, composition and proof

**Records and forgetting.** A record r:X→A determines F exactly when ker r⊆ker F ([CRS1](../../research/COMPOSITIONAL_RECORD_SUFFICIENCY.md#exact-factorization)). Equal kernels support the same targets. Processing a record alone cannot recover distinctions it lost ([AI2](../../research/FACTORIZATION.md)). Memory can preserve a record after its source is gone. [Construction](#construction-and-unlimited-development) can introduce new organizations.

**Translation.** An adequate translation carries every table, domain and port together with the labels. It then preserves solutions, obstructions and query relations ([THM CO2](../../research/COORDINATION.md#thm-co2--adequate-diagram-transport)). Relabelling a port without carrying its tables can change the result (CM M10). For example, flipping one bit of the even-parity relation, while keeping the old table, produces the odd-parity relation. Goguen and Burstall's satisfaction condition (1992) states the general principle for logical systems: truth is invariant under a change of notation that is carried through consistently.

**Composition and the XOR example.** The triples satisfying x₁⊕x₂⊕x₃=0, those satisfying x₁⊕x₂⊕x₃=1 and the full three-bit cube have identical projections onto every pair. The restriction on the triple disappears. The coordination check verifies this for all proper projections of parity on 3 to 7 bits. By contrast, (x₁,x₂) and (x₂,x₃) recorded for the *same triple* determine its parity. Matching values of x₂ alone cannot establish that common origin. A record can also [settle F⊕G](../../research/QUESTION_DEFINABILITY.md#whole-query-firewall-no-go-qd5) without settling either term.

**Proof.** A derivation makes available a consequence that the premises already determine. Several properties must be kept apart. The existing [formal guide](RESULTS.md#what-the-formal-criterion-establishes) and [AI7](../../research/FACTORIZATION.md) separate the first four.

| Property | Question it answers | Example |
|---|---|---|
| Determinacy | Does the consequence hold, given the organization? | The parity of a specified million-bit string |
| Expressibility | Can a formula in a chosen language state it? | A parity formula in a language with modular counting |
| Computability | Does an algorithm compute it? | Parity is computable in linear time; the halting function, classically well defined, is not computable |
| Realizability | Is there an implemented procedure or physical instance? | A machine with enough memory to hold the string |
| Accessibility | Is it available to this inquirer now? | Only after the computation or proof has been carried out |

None of these properties entails the next. Surprise at a theorem reflects the investigator's expectations. It is not a separate measure of how accessible the consequence was, and it does not show the ontological status of the relation discovered. The halting example assumes classical logic; constructivists dispute that the function is determinate. That dispute is part of the question of logical pluralism below.

Developmental research supports the role given to records here. Core systems represent approximate magnitude and small sets (Feigenson, Dehaene and Spelke 2004). Exact arithmetic beyond small numbers is reported to depend on a learned symbolic system (Pica et al. 2004; Carey 2009). Pirahã speakers, whose language has no number words, matched exact quantities when the items stayed visible. Their performance fell when the task required remembering an exact quantity (Frank et al. 2008). The authors interpret number words as a cognitive technology for storing exact cardinality. These studies concern human cognition. They do not show that the constraints themselves depend on symbols.

## Construction and unlimited development

Mathematical activity constructs new organizations of relations: new definitions, axiom systems, extensions and generalizations. It also finds their necessary consequences. Defining a group is an act of construction. The Sylow theorems are consequences discovered once the definition is fixed. Invention and discovery apply to different aspects of the same activity. Lakatos's history of the Euler conjecture shows definitions being revised under the pressure of proofs and counterexamples (Lakatos 1976).

Development needs only locally sufficient content. A proof needs its premises, not an inventory of all mathematics. The repository already separates local sufficiency from global completeness. A factor on one support need not extend to a larger one ([NO-GO CRS3](../../research/COMPOSITIONAL_RECORD_SUFFICIENCY.md#exact-factorization)). Coarse existence need not lift to a finer carrier ([CO3, CM M16](../../research/COORDINATION.md#prop-co3--changing-carriers-without-selecting-representatives)). Four locally uniform parity contexts can have no global assignment ([E2E-B](../../research/COUNTERMODELS.md)).

The potential for mathematical development is unlimited: new organizations can always be constructed, and many existing ones can be extended or generalized. This does not require that every organization admit a consistent extension preserving all its relations. A complete theory has no consistent proper extension in its own language, and an algebraically closed field has no proper algebraic extension. Development can proceed by changing the language, weakening a relation or building a different organization. Nor does unlimited development require a completed totality of all mathematical structures, and standard results block one natural way of forming one. ZF-style set theories provide no set of all sets. No consistent, effectively axiomatized theory containing elementary arithmetic decides every arithmetic sentence (Gödel–Rosser). Linnebo and Shapiro (2019) give a precise potentialist account of infinity. SS does not adopt their modal framework, and it does not reject actual-infinite mathematics. The consequences of ZFC are definite constraints of that organization. What SS does not require is that all possible organizations together form one completed object.

## A common articulation of necessity, many structures, no single logic

Relative to a declared organization, a consequence is necessary when it holds in every admitted case ([modality](MODALITY.md#what-gives-modality-positive-content)). Diverse structures give diverse organizations and classes of cases. They do not require diverse kinds of necessity. Beall and Restall's generalized Tarski thesis has a similar form: an argument is valid when truth is preserved in every case of a given kind, and different kinds of case give different consequence relations (Beall and Restall 2006). Each logic preserves its own content: constructive content, relevance or classical truth.

The schema is a common way of articulating necessity, not a universal metalogic. It does not fix what counts as a case or how holding in a case is evaluated, and it does not fix which consequence relation results. Those vary with the organization. SS therefore posits neither a single correct logic nor a logic of logics, and no global mathematical system.

The schema is stated in a metalanguage that itself uses some logic. SS claims no logic-free standpoint. This is the same self-application as its universal scope without a [global perspective](OVERVIEW.md#universal-scope-without-a-global-perspective).

## The applicability of mathematics

**Wigner (1960)** called the appropriateness of mathematical language for physical law “a wonderful gift which we neither understand nor deserve”: concepts chosen for formal reasons later prove effective in physics.

A derivation preserves consequences of its premises. To use the result elsewhere we must establish which of those constraints hold there, over what range and with which idealizations. This work remains necessary after extensions, completions and changes of representation. An adequate correspondence explains how the inference transfers without positing two independent realities to be linked. Compare Bueno and Colyvan’s (2011) account of embedding, derivation and interpretation, and Pincock’s (2012) mapping account. Neither presupposes SS.

**Steiner (1998)** turns Wigner's puzzle into a question about discovery. Physicists sometimes chose theories by analogies of mathematical form that had no physical interpretation, and these strategies succeeded. Steiner argues that mathematical concepts are selected partly by human aesthetic and formal criteria, so their success suggests the world is specially suited to human cognition, against naturalism.

An attractive formal analogy can suggest a constraint to try. Its warrant in a new setting still depends on what the system realizes. How often these strategies succeed and why are questions about discovery.

- Formally attractive proposals also fail. Minimal SU(5) unification predicted proton decay at rates that searches have excluded (Super-Kamiokande, Abe et al. 2017). A count of successes without the failures does not measure reliability.
- Criteria such as symmetry, invariance, closure under operations and economy of generators favour content that stays fixed under removed differences and survives adequate translation. These criteria developed through problems, many of them physical (Lakatos 1976; Maddy 2007).

One further question remains: why does this world exhibit these particular constraints, such as these symmetries? It is a substantive physical question about particular organizations. Answering it requires physics, not an extra-structural ground. Asking why the world has any structure at all, with no contrast specified, has no identified content to answer; [absolute nothing](RELATIONS.md#absolute-nothing) is the limit of abstraction, not a specified alternative.

## Hard questions revisited

Does any classical problem, once existing substantive answers are taken into account, leave a well-defined problem that requires an extra-structural ground? SS does not replace those answers.

| Question | Existing resources used | What remains, and its kind |
|---|---|---|
| Unreasonable effectiveness | Abstraction and saturation; inferential and mapping accounts | Empirical: whether particular constraints are realized. Methodological: how reliable formally motivated strategies of discovery are |
| Benacerraf's epistemological problem (1973) | Knowledge of constraints realized in relations and of consequences of constructed organizations; developmental studies | Substantive: how particular competences arise. Under SS there is no causally isolated domain to contact, which answers the epistemic horn. The semantic horn returns: a uniform semantics for arithmetic truth is still owed. SS would supply it as truth in the constructed organization rather than reference to objects; whether that meets Benacerraf's demand is open |
| Benacerraf's identification problem (1965) | Q-test: whether 1∈3 holds differs between the von Neumann presentation (true) and the Zermelo presentation (false), although both have the same arithmetic relations, so it is not arithmetic content; no selector is warranted | None for arithmetic. Which presentation to use is a choice of representation |
| Rule-following (Wittgenstein 1953, §§185–242; Kripke 1982) | A finite past record does not determine a rule's extension (a Q-failure relative to that record). Kripke's sceptic also rejects dispositional and mental facts as fixing it, so the record is only the first step of the argument | Substantive: an account of correctness constituted by practices of correction, training and agreement. SS rejects the sceptic's demand for a fact beyond such relations; whether the relations of a practice suffice for normativity is the live dispute |
| Induction (Hume 1748, §IV pt. II; Goodman 1955, ch. III) | Past records do not determine the future, and green and grue share their records; inductive warrant comes from domain facts (Norton 2003) and transportability from explicit causal assumptions (Pearl and Bareinboim 2014) | A global, formal justification is not supplied; SS treats demanding one as an additional requirement that must state its content. Local warrants can be revised |
| Invention or discovery | Organizations are constructed; their consequences are discovered | No exclusive alternative |
| Objectivity | Consequences are invariant under adequate translation and checkable by anyone with the organization; applications are tested through correspondences | Substantive: adequacy of particular correspondences |
| Unity and incompleteness | Interpretations and translations between theories; incompleteness of effectively axiomatized theories | Open mathematics. Unity is relational and local, not a global system |
| Quine–Putnam indispensability (Putnam 1971; Colyvan 2001) | Indispensability shows that relational content is indispensable to physics. Field (1980) and Maddy (1992) contest the inference to abstract objects. Baker's (2005) explanatory version, the prime life cycles of cicadas, explains through a constraint on how cycles overlap | Under SS, indispensable relational content does not extend to objects with determinacy beyond it. Whether particular mathematical explanations are genuine stays open |
| Logical pluralism (Beall and Restall 2006) | A common articulation of necessity with several classes of cases; no universal metalogic | Substantive: which consequence relation fits a given domain |

**The strongest objections, examined.**

- *Unrealized structures.* Large-cardinal axioms describe structures with no known physical instance. Their content is the constraints of the organization constructed by the axioms and the logic. Their consequences are definite relative to that organization. An inscription of an axiom does not take on the properties it describes ([articulation and content](MODALITY.md#articulation-and-what-it-describes)). Some statements are undecided by ZFC, such as the continuum hypothesis. Whether they have a further definite truth value is a live dispute in set theory (Hamkins 2012). SS does not decide it. If such definiteness obtains, SS excludes an extra-structural ground for it: it would be a matter of further substantive relations.
- *Platonism with necessary objects.* The strongest rival grants that relations fix every mathematical truth. It adds abstract objects that exist necessarily, so nothing varies while the relations stay fixed. Q-factorization cannot decide this, because the added objects make no difference to any declared answer. SS excludes them insofar as their determinacy goes beyond relational content, as with the necessarily connected nonrelational ground answered in [the argument against a necessary ground](ARGUMENTS.md#against-a-necessary-ground). Benacerraf's identification problem shows that identity beyond relational position is fixed by no arithmetic content. This is not nominalism. Structures and positions in them are relational content, and a structure's independence of any particular system that exemplifies it is compatible with SS. Ante rem structuralism (Shapiro 1997) shares much of this. SS parts from it only if ante rem structures are given determinacy beyond their relations, and whether they are is a point of interpretation, not a settled conflict. A platonist who adds nonrelational identity must say what it contributes. An argument that such objects are indispensable is an external challenge to SS, not an internal obligation.
- *Circularity.* Saturation and kernels are themselves mathematics. The account is an articulation inside mathematics and practice, not a foundation laid from outside them. It derives no mathematics from something non-mathematical. The exclusion of a further ground is the SS commitment, defended philosophically, not a conclusion of the formal results.

**Verdict.** SS's exclusion of extra-structural mathematical determinacy is a philosophical commitment, defended in [the argument](ARGUMENTS.md#against-a-necessary-ground); this application neither weakens it to "no ground is needed" nor claims to prove it. The check here is narrower. After existing substantive answers are taken into account, does mathematics supply a well-defined problem that requires such a ground? In the cases examined, none was found, though empirical, mathematical and philosophical questions remain as listed. A specified contrast left unexplained after the relevant relations have been taken into account would be a challenge to SS, to be assessed on its merits.

## Predecessors and independent support

Dedekind, Wilson, Lakatos, Goguen and Burstall, the developmental studies of number, the inferential and mapping accounts of application, Norton, and Pearl and Bareinboim are discussed above where their results are used. Three further positions mark the boundaries of the view. Cassirer (1910/1923) treats concepts as relational functions rather than impoverished generic images; SS shares this without his critical idealism. Hellman (1989) gives a structuralism without mathematical objects, but at the price of primitive logical modality, which SS does not adopt. Maddy (1992; 2007) assesses mathematics through its practice; SS adds an explicit ontological commitment that her naturalism declines. These convergences support particular claims, not the whole position.
