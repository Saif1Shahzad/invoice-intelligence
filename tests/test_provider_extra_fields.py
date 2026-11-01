import unittest
from invoice_intelligence.extraction.groq import expand
from invoice_intelligence.domain.errors import DocumentError
class ExtraFieldTests(unittest.TestCase):
 def test_extra_fields_are_dropped_with_visible_warning(self):
  r=expand({'fields':{'total':['12.00',[1]],'unknown':['bad',[1]]},'line_items':[],'taxes':[],'warnings':[]},{1:'p1:w1'})
  self.assertEqual(r['fields']['total']['value'],'12.00');self.assertNotIn('unknown',r['fields']);self.assertTrue(r['warnings'])
 def test_invalid_group_is_still_rejected(self):
  with self.assertRaises(DocumentError):expand({'fields':[],'line_items':[],'taxes':[],'warnings':[]},{})
 def test_invalid_references_still_rejected(self):
  with self.assertRaises(DocumentError):expand({'fields':{'total':['12.00',['fake']]},'line_items':[],'taxes':[],'warnings':[]},{})
