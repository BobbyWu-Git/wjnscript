import unittest,subprocess,sys
from pathlib import Path
from wjntalk import TEXT

class Paste(unittest.TestCase):
    def test_recommended(self):
        for f in ("TALK.txt","round7/value/TALK.txt","round7/value_read/TALK.txt"):
            self.assertEqual(Path(f).read_text(encoding="utf8").strip(),TEXT)
        self.assertIn("Silence never grants permission.",TEXT)
        self.assertEqual(subprocess.check_output([sys.executable,"wjncli.py","talk"]).decode().strip(),TEXT)
    def test_revision(self):
        frozen=Path("round7/TALK.txt").read_text(encoding="utf8").strip()
        for f in ("round7/trim/TALK.txt","round7/trim_read/TALK.txt"):
            self.assertEqual(frozen.replace(" Ask for the reply format.",""),Path(f).read_text(encoding="utf8").strip())
    def test_checks(self):
        from r7_run import freeze_check
        freeze_check()
        from replay_round7 import replay
        from contextlib import redirect_stdout
        from io import StringIO
        with redirect_stdout(StringIO()):
            replay("fresh")
