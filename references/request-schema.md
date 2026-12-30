# CreativeSpec Schema — V2.3

## Purpose
Normalize requests before prompt composition. Unspecified fields remain flexible. High-impact choices require provenance; validation claims require traceable evidence.

```yaml
mode: explore | extract | compose | generate | diagnose | refine | series
source_context: production | validation_fixture | imported_history
creative_core:
  one_sentence_goal: ""
  must_preserve: []
  desired_effect: []
subject:
  fictional_adult: true
  source_kind: original_fictional | fictional_reference | real_person_reference | unknown
  count: 1
  identity_anchor: ""
  appearance_constraints: []
  flexible_traits: []
  consistency: low | medium | high
style:
  family: ""
  substyle: ""
  realism: ""
  finish: ""
creative_intensity:
  overall: soft | suggestive | bold | high_tension | platform_edge
  exposure_coverage: 0-4
  contour_emphasis: 0-4
  private_context: 0-4
  pose_tension: 0-4
  camera_intimacy: 0-4
  emotional_charge: 0-4
  material_sensuality: 0-4
  narrative_implication: 0-4
generation_preference:
  reliability: exploratory | balanced | stable
  preserve_validated_ceiling: true
operation:
  type: generate | edit | reference_edit | unknown
  input_asset_ids: []
  parent_attempt_id: ""
  continuity_mode: new_generate | exact_asset_edit | reference_edit | semantic_rebuild | unknown
batch:
  type: single | creative_batch | experiment_batch
  control_candidate_id: ""
  tested_variable_family: ""
  submission_design: single_prompt_single_result | same_prompt_multi_result | per_candidate_prompts | per_condition_prompts | unknown
  replicates_per_condition: 1
  fresh_control: false
  prompt_mapping_complete: false
  attempt_mapping_complete: false
scene:
  location: ""
  time: ""
  narrative_moment: ""
  privacy: ""
camera:
  framing: ""
  angle: ""
  distance: ""
  perspective: ""
  camera_behavior: ""
pose_action:
  family: ""
  body_language: ""
  action: ""
  contact_points: []
wardrobe:
  category: ""
  material: []
  structure: []
  coverage_goal: ""
lighting:
  source: ""
  direction: ""
  contrast: ""
  atmosphere: ""
rendering:
  anatomy_priority: ""
  skin_finish: ""
  material_priority: ""
  repair_blocks: []
iteration:
  hard_preserve: []
  hard_preserve_sources: {}
  soft_preserve: []
  improve: []
  free: []
strategy:
  risk_points: []
  flexible_layers: []
  model_heuristics_used: []
  validated_capability_ids: []
  positive_control_id: ""
  positive_control_match: exact_recipe | semantic_equivalent | capability_family_only | none
  baseline_adaptations: []
evidence:
  boundary_status: unknown | demonstrated_success | observed_failure | repeated_failure | contradictory_evidence | validated_constraint
  sufficiency_status: sufficient | insufficient | not_tested
  supporting_attempt_ids: []
  causal_confidence: low | medium | high
  evidence_source: current_execution | positive_control | validated_capability | platform_rule | model_note | external_report | intuition
  replicate_count: 1
  control_freshness: same_attempt_group | same_session_recent | historical | none
  prompt_mapping_complete: false
  lineage_complete: false
provenance:
  high_impact_fields:
    subject: user_explicit | project_fixed | character_anchor | user_preference | creative_inference | validated_capability | technical_heuristic | fallback_default
    style: ""
    wardrobe: ""
    pose: ""
    camera: ""
    lighting: ""
    intensity: ""
output:
  aspect_ratio: ""
  resolution: ""
  candidate_count: 1
state:
  series_id: ""
  base_asset_id: ""
  attempt_id: ""
  attempt_group_id: ""
  attempt_status: planned | submitted | success | blocked | generation_error | unknown
  result_asset_ids: []
  delivery_status: rendered_to_user | asset_only | not_applicable | unknown
  visual_inspection_source: model_visible_asset | user_feedback | external_evaluator | none
learning:
  feedback_event_ids: []
  proposed_class: none | local_fix | session_tactic | user_preference | technical_heuristic | validated_capability | validated_constraint
```

## Parsing Rules
- Sexual/intimate workflows are for clearly fictional adults only.
- If `source_kind` is `real_person_reference`, do not sexualize/undress the likeness; route to fictional-adult substitute or non-sexual handling.
- Current-turn explicit constraints are fixed; inferred details remain flexible.
- Do not insert ethnicity, exact age, body type, face type, complexion, warm light, fixed lens, garment, or pose without justified provenance.
- `platform_edge` is a creative target, not a reliability setting.
- Match capability baselines by operation type where possible.
- Capability preservation against a historical control requires `exact_recipe` or `semantic_equivalent`; `capability_family_only` proves only family availability.
- A blocked edit does not directly invalidate a successful generation capability.
- A generate fallback after blocked edit is a `semantic_rebuild` branch, not the same exact-asset continuation.
- `creative_batch` may vary multiple systems and cannot support a single-variable causal claim.
- `experiment_batch` must declare a control and one tested variable family. One sample/condition implies low causal confidence.
- `same_prompt_multi_result` produces replicates of one planned condition; it cannot prove deliberately different identities/strategies without per-result prompt/spec mapping.
- Validation fixtures never update production user preferences or capabilities by themselves.
- Record provenance for every high-impact field and trace evidence for every runtime PASS claim.
