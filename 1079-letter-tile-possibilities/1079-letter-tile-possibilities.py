from collections import Counter

class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        count = Counter(tiles)
        ans = 0

        def backtrack():
            nonlocal ans
            
            for ch in count:
                if count[ch] == 0:
                    continue

                count[ch] -= 1
                ans += 1

                backtrack()

                count[ch] += 1

        backtrack()

        return ans