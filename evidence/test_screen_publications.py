import unittest
from screen_publications import parse
class StatusTests(unittest.TestCase):
    def article(self, body):
        return parse('<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>123</PMID>'+body+'</MedlineCitation></PubmedArticle></PubmedArticleSet>')["123"]
    def test_retracted(self):
        self.assertIn("retraction",self.article("<PublicationTypeList><PublicationType>Retracted Publication</PublicationType></PublicationTypeList>")["flags"])
    def test_direction(self):
        self.assertEqual(self.article('<CommentsCorrectionsList><CommentsCorrections RefType="RetractionOf"><PMID>456</PMID></CommentsCorrections></CommentsCorrectionsList>')["flags"],["notice_record"])
    def test_correction(self):
        self.assertIn("correction_or_update",self.article('<CommentsCorrectionsList><CommentsCorrections RefType="ErratumIn"/></CommentsCorrectionsList>')["flags"])
    def test_no_flag(self):
        self.assertEqual(self.article("")["status"],"no_flag_in_retrieved_record")
