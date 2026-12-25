"""Exercise the installed tools and fail closed on ambiguous results."""
import unittest
from example import run,verify

class Compatibility(unittest.TestCase):
    def test_demo(self):
        result=run()
        self.assertEqual(result['decisions'],['ALLOWED','REQUIRES_APPROVAL','DENIED','ALLOWED'])
        self.assertIs(result['paymentExecutionAllowed'],False)
        self.assertEqual(result['reportedMicros'],8)
        self.assertTrue(result['retryMatched'])

    def test_authority(self):
        valid=dict(simulatedDecision="ALLOWED",simulation=True,paymentExecutionAllowed=False)
        for key,value in [('simulation',1),('paymentExecutionAllowed',True),('paymentExecutionAllowed',0),('simulatedDecision','DENIED')]:
            with self.assertRaises(ValueError):
                verify({**valid,key:value},'ALLOWED')
        for key in valid:
            with self.assertRaises(ValueError):
                verify({k:v for k,v in valid.items() if k!=key},'ALLOWED')
if __name__=='__main__':unittest.main()

