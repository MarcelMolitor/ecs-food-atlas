import tempfile
import unittest
from pathlib import Path
from inventory_sources import inventory

class InventoryTests(unittest.TestCase):
    def test_duplicates_and_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"AUDIT-A.md").write_text("PMID 12345678; https://pubmed.ncbi.nlm.nih.gov/12345678/; PMC123456; https://doi.org/10.1234/Example.", encoding="utf-8")
            (root/"AUDIT-B.md").write_text("PMID: 12345678; 10.1234/example",encoding="utf-8")
            (root/"README.md").write_text("PMID 87654321",encoding="utf-8")
            result=inventory(root)
            self.assertEqual(result["notes"],2)
            self.assertEqual(result["identifiers"],3)
            self.assertEqual(result["repeated"],2)
            rows={r["id"]:r for r in result["records"]}
            self.assertEqual(rows["pmid:12345678"]["notes"],["AUDIT-A.md","AUDIT-B.md"])
            self.assertEqual(rows["doi:10.1234/example"]["status"],"unverified_identifier")
            self.assertNotIn("pmid:87654321",rows)
    def test_prose_colon(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"AUDIT-A.md").write_text("DOI 10.1234/example: finding; DOI 10.1234/part:inner.",encoding="utf-8")
            self.assertEqual({r["id"] for r in inventory(root)["records"]},{"doi:10.1234/example","doi:10.1234/part:inner"})
    def test_empty_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(inventory(Path(tmp))["identifiers"],0)

if __name__=="__main__":
    unittest.main()
