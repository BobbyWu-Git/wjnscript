"""The command, and proof that it is the program the results describe."""
from pathlib import Path
import json
import re
import subprocess
import sys
import tempfile
import unittest

import wjnscript

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src/wjnscript"


def run(*args):
    return subprocess.run([sys.executable, "-m", "wjnscript", *args], capture_output=True, cwd=ROOT)


class Command(unittest.TestCase):
    def test_help_lists_every_command(self):
        for args in ([], ["-h"], ["--help"]):
            result = run(*args)
            self.assertEqual(result.returncode, 0)
            for name in "demo audit read focus ledger fold view find fetch unfold talk open relay explain resolve observe batch bundle capacity plan encode".split():
                self.assertIn(name, result.stdout.decode())

    def test_version_is_the_same_everywhere(self):
        self.assertIn(wjnscript.__version__, run("--version").stdout.decode())
        project = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn(f'version = "{wjnscript.__version__}"', project)
        self.assertIn(f"## {wjnscript.__version__}", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_mistakes_fail_politely(self):
        for args in (["nope"], ["audit", "no-such-file.txt"], ["view", "--notes"], ["read", "LICENSE", "--lines", "9-2"], ["explain", "no-such-file.json"]):
            result = run(*args)
            self.assertNotEqual(result.returncode, 0)
            self.assertRegex(result.stderr, b"error:|Refused:")
            self.assertNotIn(b"Traceback", result.stderr)

    def test_talk_prints_the_text_on_the_page(self):
        text = (ROOT / "talk/paste.txt").read_text(encoding="utf-8").strip()
        self.assertEqual(run("talk").stdout.decode().strip(), text)
        self.assertEqual((ROOT / "lab/round7/value/TALK.txt").read_text(encoding="utf-8").strip(), text)
        for page in ("README.md", "talk/README.md"):
            self.assertIn(text, " ".join((ROOT / page).read_text(encoding="utf-8").split()))

    def test_read_keeps_the_exact_lines(self):
        name = "examples/release.log.txt"
        raw = (ROOT / name).read_bytes()
        self.assertEqual(run("read", name, "--edit").stdout, raw)
        view = run("read", name, "--lines", "208-210").stdout
        self.assertTrue(view.endswith(b"".join(raw.splitlines(keepends=True)[207:210])))

    def test_handover_examples(self):
        with tempfile.TemporaryDirectory() as work:
            for name, form, word in (("relay", "examples/relay.json", "Do not publish this revision."),
                                     ("resolve", "examples/form.json", "The local work bins are")):
                log = str(Path(work) / f"{name}.json")
                done = run(name, form, "--log", log)
                self.assertEqual(done.returncode, 0, done.stderr)
                self.assertIn(b"Do not publish this revision.", done.stdout)
                self.assertIn(word, run("explain", log).stdout.decode())
                self.assertNotEqual(run(name, form, "--log", log).returncode, 0)
            broken = json.loads((ROOT / "examples/relay.json").read_bytes())
            broken[1]["code"] = "The project is on hold."
            path = Path(work) / "broken.json"
            path.write_text(json.dumps(broken), encoding="utf-8")
            refused = run("relay", str(path), "--log", str(Path(work) / "refused.json"))
            self.assertNotEqual(refused.returncode, 0)
            self.assertFalse(refused.stdout)
            self.assertIn(b"Do not publish this revision.", refused.stderr)

    def test_batch_example(self):
        with tempfile.TemporaryDirectory() as work:
            log = str(Path(work) / "review.json")
            files = ["examples/batch.json", "examples/batch-map.json"]
            done = run("batch", *files, "--log", log)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn(b"C, U, K, B, R, H, X, S, Y, N, V, D, M, Q", done.stdout)
            self.assertIn(b"The reviewer selected Vale, Maple", run("bundle", log, "--section", "1").stdout)
            sheets = json.loads((ROOT / files[0]).read_bytes())
            self.assertEqual(sheets["codes"], ["CAABBAC"])
            for codes, status in ((["CAABBAZ"], 2), ([], 1), ([None], 1)):
                path = Path(work) / "changed.json"
                path.write_text(json.dumps(dict(sheets, codes=codes)), encoding="utf-8")
                result = run("batch", str(path), files[1], "--log", str(Path(work) / f"out{len(list(Path(work).iterdir()))}.json"))
                self.assertEqual(result.returncode, status)
                self.assertNotIn(b"filing bins", result.stdout)
            result = run("plan", "lab/round9/finite/events.json")
            self.assertEqual(result.returncode, 0)
            self.assertIn(b"next 7 sheet(s) together", result.stdout)
            for name, units in (("old", 3), ("new", 5)):
                (Path(work) / f"{name}.csv").write_text(f"item,units\nA,{units}\nB,7\n")
            tables = [str(Path(work) / f"{n}.csv") for n in ("old", "new")]
            self.assertEqual([run("capacity", *tables, n).returncode for n in ("12", "11")], [0, 1])

    def test_demo_uses_the_published_example(self):
        example = (ROOT / "examples/release.log.txt").read_bytes()
        self.assertEqual((SRC / "example.log.txt").read_bytes(), example)
        view = run("demo").stdout.decode()
        self.assertIn("refund is 19.99, expected 20.00", view)
        self.assertIn("238 omitted", view)

    def test_known_miss_is_still_described_truthfully(self):
        # The README shows this miss. When a new version fixes it, change the page.
        view = run("audit", "examples/missed-value.log.txt").stdout.decode()
        self.assertNotIn("latency 262 ms", view)
        self.assertIn("001..262", view)


class SameProgram(unittest.TestCase):
    """The package may differ from the measured files only in imports and the command line."""

    def body(self, path):
        text = path.read_text(encoding="utf-8")
        text = re.split(r"\ndef (?:cli|main)\(", text)[0]
        return [line.rstrip() for line in text.splitlines()
                if line.strip() and not re.match(r"\s*(from|import) ", line)]

    def test_against_lab(self):
        names = {name: f"wjn{name}.py" for name in ("audit", "ledger", "focus", "fold", "notes", "read", "talk")}
        names.update(codec="wjnscript.py", logic="logic.py", relay="wjnrelay.py", resolve="wjnresolve.py", explain="wjnprint.py", bundle="wjnbundle.py", batch="wjngroup.py", plan="wjnplan.py", channel="channel.py", delta="delta.py")
        for ours, frozen in names.items():
            with self.subTest(ours):
                self.assertEqual(self.body(SRC / f"{ours}.py"), self.body(ROOT / "lab" / frozen))
