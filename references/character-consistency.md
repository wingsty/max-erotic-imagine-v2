# Character Consistency

## Character Anchor
```yaml
character_id: ""
fictional_adult: true
identity:
  face_anchor: []
  hair_anchor: []
  build_anchor: []
  signature_traits: []
visual_vibe: []
fixed: []
flexible: []
reference_images: []
```

## Rules
- Keep identity anchors short and discriminative.
- Do not mix temporary wardrobe/lighting into permanent identity.
- In series mode, first lock identity, then vary scene systems.
- When supported, prefer reference-image editing/conditioning for continuity over repeatedly expanding text descriptions.
- If consistency drifts, diagnose which identity anchors were lost before changing unrelated scene parameters.
