"""Offline contract tests. Run as a fresh process with Python 3.12."""
from pathlib import Path
from hashlib import sha256
import unittest, json, sys, ipaddress, socket
from unittest.mock import patch
def local_only(event,args):
    if event in ("socket.connect","socket.bind","socket.getaddrinfo"):
        host=args[0] if event=="socket.getaddrinfo" else args[1][0]
        if host!="localhost" and not ipaddress.ip_address(host).is_loopback:
            raise RuntimeError("Non-loopback socket blocked")
sys.addaudithook(local_only)
from example import run, SCENARIOS, FixtureClient

EXPECTED={
 "allowed":"REPORTED","denied":"DENIED","approval":"REQUIRES_APPROVAL","expired":"EXPIRED",
 "check_timeout":"CHECK_UNCERTAIN","malformed_check":"CHECK_UNCERTAIN",
 "provider_timeout":"PROVIDER_UNCERTAIN","unknown_cost":"PROVIDER_UNCERTAIN",
 "report_timeout":"REPORT_UNCERTAIN","malformed_report":"REPORT_UNCERTAIN",
 "overage":"OVERAGE_REPORTED","unverified_report":"REPORT_UNVERIFIED"}
def contract(test,run,expected_value):
    test.assertEqual(set(EXPECTED),set(SCENARIOS))
    for case,status in EXPECTED.items():
        with test.subTest(scenario=case):
            r=run(case)
            test.assertIs(r["simulation"],True)
            test.assertIs(r["paymentExecutionAllowed"],False)
            test.assertEqual(r["status"],status)
            calls=int(status not in {"DENIED","REQUIRES_APPROVAL","EXPIRED","CHECK_UNCERTAIN"})
            test.assertEqual(r["local_calls"],calls)
            test.assertEqual(r["fixture_result"],expected_value if calls else None)
            test.assertEqual(r["report_attempted"],bool(calls and status!="PROVIDER_UNCERTAIN"))
            test.assertEqual(r["sdk_paths"],["/api/spend/check"]+["/api/spend/report"]*int(r["report_attempted"]))
            if r["report_attempted"]:
                test.assertEqual(r["observed_micros"],10001 if case=="overage" else 8)
            else:test.assertIsNone(r["observed_micros"])

if not __debug__:raise RuntimeError("Do not optimize tests")
class Compatibility(unittest.TestCase):
    def test_twelve(self):contract(self,run,2)
    def test_no_real_authority(self):
        with patch.object(FixtureClient,'check_spend',return_value={"decision":"ALLOWED","paymentExecutionAllowed":True}):
            result=run("allowed")
            self.assertEqual(result["status"],"CHECK_UNCERTAIN")
            self.assertEqual(result["local_calls"],0)
    def test_missing_identity(self):
        with patch.object(FixtureClient,'check_spend',return_value={"decision":"ALLOWED","simulation":True,"paymentExecutionAllowed":False,"authorizedMaxCents":1}):
            self.assertEqual(run("allowed")["local_calls"],0)
    def test_invalid_amount(self):
        for value in (True,8.5,-1):
            with patch("example._mock_resource",return_value={"fictional":True,"reference":"observation","observed_micros":value}):
                result=run("allowed")
                self.assertEqual(result["status"],"PROVIDER_UNCERTAIN")
                self.assertFalse(result["report_attempted"])
if __name__=='__main__':unittest.main()
