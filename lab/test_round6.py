import unittest
from unittest.mock import patch
import r6_read as read

class Numbers(unittest.TestCase):
    def test_missing_number_does_not_shift(self):
        rows={"answer":'{"1":"first","3":"third","20":"last"}'}
        with patch.object(read,"get",return_value=rows):
            ans=read.answers(1,"Sol","full")
            self.assertEqual(ans[0:3],["first","","third"])
            self.assertEqual(ans[19],"last")
            self.assertEqual(ans.count(""),17)
    def test_repair_is_scoped(self):
        def reply(p):
            if p.name.endswith("-0.json"):
                return {"answer":'{"2":"not in this view","4":"unknown","10":"already given"}'}
            return {"answer":'{"2":"now known","10":"unrequested"}'}
        with patch.object(read,"get",side_effect=reply):
            self.assertEqual(read.requests(1,"Sol","audit"),[2])
            self.assertEqual(read.requests(1,"Sol","full"),[])
            ans=read.answers(1,"Sol","audit")
            self.assertEqual(ans[1],"now known")
            self.assertEqual(ans[3],"unknown")
            self.assertEqual(ans[9],"already given")
    def test_parse_fails_closed(self):
        for body in ('["a","b"]','not-json','{"23":"bad"}'):
            self.assertEqual(read.numbered(body),{})
