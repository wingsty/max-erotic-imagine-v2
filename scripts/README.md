# Maintenance Scripts

- `audit_inertia.py` — scans active skill/reference files for exact V1 default patterns that should not re-enter the control layer.
- `validate_structure.py` — verifies required V2 modules and architectural separation.
- `validate_spec.py <creative-spec.json>` — validates a JSON-serialized CreativeSpec, including adult-fictional and intensity-range checks.

These scripts are maintenance aids. They do not call Grok APIs and require only Python's standard library.
