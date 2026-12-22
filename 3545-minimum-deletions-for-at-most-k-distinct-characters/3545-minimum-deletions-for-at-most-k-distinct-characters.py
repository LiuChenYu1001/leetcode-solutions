from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        freq = sorted(count.values())
        n = len(freq)

        if n < k:
            return 0

        return sum(freq[:n - k])