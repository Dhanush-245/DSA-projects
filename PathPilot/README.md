# PathPilot — Graph Route Planner

A dependency-free route planner implementing weighted and unweighted graph algorithms over a JSON city network.

## Algorithms

- BFS and DFS path discovery
- Dijkstra shortest path
- A* with Haversine-distance heuristic
- Floyd–Warshall all-pairs shortest paths
- Route-distance and fuel-cost estimation

## Run

```bash
python main.py
python -m unittest -v test_graph.py
```

Edit `cities.json` to add coordinates and weighted roads. The CLI validates city names, prints the chosen route, and estimates fuel consumption and cost.

## Structure

```text
graph.py       RouteGraph implementation
cities.json    Sample city and road network
main.py        Interactive CLI
test_graph.py  Algorithm tests
```

Complexity: BFS/DFS are `O(V + E)`, Dijkstra/A* are approximately `O((V + E) log V)`, and Floyd–Warshall is `O(V³)`.

## Author

**Lingareddy Dhanush**
