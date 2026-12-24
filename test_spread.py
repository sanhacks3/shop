import unittest

from spread import spread


class TestSpread(unittest.TestCase):
    def test_empty_list_returns_none(self):
        self.assertIsNone(spread([]))

    def test_single_item_returns_zero(self):
        self.assertEqual(spread([5]), 0)

    def test_multiple_items(self):
        self.assertEqual(spread([3, 1, 4, 1, 5, 9, 2, 6]), 8)

    def test_negative_numbers(self):
        self.assertEqual(spread([-10, -2, 3]), 13)


if __name__ == "__main__":
    unittest.main()
