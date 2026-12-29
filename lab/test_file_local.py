import unittest
from wjnfile import *
from r9_data import get,base,D
class FileLocal(unittest.TestCase):
    def setUp(self):
        self.manifest=get(D/"example.json")
        self.sheet=get(D/"filing.json")
    def test_match(self):
        self.assertEqual(file_locally(self.manifest,self.sheet)["filing"],"SUFT")
    def test_stale(self):
        self.sheet[1]["pairs"].reverse()
        with self.assertRaises(ValueError):file_locally(self.manifest,self.sheet)
    def test_missing(self):
        self.manifest["codes"]=[None]
        self.assertIsNone(file_locally(self.manifest,self.sheet)["filing"])
    def test_malformed(self):
        self.sheet[0]["bins"][1]=["B","B"]
        with self.assertRaises(ValueError):file_locally(self.manifest,self.sheet)
    def test_hold(self):
        self.manifest["events"][1]["notices"]=[dict(kind="doubt",sentence="The date is uncertain.")]
        self.assertTrue(file_locally(self.manifest,self.sheet)["log"]["next"].startswith("Hold"))
