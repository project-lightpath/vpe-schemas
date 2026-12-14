# Versioning

VPE output schemas are versioned independently of the VPE code and of the
adapter image.

## Rules

- Schema path: `schemas/<document>/<major.minor>/schema.json`.
- A released schema directory is immutable. Do not edit a published version.
- Backward-compatible additions (new optional fields, new enum members only when
  documented as additive) may use a new minor version.
- Required-field, type, or incompatible enum changes require a new major
  version.
- Every schema has a stable `$id` using its versioned path and at least one
  example under `examples/<document>/<major.minor>/`.
- Consumers pin a tag or commit. Do not depend on `main`.

## Compatibility policy

Unless a schema says otherwise, VPE outputs are additive:

- Consumers must ignore unknown object fields.
- Producers may add optional fields without a major version bump.
- Removing a field, changing its type, or changing the meaning of an existing
  enum value is a breaking change.

## Release process

1. Add the new schema version directory and examples.
2. Run `python3 scripts/validate.py`.
3. Tag the release, for example `assessment-result/v1.0.0`.
4. VPE updates its contract-test pin in a separate change.
