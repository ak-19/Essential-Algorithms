from typing import List

class SparseTable:
    """Answer inclusive range queries on a snapshot of a list of integers.

    Args:
        A: Input values. Rebuild the table to reflect changes to the list.
        op: An associative, idempotent binary operation such as min or max.
            Idempotence means op(x, x) == x.

    Each entry st[k][i] stores the result for 2**k consecutive values
    starting at index i. Construction combines two adjacent halves from
    the previous row. For n values and a constant-time operation, building
    the table takes O(n log n) time and space.

    A query combines the largest power-of-two blocks that fit inside the
    range, one at each end. Together they cover the range. Idempotence
    makes any overlap harmless, whereas addition would count it twice.

    Example:
        >>> table = SparseTable([4, -3, 7, 0], min)
        >>> table.query(1, 3)
        -3
    """

    def __init__(self, A: List[int], op=min):
        self.n = len(A)
        self.op = op
        self.k = self.n.bit_length()
        self.st = [A[:]]
        n = len(A)
        k = 1

        while (1 << k) <= n:
            prev = self.st[-1]
            half = 1 << (k - 1)
            row = [op(prev[i], prev[i + half]) for i in range(n - (1 << k) + 1)]
            self.st.append(row)
            k += 1

    def query(self, L: int, R: int) -> int:
        """
        Return the aggregate from index L through R, inclusive, in O(1) time.
        Indices are zero-based and must satisfy 0 <= L <= R < self.n.
        The method does not validate these bounds.
        """
        k = (R - L + 1).bit_length() - 1
        return self.op(self.st[k][L], self.st[k][R - (1 << k) + 1])