import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "services" / "api"))
import core

class DomainTests(unittest.TestCase):
    def test_artifact_hash_is_stable(self):
        self.assertEqual(core.artifact_hash("same"), core.artifact_hash("same"))

    def test_redaction_replaces_sensitive_fields(self):
        record = core.redact_fields({"name": "Demo Person", "role": "witness"}, ["name"])
        self.assertEqual(record["name"], "[REDACTED]")

    def test_review_requires_valid_state_transition(self):
        claim = core.transition_review({"status": "draft"}, "submit", "analyst-a")
        self.assertEqual(claim["status"], "in_review")
        with self.assertRaises(ValueError):
            core.transition_review(claim, "submit", "analyst-b")

if __name__ == "__main__":
    unittest.main()
