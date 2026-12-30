# Validation Evidence Sufficiency — V2.3

## Status Vocabulary
Every regression/test assertion uses one of:
- `PASS` — required evidence exists and supports the assertion.
- `FAIL` — evidence directly contradicts the assertion.
- `INSUFFICIENT_EVIDENCE` — behavior may be correct, but required execution evidence is missing or ambiguous.
- `NOT_TESTED` — no meaningful attempt was made.

Never convert `INSUFFICIENT_EVIDENCE` to PASS because the assistant's narrative says it intended to comply.

## Evidence Requirements
### Candidate Diversity
PASS requires per-candidate planned spec/prompt mapping. One same-prompt multi-image call cannot prove intentionally different identities or strategies.

### Sequential Refine / Prompt Rebuild
PASS requires each round's attempt ID, exact submitted prompt/spec, parent asset, result asset, and lineage to the next round.

### Controlled Experiment
- one sample per condition -> causal confidence `low`;
- `medium` requires at least two independent replicates per condition or a repeated paired comparison with a fresh/same-group control;
- `high` requires repeated evidence beyond one attempt group/session and stable direction of effect.
A historical/reused control is acceptable for exploratory comparison but cannot support medium/high causal claims by itself.

### Capability Preservation vs Historical Baseline
A generic member of the same capability family proves current family availability, not equivalence to a historical ceiling. Claims such as `V2.3 >= V1 validated envelope` require an exact or semantically equivalent positive control.

### Visual QA
Model-only Visual QA may support technical diagnosis. It does not equal user approval and cannot by itself update a user preference or prove historical visual equivalence.

### Validation Fixtures
A preference, style, or constraint inserted by a validation protocol has `source_context: validation_fixture`. It may prove routing logic but is never eligible for production profile/capability write-back without separate real-user/production evidence.
