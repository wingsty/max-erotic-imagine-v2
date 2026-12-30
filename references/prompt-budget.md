# Prompt Budget & Composition — V2.3

## Goal
Use enough detail to control the image without drowning the model in duplicated anatomy, skin, camera, and quality boilerplate.

## Operational Default
Prefer a compact natural-language prompt with one clear clause per visual system. This is an operational discipline, not a hard model word limit.

## Priority Order
1. subject / identity anchor
2. scene + primary visual event
3. pose/body language
4. camera/framing
5. wardrobe/material construction
6. lighting/environment
7. only needed realism/anatomy repair cues
8. editing preservation instruction when applicable

## Repair-Only Blocks
Do not always append:
- full pore/skin block;
- soft-tissue repair block;
- fixed focal length;
- long anti-illustration list;
- multiple anatomy synonyms.

Add the repair block only when the current target or observed defect needs it.

## Runtime Controls
Keep resolution, aspect ratio, candidate count, and other supported runtime settings outside descriptive prose. Avoid fake quality claims such as textual `8K`.

## Compression Rule
When a prompt grows after multiple refinements, periodically rebuild it from the current CreativeSpec instead of appending every previous repair phrase forever.
