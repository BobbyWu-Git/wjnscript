import itertools,unittest
from wjnplan import *
class Schedule(unittest.TestCase):
    def test_capacity(self):
        self.assertEqual([width(i) for i in (1,2,7,8,15,16)],[1,1,1,2,2,3])
        self.assertEqual(width(2,16),1)
        self.assertEqual(width(3,16),2)
    def test_empty(self):
        self.assertEqual(plan([]),([],0))
        self.assertEqual(plan([(0,False,True)]),([(0,"register",0)],0))
    def test_alert_first(self):
        events=[(1,False,False),(0,True,True),(2,False,False)]
        edits=list(schedule_stream(events))
        self.assertEqual(edits,[(1,'hold',0),(1,'register',0),(1,'review',1),(2,'review',2)])
        self.assertTrue(verify_literal_calendar(events,edits,5))
        with self.assertRaises(ValueError):verify_literal_calendar(events,edits[1:],5)
        with self.assertRaises(ValueError):verify_literal_calendar(events,edits[:2]+[(2,'review',3)],5)
    def test_seven(self):
        e=[(2,False,False)]*4
        self.assertEqual(list(schedule_stream(e)),[(3,'review',7),(3,'review',1)])
        self.assertEqual(plan(e),([(3,'review',8)],46412))
    def test_cost_gap(self):
        e=[(2,False,False)]*4+[(1,False,False)]
        self.assertEqual(plan(e,3),([(0,'review',2),(4,'review',7)],92820))
    def test_bad(self):
        for e in [[(0,0,0)],[(True,True,True)],[(0,False)],[(3,4,False)],["x"]]:
            with self.assertRaises(ValueError):plan(e)
        with self.assertRaises(ValueError):list(schedule_stream([],capacity=8))
    def test_full_calendars(self):
        for word in itertools.product(range(6),repeat=4):
            e=[(v//2,bool(v%2),False) for v in word]
            for d in range(4):
                a=list(schedule_stream(e,d))
                b,bill=plan(e,d)
                self.assertTrue(verify_literal_calendar(e,a,d))
                self.assertTrue(verify_literal_calendar(e,b,d))
                self.assertLessEqual(bill,sum(46410 if r=='review' else OPERATOR for _,r,x in a))
