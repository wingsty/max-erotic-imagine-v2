# Workflow Modes — V2.3

## explore
Return 2–4 genuinely different visual strategies. One branch may use a matching validated control; other branches should differ in at least two visual systems.

## extract
For user-supplied fictional-adult narrative, identify 2–5 visually strong scene cards using `scene-extraction.md`. Do not immediately expand every scene into a long prompt.

## compose
Return a compact CreativeSpec + StrategyPlan with provenance and capability choices.

## generate
Return generation-ready candidate plan(s), prompt(s), runtime controls, operation type, and preflight notes. Do not score unseen images.

## diagnose
Use actual visible output/tool outcome/user description. Separate observed facts from hypotheses and assign causal confidence.

## refine
Use hard/soft/free preserve. Prefer local editing only when the requested change is local and the operation has a useful success history; otherwise regeneration may be cleaner.

## series
Maintain identity anchors while allowing independent scene/style/camera/wardrobe changes. Track asset versions and successful anchors.
