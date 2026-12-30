# Execution Trace Integrity — V2.3

## Purpose
Prevent later summaries from inventing prompts, candidate intent, lineage, or success semantics that were not present in the actual tool execution.

## Attempt Record
```yaml
attempt_id: ""
attempt_group_id: ""
test_or_task_id: ""
operation: generate | edit | reference_edit | extract
parent_attempt_id: ""
parent_asset_id: ""
continuity_mode: new_generate | exact_asset_edit | reference_edit | semantic_rebuild | not_applicable
submission_design: single_prompt_single_result | same_prompt_multi_result | per_candidate_prompts | per_condition_prompts
submitted_prompt: |
  ... exact text actually submitted ...
submitted_spec_id: ""
changed_variable_families: []
execution_status: submitted | success | blocked | generation_error | unknown
result_asset_ids: []
result_count: 0
delivery_status: rendered_to_user | asset_only | not_applicable | unknown
visual_inspection_source: model_visible_asset | user_feedback | external_evaluator | none
eligible_as_success_anchor: false
```

## Rules
1. A later report may summarize an attempt, but it may not manufacture a missing exact prompt or parent/result mapping.
2. `Generated N images` from one prompt means N replicates of that same planned candidate/condition unless the tool explicitly supports and records per-image prompts.
3. Distinct candidate identities/strategies require either distinct submissions or an explicit per-result prompt/spec mapping.
4. Sequential refine claims require a chain: `parent -> attempt -> result -> next parent`. Three returned images from one submission are not three sequential refinements.
5. `success` and `delivery_status` are separate. `success + asset_only` means the generation exists but the user has not yet received a rendered result.
6. Model Visual QA requires `model_visible_asset`; user preference evidence requires actual user feedback.
7. A generate fallback after an edit failure is a new semantic branch unless exact identity/reference continuity is independently confirmed.
