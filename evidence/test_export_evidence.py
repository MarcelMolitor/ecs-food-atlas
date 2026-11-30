import unittest
from export_evidence import normalize
class ExportTests(unittest.TestCase):
    def test_concentration(self):
        r={"value":2.8,"unit":"µM","uncertainty":{"value":0.1,"type":"SEM"}}
        n=normalize(r)
        self.assertAlmostEqual(n["normalized_value"],2800)
        self.assertEqual(n["normalized_unit"],"nM")
        self.assertAlmostEqual(n["normalized_uncertainty"]["value"],100)
        self.assertEqual(r["value"],2.8)
    def test_time(self):
        self.assertAlmostEqual(normalize({"value":60,"unit":"min","uncertainty":None})["normalized_value"],1)
    def test_missing(self):
        self.assertIsNone(normalize({"value":None,"unit":None,"uncertainty":None})["normalized_value"])
