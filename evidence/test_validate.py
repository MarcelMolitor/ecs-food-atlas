import copy
import json
import unittest
from validate import ROOT, validate

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.schema = json.loads((ROOT / "evidence/evidence.schema.json").read_text(encoding="utf-8"))
        self.data = json.loads((ROOT / "evidence/evidence.v0.2.json").read_text(encoding="utf-8"))

    def check(self, expected):
        self.assertTrue(any(expected in e for e in validate(self.data, self.schema, ROOT)))

    def test_valid_snapshot(self):
        self.assertEqual(validate(self.data, self.schema, ROOT), [])

    def test_duplicate_id(self):
        self.data["records"].append(copy.deepcopy(self.data["records"][0]))
        self.check("Duplicate ID")

    def test_missing_source(self):
        self.data["records"][0].update(pmid=None, doi=None)
        self.check("Missing source")

    def test_invalid_doi(self):
        self.data["records"][0]["doi"] = "invalid"
        self.check("Invalid DOI")

    def test_missing_unit(self):
        self.data["records"][0]["unit"] = None
        self.check("Metric/value/unit mismatch")

    def test_wrong_unit(self):
        self.data["records"][0]["unit"] = "h"
        self.check("Unexpected unit")

    def test_negative_value(self):
        self.data["records"][0]["value"] = -1
        self.check("Negative value")

    def test_missing_provenance(self):
        self.data["records"][0]["provenance"] = "nonexistent-provenance.md"
        self.check("Missing provenance")

    def test_broken_conflict(self):
        self.data["records"][0]["conflict_id"] = "missing"
        self.check("Invalid conflict link")

    def test_missing_required_field(self):
        del self.data["records"][0]["compound"]
        self.check("required property")

if __name__ == "__main__":
    unittest.main()
