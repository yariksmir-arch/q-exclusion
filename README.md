# Q-Exclusion

When the scientific account of a colour, a pain or a capacity has been given, is something still left over: a further fact of phenomenality, modality or grounding that the account has not touched? This project argues that nothing ontological is left over, and that the appearance of a remainder usually comes from the form of the question rather than from its subject matter.

**The starting point.** Inquiry begins with differences given in experience: colour, pain, remembered change, experienced action. Experience is primary access to determinacy. It is not a separate substance, a privileged first person or the cause of all other relations, and its articulations can be corrected. Scientific descriptions arise within this inquiry and can reshape later discrimination; their success does not make them the foundation of the determinacy through which they are built and checked.

**The position.** *Structural Sufficiency* (SS) holds that there is no ontological determinacy beyond substantive differences and relations. This is stronger than supervenience. SS excludes not only a remainder that could vary while the relations stay fixed, but also a nonrelational ground claimed to be necessarily connected to them. It requires neither a complete description nor a global perspective, and it does not begin by dividing relations into phenomenal and nonphenomenal kinds.

**The formal tool.** The project's name comes from the *Q-test*, a standard factorization criterion: an answer follows from a stated account exactly when it does not vary among cases the account treats as equal. A failed test shows that new content is needed relative to that account. It does not show that the content is nonstructural, and it does not prove SS. SS is defended by philosophical argument.

**The argument.** A proposed further ground either carries content of its own, in which case it is one more substantive difference to investigate, or it carries none. In that case nothing distinguishes it from the determinacy it is supposed to ground. Necessary connection cannot supply the missing difference, because two articulations of one determinacy are also necessarily connected. The argument rests on the principle that distinctness requires a difference. Haecceitists, primitivists about grounding and Russellian views on which acquaintance reveals intrinsic natures each reject a premise. They are SS's main opponents. The [argument](docs/public/ARGUMENTS.md) states the premises and their costs.

**What it yields.** The leftover question is replaced by definite ones: which differences and dependencies need explaining, what supports a capacity or counterfactual, and which circumstances bear on responsibility. These questions keep their full content under SS.

## Read

- **Philosopher, about an hour:** [the position](docs/public/OVERVIEW.md) → [the argument](docs/public/ARGUMENTS.md) → [objections and limits](docs/public/SCOPE.md) → [worked examples](docs/public/EXAMPLES.md).
- **Mathematician, two to three hours:** [formal guide and proof map](docs/public/RESULTS.md) → linked definitions, proofs and countermodels → [reproducibility](docs/public/REPRODUCIBILITY.md).

Applications, each self-contained:

- [Phenomenal structuralism](docs/public/PHENOMENAL_STRUCTURALISM.md): comparison with structuralist consciousness research; the Mary, novel-experience and lonely-experience objections.
- [Modality](docs/public/MODALITY.md): capacities, constraints and counterfactuals without a catalogue of possible worlds.
- [Open histories](docs/public/OPEN_HISTORIES.md): why SS does not entail that there is absolutely only one history, and why this is no argument for many worlds.
- [Normativity and agency](docs/public/NORMATIVITY.md): function, moral revision, control and responsibility.
- [Relations, absence, chance and levels](docs/public/RELATIONS.md): Bradley's regress, absolute nothing, negative facts, chance, composition, causal exclusion, emergence and grounding.
- [Mathematics](docs/public/MATHEMATICS.md): abstraction, mathematical necessity and the applicability of mathematics.

## Verify

With Python 3.12 and Windows PowerShell, from this repository root:

~~~powershell
python -B research/regression/canonical_regression.py
python -B research/verification/open_histories_check.py
python -B research/verification/verify_public.py
~~~

No package, dataset, account or service is required. See [reproducibility](docs/public/REPRODUCIBILITY.md) for the remaining suites, archive reconstruction and CI. Finite checks are not proofs of general claims.

## Licensing

Copyright © 2026 Yaroslav Vyacheslavovich Smirnov (Смирнов Ярослав Вячеславович).

Software and configuration: [MIT](LICENSE). Research text, documentation and metadata: [CC BY 4.0](LICENSE-CONTENT.md). Third-party materials keep their own terms; see [NOTICE.md](NOTICE.md).
