import unittest

from cad_reference.describe import parse_batch


class DescribeTests(unittest.TestCase):
    def test_exact_null_is_evidence(self):
        rows = [{"id":"a","input":None,"output":None},{"id":"b","input":{"type":"object"},"output":False}]
        self.assertEqual(parse_batch(rows, ["a", "b"]), {"a":rows[0],"b":rows[1]})
    def test_reject_incomplete_and_duplicate(self):
        row = {"id":"a","input":None,"output":None}
        for payload in ([row], [row,row], [{"id":"a","input":None},row]):
            with self.assertRaises(ValueError):
                parse_batch(payload, ["a","b"])
