from pathlib import Path

from motion_artist_kit.adapters import validate_adapter_manifests
from motion_artist_kit.schema_check import validate_instance, validate_schemas_and_samples

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_schemas_and_samples_pass():
    errs = validate_schemas_and_samples(REPO_ROOT)
    assert errs == []


def test_adapter_manifests_pass():
    errs = validate_adapter_manifests(REPO_ROOT)
    assert errs == []


def test_schema_validator_catches_bad_instance():
    schema = {
        "type": "object",
        "required": ["name", "count"],
        "additionalProperties": False,
        "properties": {
            "name": {"type": "string", "minLength": 2},
            "count": {"type": "integer", "minimum": 1},
        },
    }
    errs = validate_instance({"name": "a", "count": 0, "extra": True}, schema)
    assert len(errs) == 3
