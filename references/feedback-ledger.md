# Feedback Ledger — V2.3

## Purpose
Treat the user's visual feedback as structured evidence instead of vague global preference updates.

```yaml
result_id: ""
attempt_id: ""
source_context: production | validation_fixture | imported_history
observed: true
feedback:
  sentiment: positive | negative | mixed | neutral
  scope:
    - face
    - anatomy
    - skin
    - wardrobe
    - pose
    - camera
    - lighting
    - intensity
    - overall
  statement: ""
  strength: weak | medium | strong
learning_action:
  local_fix: []
  preference_candidate: []
  heuristic_candidate: []
  capability_candidate: []
```

## Scoping Examples
- “face is good, skin is fake” → positive face evidence + negative skin evidence; do not promote the whole prompt.
- “these faces are all good” → supports a face-aesthetic family, not one fixed identity.
- “there is some improvement” → weak positive evidence; do not mark the new recipe high confidence.
- “this direction is bad, abandon it” → strong negative evidence for that technique under the tested conditions.


## Fixture Isolation
Feedback embedded in a validation protocol is a test fixture unless the user independently states it in production. It may test routing but is not eligible for profile write-back by itself.
