import unittest
from routeledger import plan,DEMO,route_length,nearest
class T(unittest.TestCase):
 def test_all_stops(self): self.assertEqual(sorted(plan((0,0),DEMO,20)['order']),list('ABCDE'))
 def test_capacity(self):
  with self.assertRaises(ValueError): plan((0,0),DEMO,5)
 def test_two_opt_not_worse(self):
  p=plan((0,0),DEMO,20); self.assertLessEqual(p['km'],route_length((0,0),DEMO,nearest((0,0),DEMO))+0.01)
 def test_audit_stable(self): self.assertEqual(plan((0,0),DEMO,20)['audit'],plan((0,0),DEMO,20)['audit'])
if __name__=='__main__': unittest.main()
