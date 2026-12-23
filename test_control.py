import unittest
from control import *
a,b,c = [date(2026,12,i) for i in (21,22,23)]
class Checks(unittest.TestCase):
    def test_open(self): self.assertEqual(status(c,None,b),("В работе",0))
    def test_today(self): self.assertEqual(status(b,None,b),("Срок сегодня",0))
    def test_delay(self): self.assertEqual(status(a,None,c),("Просрочено",2))
    def test_future(self): self.assertEqual(status(a,c,b),("Просрочено",1))
    def test_late(self): self.assertEqual(status(a,c,c),("Закрыто поздно",2))
    def test_closed(self): self.assertEqual(status(a,a,c),("Закрыто в срок",0))
    def test_invalid(self): self.assertRaises(ValueError,parse,"2026-02-29")
    def test_duplicate(self):
        row=["A","D","X",str(a),""]
        self.assertRaises(ValueError,report,[row,row],c)
