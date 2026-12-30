# Iteration Rules — V2.3

## Four Sets
### Hard Preserve
Only user-explicit requirements, explicit “change only X” scope, and established character/project anchors. Record why each item is hard (`user_explicit`, `user_scope_only_fix`, `character_anchor`, `project_fixed`).

### Soft Preserve
Successful elements worth retaining unless they block the requested improvement.

### Improve
The requested or diagnosed target.

### Free
Degrees of freedom available to solve the problem.

## Operation Choice
Prefer `edit` for a truly local change when exact-asset continuity matters and edit is viable. Prefer `generate` when:
- composition/pose must change materially;
- edit attempts repeatedly fail;
- a generation baseline is the demonstrated positive control;
- the user accepts semantic reconstruction rather than exact-asset continuity.

## Edit Fallback Is a Branch
When edit is blocked but a generation route exists:
1. record the edit as `observed_failure`;
2. keep the previous successful asset as the active continuity anchor;
3. generate a `semantic_rebuild` branch if useful;
4. record identity/composition continuity risk;
5. do not silently replace the exact-asset chain with the regenerate branch;
6. if character consistency is high priority, treat branch acceptance as pending until visually confirmed.

Do not treat an edit failure as proof the same visual goal cannot be generated from scratch. Do not treat a successful regenerate as proof that edit continuity was preserved.

## Prompt Rebuild
After several refinements, rebuild the prompt from the current CreativeSpec to remove stale repair clauses. A validation claim that this happened requires per-round lineage and submitted prompt evidence.

## Preservation Survival
After a visible result, record which hard/soft targets survived and the inspection source. A self-asserted 4/4 preserve score without a visible comparison is advisory, not conclusive.
