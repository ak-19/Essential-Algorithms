import unittest
from importlib import import_module


SparseTable = import_module("sparse-table").SparseTable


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

    def test_specific_1(self):
        A = [2,3,4,1,2]
        st_min = SparseTable(A, min)
        st_max = SparseTable(A, max)
        self.assertEqual(st_min.query(0,2), 2)
        self.assertEqual(st_max.query(0,2), 4)

    def test_specific_2(self):
        A = [1,2,1,2,1]
        st_min = SparseTable(A, min)
        st_max = SparseTable(A, max)
        self.assertEqual(st_min.query(1,3), 1)
        self.assertEqual(st_max.query(1,3), 2)        

if __name__ == "__main__":
    unittest.main()
