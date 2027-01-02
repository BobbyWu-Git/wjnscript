import unittest
from r11_lang import *
from wjnspeech import render
from r11_race import check
class FreeLanguage(unittest.TestCase):
    def test_prior(self):
        for stage in ("practice","r11"):
            pages=packets(stage)
            self.assertEqual(len(pages),12)
            self.assertEqual(Counter(x["kind"] for p in pages for x in p["messages"]),{k:8 for k in TYPES})
            self.assertEqual(sum(len(p["messages"]) for p in pages),96)
    def test_guards(self):
        msg=dict(text="Batch 7 is ready. {{Do not release.}} Approval is uncertain.")
        self.assertEqual(body(msg),"Batch 7 is ready.")
        self.assertIn('Do not release.',literal(msg));self.assertIn('uncertain',literal(msg))
    def test_receipts(self):
        check("r11")
        for p in ROOT.glob("r*/archive/*.json"):
            log=get(p)
            for side in ("source","received","wire"):
                self.assertTrue(render(log,side))
                with self.assertRaises(ValueError):render(log,side,0)
    def test_missing_guard(self):
        r=dict(source="Wait.",received="Wait.",wire="Proceed.",notice="Wait.",right=False)
        with self.assertRaises(ValueError):render(dict(prior="P",records=[r]))
    def test_predictor(self):
        self.assertGreater(bits("","", ""),0)
        self.assertLess(bits("the red boat","the red boat", "the red boat"),bits("","", "the red boat"))
