import unittest
from main import route
class Extended(unittest.TestCase):
    def test_same_node(self): self.assertEqual(route({}, 'a', 'a'), (0, ['a']))
    def test_negative(self):
        with self.assertRaises(ValueError): route({'a':[('b',-1)]},'a','b')
    def test_changed_cost(self):
        g={'a':[('b',1),('c',4)],'b':[('c',1)]}
        self.assertEqual(route(g,'a','c')[0],2)
        g['b']=[('c',9)]
        self.assertEqual(route(g,'a','c')[0],4)
