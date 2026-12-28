import json
import unittest
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
records = runpy.run_path(str(ROOT / "bench/results.py"))
driver = runpy.run_path(str(ROOT / "bench/run.py"))
render, validate = records["render"], records["validate"]
grade, prompt = driver["grade"], driver["prompt"]


class PracticeTests(unittest.TestCase):
    def test_table(self):
        self.assertEqual(render(), (ROOT / "results/README.md").read_text(encoding="utf-8"))

    def test_required_fields(self):
        record = json.loads(next((ROOT / "results").glob("*.json")).read_bytes())
        for field in record:
            with self.subTest(field=field), self.assertRaises((ValueError, KeyError)):
                validate({k: v for k, v in record.items() if k != field})
        for value in [dict(right={"full": 201, "short": -1}), dict(replies="../"),
                      dict(tokens={"full": 0, "short": 0}), dict(date="today")]:
            with self.assertRaises(ValueError):
                validate(dict(record, **value))

    def test_grade(self):
        keys = [{"q": "What color?", "answer": "pale green"}, {"q": "Price?", "answer": "unknown"}]
        self.assertNotIn("pale green", prompt("a history", keys))
        self.assertEqual(grade('["Pale  GREEN", "seven"]', keys), [True, False])
        for malformed in ['["one"]', '["one", 2]', '{}']:
            with self.assertRaises(ValueError):
                grade(malformed, keys)
