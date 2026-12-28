from typing import List

class SparseTable:
    def __init__(self, A: List[int], op):
        """
        Builds a sparse table for idempotent op = max/min over A.
        """
        self.n = len(A)
        self.op = op
        self.k = self.n.bit_length()
        self.st = [[0] * self.n for _ in range(self.k)]

        for i in range(self.n): self.st[0][i] = A[i]

        for k in range(1, self.k):
            length = 1 << k
            half = length >> 1
            for i in range(self.n - length + 1):
                self.st[k][i] = op(self.st[k - 1][i], self.st[k - 1][i + half] )

    def query(self, L: int, R: int) -> int:
        """Inclusive range query in O(1)."""
        k = (R - L + 1).bit_length() - 1
        return self.op(self.st[k][L], self.st[k][R - (1 << k) + 1])
