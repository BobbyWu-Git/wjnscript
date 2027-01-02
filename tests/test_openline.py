"""The open command is the program of round 37, and the pages quote its numbers."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def run(*args, data=b""):
    return subprocess.run([sys.executable, "-m", "wjnscript", "open", *args], input=data, capture_output=True, cwd=ROOT)


class Open(unittest.TestCase):
    def test_same_program_as_the_lab(self):
        self.assertEqual((ROOT / "src/wjnscript/openline.py").read_bytes(), (ROOT / "lab/wjnopen.py").read_bytes())

    def test_good_lines_pass_unchanged(self):
        data = "bug: new ref, re-render. useMemo\nnote: 新 stays\n".encode()
        done = run(data=data)
        self.assertEqual((done.returncode, done.stdout), (0, data))
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "messages.txt"
            path.write_bytes(data)
            self.assertEqual(run(str(path)).stdout, data)

    def test_a_bad_line_stops_everything(self):
        done = run(data=b"bug: fine\nno word here\n")
        self.assertEqual((done.returncode, done.stdout), (1, b""))
        self.assertIn(b"line 2", done.stderr)
        for args in (["no-such-file.txt"], ["a", "b"], ["--nope"]):
            done = run(*args)
            self.assertNotEqual(done.returncode, 0)
            self.assertNotIn(b"Traceback", done.stderr)

    def test_rule(self):
        self.assertIn(b"No backticks", run("--rule").stdout)

    def test_pages_quote_the_lab(self):
        new = json.loads((ROOT / "lab/round19/table.json").read_bytes())
        old = json.loads((ROOT / "lab/round18/table.json").read_bytes())["arms"]
        self.assertTrue(all(new["pass"].values()))
        front, bench, release = ((ROOT / p).read_text(encoding="utf-8").replace("**", "") for p in ("README.md", "docs/benchmarks.md", "docs/releases/v0.9.1.md"))
        for arm in ("mega", "open", "ultra"):
            x = new[arm]
            self.assertFalse(sum(x["wrong"], []))
            for page in (front, release, bench):
                self.assertIn(f"{x['total'][0]:,.0f}", page)
            self.assertIn(f"{int(x['whole'] + 0.5):,}", bench)
        for i, name in enumerate(("o200k", "cl100k", "Qwen", "DeepSeek")):
            self.assertIn(f"| Together, {name} | " + " | ".join(f"{new[a]['total'][i]:,.0f}" for a in ("mega", "open", "ultra")) + " |", bench)
        for arm, label in (("mega", "Megacave"), ("megahelp", "Megacave with the same help")):
            total = f"{old[arm]['receipt_total']:,.0f}"
            self.assertFalse(sum(old[arm]["wrong"], []))
            self.assertRegex(bench, rf"\| {label} \| [^\n]*\| {total} \| 180 of 180 \|")
            self.assertIn(f"| {total} | 180 of 180 |", front)
        self.assertEqual(round(new["saved_percent"]["mega"]["total"][0]), 35)
        for page in (front, bench, release):
            self.assertIn("short English", page)


if __name__ == "__main__":
    unittest.main()
