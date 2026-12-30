import unittest
from itertools import product

from sparse_table_binary_search import longest_bounded_subarray


class LongestBoundedSubarrayTest(unittest.TestCase):
    def test_example(self):
        values = [3, 7, 1, 4, 5, 2, 8, 3, 7, 4]
        self.assertEqual(longest_bounded_subarray(values, 3), 3)

    def test_full_range_at_limit(self):
        self.assertEqual(longest_bounded_subarray([4, 1, 3, 2], 3), 4)

    def test_zero_limit_finds_longest_equal_run(self):
        self.assertEqual(longest_bounded_subarray([2, 2, -1, -1, -1], 0), 3)

    def test_no_valid_subarray(self):
        self.assertEqual(longest_bounded_subarray([], 3), 0)
        self.assertEqual(longest_bounded_subarray([5], -1), 0)

    def test_matches_brute_force_on_short_arrays(self):
        for size in range(1, 6):
            for items in product((-2, 0, 1), repeat=size):
                values = list(items)
                for k in range(4):
                    with self.subTest(values=values, k=k):
                        expected = 0
                        for start in range(size):
                            for stop in range(start + 1, size + 1):
                                window = values[start:stop]
                                if max(window) - min(window) <= k:
                                    expected = max(expected, len(window))
                        self.assertEqual(longest_bounded_subarray(values, k), expected)


if __name__ == "__main__":
    unittest.main()
