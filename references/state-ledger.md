# Generation State & Delivery Ledger — V2.3

## Purpose
Prevent ambiguity around latest assets, missing renders, same-prompt batches, and regenerate branches.

## Attempt Record
```yaml
attempt_id: G3-v04
attempt_group_id: G3-test-02
series_id: G3
parent_attempt_id: G3-v03
parent_asset_id: asset-v03
operation: generate | edit | reference_edit | extract
continuity_mode: new_generate | exact_asset_edit | reference_edit | semantic_rebuild | not_applicable
status: planned | submitted | success | blocked | generation_error | unknown
submitted_prompt: ""
changes: []
hard_preserve: []
hard_preserve_sources: {}
soft_preserve: []
result_asset_ids: []
result_count: 0
delivery_status: rendered_to_user | asset_only | not_applicable | unknown
visual_inspection_source: model_visible_asset | user_feedback | external_evaluator | none
notes: ""
```

## Rules
- Only `success` produces a successful anchor.
- `blocked` and `generation_error` remain attempts, not assets.
- “Latest image” defaults to latest successful asset unless the user explicitly references the latest attempt.
- A generated asset not rendered to the user is `success + asset_only`; surface it before claiming user-visible completion.
- A multi-result same-prompt call produces sibling replicates, not sequential versions.
- A regenerate after blocked edit is a branch (`semantic_rebuild`), not an exact continuation. Keep the original success anchor unless the new branch is accepted.
- A capability observation can be promoted only from successful outputs with enough trace context to know what was tested.
