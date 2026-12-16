class Solution:
    def maxCoins(self, piles: list[int]) -> int:
        piles.sort()
        n = len(piles) // 3
        ans = 0

        for i in range(n, len(piles), 2):
            ans += piles[i]

        return ans