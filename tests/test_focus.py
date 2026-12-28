import unittest
from wjnscript.focus import PROTECT,focus

CAUTIONS="""Warning: calibration drifts above 40 degrees.
WARN 19 stale replica
Caution, this unit reads in feet.
Danger of irreversible overwrite.
⚠ The blue directory is shared.
Watch out for an older seal.
ALERT the date column is shifted.
Risk of lost annotations when exporting.
Beware of the unsigned package.
Critical mismatch in revision 8.
Do not restart the queue.
Don't close the draft.
Never open both shutters.
You must not replace a stamped sheet.
Copying is forbidden here.
No external transfers.
Changes prohibited until Friday.
The release branch is off-limits.
Keep out of the closed wing.
Writes are blocked during inspection.
You may edit the draft.
You can inspect the counter only.
Permission granted for two runs.
Reviewers are allowed to read the ledger.
The owner authorized a single export.
This code permits staging use only.
Go ahead with the first pass.
Editors have clearance to preview.
You are free to reorder these cards.
Green light for internal review only.
Waiting for approval from the editor.
Sign-off outstanding for item 71.
Awaiting a second reviewer.
Access request pending.
Needs the publisher's consent.
Hold off until the steward replies.
Requires review by the shift lead.
Wait for a second signature.
The release is on hold.
Final authorization has not arrived.""".splitlines()

class FocusTests(unittest.TestCase):
    def test_guards(self):
        self.assertEqual(len(CAUTIONS),40)
        lines=["$ print report"]+["cycle 202 matching"]*3000
        for n,s in enumerate(CAUTIONS):
            lines[50+n*70]=s
        result=focus("\n".join(lines),"cycle 202")
        for s in CAUTIONS:
            with self.subTest(s=s):
                self.assertRegex(s,PROTECT)
                self.assertIn(s,result.splitlines())
    def test_volume_override(self):
        log=["warning %d: use backup only"%i for i in range(600)]
        self.assertEqual(focus("\n".join(log),"backup").splitlines()[2:],log)
    def test_local_search(self):
        source="\n".join(f"sensor {i} read green" for i in range(2000))
        view=focus(source,"1179\nmissingterm")
        self.assertIn("sensor 1179 read green",view)
        self.assertIn("SHORTENED",view)
        self.assertIn("query lines 2.",view)
        self.assertLess(len(view),len(source)//5)
    def test_odd_line(self):
        self.assertIn("column reversed",focus("normal\n"*300+"column reversed\n"+"normal\n"*300,"why?"))
    def test_unchanged_bytes(self):
        import tempfile,subprocess,sys
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"history.txt"
            data=("log 90\r\n"*500+"禁止加工\r\n").encode()
            p.write_bytes(data)
            out=subprocess.check_output([sys.executable,"-m","wjnscript","focus",str(p),"--task","notes"])
            self.assertIn("禁止加工",out.decode())
            self.assertEqual(p.read_bytes(),data)
            self.assertEqual([p],list(p.parent.iterdir()))
