import unittest

from subset_sum_table import subset_sum_table


class SubsetSumTableTest(unittest.TestCase):
    def test_reachable_and_unreachable_sums(self):
        self.assertEqual(subset_sum_table([2, 3, 5]), [True, False, True, True, False, True, False, True, True, False, True] )

    def test_empty_input_reaches_only_zero(self):
        self.assertEqual(subset_sum_table([]), [True])

    def test_zero_values_preserve_reachable_sums(self):
        self.assertEqual(subset_sum_table([0, 0]), [True])
        self.assertEqual(subset_sum_table([0, 2, 0]), [True, False, True])

    def test_single_value_cannot_be_reused(self):
        self.assertFalse(subset_sum_table([2, 5])[4])

    def test_duplicate_values_can_each_be_used_once(self):
        self.assertEqual(subset_sum_table([2, 2]), [True, False, True, False, True])


if __name__ == "__main__":
    unittest.main()
