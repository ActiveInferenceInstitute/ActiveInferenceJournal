"""Check nullable metadata declarations and, when available, draft 2020-12."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "docs/workflows/record-identity.schema.json"
SAMPLE = (
    ROOT
    / "data/video/activeinferenceinstitute/Applied Active Inference Symposium"
    / "2023 Ecosystem Symposium/First_Interval/metadata.json"
)


class MetadataSchemaTests(unittest.TestCase):
    def setUp(self) -> None:
        self.schema = json.loads(SCHEMA.read_bytes())
        self.metadata = json.loads(SAMPLE.read_bytes())

    def test_required_nullable_fields_match_a_real_record(self) -> None:
        for field in ("category", "episode"):
            with self.subTest(field=field):
                self.assertIsNone(self.metadata[field])
                self.assertIn(field, self.schema["required"])
                self.assertCountEqual(self.schema["properties"][field]["type"], ["string", "null"])

    def test_draft_2020_12_nullable_strings_only(self) -> None:
        try:
            from jsonschema import Draft202012Validator
        except ModuleNotFoundError as exc:
            if exc.name != "jsonschema":
                raise
            self.skipTest("optional jsonschema package is unavailable")
        Draft202012Validator.check_schema(self.schema)
        validator = Draft202012Validator(self.schema)
        validator.validate(self.metadata)
        for field in ("category", "episode"):
            with self.subTest(field=field):
                validator.validate({**self.metadata, field: "sample"})
                self.assertFalse(validator.is_valid({**self.metadata, field: 3}))
                self.assertFalse(
                    validator.is_valid({k: v for k, v in self.metadata.items() if k != field})
                )


if __name__ == "__main__":
    unittest.main()
