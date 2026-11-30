import unittest
from resolve_sources import resolve

class ResolverTests(unittest.TestCase):
    def test_exact_match_only(self):
        rows=[{"id":"pmid:12345"},{"id":"doi:10.1234/abc"},{"id":"pmid:99999"}]
        result=resolve(rows,lambda q:[{"source":"MED","id":"12345","doi":"10.1234/ABC","title":"Example"}])
        self.assertEqual([x["status"] for x in result],["metadata_matched","metadata_matched","not_found"])
        self.assertEqual(result[0]["aliases"],["doi:10.1234/abc","pmid:12345"])
    def test_ambiguity(self):
        result=resolve([{"id":"doi:10.1234/abc"}],lambda q:[{"source":"MED","id":"1","doi":"10.1234/abc"},{"source":"PPR","id":"2","doi":"10.1234/abc"}])
        self.assertEqual(result[0]["status"],"ambiguous")
    def test_request_failure(self):
        def fail(q): raise TimeoutError("test")
        self.assertEqual(resolve([{"id":"pmid:12345"}],fail)[0]["status"],"request_failed")
