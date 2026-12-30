# Experiment Protocol — V2.3

## Principle
Do not convert anecdotal success or failure into model law.

## Before Testing
Declare:
- goal;
- operation type;
- control candidate;
- tested variable family;
- fields held constant;
- result metric(s).

## Controlled Test
Prefer an `experiment_batch`:
- control + 2–4 candidates when useful;
- one variable family changed at a time;
- same subject/scene/camera/light unless those are the test;
- record tool outcome separately from visual quality.

## Outcome Categories
- success
- blocked
- generation_error
- ambiguous

## Promotion
- one success → observation;
- repeated comparable success → heuristic/capability candidate;
- one failure → observed_failure;
- repeated comparable failure → repeated_failure;
- only repeated controlled evidence or authoritative rule → validated_constraint.

## External Research
Use external reports to propose tests, not to overwrite current-session results.
