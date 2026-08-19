<h1 align="center">Python Data Structures & Algorithms Projects</h1>

<p align="center">Seven practical applications that turn core data structures and algorithms into working command-line and desktop programs.</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/projects-7-8B5CF6?style=for-the-badge" alt="Seven projects">
  <img src="https://img.shields.io/badge/tests-unittest-10B981?style=for-the-badge" alt="unittest">
</p>

## Portfolio

| Project | Core concepts | Application |
|---|---|---|
| [PathPilot](./PathPilot/) | Graphs, BFS, DFS, Dijkstra, A*, Floyd–Warshall | Route planning and fuel estimation |
| [CompilerCraft](./CompilerCraft/) | Tokenization, recursive descent, AST evaluation | Tiny language frontend and interpreter |
| [SuggestionForge](./SuggestionForge/) | Trie, frequency ranking, edit distance | Autocomplete and fuzzy suggestions |
| [NovaExplorer](./NovaExplorer/) | Tree traversal, filesystem operations | Cross-platform desktop file manager |
| [KnightMind](./KnightMind/) | Minimax, alpha-beta pruning, move ordering | Playable chess engine |
| [SwiftCache](./SwiftCache/) | Hash map, doubly linked list, TTL | O(1) LRU cache with persistence |
| [PocketSearch](./PocketSearch/) | Inverted index, TF-IDF, crawling | Local search engine |

## Quick start

```bash
git clone https://github.com/Dhanush-245/DSA-projects.git
cd DSA-projects/PathPilot
python main.py
python -m unittest -v
```

Each folder contains its own README and `requirements.txt`. Most projects use only the standard library; KnightMind requires `python-chess`, and NovaExplorer lists Pillow as an optional UI enhancement.

## Engineering notes

- Each application has an isolated entry point and test module.
- Runtime databases, histories, caches, archives, and generated artifacts are ignored.
- Algorithms favor readability and educational value over production-scale optimization.
- File-manager deletion and web crawling require explicit care; read the project safety notes first.

## Author

**Lingareddy Dhanush** · [GitHub](https://github.com/Dhanush-245)
