# subset sum table, returns every possible value of sum subset as boolean array
def subset_sum_table(A):
    S = sum(A)
    n = len(A)
    T = [[False] * (S + 1) for  _ in range(n + 1)]
    T[0][0] = True
    for i, x in enumerate(A, start = 1):
        for s in range(S + 1):
            T[i][s] = T[i - 1][s] or (s >= x and T[i - 1][s - x])
    return T[-1]