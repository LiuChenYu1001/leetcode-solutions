from collections import defaultdict

class Solution:
    def sortMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        diags = defaultdict(list)

        for r in range(m):
            for c in range(n):
                diags[r - c].append(grid[r][c])

        for key, diag in diags.items():
            diag.sort(reverse = (key < 0))

        for r in range(m):
            for c in range(n):
                grid[r][c] = diags[r - c].pop()

        return grid