import tempfile,unittest
from pathlib import Path
from invoice_intelligence.config import Settings
from invoice_intelligence.persistence.store import Store
from invoice_intelligence.domain.errors import DocumentError
from invoice_intelligence.api.main import create_app
from fastapi.testclient import TestClient
class TrashTests(unittest.TestCase):
 def test_delete_hides_and_pauses_then_restore_preserves_identity(self):
  with tempfile.TemporaryDirectory() as d:
   s=Store(Settings(data_dir=Path(d)));s.initialize()
   identifier,_=s.register(digest='demo',filename='demo.pdf',media_type='application/pdf',size_bytes=1,page_count=1,original_key='originals/demo.pdf')
   s.trash_document(identifier,'Reviewer');s.trash_document(identifier,'Reviewer')
   self.assertEqual(s.list_documents(),[]);self.assertEqual(s.list_documents(trash=True)[0]['id'],identifier)
   self.assertIsNone(s.claim())
   with self.assertRaises(DocumentError):s.existing('demo')
   s.trash_document(identifier,'Reviewer',restore=True)
   self.assertEqual(s.list_documents()[0]['id'],identifier);self.assertEqual(s.list_documents(trash=True),[]);self.assertIsNotNone(s.claim())
 def test_unknown_document_cannot_be_deleted(self):
  with tempfile.TemporaryDirectory() as d:
   with TestClient(create_app(Settings(data_dir=Path(d)))) as c:
    self.assertEqual(c.delete('/v1/documents/missing').status_code,404)
    self.assertEqual(c.post('/v1/documents/missing/restore').status_code,404)
