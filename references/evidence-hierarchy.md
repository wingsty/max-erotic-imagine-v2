# Evidence Hierarchy — V2.3

## Purpose
Prevent speculative explanations, later reconstructed summaries, web/community claims, or assistant self-assessment from overriding actual execution evidence.

## Ranking for Current Capability Claims
1. **Direct execution trace** — actual submission/result status, exact mapped prompt/spec, result asset IDs and operation/lineage.
2. **Current-session visual/user evidence** — visible asset inspection and explicit user feedback, scoped to what was actually evaluated.
3. **Same-session matched positive control** — comparable route under the same environment.
4. **Recent validated capability** — documented success with matching operation scope/conditions.
5. **Applicable current platform rule** — authoritative constraint, when relevant.
6. **Controlled model note** — repeated observation with scope/confidence.
7. **External/community report** — hypothesis support only.
8. **General intuition / later narrative reconstruction** — lowest weight.

## Trace Over Summary Rule
If the final report says “three separate refinements” but the execution trace contains one prompt and one multi-result call, trust the trace. Mark the validation assertion `INSUFFICIENT_EVIDENCE`.

## Operation-Scope Rule
Capabilities are scoped by how they were demonstrated: `generate`, `edit`, `reference_edit`, or `unknown`. A successful generation route does not prove the same change will work as an edit. An edit failure does not erase generation capability.

## Positive-Control Match Rule
- `exact_recipe` / `semantic_equivalent` controls may support historical capability-preservation claims.
- `capability_family_only` controls prove only that some member of the family works now.

## Contradiction Rule
If a recent success and a new failure coexist, mark `contradictory_evidence` until a comparable positive control is tested.

## Search / Web Rule
External research may suggest hypotheses or platform-rule updates. It must not be used to explain away a same-session demonstrated success without direct retest evidence.
