# Mathematics, Abstraction and Structural Necessity

**Status: philosophical application conditional on Structural Sufficiency (SS), using existing results.** No new theorem, formal module or physical claim is introduced. Every formal statement below is standard mathematics, used through results already in this repository. [Sources and reading locations](BIBLIOGRAPHY.md#mathematics-abstraction-and-applicability) identify the cited texts. Agreement with them supports particular claims. It does not prove SS or make those authors proponents of SS.

## Main claim

Mathematics results from abstracting away the local specifics of content. This lets universal relations and constraints be identified. Mathematical structures, mathematical constraints and mathematical activity have different roles. They do not form independent ontological domains.

- A **constraint** is a substantive restriction on how relations can combine. It is realized in relations and does not require prior mathematical articulation.
- A **structure** is an articulated organization of relations: a definition, a presentation or an axiom system together with what it excludes.
- **Activity** covers constructing, recording, translating, composing and proving. It changes what can be articulated, used and accessed.

Under SS there is no additional ontological determinacy in mathematics beyond substantive differences and relations. This excludes abstract objects or necessity-makers whose identity goes beyond relational content, even if they are claimed to exist necessarily and never to vary with the relations. Mathematical necessity is a feature of how consequences depend on an organization. It is not a separate entity. This is the SS commitment applied to mathematics, not a result derived from the mathematics below.

## Constraints present before articulation

Three Ising spins on a triangle with pairwise antiferromagnetic couplings cannot satisfy all three couplings at once. Twenty-three counters cannot be split into two equal piles. A cycle of agreement constraints containing an odd number of “differ” links has no consistent assignment. These restrictions hold for the specified organization whether or not anyone writes them down. The [finite example](EXAMPLES.md#independent-constraints-can-correct-an-answer) a=b, b=c, c≠a is the smallest instance. The existing [coordination check](../../research/verification/coordination_check.py) runs such cycles with 3 to 7 nodes and checks that every proper subset of the constraints is satisfiable.

Whether a particular physical system realizes such a relation is a separate empirical question. A diagram of a triangle does not show that three magnets are coupled antiferromagnetically. The [modal application](MODALITY.md#what-gives-modality-positive-content) makes the same distinction between a supplied relation and evidence that a device implements it.

## Abstraction and universality

Abstraction removes some distinctions and keeps others. In this repository it is represented by a map f:X→Y that identifies elements differing only in removed respects. Constraints are represented by subsets C⊆X.

**Factorization criterion (standard; [PROP CO1](../../research/COORDINATION.md#prop-co1--exact-relational-empirical-descent-standard-t04) and T0).** C is expressible at the abstract level exactly when C=f⁻¹(f(C)), meaning membership in C is constant on every f-fibre. In that case f(C) is the unique abstract constraint on the occupied image. When the equation fails, f(C) is only an existential weakening: f⁻¹(f(C)) strictly contains C. Countermodel CM M14 (X={0,1}, f constant, C={0}) shows that the image of a constraint can be nonempty even though membership does not descend.

Three consequences follow.

1. **Universality is relative.** A constraint is universal for a class of realizations when it is independent of the differences that f removes. The same C can be saturated for one abstraction and fail for a coarser one. Universality is not an absolute property of content.
2. **Losing specifics is compatible with keeping a constraint.** Abstraction always loses content: the distinctions removed by f are no longer available at the abstract level. That loss is compatible with keeping a specific constraint. If C is saturated and f(C) is a proper subset of im f, the abstract constraint still excludes something. The local specifics are gone and the restriction remains. An unsaturated C has no exact abstract counterpart; it is lost along with the specifics.
3. **New cases.** Any realization whose relevant differences fall within the fibres of f satisfies f(C) whenever it satisfies the retained conditions. Recognizing such a case requires establishing the correspondence.

Dedekind's definition of the natural numbers (1888, §73) is the classic instance. It sets aside the special character of the elements, keeps their distinguishability, and attends only to the relations established by the ordering map. Dedekind calls the result a free creation of the human mind. SS accepts the abstraction but not that further description: the retained relations are not created by being abstracted. Physical universality classes are a scientific instance of the same pattern. Microscopically different systems share critical exponents because the renormalization-group analysis shows those exponents to be independent of the removed details, near the relevant fixed point (Wilson 1983). The universality stops where the analysis stops: away from criticality, the details matter again.

## Records, translation, composition and proof

Recording, forgetting, translating, composing and proving change the **accessibility** of mathematical content. They do not create the dependencies they make available. Construction is different: it introduces new organizations, discussed [below](#construction-and-unlimited-development). Once an organization is constructed, its consequences are fixed by it.

**Records and forgetting.** A record r:X→A supports a target F exactly when ker r⊆ker F ([CRS1](../../research/COMPOSITIONAL_RECORD_SUFFICIENCY.md#exact-factorization)). Two records with equal kernels therefore support exactly the same targets, whatever their notation. Forgetting composes a record with a non-injective map. Processing downstream cannot undo the loss; recovering it requires new access ([AI2](../../research/ARTICULATION_CALCULUS.md)). Memory keeps a record available after its source is gone.

**Translation.** An adequate translation carries every table, domain and port together with the labels. It then preserves solutions, obstructions and query relations ([THM CO2](../../research/COORDINATION.md#thm-co2--adequate-diagram-transport)). Relabelling a port without carrying its tables can change the result (CM M10). For example, flipping one bit of the even-parity relation, while keeping the old table, produces the odd-parity relation. Goguen and Burstall's satisfaction condition (1992) states the general principle for logical systems: truth is invariant under a change of notation that is carried through consistently.

**Composition and the XOR example.** Let P⊆{0,1}³ contain the triples with x₁⊕x₂⊕x₃=0. Every projection of P onto two coordinates is all of {0,1}², and the same holds for its complement and for the whole cube. Binary tables therefore cannot distinguish the joint constraint from its negation or from no constraint at all. Relative to the binary data, the joint constraint needs new content (coordination M4). The existing check verifies the general version, that n-ary parity is invisible in every proper projection, for n=3 to 7. A record of one instance is different. Given (x₁,x₂) and (x₂,x₃) with an agreed shared port x₂, the triple and its parity are determined. Coordinated records keep joint content that pooled marginal tables lose. The [whole-query firewall](../../research/QUESTION_DEFINABILITY.md#whole-query-firewall-no-go-qd5) is the same phenomenon for questions: F⊕G can be determined even when neither F nor G is.

**Proof.** A derivation makes available a consequence that the premises already determine. Several properties must be kept apart. The existing [formal guide](RESULTS.md#what-the-formal-criterion-establishes) and [AI7](../../research/ARTICULATION_CALCULUS.md) separate the first four.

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

The potential for mathematical development is unlimited: new organizations can always be constructed, and many existing ones can be extended or generalized. This does not require that every organization admit a consistent extension preserving all its relations. A complete theory has no consistent proper extension in its own language, and an algebraically closed field has no proper algebraic extension. Development can proceed by changing the language, weakening a relation or building a different organization. Unlimited development also does not require a completed totality of all mathematical structures. Standard results also block one natural way of forming such a totality. ZF-style set theories provide no set of all sets. No consistent, effectively axiomatized theory containing elementary arithmetic decides every arithmetic sentence (Gödel–Rosser). Linnebo and Shapiro (2019) give a precise potentialist account of infinity. SS does not adopt their modal framework, and it does not reject actual-infinite mathematics. The consequences of ZFC are definite constraints of that organization. What SS does not require is that all possible organizations together form one completed object.

## A common articulation of necessity, many structures, no single logic

Relative to a declared organization, a consequence is necessary when it holds in every admitted case ([modality](MODALITY.md#what-gives-modality-positive-content)). Diverse structures give diverse organizations and classes of cases. They do not require diverse kinds of necessity. Beall and Restall's generalized Tarski thesis has a similar form: an argument is valid when truth is preserved in every case of a given kind, and different kinds of case give different consequence relations (Beall and Restall 2006). Each logic preserves its own content: constructive content, relevance or classical truth.

The schema is a common way of articulating necessity, not a universal metalogic. It does not fix what counts as a case or how holding in a case is evaluated, and it does not fix which consequence relation results. Those vary with the organization. SS therefore posits neither a single correct logic nor a logic of logics, and no global mathematical system.

The schema is stated in a metalanguage that itself uses some logic. SS claims no logic-free standpoint. This is the same self-application as its universal scope without a [global perspective](OVERVIEW.md#why-universal-scope-requires-no-global-perspective).

## The applicability of mathematics

**Wigner (1960)** called the appropriateness of mathematical language for physical law “a wonderful gift which we neither understand nor deserve”: concepts chosen for formal reasons later prove effective in physics.

On the account above, a mathematical generalization keeps a constraint while abstracting from how it is realized. Finding the same constraint in another physical organization is then not a separate ontological problem. Being surprised by it is like extracting the common content of several concepts and then being surprised to find it again in a new case that falls under the generalization. The same holds for structures reached through further formal transformations, such as extension, completion or changes of representation. Adequate derivations and translations preserve the consequences of the retained constraints. Applying the resulting structure requires a concrete correspondence with the target system. It does not require an explanation of how two independent realities are linked. This matches the inferential conception of Bueno and Colyvan (2011): embed the empirical setting in mathematics, derive, then interpret the result back. It also matches mapping accounts (Pincock 2012). Neither account depends on SS.

The empirical questions remain fully in place. Does this system realize the constraint? Over what range? With which idealizations? These are questions about particular models, and they are answered by evidence. An inappropriate correspondence fails. The account explains why correct correspondences can work. It does not guarantee that any proposed correspondence is correct.

**Steiner (1998)** turns Wigner's puzzle into a question about discovery. Physicists sometimes chose theories by analogies of mathematical form that had no physical interpretation, and these strategies succeeded. Steiner argues that mathematical concepts are selected partly by human aesthetic and formal criteria, so their success suggests the world is specially suited to human cognition, against naturalism.

SS's answer does not depend on how often such strategies succeed. A structure reached by formal motivation applies only where it keeps content that a physical organization also realizes, namely constraints preserved through abstraction and adequate derivation. How the structure was chosen does not change what it keeps. When that content is found in a new organization, a case has been recognized as falling under it, and the recognition rests on a concrete correspondence. Explaining it does not require a relation between two independent realities, whatever route led the investigator to the structure.

What remains of Steiner's question is methodological: how reliable are formally motivated strategies of discovery, and why? This is a substantive question about research methods, and it stays open as one. Several considerations bear on it. They inform the assessment of methods, not the ontological answer:

- Formally attractive proposals also fail. Minimal SU(5) unification predicted proton decay at rates that searches have excluded (Super-Kamiokande, Abe et al. 2017). A count of successes without the failures does not measure reliability.
- Criteria such as symmetry, invariance, closure under operations and economy of generators favour content that stays fixed under removed differences and survives adequate translation. These criteria developed through problems, many of them physical (Lakatos 1976; Maddy 2007).

One further question remains: why does this world exhibit these particular constraints, such as these symmetries? It is a substantive physical question about particular organizations. Answering it requires physics, not an extra-structural ground. Asking why the world has any structure at all, with no contrast specified, has no identified content to answer; [absolute nothing](RELATIONS.md#absolute-nothing) is the limit of abstraction, not a specified alternative. The surprise of discovery belongs to the investigator's expectations and available routes. It does not reveal the ontological status of what was found.

## Hard questions revisited

The aim is to check whether existing substantive answers leave behind a well-defined problem that requires an extra-structural ground. SS does not replace those answers. The table states what each question looks like after they are taken into account.

| Question | Existing resources used | What remains, and its kind |
|---|---|---|
| Unreasonable effectiveness | Abstraction and saturation; inferential and mapping accounts | Empirical: whether particular constraints are realized. Methodological: how reliable formally motivated strategies of discovery are |
| Benacerraf's epistemological problem (1973) | Knowledge of constraints realized in relations and of consequences of constructed organizations; developmental studies | Substantive: how particular competences arise. Under SS there is no causally isolated domain to contact, so the dilemma loses its second horn |
| Benacerraf's identification problem (1965) | Q-test: whether 1∈3 holds differs between the von Neumann presentation (true) and the Zermelo presentation (false), although both have the same arithmetic relations, so it is not arithmetic content; no selector is warranted | None for arithmetic. Which presentation to use is a choice of representation |
| Rule-following (Wittgenstein 1953, §§185–242; Kripke 1982) | A finite past record does not determine a rule's extension (a Q-failure relative to that record); correctness is constituted by practices of correction, training and agreement | Substantive: an account of correctness in particular practices. The sceptical conclusion that there is no fact at all does not follow from a single record failing to determine one |
| Induction (Hume 1748, §IV pt. II; Goodman 1955, ch. III) | Past records do not determine the future, and green and grue share their records; inductive warrant comes from domain facts (Norton 2003) and transportability from explicit causal assumptions (Pearl and Bareinboim 2014) | A global, formal justification is not supplied; SS treats demanding one as an additional requirement that must state its content. Local warrants can be revised |
| Invention or discovery | Organizations are constructed; their consequences are discovered | No exclusive alternative |
| Objectivity | Consequences are invariant under adequate translation and checkable by anyone with the organization; applications are tested through correspondences | Substantive: adequacy of particular correspondences |
| Unity and incompleteness | Interpretations and translations between theories; incompleteness of effectively axiomatized theories | Open mathematics. Unity is relational and local, not a global system |
| Quine–Putnam indispensability (Putnam 1971; Colyvan 2001) | Indispensability shows that relational content is indispensable to physics. Field (1980) and Maddy (1992) contest the inference to abstract objects. Baker's (2005) explanatory version, the prime life cycles of cicadas, explains through a constraint on how cycles overlap | Under SS, indispensable relational content does not extend to objects with determinacy beyond it. Whether particular mathematical explanations are genuine stays open |
| Logical pluralism (Beall and Restall 2006) | A common articulation of necessity with several classes of cases; no universal metalogic | Substantive: which consequence relation fits a given domain |

**The strongest objections, examined.**

- *Unrealized structures.* Large-cardinal axioms describe structures with no known physical instance. Their content is the constraints of the organization constructed by the axioms and the logic. Their consequences are definite relative to that organization. An inscription of an axiom does not take on the properties it describes ([articulation and content](MODALITY.md#articulation-and-what-it-describes)). Some statements are undecided by ZFC, such as the continuum hypothesis. Whether they have a further definite truth value is a live dispute in set theory (Hamkins 2012). SS does not decide it. If such definiteness obtains, SS excludes an extra-structural ground for it: it would be a matter of further substantive relations.
- *Platonism with necessary objects.* The strongest rival grants that relations fix every mathematical truth. It adds abstract objects that exist necessarily, so nothing varies while the relations stay fixed. Q-factorization cannot decide this, because the added objects make no difference to any declared answer. SS excludes them all the same, as with the necessarily connected nonrelational ground discussed under [Russellian monism](SCOPE.md#strong-objections). Benacerraf's identification problem shows that identity beyond relational position is fixed by no arithmetic content. Ante rem structuralism (Shapiro 1997) treats objects as positions in structures and largely converges with SS, though SS does not adopt its ontology of abstract structures. A platonist who adds nonrelational identity must say what it contributes. An argument that such objects are indispensable is an external challenge to SS, not an internal obligation.
- *Circularity.* Saturation and kernels are themselves mathematics. The account is an articulation inside mathematics and practice, not a foundation laid from outside them. It derives no mathematics from something non-mathematical. The exclusion of a further ground is the SS commitment, defended philosophically, not a conclusion of the formal results.
- *Necessity as a hidden entity.* Calling the dependency “necessary” names its form: the consequence holds in every admitted case of a stated organization. SS excludes not only a necessity that could vary while the organization stays fixed but also a necessarily connected bearer or source of necessity beyond the organization.

**Verdict.** Two levels must be kept apart. SS's exclusion of extra-structural mathematical determinacy is a philosophical commitment. This application neither weakens it to "no ground is needed" nor claims to prove it. The independent check asks something narrower: does mathematics, after existing substantive answers are taken into account, supply a well-defined problem that requires such a ground and so counts against SS? In the cases examined, no such problem was found. Substantive empirical, mathematical and philosophical questions remain, as listed in the table. The check is a finding across the cases examined, not a proof that no such problem can arise. A specified contrast left unexplained after the relevant relations have been taken into account would be an external challenge to SS. It would have to be assessed on its merits. It would not be an internal obligation to add a ground.

## Predecessors and independent support

Independent work in philosophy, mathematics and empirical science converges with particular claims made here. That convergence supports those claims. It is not a negative result about novelty, and it is not a proof of the whole position.

| Source | Convergent point | Difference from SS |
|---|---|---|
| Dedekind (1888) | Abstraction from the nature of the elements while keeping their relations | SS rejects the description of the result as a free creation of the mind |
| Cassirer (1910/1923) | Concepts as relational functions rather than impoverished generic images | SS does not adopt his critical idealism |
| Benacerraf (1965; 1973) | Identification and access problems | SS treats identification as a representation choice and access as relational |
| Hellman (1989) | Structuralism without mathematical objects | SS does not adopt his primitive logical modality |
| Shapiro (1997) | Objects as positions in structures | SS does not adopt an ontology of abstract ante rem structures |
| Lakatos (1976) | Development of concepts through proof and counterexample | SS makes no general claim about method |
| Maddy (1992; 2007) | Practice-based, naturalistic assessment | SS makes an explicit ontological commitment |
| Goguen and Burstall (1992) | Truth preserved under change of notation | A formal model theory, not an ontology |
| Linnebo and Shapiro (2019) | Potential infinity made precise | SS adopts no modal framework of its own |
| Wilson (1983) | Universality explained by independence from removed details | A physical-mathematical result limited to its scope |
| Feigenson, Dehaene and Spelke (2004); Pica et al. (2004); Carey (2009); Frank et al. (2008) | Symbols, records and memory shape access to exact number | Findings about human cognition, not about the constraints |
| Bueno and Colyvan (2011); Bueno and French (2018) | Application through embedding, derivation and interpretation | Accounts of application, neutral on SS |
| Norton (2003) | Induction licensed by material facts | A theory of induction only |
| Pearl and Bareinboim (2014); Bareinboim and Pearl (2016) | Transfer licensed by explicit assumptions about what two settings share | A causal formalism, not a premise of SS |

## Audit

- **Mathematical.** Saturation, kernel factorization, transport, parity projections, incompleteness and uncomputability are standard. Repository identifiers locate where these results are used. They are not new SS theorems. The XOR claims are checked by the existing coordination suite.
- **Semantic and Q-audit.** Universality is relative to an abstraction. Losing local specifics is compatible with keeping a specific constraint. Necessity is the form of a dependency, and its common articulation is not a universal metalogic. Unlimited development neither means that every organization can be consistently extended nor requires a completed infinite whole. Determinacy is distinct from accessibility. The SS exclusion is a commitment, and the finding that no counter-problem arose is not a proof that none can.
- **Representation.** No presentation of numbers or structures is chosen as the true one (Benacerraf row). Translations preserve content only when carried through adequately (CO2, CM M10).

Q checks determination relative to supplied content. SS adds the conditional exclusion of additional ontological determinacy, including a necessarily connected nonrelational ground. This application organizes existing answers; it does not replace philosophy of mathematics or physics.
