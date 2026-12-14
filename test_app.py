import io, unittest
from app import profile
class Test(unittest.TestCase):
    def test_profile(self):
        r=profile(io.StringIO('a,b\n1,x\n3,\n'));self.assertEqual(r['rows'],2);self.assertEqual(r['columns']['a']['mean'],2);self.assertEqual(r['columns']['b']['missing'],1)
    def test_empty(self):self.assertEqual(profile(io.StringIO('a\n'))['columns']['a']['mean'],None)
