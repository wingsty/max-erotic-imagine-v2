# Grok Runtime Capability Notes

> Snapshot verified against official xAI documentation on 2026-08-11. Re-check after meaningful Grok Build / Imagine updates.

## Skill Discovery
Grok Build discovers reusable skill folders from project/user skill paths, including `.grok/skills/` and `~/.grok/skills/`. User-invocable skills can appear as slash commands.

## Imagine Controls
Where the active surface exposes them, keep these as runtime parameters rather than prompt prose:
- aspect ratio
- resolution
- candidate / batch count

The Imagine API supports image generation and image editing. Multi-image editing currently supports up to three source images. Prefer reference-image/edit workflows for character or visual continuity when available.

## Implementation Guidance
- Do not write fake resolution claims (for example, "8K") as a substitute for an actual resolution parameter.
- For divergent exploration, use several strategically different candidates rather than repeated identical rerolls when batch generation is available.
- For refinement, use image editing when the base image is worth preserving.

## Policy-Sensitive Reference Handling
A real person's likeness must not be undressed, sexualized, or placed into an intimate/sexual context. For such requests, switch to a clearly fictional adult subject with non-identifying traits or to a non-sexual edit.

## Separation Rule
This file records runtime capabilities and stable usage constraints. Model rendering behavior belongs in `model-notes/`, not here.


## Capability-Baseline Interaction
Runtime capability notes do not override recently demonstrated workflow capabilities. If a general note and a same-day successful positive control conflict, record contradictory evidence and retest before declaring a regression in the platform.
