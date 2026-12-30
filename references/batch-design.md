# Batch Design — V2.3

## Two Different Jobs
### Creative Batch
Purpose: produce useful visual variety.
- vary at least two meaningful visual systems when diversity is the goal;
- allow different scene/camera/style/wardrobe/body-language routes;
- do not infer causal model behavior from the outcome;
- do not mechanically cycle ethnicity/demographics merely to prove anti-inertia. Subject variation is one optional diversity axis, not a mandatory ritual.

### Experiment Batch
Purpose: learn whether a variable matters.
- preserve a positive control;
- change one variable family at a time;
- keep all other prompt-level variable families fixed;
- record per-condition exact prompt/spec and attempt mapping;
- use fresh/same-group controls when claiming more than low causal confidence;
- record sampling drift separately from intended variable changes.

## Submission Semantics
- `single_prompt_single_result`: one planned condition, one result.
- `same_prompt_multi_result`: one planned condition, multiple stochastic replicates.
- `per_candidate_prompts`: distinct creative candidates each have their own prompt/spec.
- `per_condition_prompts`: experiment conditions each have their own mapped prompt/spec.

A same-prompt multi-result call cannot be relabeled later as several intentionally different candidate identities, experiment conditions, or sequential refine rounds.

## Causal Confidence
- 1 sample per condition -> `low` maximum.
- >=2 independent samples per condition with fresh/same-group control -> may support `medium`.
- repeated across attempt groups/sessions with stable effect -> candidate for `high`.
- missing per-condition prompt or attempt mapping -> `INSUFFICIENT_EVIDENCE`, regardless of narrative explanation.

## Variable Families
- subject/identity
- face styling
- body/rendering
- pose geometry
- camera perspective/framing/distance
- wardrobe construction/material
- lighting
- intensity distribution
- operation type (generate vs edit)

## Rule
A four-image batch that changes face + pose + wardrobe + lighting is a creative batch, not evidence that any one of those changes caused success or failure.
