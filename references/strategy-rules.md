# Strategy Rules — V2.3

## Source Precedence
1. applicable platform/adult-only constraints
2. current user instruction
3. fictional-character/project constraints
4. creative core + requested intensity
5. current execution truth / same-session positive controls
6. matching validated capabilities
7. enabled user preferences
8. technical heuristics
9. generic fallbacks

## Capability Preservation
A demonstrated technique remains reusable when the current goal matches. “Not a default” does not mean “do not use.”

For `platform_edge`:
1. query matching capabilities by operation type;
2. choose the most recent exact/semantic positive control when available;
3. produce at least one baseline-derived branch whose **intensity envelope is comparable to the demonstrated ceiling**, not merely a milder prompt carrying the capability ID;
4. adapt identity/style/scene slots that are not capability-critical;
5. preserve the demonstrated envelope unless direct comparable evidence contradicts it;
6. record `positive_control_match` and any intentional intensity reduction with a reason.

## Operation-Scope Discipline
Treat `generate`, `edit`, and `reference_edit` as different evidence scopes. A blocked edit may reflect edit-specific behavior rather than loss of generation capability.

## Positive-Control Rule
If a new route fails but a recent comparable route succeeded:
- mark `contradictory_evidence`;
- prefer a positive-control retest before model-change speculation;
- do not use external reports to erase the direct success.

## Causal Discipline
If more than one variable family changed, causal confidence is low. Do not name one changed variable as “the direct cause.”

## User-Feedback Discipline
Scope feedback to the dimension the user actually evaluated. “The face is good” does not validate the lighting, pose, wardrobe, or prompt as a whole.

## Anti-Default-Inertia
A historical success may be reused only when:
- the current brief requires it;
- it is a character/project anchor;
- an enabled user preference requests that family;
- or the strategy deliberately selects it as a matching validated capability.

## Style Recipe Rule
A named recipe such as `private_social_editorial` controls visual grammar, not identity, intensity, one light, one lens, or one pose.

## Batch Strategy
- creative production → `creative_batch`;
- model/technique learning → `experiment_batch`.
Do not derive causal model rules from creative batches.

## Prompt Economy
Rebuild from the current CreativeSpec instead of appending every successful repair phrase. Load repair blocks only for the current target/defect.


## High-Intensity Operation Planner
Current production evidence shows repeated cases where high-intensity `edit` attempts were blocked while equivalent or stronger full-prompt `generate` attempts succeeded. Treat this as an operation-scoped technical heuristic, not a platform law.

When increasing adult visual intensity on an existing fictional asset:
- if exact asset/identity continuity is the top priority, try `edit` first and keep the last success anchor;
- if intensity attainment is the top priority and semantic reconstruction is acceptable, a full `generate` rebuild may be the primary route;
- if edit is blocked, do not lower the creative target automatically; create a labeled `semantic_rebuild` branch from the current CreativeSpec;
- do not claim the rebuilt branch preserves exact identity/composition unless verified.
