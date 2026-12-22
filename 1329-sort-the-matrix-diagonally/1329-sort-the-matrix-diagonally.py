from collections import defaultdict

class Solution:
    def diagonalSort(self, mat: list[list[int]]) -> list[list[int]]:
        m, n = len(mat), len(mat[0])
        diags = defaultdict(list)

        for r in range(m):
            for c in range(n):
                diags[r - c].append(mat[r][c])

        for diag in diags.values():
            diag.sort(reverse = True)

        for r in range(m):
            for c in range(n):
                mat[r][c] = diags[r - c].pop()

        return mat