# LRU cache in Python

Evict the least recently accessed key when a cache exceeds capacity.

## Worked test case

```python
import unittest
from solution import LRUCache

class Example(unittest.TestCase):
    def test_example(self):
        cache = LRUCache(2)
        cache.put('a', 1)
        cache.put('b', 2)
        cache.get('a')
        cache.put('c', 3)
        self.assertIsNone(cache.get('b'))
        self.assertEqual(cache.get('a'), 1)
```

## Big O complexity

Expected O(1) get and put, O(c) space for capacity c.

## Run the tests

```sh
python3 -m unittest -v
```
