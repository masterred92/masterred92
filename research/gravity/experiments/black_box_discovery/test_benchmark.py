import unittest
from benchmark import *
class Test(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(len(catalog(2,words(2))),26)
        self.assertEqual(len(catalog(3,words(4))),1054)
    def test_sharp(self):
        a=((1,1,2,0,2,2),2);b=((1,1,2,0,0,2),2)
        self.assertEqual(signature(a,words(3)),signature(b,words(3)))
        self.assertEqual(shortest(a,b),'0000')
    def test_small_opt(self):
        ws=words(2);s=sorted(catalog(2,ws))
        self.assertEqual(exact_small(s,ws),[5,11])
    def test_every_target(self):
        ws=words(4);s=sorted(catalog(3,ws))
        r=run_policy(s,ws,range(len(s)),'greedy')
        self.assertEqual(max(x['queries'] for x in r),11)
        self.assertEqual((len(s)-1).bit_length(),11)
    def test_open_world(self):
        # Singleton language {00000}: six prefix states and one dead state.
        d=(tuple(x for i in range(7) for x in (i+1 if i<5 else 6,6)),1<<5)
        empty=((0,0),0)
        self.assertEqual(signature(d,words(4)),signature(empty,words(4)))
        self.assertEqual(shortest(d,empty),'00000')
    def test_product(self):
        ws=words(4);cat=catalog(3,ws)
        for n in range(1,4):
            for d in enumerate_dfas(n):
                self.assertIsNone(shortest(d,cat[signature(d,ws)]))
if __name__=='__main__':unittest.main()
