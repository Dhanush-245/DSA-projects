import tempfile,time,unittest
from pathlib import Path
from cache import LRUCache
class CacheTests(unittest.TestCase):
    def test_lru(self):
        c=LRUCache(2);c.put("a",1);c.put("b",2);c.get("a");c.put("c",3)
        self.assertIsNone(c.get("b"));self.assertEqual(c.display(),[("c",3),("a",1)])
    def test_ttl(self):
        c=LRUCache(1);c.put("a",1,0.01);time.sleep(.02);self.assertIsNone(c.get("a"))
    def test_persistence(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"c.json";c=LRUCache(2);c.put("x",4);c.save(p);self.assertEqual(LRUCache.load(p).get("x"),4)
if __name__=="__main__":unittest.main()
