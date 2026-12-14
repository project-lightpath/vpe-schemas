#!/usr/bin/env python3
"""Validate every VPE schema against the metaschema and every example against it."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - report and fail
        ERRORS.append(f"{path}: {exc}")
        return None


def main() -> int:
    schemas = sorted((ROOT / "schemas").glob("*/*/schema.json"))
    if not schemas:
        ERRORS.append("no schemas found under schemas/<document>/<version>/schema.json")
        return report()

    validated = 0
    for schema_path in schemas:
        document = schema_path.parent.parent.name
        version = schema_path.parent.name
        schema = load(schema_path)
        if schema is None:
            continue
        try:
            Draft202012Validator.check_schema(schema)
        except Exception as exc:  # noqa: BLE001
            ERRORS.append(f"{schema_path}: invalid schema: {exc}")
            continue

        validator = Draft202012Validator(
            schema, format_checker=FormatChecker()
        )
        examples = sorted(
            (ROOT / "examples" / document / version).glob("*.json")
        )
        if not examples:
            ERRORS.append(f"{schema_path}: no examples under examples/{document}/{version}")
            continue
        for example_path in examples:
            example = load(example_path)
            if example is None:
                continue
            for error in validator.iter_errors(example):
                location = ".".join(str(part) for part in error.absolute_path) or "<root>"
                ERRORS.append(f"{example_path}: {location}: {error.message}")
            validated += 1

    print(f"validated {len(schemas)} schema(s) and {validated} example(s)")
    return report()


def report() -> int:
    if not ERRORS:
        return 0
    for error in ERRORS:
        print(f"ERROR: {error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
