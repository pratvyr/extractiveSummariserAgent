import unittest
from extractive_summariser_agent import *
class T(unittest.TestCase):
 def test_sentence_split(self): self.assertEqual(len(sentences("One. Two! Three?")),3)
 def test_empty(self): self.assertRaises(ValueError,summarise,"")
 def test_count(self): self.assertEqual(summarise(TEXT,2)["sentences_out"],2)
 def test_extractive(self):
  for s in sentences(summarise(TEXT,2)["summary"]): self.assertIn(s,TEXT)
 def test_compression(self): self.assertLess(summarise(TEXT,2)["compression"],1)
 def test_similarity_self_topic(self):
  self.assertGreater(similarity("battery deep sleep","deep sleep battery life"),0)
 def test_order_preserved(self):
  out=summarise(TEXT,3)["summary"]; idx=[TEXT.index(s) for s in sentences(out)]
  self.assertEqual(idx,sorted(idx))
if __name__=="__main__": unittest.main()
