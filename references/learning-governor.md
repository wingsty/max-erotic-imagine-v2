# Learning Governor — V2.3

## Why This Exists
V1 repeatedly turned a successful local repair into a universal default. V2 over-corrected by suppressing useful capabilities. V2.3 additionally prevents validation fixtures and assistant self-reports from contaminating long-term knowledge.

## Source Context
Every learning event declares:
- `production` — real user workflow/result;
- `validation_fixture` — synthetic instruction used to test routing/behavior;
- `imported_history` — earlier conversation/log evidence.

A `validation_fixture` may prove that routing logic works. It cannot by itself create/update a real user preference, capability, or constraint.

## Learning Classes
### Local Asset Fix
Correction for one image/result. Never becomes a global default automatically.
### Session Tactic
Temporary strategy useful in the current sequence.
### User Preference
Aesthetic preference explicitly stated or repeatedly confirmed by the real user in production/history. Stored in a profile, not model notes.
### Technical Heuristic
Narrow model/rendering observation supported by repeated/comparable evidence. Advisory only.
### Validated Capability
A route that demonstrably achieves a useful target under documented conditions and sufficient trace evidence.
### Validated Constraint
Narrow limitation supported by authoritative rule or repeated controlled evidence. One failure is insufficient.

## Promotion Rules
- assistant self-evaluation alone -> cannot promote long-term learning;
- validation fixture alone -> cannot promote production memory;
- one user complaint + one successful fix -> local asset fix;
- explicit real-user preference statement -> user preference;
- repeated comparable operation outcomes -> technical heuristic candidate;
- successful route + tool/user confirmation + documented conditions + trace mapping -> demonstrated capability;
- repeated controlled failures or authoritative platform rule -> constraint candidate.

## Operation Tendency vs Constraint
Two or more examples where edits fail and semantic generate rebuilds succeed may support a medium-confidence **operation tendency** heuristic. Do not label this “Edit is generally stricter” or a validated constraint without broader controlled evidence.

## Demotion / Expiry
Every capability/heuristic records `last_confirmed`, operation scope, confidence, and evidence source. New contradictory evidence lowers confidence until retested.

## Anti-Preference Contamination
Do not place complexion, face geometry, body shape, intimate anatomy traits, makeup, ethnicity, lens, or lighting into core model rules because the user liked one result. Those belong in optional profiles or local repair notes.
