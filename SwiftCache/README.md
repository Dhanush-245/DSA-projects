# SwiftCache — O(1) LRU Cache

A thread-safe least-recently-used cache implemented with a hash map and doubly linked list, plus TTL expiry and JSON persistence.

## Features

- Average `O(1)` get, put, and remove operations
- Capacity-based least-recently-used eviction
- Per-item or default time-to-live
- Thread-safe mutation
- Ordered inspection and JSON save/load

```python
from cache import LRUCache

cache = LRUCache(100, default_ttl=60)
cache.put("user:1", {"name": "Ada"})
print(cache.get("user:1"))
```

```bash
python main.py
python -m unittest -v test_cache.py
```

Persistence is intended for JSON-serializable values. TTL cleanup occurs during access and display operations rather than through a background worker.

## Author

**Lingareddy Dhanush**
