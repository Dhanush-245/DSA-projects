import tempfile,unittest
from pathlib import Path
from engine import SearchEngine
class EngineTests(unittest.TestCase):
    def test_index_search(self):
        with tempfile.TemporaryDirectory() as d:
            e=SearchEngine(":memory:");p=Path(d)/"a.txt";p.write_text("Python graph algorithms and shortest paths")
            e.add_file(p);result=e.search("graph python");self.assertEqual(result[0]["title"],"a.txt");self.assertIn("Python",result[0]["snippet"]);e.close()
if __name__=="__main__":unittest.main()
