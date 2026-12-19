from collections import Counter

class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        words_set = Counter(words)
        n = len(s)
        ans = 0

        for i in range(n):
            if s[:i + 1] in words_set:
                ans += words_set[s[:i + 1]]

        return ans