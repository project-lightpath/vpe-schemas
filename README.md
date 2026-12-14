# vpe-schemas

Language-neutral JSON Schemas for the output documents published by
[project-lightpath/vulnerability-prioritization-engine](https://github.com/project-lightpath/vulnerability-prioritization-engine) (VPE).

This repository exists so external consumers can parse VPE outputs without
importing VPE's Go module or reading VPE-internal code.

## Scope

**In scope:** VPE output documents that leave the system.

| Document | Schema | Status |
|---|---|---|
| `AssessmentResult` | [`schemas/assessment-result/1.0/schema.json`](schemas/assessment-result/1.0/schema.json) | available |
| `DownstreamImpactReport` | — | planned |
| `PathWitnessAttestation` | — | planned |
| `ManifestResolution` | — | planned |
| `CsafVexDocument` | — | deferred until VEX emission lands |

**Out of scope:** VPE-internal ingestion contracts. The adapter reachability
document, `AnalysisContext`, and the adapter facts/graph document stay inside
VPE. They are implementation contracts, not external outputs.

## Using a schema

Pin a tag or commit, then reference the versioned schema:

```text
https://raw.githubusercontent.com/project-lightpath/vpe-schemas/<tag>/schemas/assessment-result/1.0/schema.json
```

Every schema has a stable `$id`, an immutable version directory (`1.0`), and at
least one example under `examples/`.

## Versioning

- A schema directory is immutable once released: `schemas/<document>/<major.minor>/schema.json`.
- Backward-compatible additions may extend a minor version.
- Required-field or enum changes require a new major version.
- VPE pins a schema tag/version in its contract tests; it does not track `main`.

See [`docs/versioning.md`](docs/versioning.md).

## Validation

```sh
python3 -m pip install jsonschema
python3 scripts/validate.py
```

CI runs the same validation on every push and pull request.

## License

Apache License 2.0 — see [`LICENSE`](LICENSE).
