# Factorization, access and the word "articulation"

Status: KNOWN mathematics plus one `RECOGNITION THEOREM` (AF) on what the
word "articulation" contributes; no core change or new primitive. Replaces the
former articulation calculus and model zoo; labels AI1–AI7 are kept. Check:
`python -B research/regression/factorization_check.py` (stdlib), 7975
separately counted assertions; kernel and rational checks exact, entropy
checks in floats (tolerance 1e-10). Fixture maps are not available probes.

## Declared types

**DEF AI-D1.** X is a finite declared structural/discriminability carrier,
represented at L0; never raw phenomenality. A:X→Z and a finite family
F_i:X→Y_i are total maps on the stated support, with explicit failure tags
when totalizing declared partial procedures. Coding alphabets are chosen
interface data. Concrete procedures are L1; their maps are L2 only after the
raw input/output empirical descent squares; otherwise maps are L0 diagnostics,
not available records. Kernels and quotients are unique relative to these
inputs, up to adequate transport. If X is itself an empirical quotient,
representatives must give well-defined A and F_i on it. No carrier or target
repertoire is inferred from interpretation.

## AF — what "articulation" names

**DEFINITION AF-D (descriptive, not core).** An *articulation* is a specified
relation (record, readout, report, concept, theory or measurement) considered
for what it retains of a declared support. It is not a primitive. Every
explanatory use of the word in this corpus is carried by one of three
existing items:

1. *what it retains*: the factorizations it admits (AI1; partial maps AF2;
   set-valued processes BCS3; stochastic maps, garbling order);
2. *whether it is available*: a realizing route in a declared grammar (AI7,
   RR4–7);
3. *whether it adds distinctions*: a change of support or interface (AI2,
   EA-A3, CC5–7), which is not a factorization (AF4).

There is no universal split between articulating and articulated: a record is
a declared port of one composed process (AI-D4) whose output can enter further
composition (AI7). Where the line matters, specified production, execution or
correction relations draw it.

**THM AF1 — two maps from one support (standard).** For total A:X→Z and
B:X→W on a declared X: some d:im A→W satisfies B=d∘A iff ker A⊆ker B, and d is
then unique; a bijection h:im A→im B with B=h∘A exists iff ker A=ker B. The
pair (A,B) is a function of x in every case, comparable kernels or not.

Proof: the first claim is AI1. If the kernels are equal, the factor d is
injective, and it is onto im B because every B-value is attained; if h is
injective, h(A(x))=h(A(y)) forces A(x)=A(y), so ker B⊆ker A. The check
enumerates all partition pairs on 1–4 points (765 assertions, by brute-force
search for factors, not by AI1).

Interpretation, used in [the argument](../docs/public/ARGUMENTS.md#against-a-necessary-ground),
as an extensional analogue only: co-determination holds for every pair of
maps on one support, so it cannot witness that one of them is something
additional, and for total deterministic maps only kernel difference
distinguishes what they retain (for stochastic maps the equivalence is mutual
garbling, AF2). A factor shows determination on the declared support, not
necessity or grounding; a modal reading needs its own justified comparison
class (SS_MODALITY). An opponent who denies that a ground is a function on any
support rejects the analogue, so it illustrates P1 and does not prove it.

**PROP AF2 — retained content beyond total functions (known).** What a
process retains is its factorization order in the category of such processes.
It reduces to kernel inclusion only for total functions.

- *Partial maps:* for a descended record r:S→L, a partial update u:S⇀S has
  a factor ū with ū r=r u on im r iff dom u is r-saturated and r u is constant
  on each enabled r-fibre (T0.4, CMQ7); necessity applies the factor to equal
  record values, including definedness, and sufficiency reads one output and
  one domain flag per value. Witnesses: r(0)=r(1) with u enabled only at 0;
  r=(0,0,1) with u(0)=0, u(1)=2. One support point hides such failures.
- *Relations:* take total relations R:X→Z with nonempty values and total
  decoders. A target is determined by every single outcome z iff it is
  constant on each R⁻¹(z), hence on the connected components of these
  overlapping sets; it is determined by the complete outcome set iff it
  factors through x↦R(x). Witness: a↦{1}, b↦{1,2}, c↦{2}. Only constant
  targets are determined by single outcomes, yet x↦R(x) is injective and
  outcome 2 excludes a. The cover {{a,b},{b,c}} is not a partition; the content
  of a set-valued process is its image map (BCS3). Unrestricted relational
  composition matches neither reading: with R(x)={u,v}, R(y)={v,w} and a
  partial decoder discarding v, D∘R separates x and y although outcome v
  cannot.
- *Stochastic maps (optional, AI-D2):* rows Z=((1,0),(½,½)) and
  S=((¾,¼),(¼,¾)). Each separates the two inputs, so their kernels are equal.
  Neither is a garbling of the other: both matrices are invertible, so the
  unique candidate garbling Z⁻¹S (resp. S⁻¹Z) is checked and has a negative
  entry. Z certifies input 1 with zero error at its second output; S cannot. S has
  minimax guessing error ¼, since for any rule (a,b) its errors satisfy
  e₀+e₁=1−(a−b)/2≥½; for any rule of Z guessing 0 with probabilities
  (a,b) at the two outputs, the errors e₀=1−a and e₁=(a+b)/2 satisfy
  e₀+2e₁=1+b≥1, so max(e₀,e₁)≥⅓. Equal kernels, incomparable content
  (Blackwell 1953; [stochastic comparison](INTERFACE_QUESTIONS.md#statistical-experiments-distinct-optional-input)).
- *Dynamics and operations:* target sufficiency (AI1) does not give a factor
  of the dynamics (T0.4/T0.5, CMQ7). Branching uses powerset-image descent
  (BCS3), which need not coincide with trace sufficiency (BCS5).
- *Local factorizations:* agreement on overlaps is a separate condition
  (CRS10, NO-GO CRS3); local factors can fail to glue (E2E-B parity contexts).

**PROP AF3 — one factorization, different organizations (known).** The
retained-source writer w(x)=(x,A(x)) and the destructive writer
v(x)=(⊥,A(x)) have the same record projection A. w is injective; ker v=ker A.
For uniform pairs with A=i, the target j factors through w and not through v.
Factorization of a result does not fix the organization realizing it;
retention, reuse and cost (EA-M3, EA-M5) are further relations, not a residue.

**NO-GO AF4 — construction is not a factorization of the old support.**
Every downstream map satisfies ker A⊆ker(B∘A) (AI2), so no processing of an
output adds distinctions. Refinement needs a new probe, and a changed support
or interface can give quotients incomparable with the old ones (EA-A3;
competing families below). A construction can be represented as a
factorization only of an enriched support that already contains the new
distinctions; the passage from the old support to it is the change of AF-D
item 3. Q-audit: requiring one fixed support to represent every construction
would need a carrier of all future distinctions, a global completion excluded
by the frozen core; the enriched-support representation imports no Q but no
longer presents construction as factorization of what was given. Hence new
access (EA-M4: the immediate repertoire changes, the full contextual closure
does not) differs from new content (the closure quotient changes; `NEW THEORY
REQUIRED` relative to the old account).

**Verdict.** "Articulation = factorization" holds for what an articulation
retains (AF1; AF2 in the appropriate category) and fails for how it is
realized (AF3) and for construction relative to a given support (AF4).

## Static and operational sufficiency

**PROP AI1 — image factorization.** F=d∘A with d:im A→Y iff ker A⊆ker F. The
factor is unique on im A; no extension over unused Z labels is asserted.
Define theta_F=⋂_i ker F_i and q_F:X→X/theta_F. A preserves every F_i iff
q_F=s∘A for a unique surjection s:im A→X/theta_F, so q_F is the coarsest
static sufficient articulation. For a refinement of an existing A the
diagnostic minimum is ker A∩theta_F. Proof: equal A-values must have equal
target values; conversely each image value has a unique common target tuple.
Surjectivity gives uniqueness without a selected representative (T0.3,
CRS1/2/5, CMQ4).

**PROP AI2 — kernel order.** For declared B:Z→W, ker A⊆ker(B∘A); a target
failing AI1 cannot be recovered by downstream forgetting. An independently
available, jointly executable descended probe H:X→O gives
ker(A,H)=ker A∩ker H: restoration uses new access, not inversion of A.
Increasing a fixed-semantics target family refines theta_F (CMQ6). Bijective A
preserves every target. Support expansion requires a new kernel test on the
expanded support (CRS10); local factors need not agree on overlaps.

**PROP AI3 — operational universal property.** For declared finite-arity
partial operations and Boolean relations K with T0.5 strong stability (domains
saturated, outputs class-invariant, relations product-fibre invariant),
C_K(theta_F) is the greatest K-stable equivalence below theta_F. Any statically
sufficient K-stable record kernel lies below it, so its image maps onto this
operational quotient, which is mathematical, not an implemented record. If A
must also be preserved, use C_K(ker A∩theta_F). This is T0.5 plus CMQ4.
Available realization still requires RR4–7/CRS7 sound separating probes and
their actual closure; recursive updates need CMQ7 domain saturation and
record-output invariance; unrelated protocol composition needs CPC5. Static
sufficiency implies none of these.

## Optional probability interface

**DEF AI-D2.** Independently declare p:X→[0,1], Σp=1, on nonempty finite X,
with S=supp p. It is optional interface data (L1 assignment, L2 only with its
own descended interface), not derived from frequencies. Transport includes
pushforward of p. Logarithms are base 2.

**PROP AI4 — conditional entropy.** H_p(F(X)|A(X))=0 iff
ker(A|S)⊆ker(F|S). Structural factorization on X is therefore equivalent to
zero conditional entropy for every p on X, and for any one full-support p;
a conflicting pair given positive mass refutes the universal claim. For
W=B(A(X)), H_p(F|W)≥H_p(F|A); for Z+=(A(X),H(X)), H_p(F|Z+)≤H_p(F|A), by the
chain rule and nonnegativity. Equality in the first means conditional
independence of F and A given W on this support, not recoverability of A.

**PROP AI5 — fibre bound.** H_p(X|A(X))≤Σ_z p(A=z) log₂|A⁻¹(z)∩S|, with
equality iff p conditioned on every positive-mass fibre is uniform (entropy on
n points is at most log₂n, with equality exactly at uniformity). Zero-mass
fibres contribute nothing.

"Q-descent = distribution-free zero-error sufficiency" is exact only for the
specified set-level forgetful map: A=U, F total with equality as target
comparison, a finite nonempty carrier, all extensions tested. It is not an
identity between Q-exclusion and generic statistical sufficiency.
Groupoid coherence (RD3b), partial domains and quotient target equality keep
their separate tests. Descent failure means additional content is required,
not that F does not exist.

## Retained source and controller access

**DEF AI-D4.** A finite L1 record-writing interface declares generation,
readout, controller input ports and actual composition grammar. A
retained-source implementation is w(x)=(x,A(x)). The product names subsystem
ports of one procedure diagram, not a global world carrier; non-destructive
retention is an assumption of this implementation.

**PROP AI6 — retained-source identity.** w is injective with π_Xw=id_X, while
π_Zw=A can be lossy; on optional p, H_p(w(X))=H_p(X). No physical
reversibility, thermodynamic conclusion or available inverse procedure follows
from this identity.

**PROP AI7 — scoped access criterion.** Fix declared controller grammars
G₀⊆G₁ with executable record-only decoders D_G. A deterministic record-only
controller realizes F exactly when some d∈D_G satisfies d∘A=F. So
ker A⊆ker F is necessary, and sufficient only when the factor is available
with its routing. If G₀ has no route to F and G₁ supplies write/read/decoder
composition realizing it, F gains controller accessibility while exact-data
distinctions along the retained-source graph do not increase (AI6). The route
is new interface content, not recovered from the old reduct. A new route, a
new question and a new source interaction are different changes.

For an empirical no-gain statement, fix the complete old contextual source
profile s:X→V, retain all old readouts, and include all new contextual probes
P'. The source quotient is unchanged iff each P' is ker s-constant; adding A
alone requires ker s⊆ker A. Sound seeds are insufficient if their closure
splits a class (RR/T0 quotient-versus-signature separation). Injectivity of w
does not establish empirical no-gain; operational signature, routes or costs
can change with equal quotient carriers. Combined access (A,H) needs concrete,
descended joint readout; reuse needs CMQ7; nondeterministic policies keep BCS
codomain distinctions. Self, agency and consciousness supply no theorem here.

## Countermodels and finite blocks

| Witness | Data | Verdict |
|---|---|---|
| Bijection | X={0,1,2,3}, A(x)=3−x | ker A is equality; all targets kept |
| Equal entropy | Uniform bit pairs, A=i, B=j | H(X\|A)=H(X\|B)=1; i factors only through A, j only through B |
| New probe | Joint (i,j) | j restored only by added j access |
| Zero mass | X={0,1}, A constant, F=id, p=(1,0) | H(F\|A)=0, all-X descent fails |
| Support expansion | Same maps, S={0} enlarged | Support factor fails on expansion |
| Reweighting | Constant A, F=id, p=(.5,.5) vs (.9,.1) | Same kernel, different entropy |
| Retained source | w(x)=(x,i) | Projection loses j; w injective; H(w)=H(X) |
| Record-only controller | All four binary decoders on i | Each constant on ker i; none realizes j |
| Access route | G₀ constant; G₁ adds executable i write/read/decode edge tables | i newly accessible; direct path absent; source retained |
| Unavailable decoder or separator | Factor exists; grammar lacks the route | Mathematical factor is not an implementation |
| Failed update | r=(0,0,1), u=(0,2,2); or u defined only at 0 | Static sufficiency without update or domain descent |
| Competing families | Targets {i} and {j} | Incomparable coarsest quotients; joint family refines both |
| Unary vs binary | Unary identity stable for r=(0,0,1); binary op differs at (0,0),(1,0) | Binary composition fails descent |
| Write leakage | Empirical twins, writes 0/1 | Writer fails its own descent |
| Empirical vs exact | Constant old profile, new identity readout | Injectivity does not fix the empirical quotient |
| Unsound closure | Constant seed, identity contextual probe | Seed soundness does not give closure soundness |
| A versus U | A=id, F=id, U constant | A-factorization passes; Q-test fails |
| Data processing | Target i, fine j, coarse constant | Equal loss without target determination |
| Carrier vs target | F=(0,0,1), p=(.25,.25,.5) | Uniform target, nonuniform carrier |
| Presentation | All 24 permutations of four inputs | Factor verdicts and entropies unchanged |

The AF1–AF3 witnesses are stated with their results above and executed by the same check.

Exhaustive blocks: all partitions and binary targets on 1–4 points (290 kernel
tests, 1534 static-quotient comparisons); 868 partition/target/probability
cases for each of support equivalence, data processing, refinement, fibre
bound and its equality criterion (uniform, positive unequal and last-point-zero
probabilities); 216 three-point total-unary cases comparing the greatest
stable sufficient partition with the residual normal form. Unavailability is
tested against the listed tiny grammars, never against all algorithms. General
partial, multi-sort, relational and unbounded claims rest on the cited proofs.

## Literature

AF1 is abstraction by an equivalence, as in Frege's directions (1884, §64);
SS adds no abstract object as the bearer of the quotient. Congruences factor
operations, not only partitions (Burris and Sankappanavar 1981; AI3).
Quasi-analysis from a non-transitive similarity yields overlapping classes
(Carnap 1928; Goodman 1951), the relational case of AF2. Branching versus
trace content is Hennessy and Milner's (1985) contrast (BCS3/5); the garbling
order is Blackwell's (1953); local sections without a global section are
treated by Abramsky and Brandenburger (2011).

All formulas transport under adequate carrier, label, support, target,
operation and grammar comparison, with probability transported where used. No
natural articulation, canonical encoder, selector, final target family,
probability, primitive chronology, bearer or phenomenality is reconstructed;
initial boundary and repertoire remain input. No theorem-level novelty is
claimed.
