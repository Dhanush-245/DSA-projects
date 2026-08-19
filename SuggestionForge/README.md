# SuggestionForge — Trie Autocomplete

An autocomplete engine combining trie prefix lookup, frequency ranking, recent selections, and Levenshtein-based fuzzy correction.

## Features

- Case-normalized trie insertion and removal
- Frequency-ranked prefix suggestions
- Fuzzy matches within edit distance two
- Persistent recent-selection history
- Plain-text dataset with optional frequencies

```bash
python main.py
python -m unittest -v test_search.py
```

Dataset lines can contain a phrase followed by an optional integer frequency. Runtime `history.json` is ignored by Git.

```text
trie.py         Trie and node implementation
search.py       Ranking, fuzzy matching, and history
dataset.txt     Sample suggestion corpus
main.py         Interactive search prompt
```

Exact prefix lookup is `O(P + R)`, where `P` is prefix length and `R` is the traversed result subtree. Fuzzy fallback scans the current vocabulary.

## Author

**Lingareddy Dhanush**
