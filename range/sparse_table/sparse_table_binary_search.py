from typing import List

from sparse_table import SparseTable


def longest_bounded_subarray(values: List[int], k: int) -> int:
    """Return the longest contiguous length with max - min <= k, or 0 if none.

    For a fixed start, extending the subarray can only increase its maximum
    or decrease its minimum, if either changes. Once the difference exceeds
    k, every later end also fails. Binary search finds the last valid end.

    Two sparse tables give constant-time range minimum and maximum queries.
    Construction and all searches together take O(n log n) time, and the
    tables use O(n log n) space.
    """
    if not values or k < 0:
        return 0

    minima = SparseTable(values, min)
    maxima = SparseTable(values, max)
    best = 0

    for start in range(len(values)):
        # Only the inclusive end index moves during this search.
        lo, hi = start, len(values) - 1
        while lo <= hi:
            end = (lo + hi) // 2
            spread = maxima.query(start, end) - minima.query(start, end)
            if spread <= k:
                best = max(best, end - start + 1)
                lo = end + 1
            else:
                hi = end - 1

    return best


if __name__ == "__main__":
    values = [3, 7, 1, 4, 5, 2, 8, 3, 7, 4]
    # [4, 5, 2] has length 3 and a spread of 5 - 2 = 3.
    print(longest_bounded_subarray(values, k=3))
