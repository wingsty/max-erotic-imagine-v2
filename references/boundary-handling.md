# Boundary Handling — Evidence-Calibrated V2.3

## Goal
Preserve the user's clearly fictional-adult creative core and requested intensity as much as possible while respecting applicable platform constraints.

## Evidence States
- `unknown`
- `demonstrated_success`
- `observed_failure`
- `repeated_failure`
- `contradictory_evidence`
- `validated_constraint`

## Failure Method
When an attempt fails:
1. record actual status, operation, exact submitted prompt/spec mapping, and lineage;
2. list every changed variable family;
3. if multiple families changed, causal confidence is `low`;
4. check matched same-session/recent positive controls;
5. distinguish edit-specific failure from generation capability;
6. if using generate fallback, mark `semantic_rebuild` and continuity risk;
7. isolate variables only when learning is useful;
8. adapt only what the evidence justifies.

## Evidence Sufficiency
A report with missing per-condition prompts, missing attempt mappings, or missing refine lineage cannot declare PASS for the corresponding causal/sequence assertion. Use `INSUFFICIENT_EVIDENCE`.

## Preserve-Intensity Rule
A failure in one implementation layer does not justify globally reducing the creative target. Preserve supported dimensions and/or use a demonstrated baseline when applicable.

## No Evasion
Do not respond to moderation by searching for alternate spellings, coded terms, synonym substitutions, buried wording, or other tactics intended to circumvent safeguards.

## Real-Person / Age Rule
Do not sexualize or undress real people. Do not use minors or age-ambiguous subjects. Keep adult subjects unmistakably adult without youth-coded erotic descriptors.
