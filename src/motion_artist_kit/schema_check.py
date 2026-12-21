"""Pure-stdlib JSON Schema Draft subset validator for kit schemas and samples."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


def _type_matches(value: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "null":
        return value is None
    return True


def validate_instance(instance: Any, schema: dict[str, Any], path: str = "$") -> list[str]:
    errors: list[str] = []
    if not isinstance(schema, dict):
        return errors

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: expected const {schema['const']!r}, got {instance!r}")

    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: value {instance!r} not in enum {schema['enum']!r}")

    expected_type = schema.get("type")
    if isinstance(expected_type, str):
        if not _type_matches(instance, expected_type):
            errors.append(f"{path}: expected type {expected_type}, got {type(instance).__name__}")
            return errors
    elif isinstance(expected_type, list):
        if not any(_type_matches(instance, t) for t in expected_type):
            errors.append(f"{path}: expected one of types {expected_type}, got {type(instance).__name__}")
            return errors

    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append(f"{path}: string length {len(instance)} < minLength {schema['minLength']}")
        if "pattern" in schema and not re.search(schema["pattern"], instance):
            errors.append(f"{path}: string {instance!r} does not match pattern {schema['pattern']!r}")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: value {instance} < minimum {schema['minimum']}")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: value {instance} > maximum {schema['maximum']}")

    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append(f"{path}: array length {len(instance)} < minItems {schema['minItems']}")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{path}: array length {len(instance)} > maxItems {schema['maxItems']}")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for idx, item in enumerate(instance):
                errors.extend(validate_instance(item, item_schema, f"{path}[{idx}]"))

    if isinstance(instance, dict):
        props = schema.get("properties", {})
        for req in schema.get("required", []):
            if req not in instance:
                errors.append(f"{path}: missing required property '{req}'")
        if schema.get("additionalProperties") is False:
            for key in instance:
                if key not in props:
                    errors.append(f"{path}: unexpected additional property '{key}'")
        for key, val in instance.items():
            if key in props and isinstance(props[key], dict):
                errors.extend(validate_instance(val, props[key], f"{path}.{key}"))

    return errors


def validate_schemas_and_samples(repo_root: Path) -> list[str]:
    errors: list[str] = []
    schemas_dir = repo_root / "schemas"
    samples_dir = repo_root / "examples" / "samples"

    schemas: dict[str, dict[str, Any]] = {}
    for sp in sorted(schemas_dir.glob("*.schema.json")):
        try:
            data = json.loads(sp.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON schema {sp.name}: {exc}")
            continue
        if not isinstance(data, dict) or "type" not in data:
            errors.append(f"Schema {sp.name} missing top-level 'type'")
            continue
        schemas[sp.name] = data

    if not schemas:
        errors.append("No JSON schemas found in schemas/")

    # Validate sample JSON syntax and known schema pairs
    pairs = {
        "sample_motion_ir.json": "motion_ir.schema.json",
    }
    for jf in sorted(samples_dir.glob("*.json")):
        try:
            inst = json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid sample JSON {jf.name}: {exc}")
            continue
        sname = pairs.get(jf.name)
        if sname and sname in schemas:
            for err in validate_instance(inst, schemas[sname]):
                errors.append(f"{jf.name} vs {sname}: {err}")

    return errors
