import json
import unittest
from pathlib import Path

from scripts.validate_asyncapi import main, validate_payload, validate_spec_text

ROOT = Path(__file__).resolve().parent.parent


class TestAsyncApiEvents(unittest.TestCase):
    def test_spec_valid(self) -> None:
        text = (ROOT / "asyncapi.yaml").read_text(encoding="utf-8")
        self.assertEqual(validate_spec_text(text), [])

    def test_all_examples_valid(self) -> None:
        files = sorted((ROOT / "examples").glob("*.json"))
        self.assertEqual(len(files), 3)
        for path in files:
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(validate_payload(data), [], f"Failed on {path.name}")

    def test_rejects_bad_score(self) -> None:
        errors = validate_payload(
            {
                "eventId": "evt_1",
                "eventType": "seo.audit.completed",
                "occurredAt": "2026-11-27T12:00:00Z",
                "url": "https://saascity.io",
                "score": 150,
                "passed": True,
            }
        )
        self.assertTrue(any("score" in e for e in errors))

    def test_cli_succeeds(self) -> None:
        examples = [str(p) for p in sorted((ROOT / "examples").glob("*.json"))]
        self.assertEqual(main(["--spec", str(ROOT / "asyncapi.yaml"), *examples]), 0)


if __name__ == "__main__":
    unittest.main()
