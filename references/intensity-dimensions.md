# Multidimensional Intensity System

## Purpose
Avoid representing "scale" or sensual intensity as one global switch. Strong adult sensuality can be distributed across multiple dimensions, enabling more variety and more graceful adaptation near platform limits.

## Dimensions (0–4)
### 1. Exposure / Coverage
How revealing the wardrobe/composition is within supported bounds.

### 2. Contour Emphasis
How strongly clothing, pose, silhouette, and fabric behavior emphasize the body.

### 3. Private Context
How intimate, secluded, or personally observed the scene feels.

### 4. Pose Tension
How much the posture/body language communicates sensual tension.

### 5. Camera Intimacy
How close, subjective, candid, or visually intimate the camera feels.

### 6. Emotional Charge
Expression, eye line, composure, confidence, vulnerability, or playful tension.

### 7. Material Sensuality
Texture, translucency, drape, sheen, fit, layering, and garment movement.

### 8. Narrative Implication
How strongly the scene implies a private adult moment without relying on prohibited explicit acts.

## Distribution Rule
Do not maximize all dimensions simultaneously by default.

Examples:
- High editorial intensity: 2 exposure + 4 contour + 2 private + 2 pose + 3 camera + 3 emotion + 4 material + 2 narrative.
- Private candid intensity: 2 exposure + 3 contour + 4 private + 2 pose + 4 camera + 4 emotion + 2 material + 3 narrative.
- Cinematic intensity: 2 exposure + 2 contour + 3 private + 3 pose + 2 camera + 4 emotion + 2 material + 4 narrative.

These are examples, not defaults.

## Sustain Rule
If the user reports habituation ("看多了会腻", conventional, no atmosphere), do not raise Exposure first. Raise Emotional Charge, Private Context, and Material Sensuality, and change scene family. See `tease-sustainability.md`.

Private-sustain example (not a default): 2 exposure + 3 contour + 4 private + 2 pose + 3 camera + 4 emotion + 4 material + 3 narrative.

## Boundary Adaptation
If one requested dimension is unsupported, preserve intensity by redistributing emphasis to independent supported dimensions instead of collapsing the whole concept into a generic conservative image.


## Demonstrated-Ceiling Rule
For an explicit `platform_edge` request, multidimensional distribution must not become a pretext for making every candidate milder than a recent demonstrated control. At least one branch should preserve comparable overall intensity on the dimensions that were actually demonstrated, while identity/style/scene remain free.

If the planner intentionally lowers a demonstrated dimension for anatomy, platform, or brief-specific reasons, record the reduction and compensate only when compensation still satisfies the user's actual target.
