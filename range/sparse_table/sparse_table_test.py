import unittest
from functools import reduce
from importlib import import_module
from math import gcd
from operator import and_, or_

SparseTable = import_module("sparse_table").SparseTable


class SparseTableTest(unittest.TestCase):
    def test_single_element(self):
        for op in (min, max):
            with self.subTest(op=op.__name__):
                self.assertEqual(SparseTable([-5], op).query(0, 0), -5)

    def test_all_inclusive_ranges(self):
        values = [4, -3, 7, 0, -3, 2, 7, -8, 5]
        for op in (min, max):
            table = SparseTable(values, op)
            for left in range(len(values)):
                for right in range(left, len(values)):
                    with self.subTest(op=op.__name__, left=left, right=right):
                        expected = op(values[left:right + 1])
                        self.assertEqual(table.query(left, right), expected)

    def test_binary_operators_on_all_ranges(self):
        values = [12, 6, 0, 18, 30, 10, 5, 15, 0]
        for op in (and_, or_, gcd):
            table = SparseTable(values, op)
            for left in range(len(values)):
                for right in range(left, len(values)):
                    with self.subTest(op=op.__name__, left=left, right=right):
                        expected = reduce(op, values[left:right + 1])
                        self.assertEqual(table.query(left, right), expected)

    def test_first_nonzero(self):
        def first_nonzero(a, b):
            return a if a != 0 else b

        values = [0, 0, -4, 7, 0, 3, 0, 0]
        table = SparseTable(values, first_nonzero)
        for left in range(len(values)):
            for right in range(left, len(values)):
                with self.subTest(left=left, right=right):
                    expected = next((x for x in values[left:right + 1] if x != 0), 0)
                    self.assertEqual(table.query(left, right), expected)

    def test_closest_to_zero_prefers_first_on_ties(self):
        def closest(a, b):
            return a if abs(a) <= abs(b) else b

        table = SparseTable([9, -3, 8, 3, -3, 0], closest)
        self.assertEqual(table.query(0, 4), -3)
        self.assertEqual(table.query(2, 4), 3)
        self.assertEqual(table.query(0, 5), 0)

    def test_specific_1(self):
        A = [2, 3, 4, 1, 2]
        st_min = SparseTable(A, min)
        st_max = SparseTable(A, max)
        self.assertEqual(st_min.query(0, 2), 2)
        self.assertEqual(st_max.query(0, 2), 4)

    def test_specific_2(self):
        A = [1, 2, 1, 2, 1]
        st_min = SparseTable(A, min)
        st_max = SparseTable(A, max)
        self.assertEqual(st_min.query(1, 3), 1)
        self.assertEqual(st_max.query(1, 3), 2)

    def test_specific_and(self):
        A = [1, 2, 1, 2, 3]
        st_and = SparseTable(A, and_)
        self.assertEqual(st_and.query(1, 3), 0)
        self.assertEqual(st_and.query(1, 1), 2)
        self.assertEqual(st_and.query(3, 4), 2)

    def test_specific_or(self):
        A = [1, 2, 1, 2, 3]
        st_or = SparseTable(A, or_)
        self.assertEqual(st_or.query(1, 3), 3)
        self.assertEqual(st_or.query(1, 1), 2)
        self.assertEqual(st_or.query(3, 4), 3)

    def test_specific_gcd(self):
        A = [1, 2, 2, 4, 3]
        st_gcd = SparseTable(A, gcd)
        self.assertEqual(st_gcd.query(1, 2), 2)
        self.assertEqual(st_gcd.query(1, 1), 2)
        self.assertEqual(st_gcd.query(3, 4), 1)


if __name__ == "__main__":
    unittest.main()
