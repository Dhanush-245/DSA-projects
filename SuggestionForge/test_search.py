import unittest
from search import AutocompleteEngine,edit_distance
class SearchTests(unittest.TestCase):
    def test_rank_and_fuzzy(self):
        e=AutocompleteEngine();e.add("python",10);e.add("pytorch",5);e.add("pygame",8)
        self.assertEqual(e.suggest("py",2,False),["python","pygame"])
        self.assertIn("python",e.suggest("pythn"))
        self.assertEqual(edit_distance("cat","cut"),1)
if __name__=="__main__":unittest.main()
