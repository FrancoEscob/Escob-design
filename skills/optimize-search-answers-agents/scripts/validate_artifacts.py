#!/usr/bin/env python3
"""Validate SAGA deliverables against the bundled JSON Schemas.

The schemas in ../schemas are the single source of truth. When the `jsonschema`
package is available it is used directly. Otherwise a dependency-free fallback
enforces the same required fields, enumerations and conditional rules, so the
validator still works in a bare Python environment.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Callable

# Console output must survive any platform codepage, not just UTF-8 terminals.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schemas"

# artifact filename -> schema filename
ARTIFACTS = {
    "entity-profile.json": "entity-profile.schema.json",
    "discovery-state.json": "discovery-state.schema.json",
    "findings.json": "finding.schema.json",
    "claim-ledger.json": "claim-ledger.schema.json",
    "evidence-ledger.json": "evidence-ledger.schema.json",
    "measurement-plan.json": "measurement-plan.schema.json",
}

# findings.json is an array validated item-by-item against a single-object schema.
PER_ITEM = {"findings.json"}


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ValueError(f"{path.name}: cannot read file: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path.name}: invalid JSON at line {exc.lineno}: {exc.msg}") from exc


# --------------------------------------------------------------------------
# jsonschema path
# --------------------------------------------------------------------------

def _jsonschema_validator():
    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        return None

    def run(data: Any, schema: dict, label: str, errors: list[str]) -> None:
        validator = Draft202012Validator(schema)
        for error in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
            location = "".join(
                f".{p}" if isinstance(p, str) else f"[{p}]" for p in error.path
            )
            errors.append(f"{label}{location}: {error.message}")

    return run


# --------------------------------------------------------------------------
# dependency-free fallback
# --------------------------------------------------------------------------

def _types_of(subschema: dict) -> set[str]:
    declared = subschema.get("type")
    if isinstance(declared, list):
        return set(declared)
    if isinstance(declared, str):
        return {declared}
    return set()


def _matches(data: dict, condition: dict) -> bool:
    for field, rule in condition.get("properties", {}).items():
        if field not in data:
            return False
        if "const" in rule and data[field] != rule["const"]:
            return False
        if "enum" in rule and data[field] not in rule["enum"]:
            return False
    return True


def _check_value(value: Any, subschema: dict, label: str, errors: list[str]) -> None:
    if "enum" in subschema and value not in subschema["enum"]:
        allowed = ", ".join(sorted(str(v) for v in subschema["enum"]))
        errors.append(f"{label}: {value!r} is not one of [{allowed}]")
        return
    if "const" in subschema and value != subschema["const"]:
        errors.append(f"{label}: must be {subschema['const']!r}")
        return

    types = _types_of(subschema)
    if types:
        ok = (
            ("string" in types and isinstance(value, str))
            or ("array" in types and isinstance(value, list))
            or ("object" in types and isinstance(value, dict))
            or ("boolean" in types and isinstance(value, bool))
            or ("number" in types and isinstance(value, (int, float)) and not isinstance(value, bool))
            or ("integer" in types and isinstance(value, int) and not isinstance(value, bool))
            or ("null" in types and value is None)
        )
        if not ok:
            errors.append(f"{label}: expected {'/'.join(sorted(types))}")
            return

    if isinstance(value, str) and len(value) < subschema.get("minLength", 0):
        errors.append(f"{label}: must not be empty")
    if isinstance(value, list):
        minimum = subschema.get("minItems", 0)
        if len(value) < minimum:
            errors.append(f"{label}: requires at least {minimum} item(s)")
        if subschema.get("uniqueItems"):
            fingerprints = {json.dumps(v, sort_keys=True) for v in value}
            if len(fingerprints) != len(value):
                errors.append(f"{label}: items must be unique")
        item_schema = subschema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(value):
                _check_value(item, item_schema, f"{label}[{index}]", errors)
    if isinstance(value, dict) and subschema.get("properties"):
        _fallback_validate(value, {**subschema, "type": "object"}, label, errors)


def _fallback_validate(data: Any, schema: dict, label: str, errors: list[str]) -> None:
    """Enforce the subset of JSON Schema the SAGA schemas actually use."""
    if schema.get("type") == "array":
        if not isinstance(data, list):
            errors.append(f"{label}: must be an array")
            return
        item_schema = schema.get("items", {})
        for index, item in enumerate(data):
            _fallback_validate(item, item_schema, f"{label}[{index}]", errors)
        return

    if not isinstance(data, dict):
        errors.append(f"{label}: must be an object")
        return

    properties = schema.get("properties", {})
    for field in schema.get("required", []):
        if field not in data:
            errors.append(f"{label}: missing required field '{field}'")
            continue
        value = data[field]
        if value is None and "null" not in _types_of(properties.get(field, {})):
            errors.append(f"{label}.{field}: must not be null")

    for field, subschema in properties.items():
        if field in data:
            _check_value(data[field], subschema, f"{label}.{field}", errors)

    for rule in schema.get("allOf", []):
        condition, consequence = rule.get("if"), rule.get("then")
        if condition and consequence and _matches(data, condition):
            _fallback_validate(data, {**consequence, "type": "object"}, label, errors)


# --------------------------------------------------------------------------

def check_duplicate_ids(data: Any, key: str, label: str, errors: list[str]) -> None:
    if not isinstance(data, list):
        return
    seen: set[str] = set()
    for index, item in enumerate(data):
        if not isinstance(item, dict):
            continue
        value = item.get(key)
        if value is None:
            continue
        if value in seen:
            errors.append(f"{label}[{index}]: duplicate {key} '{value}'")
        seen.add(value)


def validate_file(path: Path, schema_name: str, errors: list[str], validate: Callable) -> None:
    schema = load_json(SCHEMA_DIR / schema_name)
    data = load_json(path)

    if path.name in PER_ITEM:
        if not isinstance(data, list):
            errors.append(f"{path.name}: root must be an array")
            return
        for index, item in enumerate(data):
            validate(item, schema, f"{path.name}[{index}]", errors)
    else:
        validate(data, schema, path.name, errors)

    check_duplicate_ids(data, "id", path.name, errors)
    check_duplicate_ids(data, "claim_id", path.name, errors)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("directory", type=Path, help="directory holding SAGA artifacts")
    parser.add_argument("--strict", action="store_true",
                        help="fail instead of falling back when jsonschema is unavailable")
    args = parser.parse_args()

    if not args.directory.is_dir():
        print(f"ERROR: not a directory: {args.directory}", file=sys.stderr)
        return 1

    validate = _jsonschema_validator()
    if validate is None:
        if args.strict:
            print("ERROR: --strict requires the jsonschema package", file=sys.stderr)
            return 1
        print("NOTE: jsonschema not installed; using the built-in fallback validator",
              file=sys.stderr)
        validate = _fallback_validate

    errors: list[str] = []
    validated: list[str] = []
    for name, schema_name in ARTIFACTS.items():
        path = args.directory / name
        if not path.exists():
            continue
        validated.append(name)
        try:
            validate_file(path, schema_name, errors, validate)
        except ValueError as exc:
            errors.append(str(exc))

    if not validated:
        print(f"ERROR: no SAGA artifacts found in {args.directory}", file=sys.stderr)
        print(f"       expected one of: {', '.join(ARTIFACTS)}", file=sys.stderr)
        return 1

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"\n{len(errors)} problem(s) across {len(validated)} artifact(s)", file=sys.stderr)
        return 1

    print(f"OK: {len(validated)} artifact(s) valid — {', '.join(validated)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
