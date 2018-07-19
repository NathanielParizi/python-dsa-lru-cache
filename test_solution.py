import unittest

from solution import LRUCache


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        cache = LRUCache(2)
        cache.put('a', 1)
        cache.put('b', 2)
        cache.get('a')
        cache.put('c', 3)
        self.assertIsNone(cache.get('b'))
        self.assertEqual(cache.get('a'), 1)

    def test_case_2(self):
        cache = LRUCache(0)
        cache.put('a', 1)
        self.assertIsNone(cache.get('a'))


if __name__ == "__main__":
    unittest.main()
