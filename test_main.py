import unittest
from main import route
class Tests(unittest.TestCase):
    def test_route(self):
        g={'A':[('B',2),('C',9)],'B':[('C',3)]}
        self.assertEqual(route(g,'A','C'),(5,['A','B','C']))
        self.assertEqual(route(g,'A','C',lambda n:{'A':5,'B':3,'C':0}[n]),(5,['A','B','C']))
    def test_unreachable(self): self.assertEqual(route({},'A','B')[1],[])
