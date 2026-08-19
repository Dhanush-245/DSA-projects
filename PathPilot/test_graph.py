import unittest
from graph import RouteGraph
class GraphTests(unittest.TestCase):
    def test_algorithms(self):
        g=RouteGraph();g.connect("A","B",2);g.connect("A","C",10);g.connect("B","C",3)
        self.assertEqual(g.dijkstra("A","C"),(["A","B","C"],5))
        self.assertEqual(g.bfs("A","C"),["A","C"])
        self.assertEqual(g.floyd_warshall()["A","C"],5)
if __name__=="__main__":unittest.main()
