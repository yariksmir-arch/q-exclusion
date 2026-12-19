# Q-Exclusion

Each of two lamps can light. Can they light together?

One switch powers the left lamp, the right lamp or neither. List the states of each lamp separately and both lists say *off, on*. Combining them freely gives a fourth state. Where did it come from?

The lists left out the connection. We still have to explain how the switch works. Once we have, what further mechanism would be needed to exclude the fourth state?

This project asks a related question about an experience, a history or a thing. Once we have accounted for what holds it together, is there a further fact of unity to explain?

**Structural Sufficiency (SS)** holds that there is no ontological determinacy beyond substantive differences and relations. Even a further nonrelational ground necessarily tied to them would be an addition. This is stronger than supervenience. The [argument](docs/public/ARGUMENTS.md) asks what distinguishes such a ground from what it grounds. If a further dependence is specified, it belongs to the relations to be explained. If nothing distinguishes the proposed addition, calling it necessary cannot supply the difference. Defenders of primitive identity, primitive grounding and intrinsic qualities can challenge these steps.

**The starting point** is experience. Consider a pain, a remembered change or one grey looking darker beside another. How we articulate these differences is fallible. Science can correct us and change what we can distinguish. This starting point requires neither a privileged observer nor a complete view of all relations.

**The Q-test** asks what an account retains. A given account determines an answer exactly when cases it treats alike give the same answer. This standard [factorization criterion](docs/public/MATHEMATICS.md#abstraction-and-universality) can expose a lost distinction. It cannot prove SS or decide which relations actually obtain.

## Read

- **Philosopher, about an hour:** [the position](docs/public/OVERVIEW.md) → [the argument](docs/public/ARGUMENTS.md) → [objections and limits](docs/public/SCOPE.md) → [worked examples](docs/public/EXAMPLES.md).
- **Mathematician, two to three hours:** [formal guide and proof map](docs/public/RESULTS.md) → linked definitions, proofs and countermodels → [reproducibility](docs/public/REPRODUCIBILITY.md).

Applications, each self-contained:

- [Phenomenal structuralism](docs/public/PHENOMENAL_STRUCTURALISM.md) asks what experiencing things together tells us about subjects and examines three objections.
- [Modality](docs/public/MODALITY.md): capacities, constraints and counterfactuals without a catalogue of possible worlds.
- [Open histories](docs/public/OPEN_HISTORIES.md) asks what makes a history one and whether counting histories can count observers.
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
