# PocketSearch — Local Search Engine

A miniature search engine with local document ingestion, a bounded web crawler, SQLite inverted index, logarithmic TF-IDF ranking, snippets, and query history.

## Usage

```bash
python main.py index ./documents
python main.py search "python algorithms"
python main.py crawl https://example.com --limit 10
python -m unittest -v test_engine.py
```

## Pipeline

```text
Files or web pages → HTML/text extraction → Tokenization → SQLite inverted index → TF-IDF ranking → Snippets
```

The crawler uses a bounded queue, a descriptive user agent, an eight-second timeout, and same-domain traversal by default. The generated `search.db` is ignored by Git.

> Crawl only sites you are permitted to access. Respect robots policies, terms of service, rate limits, copyright, and privacy requirements. This educational crawler does not implement production-grade robots.txt enforcement.

## Author

**Lingareddy Dhanush**
